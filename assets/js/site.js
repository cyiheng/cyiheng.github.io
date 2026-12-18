/* Yiheng Cao — academic website
   Progressive enhancement only: theme preference, mobile navigation, and
   the mascot quick-navigation label/dismiss behaviour.
   The site remains fully readable and navigable with JavaScript disabled. */

(function () {
  "use strict";

  var root = document.documentElement;
  var THEME_KEY = "theme";
  var themeButton = document.querySelector(".theme-toggle");
  var navToggle = document.querySelector(".nav-toggle");
  var navigation = document.getElementById("site-nav");
  var darkQuery = window.matchMedia
    ? window.matchMedia("(prefers-color-scheme: dark)")
    : null;

  function storedTheme() {
    try {
      var value = window.localStorage.getItem(THEME_KEY);
      return value === "light" || value === "dark" ? value : null;
    } catch (error) {
      return null;
    }
  }

  function effectiveTheme() {
    if (root.dataset.theme === "light" || root.dataset.theme === "dark") {
      return root.dataset.theme;
    }
    return darkQuery && darkQuery.matches ? "dark" : "light";
  }

  function updateThemeButton() {
    if (!themeButton) {
      return;
    }
    var dark = effectiveTheme() === "dark";
    var label = dark ? "Switch to light theme" : "Switch to dark theme";
    themeButton.setAttribute("aria-label", label);
    themeButton.setAttribute("title", label);
  }

  function applyTheme(theme) {
    root.dataset.theme = theme;
    try {
      window.localStorage.setItem(THEME_KEY, theme);
    } catch (error) {
      /* Storage can be unavailable in private-looking or embedded contexts. */
    }
    updateThemeButton();
  }

  if (themeButton) {
    updateThemeButton();
    themeButton.addEventListener("click", function () {
      applyTheme(effectiveTheme() === "dark" ? "light" : "dark");
    });

    if (darkQuery) {
      var syncWithSystem = function () {
        if (!storedTheme()) {
          delete root.dataset.theme;
          updateThemeButton();
        }
      };
      if (typeof darkQuery.addEventListener === "function") {
        darkQuery.addEventListener("change", syncWithSystem);
      } else if (typeof darkQuery.addListener === "function") {
        darkQuery.addListener(syncWithSystem);
      }
    }
  }

  function closeNavigation(returnFocus) {
    if (!navToggle || !navigation) {
      return;
    }
    navToggle.setAttribute("aria-expanded", "false");
    navToggle.setAttribute("aria-label", "Open menu");
    navigation.classList.remove("is-open");
    if (returnFocus) {
      navToggle.focus();
    }
  }

  function openNavigation() {
    if (!navToggle || !navigation) {
      return;
    }
    navToggle.setAttribute("aria-expanded", "true");
    navToggle.setAttribute("aria-label", "Close menu");
    navigation.classList.add("is-open");
  }

  if (navToggle && navigation) {
    navToggle.addEventListener("click", function () {
      var open = navToggle.getAttribute("aria-expanded") === "true";
      if (open) {
        closeNavigation(false);
      } else {
        openNavigation();
      }
    });

    navigation.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        closeNavigation(false);
      }
    });

    document.addEventListener("click", function (event) {
      if (
        navToggle.getAttribute("aria-expanded") !== "true" ||
        navigation.contains(event.target) ||
        navToggle.contains(event.target)
      ) {
        return;
      }
      closeNavigation(false);
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && navToggle.getAttribute("aria-expanded") === "true") {
        closeNavigation(true);
      }
    });

    var desktopQuery = window.matchMedia
      ? window.matchMedia("(min-width: 901px)")
      : null;
    if (desktopQuery) {
      var closeOnDesktop = function (event) {
        if (event.matches) {
          closeNavigation(false);
        }
      };
      if (typeof desktopQuery.addEventListener === "function") {
        desktopQuery.addEventListener("change", closeOnDesktop);
      } else if (typeof desktopQuery.addListener === "function") {
        desktopQuery.addListener(closeOnDesktop);
      }
    }
  }

  var mascot = document.getElementById("mascot");
  if (mascot) {
    var mascotSummary = mascot.querySelector("summary");
    var updateMascotLabel = function () {
      if (!mascotSummary) {
        return;
      }
      mascotSummary.setAttribute(
        "aria-label",
        mascot.open ? "Close quick navigation" : "Open quick navigation"
      );
    };

    mascot.addEventListener("toggle", updateMascotLabel);
    updateMascotLabel();

    document.addEventListener("click", function (event) {
      if (mascot.open && !mascot.contains(event.target)) {
        mascot.open = false;
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && mascot.open) {
        mascot.open = false;
        if (mascotSummary) {
          mascotSummary.focus();
        }
      }
    });
  }
})();
