/** Submit the contact form with fetch and show inline errors or a toast. */
(function () {
  "use strict";
  var P = window.Portfolio;

  function clearErrors(form) {
    P.$$("[data-error-for]", form).forEach(function (el) { el.textContent = ""; });
    P.$$(".field", form).forEach(function (el) { el.classList.remove("has-error"); });
  }

  function showErrors(form, errors) {
    Object.keys(errors).forEach(function (field) {
      var holder = P.$('[data-error-for="' + field + '"]', form);
      if (!holder) { return; }
      holder.textContent = errors[field][0];
      var wrapper = holder.closest(".field");
      if (wrapper) { wrapper.classList.add("has-error"); }
    });
  }

  /** Cheap client-side checks so obvious mistakes never leave the browser. */
  function validate(form) {
    var errors = {};
    var name = form.elements.name.value.trim();
    var email = form.elements.email.value.trim();
    var message = form.elements.message.value.trim();

    if (!name) { errors.name = ["Please enter your name."]; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { errors.email = ["Enter a valid email address."]; }
    if (message.length < 10) { errors.message = ["Please write at least 10 characters."]; }
    return errors;
  }

  P.ready(function () {
    var form = P.$("#contact-form");
    if (!form || !window.fetch) { return; }

    var button = P.$("[data-submit]", form);
    var label = P.$(".btn__label", button);

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      clearErrors(form);

      var errors = validate(form);
      if (Object.keys(errors).length) {
        showErrors(form, errors);
        return;
      }

      button.classList.add("is-loading");
      label.textContent = "Sending";

      fetch(form.action, {
        method: "POST",
        body: new FormData(form),
        headers: { "X-Requested-With": "XMLHttpRequest" },
        credentials: "same-origin"
      })
        .then(function (response) {
          return response.json().then(function (data) {
            return { ok: response.ok, data: data };
          });
        })
        .then(function (result) {
          if (result.ok && result.data.ok) {
            form.reset();
            P.toast(result.data.message, "success");
          } else {
            showErrors(form, result.data.errors || { __all__: ["Something went wrong."] });
            P.toast("Your message was not sent. Check the highlighted fields.", "error");
          }
        })
        .catch(function () {
          P.toast("Network problem. Please try again in a moment.", "error");
        })
        .then(function () {
          button.classList.remove("is-loading");
          label.textContent = "Send message";
        });
    });
  });
})();
