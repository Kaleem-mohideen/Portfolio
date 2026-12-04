/** Count up the numbers in the about section when they scroll into view. */
(function () {
  "use strict";
  var P = window.Portfolio;

  function animate(el) {
    var target = parseInt(el.getAttribute("data-count"), 10) || 0;
    if (P.prefersReducedMotion()) {
      el.textContent = target;
      return;
    }
    var duration = 1400;
    var start = null;

    function step(timestamp) {
      if (start === null) { start = timestamp; }
      var progress = P.clamp((timestamp - start) / duration, 0, 1);
      var eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = Math.round(target * eased);
      if (progress < 1) { requestAnimationFrame(step); }
    }
    requestAnimationFrame(step);
  }

  P.ready(function () {
    var counters = P.$$(".count");
    if (!counters.length) { return; }

    if (!("IntersectionObserver" in window)) {
      counters.forEach(function (el) { el.textContent = el.getAttribute("data-count"); });
      return;
    }

    var observer = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animate(entry.target);
          obs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.6 });

    counters.forEach(function (el) { observer.observe(el); });
  });
})();
