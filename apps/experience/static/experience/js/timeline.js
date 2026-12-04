/** Expand and collapse the details of each job in the timeline. */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.ready(function () {
    var timeline = P.$("[data-timeline]");
    if (!timeline) { return; }

    timeline.addEventListener("click", function (event) {
      var button = event.target.closest(".job__toggle");
      if (!button) { return; }

      var job = button.closest(".job");
      var body = P.$(".job__body", job);
      var label = P.$(".job__toggle-label", button);
      var opening = button.getAttribute("aria-expanded") !== "true";

      button.setAttribute("aria-expanded", String(opening));
      if (opening) {
        body.removeAttribute("hidden");
      } else {
        body.setAttribute("hidden", "");
      }
      if (label) { label.textContent = opening ? "Hide details" : "Show details"; }
    });
  });
})();
