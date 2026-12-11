/**
 * Gina & David RSVP receiver.
 *
 * Paste this into Extensions > Apps Script on your RSVP Google Sheet,
 * then Deploy > New deployment > Web app (Execute as: Me, Access: Anyone).
 *
 * What it does:
 *   - Saves each RSVP to this sheet (tabs are created on the first RSVP):
 *       Responses  one row per RSVP form (household), with Volunteer and Dance song columns at the end
 *       Guests     one row per person, with Friday / Saturday attendance
 *       Variety    one row per variety show signup, with A/V needs
 *       Carpool    one row per household offering or asking for a ride from Seattle
 *   - Emails YOU each time an RSVP arrives or changes.
 *   - Emails the GUEST a confirmation with a personal link to edit their RSVP.
 *   - When a guest edits, their old rows are replaced, not duplicated.
 */

// ---- Settings -------------------------------------------------------------
var SITE_URL = "https://ginaanddavid.com";  // where the site lives (no trailing slash)
var NOTIFY_EMAIL = "";                    // blank = the Google account that owns this sheet
var NOTIFY_ME = true;                     // email you on every new or changed RSVP
var EMAIL_GUESTS = true;                  // email guests their confirmation + edit link
// ---------------------------------------------------------------------------

var RESPONSE_HEADERS = ["First sent", "Last updated", "Submitted by", "Email", "Phone", "Party size", "Guest names",
  "Fri count", "Sat count", "Lodging", "Getting to the Ranch", "Variety show", "Notes", "Edit link", "Token", "Raw", "Volunteer", "Dance song"];
var GUEST_HEADERS = ["Updated", "Name", "Party contact", "Friday", "Saturday", "Not attending", "Dietary", "Lodging", "Getting to the Ranch", "Token"];
var VARIETY_HEADERS = ["Updated", "Contact", "Email", "Interest", "Performers", "Description", "A/V needs", "Token"];
var CARPOOL_HEADERS = ["Updated", "Driver or rider", "Contact", "Email", "Phone", "Open seats", "Riders", "Leaving from", "Heading over", "Heading back", "Notes", "Token"];
var TOKEN_COL = { Responses: 15, Guests: 10, Variety: 8, Carpool: 12 };

function doPost(e) {
  try {
    var action = e.parameter.action || "save";
    var data = JSON.parse(e.parameter.payload || "{}");
    if (action === "get") return json_(get_(data));
    if (action === "resend") return json_(resend_(data));
    return json_(save_(data));
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  }
}

// Visiting the web app URL in a browser shows this: a quick way to confirm it's live.
function doGet() {
  return ContentService.createTextOutput("Gina & David RSVP endpoint is running.");
}

// ---- save (new or update) --------------------------------------------------
function save_(raw) {
  var data = tidy_(raw);
  if (!data.guests.length || !/^\S+@\S+\.\S+$/.test(data.email)) return { ok: false, error: "missing name or email" };

  var lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var responses = sheet_(ss, "Responses", RESPONSE_HEADERS);
    var now = new Date();
    var row = data.token ? findRow_(responses, TOKEN_COL.Responses, data.token) : 0;
    var isUpdate = row > 0;
    var token = isUpdate ? data.token : Utilities.getUuid();
    var firstSent = isUpdate ? responses.getRange(row, 1).getValue() : now;
    var link = SITE_URL + "/rsvp.html?edit=" + token;
    data.token = token;

    var count = function (key) { return data.guests.filter(function (g) { return g[key]; }).length; };
    var values = [firstSent, now, data.submitted_by, data.email, data.phone, data.guests.length,
      data.guests.map(function (g) { return g.name; }).join(", "),
      count("friday"), count("saturday"), data.lodging, data.transport, data.talent, data.notes,
      link, token, JSON.stringify(data), data.volunteer, data.song].map(safe_);
    if (isUpdate) responses.getRange(row, 1, 1, values.length).setValues([values]);
    else responses.appendRow(values);

    var guests = sheet_(ss, "Guests", GUEST_HEADERS);
    removeRows_(guests, TOKEN_COL.Guests, token);
    data.guests.forEach(function (g) {
      guests.appendRow([now, g.name, data.submitted_by, g.friday, g.saturday, g.none, g.dietary, data.lodging, data.transport, token].map(safe_));
    });

    var variety = sheet_(ss, "Variety", VARIETY_HEADERS);
    removeRows_(variety, TOKEN_COL.Variety, token);
    if (data.talent !== "No") {
      variety.appendRow([now, data.submitted_by, data.email, data.talent, data.act_people, data.act_desc, data.av_needs, token].map(safe_));
    }

    var carpool = sheet_(ss, "Carpool", CARPOOL_HEADERS);
    removeRows_(carpool, TOKEN_COL.Carpool, token);
    if (data.carpool) {
      carpool.appendRow([now, data.carpool, data.submitted_by, data.email, data.phone, data.carpool_seats, data.carpool_riders,
        data.carpool_from, data.carpool_depart, data.carpool_return, data.carpool_notes, token].map(safe_));
    }
  } finally {
    lock.releaseLock();
  }

  // Email after the sheet is safely written. A mail hiccup never loses an RSVP.
  try { if (NOTIFY_ME) notifyOwner_(data, isUpdate); } catch (err) {}
  try { if (EMAIL_GUESTS) emailGuest_(data, link, isUpdate); } catch (err) {}
  return { ok: true, token: token };
}

// ---- reopen an RSVP for editing ---------------------------------------------
function get_(q) {
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Responses");
  var row = sh && q.token ? findRow_(sh, TOKEN_COL.Responses, String(q.token)) : 0;
  if (!row) return { ok: false };
  var data = JSON.parse(sh.getRange(row, 16).getValue());
  var updated = sh.getRange(row, 2).getValue();
  return { ok: true, data: data, updated: updated instanceof Date ? updated.toISOString() : "" };
}

// ---- lost link: email it again. Never says whether the email was found. ------
function resend_(q) {
  var email = String(q.email || "").trim().toLowerCase();
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Responses");
  if (!sh || !/^\S+@\S+\.\S+$/.test(email)) return { ok: true };
  var rows = sh.getDataRange().getValues();
  for (var i = rows.length - 1; i >= 1; i--) {
    if (String(rows[i][3]).trim().toLowerCase() === email) {
      MailApp.sendEmail(email, "Your RSVP link for Gina & David's wedding",
        "Here's the link to see or change your RSVP:\n\n" + rows[i][13] + "\n\nMore soon,\nGina & David", { name: "Gina & David" });
      break;
    }
  }
  return { ok: true };
}

// ---- emails -----------------------------------------------------------------
function summary_(d) {
  var lines = d.guests.map(function (g) {
    var days = g.none ? "can't make it" : [g.friday ? "Friday" : "", g.saturday ? "Saturday" : ""].filter(String).join(" + ");
    return "  " + g.name + ": " + days + (g.dietary ? ". Dietary: " + g.dietary : "");
  });
  lines.push("", "Staying: " + (d.lodging || "not answered"), "Getting to the Ranch: " + (d.transport || "not answered"));
  lines.push("Variety show: " + (d.talent === "No" ? "cheering" : (d.talent === "Maybe" ? "I'll think of something" : "I've got an act") + (d.act_desc ? ", " + d.act_desc : "")));
  if (d.talent !== "No" && d.av_needs) lines.push("A/V needs: " + d.av_needs);
  if (d.carpool === "Driver") lines.push("Carpool: driving from " + (d.carpool_from || "Seattle") + ", " + (d.carpool_seats || "?") + " open seat(s), " + (d.carpool_depart || "time TBD"));
  if (d.carpool === "Rider") lines.push("Carpool: " + (d.carpool_riders || "?") + " looking for a ride from " + (d.carpool_from || "Seattle") + ", " + (d.carpool_depart || "time TBD"));
  if (d.volunteer === "Yes") lines.push("Volunteering: yes, happy to help");
  if (d.song) lines.push("Dance floor song: " + d.song);
  if (d.notes) lines.push("Notes: " + d.notes);
  return lines.join("\n");
}

function notifyOwner_(d, isUpdate) {
  var to = NOTIFY_EMAIL || Session.getEffectiveUser().getEmail();
  var coming = d.guests.filter(function (g) { return !g.none; }).length;
  MailApp.sendEmail(to, (isUpdate ? "RSVP changed: " : "New RSVP: ") + d.submitted_by + " (" + coming + " coming)",
    summary_(d) + "\n\nFrom: " + d.submitted_by + " <" + d.email + ">" + (d.phone ? " " + d.phone : "") +
    "\n\nAll RSVPs: " + SpreadsheetApp.getActiveSpreadsheet().getUrl());
}

var RANCH_MAP = "https://www.google.com/maps?q=Elkhorn+Ranch,+Ellensburg,+WA+98926&ftid=0x54998eaf31bc0dfb:0x3cc4f636c0b38bde";

function emailGuest_(d, link, isUpdate) {
  var coming = d.guests.filter(function (g) { return !g.none; });
  var subject = (isUpdate ? "Your updated RSVP" : "Your RSVP") + " for Gina & David's wedding";
  var body = "Thanks, " + d.submitted_by + "! Here's what we have for you:\n\n" +
    (coming.length ? summary_(d) : d.guests.map(function (g) { return "  " + g.name + ": can't make it"; }).join("\n"));

  if (!coming.length) {
    body += "\n\nWe'll miss you! If your plans change, this link opens your RSVP so you can update it:\n" + link +
      "\n\nWith love,\nGina & David";
  } else {
    var fri = coming.some(function (g) { return g.friday; });
    var sat = coming.some(function (g) { return g.saturday; });
    var plan = [];
    if (fri) plan.push("Friday, May 14: Welcome & Variety Show, 5 to 9pm at Kittitas Cafe & Backyard, 301 Main St, Kittitas, WA 98934");
    if (sat) plan.push("Saturday, May 15: The Wedding at Elkhorn Ranch. Arrive between 1 and 3pm, ceremony at 4pm\n  " + RANCH_MAP);

    var next = [];
    if (d.lodging === "Camping at the Ranch") next.push("Camping: plan to arrive Friday, May 14, between 10am and 3pm, and camp Friday and Saturday nights (no Saturday arrivals, please). We'll email the address, where to pitch your tent and what to bring.");
    if (sat && d.transport === "Downtown shuttle") next.push("Shuttle: we'll email the shuttle schedule closer to the date, and you'll use your RSVP link to pick your times.");
    if (sat && d.transport === "Driving to the Ranch Gate") next.push("Parking: closer to the date, we'll email directions to the Ranch Gate, where a shuttle takes you up the canyon.");
    if (sat && d.transport !== "Downtown shuttle" && d.transport !== "Driving to the Ranch Gate")
      next.push("Getting to the Ranch: we'll email shuttle and parking details closer to the date. You can update your choice any time with your RSVP link.");
    if (d.carpool === "Driver") next.push("Carpool: closer to the date, we'll email you to introduce riders heading the same way.");
    if (d.carpool === "Rider") next.push("Carpool: closer to the date, we'll email you to introduce a driver heading the same way.");
    if (d.talent === "Yes") next.push("Variety show: hooray! We'll be in touch about your act and A/V.");
    if (d.talent === "Maybe") next.push("Variety show: great! Come back and tell us the gist of it when you're ready, using the edit link below.");
    if (d.volunteer === "Yes") next.push("Volunteering: thank you! We'll reach out if we have a job for you.");

    body += "\n\nThe plan:\n" + plan.map(function (l) { return "  " + l; }).join("\n");
    if (next.length) body += "\n\nWhat happens next:\n" + next.map(function (l) { return "  " + l; }).join("\n");
    body += "\n\nMost answers live at " + SITE_URL + "/faq.html" +
      "\n\nNeed to change something? This link opens your RSVP:\n" + link +
      "\n\nMore soon,\nGina & David";
  }
  MailApp.sendEmail(d.email, subject, body, { name: "Gina & David" });
}

// ---- helpers ----------------------------------------------------------------
function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function sheet_(ss, name, headers) {
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(headers);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, headers.length).setFontWeight("bold");
  } else if (sh.getLastColumn() < headers.length) {
    // A tab made before a column was added: fill in the missing header(s) at the end.
    var start = sh.getLastColumn() + 1;
    sh.getRange(1, start, 1, headers.length - start + 1).setValues([headers.slice(start - 1)]).setFontWeight("bold");
  }
  return sh;
}

function findRow_(sh, col, token) {
  var last = sh.getLastRow();
  if (last < 2) return 0;
  var vals = sh.getRange(2, col, last - 1, 1).getValues();
  for (var i = 0; i < vals.length; i++) if (vals[i][0] === token) return i + 2;
  return 0;
}

function removeRows_(sh, col, token) {
  var last = sh.getLastRow();
  if (last < 2) return;
  var vals = sh.getRange(2, col, last - 1, 1).getValues();
  for (var i = vals.length - 1; i >= 0; i--) if (vals[i][0] === token) sh.deleteRow(i + 2);
}

// Keep only the fields we expect, as plain text of a sane length.
function tidy_(raw) {
  var s = function (v, n) { return String(v == null ? "" : v).trim().slice(0, n || 300); };
  var d = {
    token: s(raw.token, 60), submitted_by: s(raw.submitted_by), email: s(raw.email), phone: s(raw.phone, 40),
    lodging: s(raw.lodging, 60), transport: s(raw.transport, 60),
    talent: ["Yes", "Maybe"].indexOf(raw.talent) >= 0 ? raw.talent : "No",
    volunteer: raw.volunteer === "Yes" ? "Yes" : "",
    act_people: s(raw.act_people), act_desc: s(raw.act_desc, 2000), av_needs: s(raw.av_needs, 2000), notes: s(raw.notes, 2000), song: s(raw.song, 200),
    carpool: ["Driver", "Rider"].indexOf(raw.carpool) >= 0 ? raw.carpool : "",
    carpool_seats: s(raw.carpool_seats, 10), carpool_riders: s(raw.carpool_riders, 10), carpool_from: s(raw.carpool_from, 120),
    carpool_depart: s(raw.carpool_depart, 120), carpool_return: s(raw.carpool_return, 120), carpool_notes: s(raw.carpool_notes, 500),
    guests: []
  };
  (Array.isArray(raw.guests) ? raw.guests : []).slice(0, 12).forEach(function (g) {
    if (g && s(g.name)) d.guests.push({ name: s(g.name), dietary: s(g.dietary), friday: !!g.friday, saturday: !!g.saturday, none: !!g.none });
  });
  return d;
}

// Text that starts with = + - @ would be read by Sheets as a formula. Store it as plain text.
function safe_(v) {
  return typeof v === "string" && /^[=+\-@]/.test(v) ? "'" + v : v;
}

// Run this once from the editor if Google ever stops the script from opening the sheet or sending mail:
// it asks for both permissions (tick "Select all" on the approval screen).
function authorize() {
  SpreadsheetApp.getActiveSpreadsheet().getName();
  MailApp.getRemainingDailyQuota();
}
