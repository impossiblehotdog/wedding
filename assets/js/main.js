document.documentElement.classList.add("js");

// Mobile menu
(function () {
  var btn = document.querySelector(".nav-toggle");
  var nav = document.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "Close" : "Menu";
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

// The home photo drifts more slowly than the page
(function () {
  var hero = document.querySelector(".hero");
  if (!hero || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var img = hero.querySelector("img"), text = hero.querySelector(".hero-text"), ticking = false;
  function move() {
    var y = window.scrollY;
    if (y < hero.offsetHeight) {
      img.style.transform = "translateY(" + (y * 0.22) + "px)";
      text.style.transform = "translateY(" + (y * -0.12) + "px)";
    }
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(move); }
  }, { passive: true });
})();
