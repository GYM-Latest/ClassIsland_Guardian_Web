/* ============================================================
   ClassIsland Guardian —— 官网交互
   ============================================================ */

(function () {
  "use strict";

  const root = document.documentElement;
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- 主题 ---------- */
  const STORAGE_KEY = "cig-theme";

  function applyTheme(theme) {
    /* 切换瞬间禁用过渡，避免颜色闪一下 */
    root.classList.add("theme-switching");
    root.setAttribute("data-theme", theme);
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", theme === "dark" ? "#070a11" : "#f4f6fb");
    window.setTimeout(function () {
      root.classList.remove("theme-switching");
    }, 80);
  }

  function initTheme() {
    const forced = new URLSearchParams(window.location.search).get("theme");
    if (forced === "light" || forced === "dark") {
      applyTheme(forced);
      return;
    }
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved === "light" || saved === "dark") {
      applyTheme(saved);
      return;
    }
    applyTheme(window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
  }

  initTheme();

  const themeBtn = document.getElementById("themeToggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
      localStorage.setItem(STORAGE_KEY, next);
    });
  }

  /* ---------- 导航滚动态 ---------- */
  const nav = document.getElementById("nav");
  let lastScroll = 0;

  function onScroll() {
    const y = window.scrollY;
    if (nav) nav.classList.toggle("scrolled", y > 8);
    lastScroll = y;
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

  /* ---------- Hero 瀑布流视差 ---------- */
  const showcase = document.querySelector(".hero-showcase");
  const tilt = showcase ? showcase.querySelector(".tilt") : null;

  if (showcase && tilt && !reduceMotion && window.matchMedia("(hover: hover)").matches) {
    let raf = 0;
    let targetX = 0;
    let targetY = 0;
    let currentX = 0;
    let currentY = 0;

    showcase.addEventListener("mousemove", function (event) {
      const rect = showcase.getBoundingClientRect();
      const px = (event.clientX - rect.left) / rect.width - 0.5;
      const py = (event.clientY - rect.top) / rect.height - 0.5;
      targetX = px * 10;
      targetY = py * -8;
      if (!raf) raf = requestAnimationFrame(animate);
    });

    showcase.addEventListener("mouseleave", function () {
      targetX = 0;
      targetY = 0;
      if (!raf) raf = requestAnimationFrame(animate);
    });

    function animate() {
      currentX += (targetX - currentX) * 0.12;
      currentY += (targetY - currentY) * 0.12;
      tilt.style.transform =
        "rotate(" + (-6 + currentY) + "deg) translate3d(" + currentX + "px, " + currentY + "px, 0)";
      if (Math.abs(targetX - currentX) > 0.1 || Math.abs(targetY - currentY) > 0.1) {
        raf = requestAnimationFrame(animate);
      } else {
        raf = 0;
      }
    }
  }

  /* ---------- 当前年份 ---------- */
  const yearEl = document.querySelector("[data-year]");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());
})();
