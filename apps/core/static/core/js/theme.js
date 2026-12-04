/** Light / dark theme toggle with persistence. */
(function () {
  "use strict";
  var P = window.Portfolio;
  var KEY = "portfolio-theme";

  function current() {
    return document.documentElement.getAttribute("data-theme") || "dark";
  }

  function apply(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    var meta = P.$('meta[name="theme-color"]');
    if (meta) { meta.setAttribute("content", theme === "dark" ? "#0f1624" : "#f3f6fb"); }
  }

  P.ready(function () {
    var button = P.$("#theme-toggle");
    if (!button) { return; }
    apply(current());
    button.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      apply(next);
      P.storage.set(KEY, next);
    });
  });
})();
