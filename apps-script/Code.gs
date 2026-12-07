/**
 * Hen & Bean RSVP receiver.
 * Paste this into Extensions > Apps Script on your RSVP Google Sheet,
 * then Deploy > New deployment > Web app (Execute as: Me, Access: Anyone).
 *
 * Writes to three tabs, created automatically on the first RSVP:
 *   Responses  one row per RSVP form (household / travel group)
 *   Guests     one row per person, with per-event attendance
 *   Talent     one row per talent show signup
 */

var RESPONSE_HEADERS = [
  "Submitted", "Submitted by", "Email", "Phone", "Party size", "Guest names",
  "Fri count", "Sat count", "Sun count", "Lodging", "Arrival", "Flying",
  "Flight", "Shuttles", "Talent", "Song", "Notes"
];
var GUEST_HEADERS = ["Submitted", "Name", "Party contact", "Friday", "Saturday", "Sunday", "Not attending", "Dietary", "Lodging", "Shuttles"];
var TALENT_HEADERS = ["Submitted", "Contact", "Email", "Interest", "Act type", "Performers", "Description"];

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var data = JSON.parse(e.parameter.payload);
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var now = new Date();
    var guests = data.guests || [];
    var count = function (key) { return guests.filter(function (g) { return g[key]; }).length; };

    sheet_(ss, "Responses", RESPONSE_HEADERS).appendRow([
      now, data.submitted_by, data.email, data.phone, guests.length,
      guests.map(function (g) { return g.name; }).join(", "),
      count("friday"), count("saturday"), count("sunday"),
      data.lodging, data.arrival, data.flying, data.flight, data.shuttles,
      data.talent, data.song, data.notes
    ]);

    var gs = sheet_(ss, "Guests", GUEST_HEADERS);
    guests.forEach(function (g) {
      gs.appendRow([now, g.name, data.submitted_by, !!g.friday, !!g.saturday, !!g.sunday, !!g.none, g.dietary, data.lodging, data.shuttles]);
    });

    if (data.talent && data.talent !== "No") {
      sheet_(ss, "Talent", TALENT_HEADERS).appendRow([
        now, data.submitted_by, data.email, data.talent, data.act_type, data.act_people, data.act_desc
      ]);
    }

    return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: String(err) })).setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

// Visiting the web app URL in a browser shows this, which is a quick way to confirm it's live.
function doGet() {
  return ContentService.createTextOutput("Hen & Bean RSVP endpoint is running.");
}

function sheet_(ss, name, headers) {
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(headers);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, headers.length).setFontWeight("bold");
  }
  return sh;
}
