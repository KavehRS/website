(function () {
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  var themeBtn = document.querySelector(".theme-toggle");

  if (themeBtn) {
    var root = document.documentElement;
    function syncThemeButton() {
      var isDark = root.getAttribute("data-theme") === "dark";
      themeBtn.setAttribute("aria-pressed", isDark ? "true" : "false");
      themeBtn.setAttribute(
        "aria-label",
        themeBtn.getAttribute(isDark ? "data-label-light" : "data-label-dark")
      );
    }

    syncThemeButton();
    themeBtn.addEventListener("click", function () {
      var nextDark = root.getAttribute("data-theme") !== "dark";
      if (nextDark) {
        root.setAttribute("data-theme", "dark");
      } else {
        root.removeAttribute("data-theme");
      }
      try {
        localStorage.setItem("kavehrs-theme", nextDark ? "dark" : "light");
      } catch (e) {}
      syncThemeButton();
    });
  }

  if (!header || !toggle || !nav) return;

  function setOpen(open) {
    nav.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }

  toggle.addEventListener("click", function () {
    setOpen(toggle.getAttribute("aria-expanded") !== "true");
  });

  nav.addEventListener("click", function (event) {
    if (event.target.closest("a")) setOpen(false);
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setOpen(false);
  });

  function onScroll() {
    header.classList.toggle("is-stuck", window.scrollY > 8);
  }

  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
})();
