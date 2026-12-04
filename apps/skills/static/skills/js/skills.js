/** Skill category tabs and animated proficiency bars. */
(function () {
  "use strict";
  var P = window.Portfolio;

  function fillBars(panel) {
    P.$$(".skill__fill", panel).forEach(function (bar, index) {
      var level = bar.getAttribute("data-level") || "0";
      if (P.prefersReducedMotion()) {
        bar.style.width = level + "%";
        return;
      }
      bar.style.transitionDelay = index * 60 + "ms";
      /* Force a reflow so the transition runs even after tab changes. */
      bar.style.width = "0";
      void bar.offsetWidth;
      bar.style.width = level + "%";
    });
  }

  P.ready(function () {
    var tabsWrap = P.$("[data-skill-tabs]");
    var section = P.$("#skills");
    if (!tabsWrap || !section) { return; }

    var tabs = P.$$(".skill-tab", tabsWrap);
    var panels = P.$$(".skill-panel", section);

    function show(tab) {
      tabs.forEach(function (t) {
        var active = t === tab;
        t.classList.toggle("is-active", active);
        t.setAttribute("aria-selected", String(active));
      });
      panels.forEach(function (panel) {
        var active = panel.id === tab.getAttribute("data-target");
        panel.classList.toggle("is-active", active);
        if (active) {
          panel.removeAttribute("hidden");
          fillBars(panel);
        } else {
          panel.setAttribute("hidden", "");
        }
      });
    }

    tabs.forEach(function (tab, index) {
      tab.addEventListener("click", function () { show(tab); });
      tab.addEventListener("keydown", function (event) {
        var next = null;
        if (event.key === "ArrowRight") { next = tabs[(index + 1) % tabs.length]; }
        if (event.key === "ArrowLeft") { next = tabs[(index - 1 + tabs.length) % tabs.length]; }
        if (next) {
          event.preventDefault();
          next.focus();
          show(next);
        }
      });
    });

    /* Fill the first panel when the section scrolls into view. */
    var first = P.$(".skill-panel.is-active", section);
    if (!first) { return; }
    if (!("IntersectionObserver" in window)) {
      fillBars(first);
      return;
    }
    var observer = new IntersectionObserver(function (entries, obs) {
      if (entries[0].isIntersecting) {
        fillBars(first);
        obs.disconnect();
      }
    }, { threshold: 0.25 });
    observer.observe(section);
  });
})();
