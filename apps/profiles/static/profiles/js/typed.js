/** Typing animation for the rotating roles in the hero. */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.ready(function () {
    var el = P.$(".typed");
    if (!el) { return; }

    var phrases = (el.getAttribute("data-typed") || "").split("|").filter(Boolean);
    if (phrases.length < 2 || P.prefersReducedMotion()) { return; }

    var phraseIndex = 0;
    var charIndex = phrases[0].length;
    var deleting = true;
    var TYPE_SPEED = 55;
    var DELETE_SPEED = 28;
    var HOLD = 1800;

    function tick() {
      var phrase = phrases[phraseIndex];
      var delay = deleting ? DELETE_SPEED : TYPE_SPEED;

      if (deleting) {
        charIndex -= 1;
      } else {
        charIndex += 1;
      }
      el.textContent = phrase.slice(0, charIndex);

      if (!deleting && charIndex === phrase.length) {
        deleting = true;
        delay = HOLD;
      } else if (deleting && charIndex === 0) {
        deleting = false;
        phraseIndex = (phraseIndex + 1) % phrases.length;
        delay = 350;
      }
      setTimeout(tick, delay);
    }

    setTimeout(tick, HOLD);
  });
})();
