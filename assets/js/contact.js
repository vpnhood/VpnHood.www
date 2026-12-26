// The contact form (/contact-us/): checks the fields, gets a Turnstile token (turnstile.js), posts the message to our
// Worker (workers/contact/) and shows "Message sent" in the form's place. The page renders every text; the script only
// fills in the visitor's address. Whatever goes wrong, the message stays in its box, with our email address beside it.
// A form without a sitekey posts itself to FormSubmit (contact-us/index.html): here only its fields are checked.
(function () {
  var form = document.getElementById('vhContactForm');
  var sent = document.getElementById('vhContactSent');
  var failed = document.getElementById('vhContactFailed');
  var button = form.querySelector('[type="submit"]');
  var label = button.textContent;
  var fields = [form.elements.email, form.elements.message];
  var sitekey = form.getAttribute('data-vh-sitekey');

  function problem(field) {
    if (!field.value.trim()) return field.getAttribute('data-vh-missing');
    return field.validity.valid ? '' : field.getAttribute('data-vh-invalid');
  }

  // Shows or clears what is wrong with a field; true when nothing is
  function check(field) {
    var text = problem(field);
    var box = document.getElementById(field.id + '-error');
    box.textContent = text;
    box.hidden = !text;
    field.setAttribute('aria-invalid', String(!!text));
    if (text) field.setAttribute('aria-describedby', box.id);
    else field.removeAttribute('aria-describedby');
    return !text;
  }

  function setSending(on) {
    button.setAttribute('aria-disabled', String(on));
    button.textContent = on ? button.getAttribute('data-vh-sending') : label;
  }

  function send() {
    return window.vhTurnstile(form.querySelector('.vh-contact-check'), sitekey, 'contact').then(function (token) {
      return fetch(form.action, {
        method: 'POST',
        body: JSON.stringify({
          email: form.elements.email.value.trim(),
          name: form.elements.name.value.trim(),
          message: form.elements.message.value.trim(),
          lang: document.documentElement.lang,
          token: token
        }),
        signal: AbortSignal.timeout(30000)
      });
    }).then(function (response) {
      if (!response.ok) throw new Error('The contact service answered ' + response.status);
    });
  }

  function showSent() {
    var card = form.parentElement;
    card.style.minHeight = card.offsetHeight + 'px';   // the page below stays where it is
    sent.querySelector('[data-vh-sent-to]').textContent = form.elements.email.value.trim();
    form.hidden = true;
    sent.hidden = false;
    sent.querySelector('h2').focus();
  }

  form.noValidate = true;   // the messages under the fields take the place of the browser's own
  if (sitekey) button.disabled = false;

  fields.forEach(function (field) {
    field.setAttribute('aria-invalid', 'false');
    field.addEventListener('change', function () { check(field); });
    field.addEventListener('input', function () {
      if (field.getAttribute('aria-invalid') === 'true') check(field);
    });
  });

  form.addEventListener('submit', function (event) {
    var wrong = fields.filter(function (field) { return !check(field); });
    if (wrong.length || sitekey) event.preventDefault();
    if (wrong.length) return wrong[0].focus();
    if (!sitekey || button.getAttribute('aria-disabled') === 'true') return;

    failed.hidden = true;
    setSending(true);
    send().then(showSent, function (error) {
      if (error) console.error(error);
      failed.hidden = false;
    }).then(function () { setSending(false); });
  });

  sent.querySelector('button').addEventListener('click', function () {
    form.elements.message.value = '';
    sent.hidden = true;
    form.hidden = false;
    form.parentElement.style.minHeight = '';
    form.elements.message.focus();
  });
})();
