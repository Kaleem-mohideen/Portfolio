/** Small toast notifications: Portfolio.toast("Saved", "success"). */
(function () {
  "use strict";
  var P = window.Portfolio;

  P.toast = function (message, type, duration) {
    var region = P.$("#toast-region");
    if (!region) { return; }

    var toast = document.createElement("div");
    toast.className = "toast toast--" + (type || "success");
    toast.setAttribute("role", type === "error" ? "alert" : "status");
    toast.textContent = message;
    region.appendChild(toast);

    setTimeout(function () {
      toast.classList.add("is-leaving");
      toast.addEventListener("animationend", function () { toast.remove(); });
    }, duration || 4500);
  };

  /* Show Django flash messages (non-AJAX form fallbacks) as toasts. */
  P.ready(function () {
    P.$$("[data-flash] .flash").forEach(function (item) {
      var type = item.classList.contains("flash--error") ? "error" : "success";
      P.toast(item.textContent.trim(), type);
    });
  });
})();
