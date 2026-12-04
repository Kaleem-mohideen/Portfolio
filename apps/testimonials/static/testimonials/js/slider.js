/** Accessible testimonial slider with dots, arrows and optional autoplay. */
(function () {
  "use strict";
  var P = window.Portfolio;
  var AUTOPLAY_MS = 7000;

  P.ready(function () {
    var slider = P.$("[data-slider]");
    if (!slider) { return; }

    var slides = P.$$(".quote", slider);
    var dotsWrap = P.$("[data-slider-dots]", slider);
    var prev = P.$("[data-slider-prev]", slider);
    var next = P.$("[data-slider-next]", slider);
    if (slides.length < 2) {
      P.$$(".slider__controls", slider).forEach(function (c) { c.classList.add("is-hidden"); });
      return;
    }

    var index = 0;
    var timer = null;
    var dots = slides.map(function (_, i) {
      var dot = document.createElement("button");
      dot.type = "button";
      dot.className = "slider__dot" + (i === 0 ? " is-active" : "");
      dot.setAttribute("aria-label", "Show testimonial " + (i + 1));
      dot.addEventListener("click", function () { go(i, true); });
      dotsWrap.appendChild(dot);
      return dot;
    });

    function go(target, userInitiated) {
      index = (target + slides.length) % slides.length;
      slides.forEach(function (slide, i) {
        slide.classList.toggle("is-active", i === index);
        slide.setAttribute("aria-hidden", String(i !== index));
      });
      dots.forEach(function (dot, i) { dot.classList.toggle("is-active", i === index); });
      if (userInitiated) { stop(); }
    }

    function start() {
      if (P.prefersReducedMotion() || timer) { return; }
      timer = setInterval(function () { go(index + 1, false); }, AUTOPLAY_MS);
    }

    function stop() {
      clearInterval(timer);
      timer = null;
    }

    prev.addEventListener("click", function () { go(index - 1, true); });
    next.addEventListener("click", function () { go(index + 1, true); });
    slider.addEventListener("mouseenter", stop);
    slider.addEventListener("mouseleave", start);
    slider.addEventListener("focusin", stop);

    go(0, false);
    start();
  });
})();
