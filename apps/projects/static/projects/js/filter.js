/** Client-side category filter for the projects grid on the home page. */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.ready(function () {
    var bar = P.$("[data-filter-bar]");
    var grid = P.$("[data-project-grid]");
    var empty = P.$("[data-filter-empty]");
    if (!bar || !grid) { return; }

    var buttons = P.$$(".filter-btn", bar);
    var cards = P.$$(".project-card", grid);

    function apply(category) {
      var shown = 0;
      cards.forEach(function (card) {
        var match = category === "all" || card.getAttribute("data-category") === category;
        card.classList.toggle("is-filtered-out", !match);
        if (match) {
          shown += 1;
          card.classList.add("is-visible");
        }
      });
      if (empty) { empty.classList.toggle("is-hidden", shown > 0); }
    }

    bar.addEventListener("click", function (event) {
      var button = event.target.closest(".filter-btn");
      if (!button) { return; }
      buttons.forEach(function (b) {
        b.classList.toggle("is-active", b === button);
        b.setAttribute("aria-pressed", String(b === button));
      });
      apply(button.getAttribute("data-filter"));
    });
  });
})();
