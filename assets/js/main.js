document.documentElement.classList.add("js");

// Mobile menu
(function () {
  var btn = document.querySelector(".nav-toggle");
  var nav = document.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
  }
})();

// Things settle into place as they scroll into view
(function () {
  var sel = ".reveal, .stroke, .print, .doodle, .grow, .map, .sched li, .steps li, .critters li";
  var items = document.querySelectorAll(sel);
  if (!("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("in"); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    var n = 0;
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      // list rows arrive one after another
      if (e.target.tagName === "LI") e.target.style.transitionDelay = (n++ * 70) + "ms";
      e.target.classList.add("in");
      io.unobserve(e.target);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
  items.forEach(function (el) { io.observe(el); });
})();

// Style preview B: the big split wordmark settles into a slim bar once you scroll
(function () {
  var hero = document.querySelector(".hero-b"), ticking = false;
  function check() {
    var limit = hero ? hero.offsetHeight * 0.55 : 40;
    document.body.classList.toggle("scrolled", window.scrollY > limit);
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(check); }
  }, { passive: true });
  check();
})();

// The invitation pop-up on the home page
(function () {
  var pop = document.getElementById("invite");
  if (!pop) return;
  var last = null;
  function open(e) { last = document.activeElement; pop.hidden = false; requestAnimationFrame(function () { pop.classList.add("on"); }); if (e) pop.querySelector(".close").focus({ preventScroll: true }); }
  function close() { pop.classList.remove("on"); setTimeout(function () { pop.hidden = true; }, 350); if (last && last.focus) last.focus({ preventScroll: true }); }
  pop.querySelector(".close").addEventListener("click", close);
  pop.addEventListener("click", function (e) { if (e.target === pop) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !pop.hidden) close(); });
  document.querySelectorAll("[data-open-invite]").forEach(function (b) { b.addEventListener("click", open); });
  // opens by itself once per visit; the "See the invitation" link brings it back
  var seen = false;
  try { seen = sessionStorage.getItem("gd-invite-seen") === "1"; } catch (err) {}
  if (!seen) { open(); try { sessionStorage.setItem("gd-invite-seen", "1"); } catch (err) {} }
})();

// Close an open "Add to calendar" menu on an outside click or Escape
document.addEventListener('click', function (e) {
  document.querySelectorAll('details.addcal[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); });
});
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') document.querySelectorAll('details.addcal[open]').forEach(function (d) { d.removeAttribute('open'); });
});
