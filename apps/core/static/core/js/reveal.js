/** Fade in elements marked with .reveal the first time they enter the viewport. */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.ready(function () {
    var items = P.$$(".reveal");
    if (!items.length) { return; }

    if (!("IntersectionObserver" in window) || P.prefersReducedMotion()) {
      items.forEach(function (el) { el.classList.add("is-visible"); });
      return;
    }

    var observer = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          obs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });

    items.forEach(function (el) { observer.observe(el); });
  });
})();
