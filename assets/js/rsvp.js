(function () {
  var form = document.getElementById("rsvp-form");
  if (!form) return;

  var guestsEl = document.getElementById("guests");
  var tpl = document.getElementById("guest-template");
  var statusEl = document.getElementById("form-status");
  var submitBtn = document.getElementById("rsvp-submit");

  function renumber() {
    var cards = guestsEl.querySelectorAll(".guest");
    cards.forEach(function (card, i) {
      card.querySelector("h4").textContent = i === 0 ? "You" : "Guest " + (i + 1);
      card.querySelector(".remove-guest").classList.toggle("hidden", cards.length === 1);
    });
  }

  function addGuest() {
    var node = tpl.content.firstElementChild.cloneNode(true);
    node.querySelector(".remove-guest").addEventListener("click", function () {
      node.remove();
      renumber();
    });
    // "Can't make it" clears the other events, and vice versa
    var none = node.querySelector('[data-event="none"]');
    var events = node.querySelectorAll('[data-event]:not([data-event="none"])');
    none.addEventListener("change", function () {
      if (none.checked) events.forEach(function (e) { e.checked = false; });
    });
    events.forEach(function (e) {
      e.addEventListener("change", function () { if (e.checked) none.checked = false; });
    });
    guestsEl.appendChild(node);
    renumber();
    return node;
  }

  addGuest();
  document.getElementById("add-guest").addEventListener("click", function () {
    addGuest().querySelector('[data-field="name"]').focus();
  });

  // Show talent details only when they want to perform
  var talentDetails = document.getElementById("talent-details");
  form.querySelectorAll('input[name="talent"]').forEach(function (r) {
    r.addEventListener("change", function () {
      talentDetails.classList.toggle("hidden", r.value === "No" && r.checked);
    });
  });

  // Prefill the "your name" field from the first guest
  guestsEl.addEventListener("input", function (e) {
    var first = guestsEl.querySelector('.guest [data-field="name"]');
    var nameCheck = document.getElementById("name_check");
    if (e.target === first && !nameCheck.dataset.touched) nameCheck.value = first.value;
  });
  document.getElementById("name_check").addEventListener("input", function () { this.dataset.touched = "1"; });

  function collect() {
    var fd = new FormData(form);
    var guests = [];
    guestsEl.querySelectorAll(".guest").forEach(function (card) {
      var g = {
        name: card.querySelector('[data-field="name"]').value.trim(),
        dietary: card.querySelector('[data-field="dietary"]').value.trim()
      };
      card.querySelectorAll("[data-event]").forEach(function (cb) { g[cb.dataset.event] = cb.checked; });
      guests.push(g);
    });
    return {
      submitted_by: (fd.get("submitted_by") || "").trim(),
      email: (fd.get("email") || "").trim(),
      phone: (fd.get("phone") || "").trim(),
      lodging: fd.get("lodging") || "",
      arrival: fd.get("arrival") || "",
      flying: fd.get("flying") || "",
      flight: fd.get("flight") || "",
      shuttles: fd.getAll("shuttles").join("; "),
      talent: fd.get("talent") || "No",
      act_type: fd.get("act_type") || "",
      act_people: fd.get("act_people") || "",
      act_desc: fd.get("act_desc") || "",
      song: fd.get("song") || "",
      notes: fd.get("notes") || "",
      guests: guests
    };
  }

  function validate(data) {
    if (data.guests.some(function (g) { return !g.name; })) return "Please add a name for each person.";
    if (data.guests.some(function (g) { return !(g.friday || g.saturday || g.sunday || g.none); }))
      return "Please pick at least one event (or “Can't make it”) for each person.";
    if (!/^\S+@\S+\.\S+$/.test(data.email)) return "Please add an email so we can send updates.";
    if (!data.submitted_by) return "Please add your name at the bottom.";
    return "";
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var data = collect();
    var err = validate(data);
    statusEl.classList.toggle("error", !!err);
    statusEl.textContent = err;
    if (err) return;

    submitBtn.disabled = true;
    submitBtn.textContent = "Sending...";

    var done = function () {
      form.classList.add("hidden");
      document.getElementById("rsvp-thanks").classList.remove("hidden");
      window.scrollTo({ top: 0, behavior: "smooth" });
    };

    if (!window.RSVP_ENDPOINT) {
      console.log("RSVP preview mode (no endpoint set):", data);
      setTimeout(done, 500);
      return;
    }

    // Apps Script web apps don't send CORS headers, so post as a simple form
    // request in no-cors mode. The response can't be read, so a network error
    // is the only failure we can detect.
    var body = new URLSearchParams();
    body.append("payload", JSON.stringify(data));
    fetch(window.RSVP_ENDPOINT, { method: "POST", mode: "no-cors", body: body })
      .then(done)
      .catch(function () {
        submitBtn.disabled = false;
        submitBtn.textContent = "Send RSVP";
        statusEl.classList.add("error");
        statusEl.textContent = "Something went wrong sending your RSVP. Please try again, or email hello@henandbean.com.";
      });
  });
})();
