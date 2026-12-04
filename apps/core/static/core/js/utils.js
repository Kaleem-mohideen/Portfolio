/**
 * Shared helpers. Every other script hangs its public API off the single
 * `Portfolio` namespace so nothing else leaks into the global scope.
 */
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  var Portfolio = (window.Portfolio = window.Portfolio || {});

  /** Shorthand for querySelector / querySelectorAll. */
  Portfolio.$ = function (selector, root) {
    return (root || document).querySelector(selector);
  };

  Portfolio.$$ = function (selector, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(selector));
  };

  /** True when the visitor asked the OS for less motion. */
  Portfolio.prefersReducedMotion = function () {
    return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  };

  /** Limit how often a function runs while events fire rapidly. */
  Portfolio.throttle = function (fn, wait) {
    var last = 0;
    var timer = null;
    return function () {
      var now = Date.now();
      var args = arguments;
      var context = this;
      var remaining = wait - (now - last);
      if (remaining <= 0) {
        last = now;
        fn.apply(context, args);
      } else if (!timer) {
        timer = setTimeout(function () {
          last = Date.now();
          timer = null;
          fn.apply(context, args);
        }, remaining);
      }
    };
  };

  /** Clamp a number between two bounds. */
  Portfolio.clamp = function (value, min, max) {
    return Math.min(Math.max(value, min), max);
  };

  /** Read a cookie by name (used for the CSRF token fallback). */
  Portfolio.getCookie = function (name) {
    var parts = ("; " + document.cookie).split("; " + name + "=");
    return parts.length === 2 ? decodeURIComponent(parts.pop().split(";").shift()) : "";
  };

  /** Safe localStorage access: private browsing can throw. */
  Portfolio.storage = {
    get: function (key) {
      try { return window.localStorage.getItem(key); } catch (e) { return null; }
    },
    set: function (key, value) {
      try { window.localStorage.setItem(key, value); } catch (e) { /* ignore */ }
    }
  };

  /** Run `fn` once the DOM is ready. */
  Portfolio.ready = function (fn) {
    if (document.readyState !== "loading") {
      fn();
    } else {
      document.addEventListener("DOMContentLoaded", fn);
    }
  };
})();
