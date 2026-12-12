// Registry, "A few things we'd love": guests mark an item they're getting so nobody doubles up.
// Claims live on the Registry tab of the RSVP Google Sheet (same endpoint as the RSVP form).
// With no endpoint set (preview), claims only last until the page reloads.
(function () {
  var list = document.getElementById("gifts");
  if (!list) return;

  var ENDPOINT = window.RSVP_ENDPOINT || "";
  var GIFTED = "Already gifted. Thank you!";
  var items = Array.prototype.slice.call(list.querySelectorAll("li.gift"));
  var previewClaims = {};   // preview mode only: item -> undo token

  function api(action, payload) {
    if (!ENDPOINT) return Promise.resolve(preview(action, payload));
    var body = new URLSearchParams();
    body.append("action", action);
    body.append("payload", JSON.stringify(payload));
    return fetch(ENDPOINT, { method: "POST", body: body }).then(function (r) { return r.json(); });
  }

  function preview(action, p) {
    if (action === "gifts") return { ok: true, full: previewFull() };
    if (action === "claim") {
      if (previewClaims[p.item]) return { ok: false, full: true };
      previewClaims[p.item] = "preview-" + p.item;
      return { ok: true };
    }
    if (action === "unclaim") {
      var hit = Object.keys(previewClaims).filter(function (k) { return previewClaims[k] === p.token; })[0];
      if (!hit) return { ok: false };
      delete previewClaims[hit];
      return { ok: true, item: hit, full: previewFull() };
    }
    return { ok: false };
  }

  function previewFull() {
    var full = {};
    Object.keys(previewClaims).forEach(function (k) { full[k] = true; });
    return full;
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  function nameOf(li) { var b = li.querySelector("b"); return b ? b.textContent : ""; }

  function clear(li) {
    li.querySelectorAll(".gift-act, .gift-form, .gift-msg").forEach(function (n) { n.remove(); });
  }

  function showGifted(li, note) {
    clear(li);
    li.classList.add("gifted");
    li.appendChild(el("span", "gift-act gift-done", GIFTED));
    if (note) li.appendChild(el("p", "gift-msg", note));
  }

  function showOpen(li) {
    clear(li);
    li.classList.remove("gifted");
    var b = el("button", "gift-act gift-claim", "I'll get this »");
    b.type = "button";
    b.addEventListener("click", function () { openForm(li); });
    li.appendChild(b);
  }

  function openForm(li) {
    items.forEach(function (o) { var f = o.querySelector(".gift-form"); if (f && o !== li) showOpen(o); });
    clear(li);
    var f = el("form", "gift-form");
    f.noValidate = true;
    f.innerHTML =
      '<label>Your name<input type="text" name="name" autocomplete="name" maxlength="120"></label>' +
      '<label>Your email<input type="email" name="email" autocomplete="email" maxlength="200"></label>' +
      '<p class="gift-help">Only we see your name. We\'ll email you a link in case you change your mind.</p>' +
      '<div class="gift-btns"><button type="submit" class="btn sm">I\'m getting it</button> <button type="button" class="gift-cancel">Never mind</button></div>' +
      '<p class="field-error" hidden></p>';
    li.appendChild(f);
    var err = f.querySelector(".field-error");
    f.querySelector(".gift-cancel").addEventListener("click", function () { showOpen(li); });
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = f.elements.name.value.trim(), email = f.elements.email.value.trim();
      f.querySelectorAll("input").forEach(function (i) { i.classList.remove("invalid"); });
      if (!name) { f.elements.name.classList.add("invalid"); err.textContent = "Please add your name."; err.hidden = false; f.elements.name.focus(); return; }
      if (!/^\S+@\S+\.\S+$/.test(email)) { f.elements.email.classList.add("invalid"); err.textContent = "Please add an email we can reach you at."; err.hidden = false; f.elements.email.focus(); return; }
      var btn = f.querySelector("button[type=submit]");
      btn.disabled = true; btn.textContent = "Sending…"; err.hidden = true;
      api("claim", { item: li.dataset.gift, name: name, email: email }).then(function (r) {
        if (r.ok) showGifted(li, "You're down for this one. We sent you an email with a link in case you change your mind.");
        else if (r.full) showGifted(li, "Someone beat you to it! Maybe one of the others?");
        else throw new Error(r.error || "failed");
      }).catch(function () {
        btn.disabled = false; btn.textContent = "I'm getting it";
        err.textContent = "That didn't go through. Please try again in a minute.";
        err.hidden = false;
      });
    });
    f.elements.name.focus();
  }

  function apply(full) {
    items.forEach(function (li) {
      if (li.querySelector(".gift-form")) return;   // leave a half-filled form alone
      if (full && full[li.dataset.gift]) { if (!li.classList.contains("gifted")) showGifted(li); }
      else showOpen(li);
    });
  }

  // Start with every item open, then mark the ones already claimed.
  items.forEach(showOpen);
  var ready = api("gifts", {}).then(function (r) {
    if (!r || !r.ok) return;
    apply(r.full);
  }).catch(function () {});

  // A link from the claim email: faq.html?unclaim=TOKEN#registry
  var undo = "";
  try { undo = new URLSearchParams(location.search).get("unclaim") || ""; } catch (e) {}
  if (undo) {
    var box = el("div", "gift-undo");
    box.innerHTML = '<p>Changed your mind? No problem. This puts the gift back on the list for someone else.</p>' +
      '<div class="gift-btns"><button type="button" class="btn sm">Release my gift</button> <button type="button" class="gift-cancel">Keep it</button></div>';
    list.parentNode.insertBefore(box, list);
    var done = function (text) { box.innerHTML = ""; box.appendChild(el("p", "", text)); };
    box.querySelector(".gift-cancel").addEventListener("click", function () { box.remove(); });
    box.querySelector(".btn").addEventListener("click", function () {
      var b = this; b.disabled = true; b.textContent = "Releasing…";
      api("unclaim", { token: undo }).then(function (r) {
        if (!r.ok) return done("We couldn't find that gift. It may already be released. Email us if something looks off.");
        ready.then(function () {
          apply(r.full);
          done("Done. It's back on the list.");
        });
      }).catch(function () { b.disabled = false; b.textContent = "Release my gift"; });
    });
    setTimeout(function () { box.scrollIntoView({ block: "center" }); }, 300);
  }
})();
