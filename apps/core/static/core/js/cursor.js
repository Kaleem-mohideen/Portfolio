/** Soft light that follows the pointer on devices with a real mouse. */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.ready(function () {
    var glow = P.$(".cursor-glow");
    if (!glow || document.body.getAttribute("data-cursor-glow") !== "true") { return; }
    if (P.prefersReducedMotion() || !window.matchMedia("(hover: hover)").matches) { return; }

    var x = window.innerWidth / 2;
    var y = window.innerHeight / 3;
    var targetX = x;
    var targetY = y;
    var running = false;

    function frame() {
      x += (targetX - x) * 0.12;
      y += (targetY - y) * 0.12;
      glow.style.transform = "translate3d(" + x + "px," + y + "px,0)";
      if (Math.abs(targetX - x) > 0.5 || Math.abs(targetY - y) > 0.5) {
        requestAnimationFrame(frame);
      } else {
        running = false;
      }
    }

    document.addEventListener("pointermove", function (event) {
      targetX = event.clientX;
      targetY = event.clientY;
      glow.classList.add("is-active");
      if (!running) {
        running = true;
        requestAnimationFrame(frame);
      }
    }, { passive: true });

    document.addEventListener("pointerleave", function () {
      glow.classList.remove("is-active");
    });
  });
})();
