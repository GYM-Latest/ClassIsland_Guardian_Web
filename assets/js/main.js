(function () {
  "use strict";

  const root = document.documentElement;
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const revealItems = document.querySelectorAll(".reveal");
  const forceReveal =
    new URLSearchParams(window.location.search).has("reveal-all") || reduceMotion;

  if (forceReveal || !("IntersectionObserver" in window)) {
    root.classList.add("reveal-instant");
    revealItems.forEach(function (el) {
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
    { rootMargin: "0px 0px -12% 0px", threshold: 0.12 }
  );

  revealItems.forEach(function (el) {
    observer.observe(el);
  });
})();
