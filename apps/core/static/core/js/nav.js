/** Navbar: mobile menu, scrolled state, active-section highlight, progress bar. */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.ready(function () {
    var navbar = P.$("#navbar");
    var menu = P.$("#nav-menu");
    var toggle = P.$("#nav-toggle");
    var progress = P.$("#scroll-progress");
    var toTop = P.$("#to-top");
    if (!navbar) { return; }

    /* ----- mobile menu ----- */
    function setMenu(open) {
      if (!menu || !toggle) { return; }
      menu.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    }

    if (toggle) {
      toggle.addEventListener("click", function () {
        setMenu(toggle.getAttribute("aria-expanded") !== "true");
      });
    }

    P.$$(".nav__link").forEach(function (link) {
      link.addEventListener("click", function () { setMenu(false); });
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") { setMenu(false); }
    });

    /* ----- scroll effects ----- */
    var onScroll = P.throttle(function () {
      var y = window.scrollY || window.pageYOffset;
      var max = document.documentElement.scrollHeight - window.innerHeight;
      navbar.classList.toggle("is-scrolled", y > 8);
      if (progress) {
        progress.style.transform = "scaleX(" + (max > 0 ? P.clamp(y / max, 0, 1) : 0) + ")";
      }
      if (toTop) { toTop.classList.toggle("is-visible", y > 600); }
    }, 50);

    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    if (toTop) {
      toTop.addEventListener("click", function () {
        window.scrollTo({ top: 0, behavior: P.prefersReducedMotion() ? "auto" : "smooth" });
      });
    }

    /* ----- highlight the link of the section in view (home page only) ----- */
    var links = P.$$(".nav__link[data-section]");
    var targets = links
      .map(function (link) {
        var hash = link.getAttribute("data-section");
        return { link: link, section: hash ? P.$(hash) : null };
      })
      .filter(function (entry) { return entry.section; });

    if (!targets.length || !("IntersectionObserver" in window)) { return; }

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) { return; }
        targets.forEach(function (t) {
          t.link.classList.toggle("is-active", t.section === entry.target);
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });

    targets.forEach(function (t) { observer.observe(t.section); });
  });
})();
