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
      card.querySelector(".remove-guest").classList.toggle("hidden", cards.length === 1);
    });
  }

  function addGuest(g) {
    var node = tpl.content.firstElementChild.cloneNode(true);
    node.querySelector(".remove-guest").addEventListener("click", function () { node.remove(); renumber(); });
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
    renumber();
    return node;
  }

  addGuest();
  document.getElementById("add-guest").addEventListener("click", function () {
    addGuest().querySelector('[data-field="name"]').focus();
  });

  function syncTalent() {
    var picked = form.querySelector('input[name="talent"]:checked');
    talentDetails.classList.toggle("hidden", !picked || picked.value === "No");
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
  var TEXT = ["submitted_by", "email", "phone", "act_people", "act_desc", "av_needs", "notes",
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
    return data;
  }

  function fill(data, when) {
    guestsEl.innerHTML = "";
    (data.guests && data.guests.length ? data.guests : [null]).forEach(addGuest);
    TEXT.forEach(function (k) { if (form.elements[k]) form.elements[k].value = data[k] || ""; });
    RADIO.forEach(function (k) {
      form.querySelectorAll('input[name="' + k + '"]').forEach(function (r) { r.checked = r.value === data[k]; });
    });
    if (form.elements.volunteer) form.elements.volunteer.checked = data.volunteer === "Yes";
    nameCheck.dataset.touched = "1";
    syncTalent();
    syncCarpool();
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
    if (data.guests.some(function (g) { return !g.name; })) return "Please add a name for each person.";
    if (data.guests.some(function (g) { return !(g.friday || g.saturday || g.none); }))
      return "Please mark Friday, Saturday or “Can't make it” for each person.";
    if (!data.submitted_by) return "Please add your name.";
    if (!/^\S+@\S+\.\S+$/.test(data.email)) return "Please add an email so we can send updates.";
    return "";
  }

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
    statusEl.textContent = err;
    if (err) return;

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
