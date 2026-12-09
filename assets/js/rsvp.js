(function () {
  var form = document.getElementById("rsvp-form");
  if (!form) return;

  var ENDPOINT = window.RSVP_ENDPOINT || "";   // empty = preview mode, nothing leaves this browser
  var KEY_TOKEN = "gd-rsvp-token";             // remembers this browser's RSVP so it reopens for editing
  var KEY_PREVIEW = "gd-rsvp-preview";

  var guestsEl = document.getElementById("guests");
  var tpl = document.getElementById("guest-template");
  var statusEl = document.getElementById("form-status");
  var submitBtn = document.getElementById("rsvp-submit");
  var talentDetails = document.getElementById("talent-details");
  var talentMaybe = document.getElementById("talent-maybe");
  var nameCheck = document.getElementById("name_check");

  function lsGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  var token = "";
  try { token = new URLSearchParams(location.search).get("edit") || ""; } catch (e) {}
  if (!token) token = lsGet(KEY_TOKEN) || "";

  // Talk to the Google Sheet. Sent as a plain form post so the browser needs no special permission.
  function api(action, payload) {
    var body = new URLSearchParams();
    body.append("action", action);
    body.append("payload", JSON.stringify(payload));
    return fetch(ENDPOINT, { method: "POST", body: body }).then(function (r) { return r.json(); });
  }

  // ---------- guests ----------
  function renumber() {
    var cards = guestsEl.querySelectorAll(".guest");
    cards.forEach(function (card, i) {
      card.querySelector("h4").textContent = i === 0 ? "You" : "Guest " + (i + 1);
      card.querySelector(".remove-guest").classList.add("hidden");
    });
  }

  function addGuest(g) {
    var node = tpl.content.firstElementChild.cloneNode(true);
    node.querySelector(".remove-guest").addEventListener("click", function () { node.remove(); renumber(); syncSections(); });
    var none = node.querySelector('[data-event="none"]');
    var events = node.querySelectorAll('[data-event]:not([data-event="none"])');
    none.addEventListener("change", function () { if (none.checked) events.forEach(function (e) { e.checked = false; }); });
    events.forEach(function (e) { e.addEventListener("change", function () { if (e.checked) none.checked = false; }); });
    if (g) {
      node.querySelector('[data-field="name"]').value = g.name || "";
      node.querySelector('[data-field="dietary"]').value = g.dietary || "";
      node.querySelectorAll("[data-event]").forEach(function (cb) { cb.checked = !!g[cb.dataset.event]; });
    }
    guestsEl.appendChild(node);
    if (guestsEl.querySelectorAll(".guest").length === 1) guestsEl.appendChild(plusWrap);
    renumber();
    return node;
  }

  // ---------- show only the questions that apply ----------
  var lodgingSet = document.getElementById("lodging-set");
  var transportSet = document.getElementById("transport-set");
  var carpoolSet = document.getElementById("carpool");
  var talentSet = document.getElementById("talent");
  var volunteerSet = document.getElementById("volunteer");
  var songSet = document.getElementById("song-set");
  var campPill = document.getElementById("camp-pill");
  var campNote = document.getElementById("camp-note");

  function days() {
    var d = { answered: false, fri: false, sat: false };
    guestsEl.querySelectorAll(".guest").forEach(function (c) {
      var f = c.querySelector('[data-event="friday"]').checked;
      var s = c.querySelector('[data-event="saturday"]').checked;
      var n = c.querySelector('[data-event="none"]').checked;
      if (f || s || n) d.answered = true;
      if (f) d.fri = true;
      if (s) d.sat = true;
    });
    if (!d.answered) { d.fri = true; d.sat = true; }   // until someone picks a day, show everything
    d.coming = d.fri || d.sat;
    return d;
  }

  function syncSections() {
    var d = days();
    lodgingSet.classList.toggle("hidden", !d.coming);
    transportSet.classList.toggle("hidden", !d.sat);
    carpoolSet.classList.toggle("hidden", !d.coming);
    talentSet.classList.toggle("hidden", !d.fri);
    volunteerSet.classList.toggle("hidden", !d.sat);
    songSet.classList.toggle("hidden", !d.coming);
    campPill.classList.toggle("hidden", !d.sat);
    campNote.classList.toggle("hidden", !d.sat);
    var camp = campPill.querySelector("input");
    if (!d.sat && camp.checked) camp.checked = false;
  }
  guestsEl.addEventListener("change", syncSections);

  // "Plus how many guests?" opens that many extra spots
  var plusWrap = document.getElementById("plus-wrap");
  var plusCount = document.getElementById("plus-count");
  function setGuestCount(extra) {
    var cards = guestsEl.querySelectorAll(".guest");
    for (var i = cards.length - 1; i > extra; i--) cards[i].remove();
    for (var k = guestsEl.querySelectorAll(".guest").length - 1; k < extra; k++) addGuest();
    renumber();
    syncSections();
  }
  plusCount.addEventListener("change", function () {
    var before = guestsEl.querySelectorAll(".guest").length;
    setGuestCount(parseInt(plusCount.value, 10) || 0);
    var cards = guestsEl.querySelectorAll(".guest");
    if (cards.length > before) cards[before].querySelector('[data-field="name"]').focus();
  });

  addGuest();
  syncSections();

  function syncTalent() {
    var picked = form.querySelector('input[name="talent"]:checked');
    var v = picked ? picked.value : "No";
    talentDetails.classList.toggle("hidden", v === "No");
    talentDetails.querySelectorAll(".yes-only").forEach(function (r) { r.classList.toggle("hidden", v !== "Yes"); });
    document.getElementById("act-desc-label").textContent = v === "Maybe" ? "Tell us your idea" : "Tell us about it";
    talentMaybe.classList.toggle("hidden", !picked || picked.value !== "Maybe");
  }
  form.querySelectorAll('input[name="talent"]').forEach(function (r) { r.addEventListener("change", syncTalent); });

  // Carpool: show the details for drivers or riders only
  var carpoolDetails = document.getElementById("carpool-details");
  function syncCarpool() {
    var picked = form.querySelector('input[name="carpool"]:checked');
    var role = picked ? picked.value : "";
    carpoolDetails.classList.toggle("hidden", !role);
    carpoolDetails.querySelector(".cp-driver").classList.toggle("hidden", role !== "Driver");
    carpoolDetails.querySelector(".cp-rider").classList.toggle("hidden", role !== "Rider");
  }
  form.querySelectorAll('input[name="carpool"]').forEach(function (r) { r.addEventListener("change", syncCarpool); });

  guestsEl.addEventListener("input", function (e) {
    var first = guestsEl.querySelector('.guest [data-field="name"]');
    if (e.target === first && !nameCheck.dataset.touched) nameCheck.value = first.value;
  });
  nameCheck.addEventListener("input", function () { this.dataset.touched = "1"; });

  // ---------- read and fill ----------
  var TEXT = ["submitted_by", "email", "phone", "act_people", "act_desc", "av_needs", "notes", "song",
    "carpool_seats", "carpool_riders", "carpool_from", "carpool_depart", "carpool_return", "carpool_notes"];
  var RADIO = ["lodging", "transport", "talent", "carpool"];

  function collect() {
    var fd = new FormData(form);
    var data = { token: token, guests: [] };
    TEXT.forEach(function (k) { data[k] = String(fd.get(k) || "").trim(); });
    RADIO.forEach(function (k) { data[k] = fd.get(k) || ""; });
    if (!data.talent) data.talent = "No";
    data.volunteer = fd.get("volunteer") ? "Yes" : "";
    // keep only the carpool answers that match the chosen role
    if (data.carpool !== "Driver") data.carpool_seats = "";
    if (data.carpool !== "Rider") data.carpool_riders = "";
    if (!data.carpool) ["carpool_from", "carpool_depart", "carpool_return", "carpool_notes"].forEach(function (k) { data[k] = ""; });
    guestsEl.querySelectorAll(".guest").forEach(function (card) {
      var g = {
        name: card.querySelector('[data-field="name"]').value.trim(),
        dietary: card.querySelector('[data-field="dietary"]').value.trim()
      };
      card.querySelectorAll("[data-event]").forEach(function (cb) { g[cb.dataset.event] = cb.checked; });
      data.guests.push(g);
    });
    if (data.guests.length) data.submitted_by = data.guests[0].name;
    var d = days();
    if (!d.coming) { data.lodging = ""; data.carpool = ""; data.song = ""; }
    if (!d.sat) { data.transport = ""; data.volunteer = ""; if (data.lodging === "Camping at the Ranch") data.lodging = ""; }
    if (!d.fri) data.talent = "No";
    if (data.talent !== "Yes") { data.act_people = ""; data.av_needs = ""; }
    if (data.talent === "No") data.act_desc = "";
    if (!data.carpool) ["carpool_seats", "carpool_riders", "carpool_from", "carpool_depart", "carpool_return", "carpool_notes"].forEach(function (k) { data[k] = ""; });
    return data;
  }

  function fill(data, when) {
    plusWrap.remove();
    guestsEl.innerHTML = "";
    (data.guests && data.guests.length ? data.guests : [null]).forEach(addGuest);
    plusCount.value = String(Math.min(4, guestsEl.querySelectorAll(".guest").length - 1));
    TEXT.forEach(function (k) { if (form.elements[k]) form.elements[k].value = data[k] || ""; });
    RADIO.forEach(function (k) {
      form.querySelectorAll('input[name="' + k + '"]').forEach(function (r) { r.checked = r.value === data[k]; });
    });
    if (form.elements.volunteer) form.elements.volunteer.checked = data.volunteer === "Yes";
    nameCheck.dataset.touched = "1";
    syncTalent();
    syncCarpool();
    syncSections();
    var note = document.getElementById("editing-note");
    var d = when ? new Date(when) : null;
    document.getElementById("editing-when").textContent =
      d && !isNaN(d) ? " on " + d.toLocaleDateString(undefined, { month: "long", day: "numeric" }) : "";
    note.classList.remove("hidden");
    document.getElementById("lookup").classList.add("hidden");
    submitBtn.textContent = "Update RSVP";
  }

  // Coming back: reopen the saved RSVP
  if (ENDPOINT && token) {
    api("get", { token: token }).then(function (res) {
      if (res && res.ok) { lsSet(KEY_TOKEN, token); fill(res.data, res.updated); }
      else { token = ""; lsSet(KEY_TOKEN, ""); }
    }).catch(function () {});
  } else if (!ENDPOINT) {
    try {
      var saved = JSON.parse(lsGet(KEY_PREVIEW) || "null");
      if (saved) fill(saved.data, saved.updated);
    } catch (e) {}
  }

  // ---------- lost link ----------
  var lookupForm = document.getElementById("lookup-form");
  var lookupStatus = document.getElementById("lookup-status");
  lookupForm.addEventListener("submit", function (e) {
    e.preventDefault();
    var email = document.getElementById("lookup-email").value.trim();
    lookupStatus.classList.remove("error");
    if (!/^\S+@\S+\.\S+$/.test(email)) {
      lookupStatus.classList.add("error");
      lookupStatus.textContent = "Please enter the email you used for your RSVP.";
      return;
    }
    if (!ENDPOINT) {
      lookupStatus.textContent = "Preview mode: once the form is connected to the Google Sheet, this emails the link.";
      return;
    }
    lookupStatus.textContent = "Sending...";
    api("resend", { email: email }).then(function () {
      lookupStatus.textContent = "If we have an RSVP under that email, a link is on its way.";
    }).catch(function () {
      lookupStatus.classList.add("error");
      lookupStatus.textContent = "That didn't go through. Please try again, or text us.";
    });
  });

  // ---------- send ----------
  function validate(data) {
    var cards = guestsEl.querySelectorAll(".guest");
    for (var i = 0; i < cards.length; i++) {
      var g = data.guests[i];
      if (!g.name) return { el: cards[i].querySelector('[data-field="name"]'), msg: "Please add a name." };
      if (!(g.friday || g.saturday || g.none))
        return { el: cards[i].querySelector(".pills"), msg: "Please pick the days " + g.name + " will be there, or “Can't make it”." };
    }
    if (!/^\S+@\S+\.\S+$/.test(data.email)) return { el: document.getElementById("email"), msg: "Please add an email so we can send you a copy and updates." };
    return null;
  }

  function clearErrors() {
    form.querySelectorAll(".invalid").forEach(function (el) { el.classList.remove("invalid"); });
    form.querySelectorAll(".field-error").forEach(function (el) { el.remove(); });
  }

  function showError(err) {
    clearErrors();
    err.el.classList.add("invalid");
    var p = document.createElement("p");
    p.className = "field-error";
    p.setAttribute("role", "alert");
    p.textContent = err.msg;
    err.el.insertAdjacentElement("afterend", p);
    err.el.scrollIntoView({ behavior: "smooth", block: "center" });
    if (err.el.tagName === "INPUT") err.el.focus({ preventScroll: true });
  }
  form.addEventListener("input", function (e) {
    var bad = e.target.closest(".invalid");
    if (bad) clearErrors();
  });
  form.addEventListener("change", function (e) {
    var bad = e.target.closest(".invalid");
    if (bad) clearErrors();
  });

  function done(message) {
    document.getElementById("thanks-note").textContent = message;
    form.classList.add("hidden");
    document.getElementById("editing-note").classList.add("hidden");
    document.getElementById("lookup").classList.add("hidden");
    document.getElementById("rsvp-thanks").classList.remove("hidden");
    document.body.classList.add("rsvp-done");
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var data = collect();
    var err = validate(data);
    statusEl.classList.toggle("error", !!err);
    statusEl.textContent = err ? "Almost there: please fill in the highlighted item above." : "";
    if (err) { showError(err); return; }
    clearErrors();

    var label = submitBtn.textContent;
    submitBtn.disabled = true;
    submitBtn.textContent = "Sending...";

    if (!ENDPOINT) {
      lsSet(KEY_PREVIEW, JSON.stringify({ data: data, updated: new Date().toISOString() }));
      setTimeout(function () {
        done("Preview mode: this RSVP is saved in this browser only. Come back to this page to see it reopen for editing.");
      }, 400);
      return;
    }

    api("save", data).then(function (res) {
      if (!res || !res.ok) throw new Error((res && res.error) || "not saved");
      token = res.token;
      lsSet(KEY_TOKEN, token);
      done("We got your RSVP and emailed you a copy. The link in that email opens your RSVP any time you need to change it.");
    }).catch(function () {
      submitBtn.disabled = false;
      submitBtn.textContent = label;
      statusEl.classList.add("error");
      statusEl.textContent = "Something went wrong sending your RSVP. Please try again, or text us.";
    });
  });
})();
