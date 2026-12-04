/**
 * Hero pipeline: small packets travel along the SVG path through four nodes
 * (collect, clean, store, serve). Each node lights up as a packet passes and
 * a counter shows how many sample records have completed the journey.
 */
(function () {
  "use strict";
  var P = window.Portfolio;
  var SVG_NS = "http://www.w3.org/2000/svg";

  P.ready(function () {
    var path = P.$("#pipe-path");
    var layer = P.$("#pipe-packets");
    var counterEl = P.$("#pipe-counter");
    var nodes = P.$$(".pipeline__node");
    if (!path || !layer || !nodes.length) { return; }

    var length = path.getTotalLength();
    var nodeStops = [0, 0.3, 0.62, 1].map(function (fraction) { return fraction * length; });
    var reduced = P.prefersReducedMotion();
    var processed = 0;
    var packets = [];
    var SPEED = 90;            // pixels per second
    var SPAWN_EVERY = 1.35;    // seconds between packets
    var lastTime = null;
    var sinceSpawn = SPAWN_EVERY;
    var visible = true;

    function spawn() {
      var circle = document.createElementNS(SVG_NS, "circle");
      circle.setAttribute("r", "5");
      circle.setAttribute("class", "pipeline__packet");
      layer.appendChild(circle);
      packets.push({ el: circle, distance: 0, lastNode: -1 });
    }

    function highlight(index) {
      var node = nodes[index];
      if (!node) { return; }
      node.classList.add("is-hot");
      setTimeout(function () { node.classList.remove("is-hot"); }, 520);
    }

    function render(packet) {
      var point = path.getPointAtLength(packet.distance);
      packet.el.setAttribute("cx", point.x);
      packet.el.setAttribute("cy", point.y);
    }

    function frame(time) {
      if (lastTime === null) { lastTime = time; }
      var dt = Math.min((time - lastTime) / 1000, 0.1);
      lastTime = time;

      if (visible) {
        sinceSpawn += dt;
        if (sinceSpawn >= SPAWN_EVERY) {
          sinceSpawn = 0;
          spawn();
        }

        for (var i = packets.length - 1; i >= 0; i--) {
          var packet = packets[i];
          packet.distance += SPEED * dt;

          for (var n = packet.lastNode + 1; n < nodeStops.length; n++) {
            if (packet.distance >= nodeStops[n] + 4) {
              packet.lastNode = n;
              highlight(n);
            }
          }

          if (packet.distance >= length) {
            packet.el.remove();
            packets.splice(i, 1);
            processed += 1;
            if (counterEl) { counterEl.textContent = processed; }
          } else {
            render(packet);
          }
        }
      }
      requestAnimationFrame(frame);
    }

    /* Pause when the hero is off-screen to save battery. */
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
        if (visible) { lastTime = null; }
      }).observe(P.$("#pipeline"));
    }

    if (reduced) {
      /* Static version: show a handful of packets resting on the path. */
      [0.12, 0.38, 0.7].forEach(function (fraction) {
        spawn();
        packets[packets.length - 1].distance = fraction * length;
        render(packets[packets.length - 1]);
      });
      if (counterEl) { counterEl.textContent = "128"; }
      return;
    }

    requestAnimationFrame(frame);
  });
})();
