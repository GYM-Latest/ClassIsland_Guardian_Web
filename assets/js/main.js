(function () {
  "use strict";

  const root = document.documentElement;
  const params = new URLSearchParams(window.location.search);
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const forceReveal = params.has("reveal-all") || reduceMotion;

  if (params.has("flat")) {
    document.body.classList.add("flat");
  }

  document.querySelectorAll(".stagger").forEach(function (box) {
    Array.prototype.forEach.call(box.children, function (child, index) {
      child.style.setProperty("--d", index * 80 + "ms");
    });
  });

  const items = document.querySelectorAll(".reveal, .stagger");

  if (forceReveal || !("IntersectionObserver" in window)) {
    root.classList.add("reveal-instant");
    items.forEach(function (el) {
      el.classList.add("in");
    });
    return;
  }

  const observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          observer.unobserve(entry.target);
        }
      });
    },
    { rootMargin: "0px 0px -10% 0px", threshold: 0.1 }
  );

  items.forEach(function (el) {
    observer.observe(el);
  });
})();
