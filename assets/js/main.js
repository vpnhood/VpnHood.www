/**
 * VpnHood site interactions — header/footer behaviour.
  */
(function () {
  'use strict';

  var start = function () {
    // ---- Header, once the page has moved ----
    // #vhHeader is fixed from the first paint, so .is-scrolled only raises it and fades it in.
    // Add no placeholder for it: one sized to the header pushed the whole page down as it
    // appeared, a layout shift on every page.
    var header = document.getElementById('vhHeader');
    if (header) {
      var onScroll = function () {
        header.classList.toggle('is-scrolled', window.pageYOffset >= 100);
      };
      onScroll();
      window.addEventListener('scroll', onScroll, { passive: true });
    }

    // ---- Back to the top (.vh-scroll-up shows once the page has moved) ----
    var scrollUp = document.querySelector('.vh-scroll-up');
    if (scrollUp) {
      var showScrollUp = function () {
        scrollUp.classList.toggle('is-visible', window.pageYOffset > 100);
      };
      showScrollUp();
      window.addEventListener('scroll', showScrollUp, { passive: true });
      // No behavior given: the page's own scroll-behavior decides, smooth unless the visitor asks
      // for reduced motion.
      scrollUp.addEventListener('click', function (e) {
        e.preventDefault();
        window.scrollTo({ top: 0 });
      });
    }

    // The desktop mega-menu opens on hover via CSS (.vh-mega-menu:hover); the mobile
    // off-canvas menu + submenus are Bootstrap Offcanvas/Collapse (declarative data-bs-*).

    // ---- Drawer ↔ burger sync (mirror Bootstrap's offcanvas open state onto the
    // header burger so it animates into an X, and lift the header above the backdrop
    // so the burger stays the visible close control while the drawer is open). ----
    var drawer = document.getElementById('mobileMenu');
    var burger = document.getElementById('vhMenuToggle');
    if (drawer && burger) {
      var markMenu = function (open) {
        burger.classList.toggle('is-open', open);
        if (header) header.classList.toggle('menu-open', open);
      };
      drawer.addEventListener('show.bs.offcanvas', function () { markMenu(true); });
      drawer.addEventListener('hide.bs.offcanvas', function () { markMenu(false); });
      // Bootstrap answers a tap before this file runs: a drawer already open has sent its event.
      if (drawer.classList.contains('show') || drawer.classList.contains('showing')) markMenu(true);
    }

    // ---- Docs drawer (_includes/docs.html, below 992px). Bootstrap puts its backdrop
    // beside it, inside #vhMain, whose z-index: 0 (_custom.scss) holds both under
    // the fixed header. Lift that main above the header while the drawer is open, so the
    // drawer covers the header and the backdrop dims it, and drop it once it has slid out. ----
    var docsSide = document.getElementById('vhDocsSide');
    var docsMain = docsSide && docsSide.closest('#vhMain');
    if (docsMain) {
      docsSide.addEventListener('show.bs.offcanvas', function () {
        docsMain.classList.add('vh-docs-drawer-open');
      });
      docsSide.addEventListener('hidden.bs.offcanvas', function () {
        docsMain.classList.remove('vh-docs-drawer-open');
      });
      if (docsSide.classList.contains('show') || docsSide.classList.contains('showing')) docsMain.classList.add('vh-docs-drawer-open');
    }

    // ---- Docs sidebar (_docs.scss): where it stays in sight, its list scrolls by itself on a
    // screen shorter than the list. Bring the reader's page into the part of it that is on the
    // screen: when the page opens, when a turned tablet or a resized window makes the sidebar
    // that column, and once the fonts are in, which can change the list's height. At no other
    // time, and not after the reader has moved the list: its scroll is theirs. ----
    var docsHere = docsSide && docsSide.querySelector('[aria-current]');
    if (docsHere) {
      var docsSideSticks = false;
      var docsSideSetTo = -1;
      var showDocsHere = function () {
        var side = docsSide.getBoundingClientRect();
        var here = docsHere.getBoundingClientRect();
        // At a page's top the sidebar's box still reaches below the screen's end.
        var bottom = Math.min(side.bottom, document.documentElement.clientHeight);
        if (here.top < side.top || here.bottom > bottom)
          docsSide.scrollTop += here.top - side.top - (bottom - side.top - here.height) / 2;
        docsSideSetTo = docsSide.scrollTop;
      };
      var onDocsLayout = function () {
        var sticks = getComputedStyle(docsSide).position === 'sticky';
        if (sticks && !docsSideSticks) showDocsHere();
        docsSideSticks = sticks;
      };
      onDocsLayout();
      window.addEventListener('resize', onDocsLayout);
      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(function () {
          if (docsSideSticks && Math.abs(docsSide.scrollTop - docsSideSetTo) < 1) showDocsHere();
        });
      }
    }

    // ---- Bootstrap tooltips, on whatever asks for one. A popover would need its start here and
    // its styles in assets/css/bootstrap.scss, which leaves them out. ----
    if (window.bootstrap) {
      document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(function (el) {
        new bootstrap.Tooltip(el, { html: true });
      });
    }
  };

  // This file is deferred, so the page is parsed when it runs: start at once. DOMContentLoaded
  // also waits for every deferred script after this one, the home page's 500KB globe among them,
  // and until then the header would not follow the page and an open menu would get no X.
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
