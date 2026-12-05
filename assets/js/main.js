/* ============================================================
   ClassIsland Guardian —— 官网交互
   ============================================================ */

(function () {
  "use strict";

  const root = document.documentElement;
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- 导航滚动态 ---------- */
  const nav = document.getElementById("nav");

  function onScroll() {
    if (nav) nav.classList.toggle("scrolled", window.scrollY > 8);
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- 滚动显现 ---------- */
  const revealItems = document.querySelectorAll(".reveal");
  const forceReveal =
    new URLSearchParams(window.location.search).has("reveal-all") || reduceMotion;

  if (forceReveal || !("IntersectionObserver" in window)) {
    root.classList.add("reveal-instant");
    revealItems.forEach(function (el) {
      el.classList.add("in");
    });
  } else {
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
  }

  /* ---------- 当前年份 ---------- */
  const yearEl = document.querySelector("[data-year]");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());
})();
