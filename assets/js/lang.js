// Keeps the language a visitor picks in the menu (data-vh-lang) in localStorage("vh_lang"); the
// links themselves already point to the right URL. The switch to that language, or on a first
// visit to the browser's, is inline in _includes/header.html, under the hreflang list it reads,
// so that it happens before the page is drawn.
(function () {
  "use strict";

  // Delegated: the menu exists in the header and in the off-canvas.
  document.addEventListener("click", function (ev) {
    var link = ev.target && ev.target.closest ? ev.target.closest("[data-vh-lang]") : null;
    if (!link) return;
    try {
      localStorage.setItem("vh_lang", link.getAttribute("data-vh-lang"));
    } catch (e) {
      /* private mode — preference just won't persist */
    }
  });
})();
