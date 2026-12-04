/**
 * Entry point loaded last. Individual features register themselves on the
 * Portfolio namespace; this file is the place for cross-cutting behaviour.
 */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.ready(function () {
    /* External links opened from the page should not leak the referrer. */
    P.$$('a[target="_blank"]').forEach(function (link) {
      var rel = (link.getAttribute("rel") || "").split(/\s+/);
      ["noopener", "noreferrer"].forEach(function (token) {
        if (rel.indexOf(token) === -1) { rel.push(token); }
      });
      link.setAttribute("rel", rel.join(" ").trim());
    });

    /* Keep in-page anchors from leaving the URL cluttered after navigation. */
    P.$$('a[href^="#"]').forEach(function (link) {
      link.addEventListener("click", function (event) {
        var id = link.getAttribute("href");
        if (id.length < 2) { return; }
        var target = P.$(id);
        if (!target) { return; }
        event.preventDefault();
        target.scrollIntoView({ behavior: P.prefersReducedMotion() ? "auto" : "smooth" });
        if (window.history && window.history.replaceState) {
          window.history.replaceState(null, "", id);
        }
      });
    });
  });
})();
