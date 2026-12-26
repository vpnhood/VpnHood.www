// A Cloudflare Turnstile token, the robot check in front of our Workers, for search.js and contact.js:
//   vhTurnstile(check, sitekey, action).then(function (token) { ... })
// It stays invisible unless Cloudflare wants a closer look; then it shows in the element `check`, in the page's theme,
// and goes again once it has passed. A token is good for one request, so every call gets a new one. Turnstile can't be
// self-hosted: Cloudflare serves api.js itself, and a page loads it only when it needs a token.
(function () {
  var API = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
  var LOAD_TIMEOUT = 20000;   // a network that drops the request would keep the reader waiting for minutes
  var loading = null;
  var widgets = new WeakMap();

  function load() {
    loading = loading || new Promise(function (resolve, reject) {
      if (window.turnstile) return resolve(window.turnstile);
      var script = document.createElement('script');
      script.src = API;
      script.async = true;
      script.onload = function () { window.turnstile ? resolve(window.turnstile) : reject(); };
      script.onerror = reject;
      document.head.appendChild(script);
      setTimeout(reject, LOAD_TIMEOUT);
    }).catch(function (error) {
      loading = null;   // the next call tries again
      throw error;
    });
    return loading;
  }

  window.vhTurnstile = function (check, sitekey, action) {
    return load().then(function (turnstile) {
      return new Promise(function (resolve, reject) {
        if (widgets.has(check)) turnstile.remove(widgets.get(check));
        check.hidden = false;
        widgets.set(check, turnstile.render(check, {
          sitekey: sitekey,
          action: action,
          appearance: 'interaction-only',
          theme: document.documentElement.getAttribute('data-theme') === 'light' ? 'light' : 'dark',
          callback: function (token) {
            check.hidden = true;
            resolve(token);
          },
          'error-callback': function () { reject(); return true; }
        }));
      });
    });
  };
})();
