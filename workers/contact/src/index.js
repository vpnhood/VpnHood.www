// The service behind the form at www.vpnhood.com/contact-us/ (assets/js/contact.js), served at contact.vpnhood.com.
// It mails a visitor's message to support@, where our support system opens a ticket of it and answers to the mail's
// Reply-To, the visitor's address. It keeps nothing, and its log never holds a word of a message.
//
// The page posts {email, name, message, lang, token} as text/plain, which keeps it a simple CORS request with no
// preflight, and gets a bare status: 204 is sent. Every request passes a limit per address and a Cloudflare Turnstile
// token, single-use, for the contact action on our hostname. See .docs/components.md.

// Fixed: a subject never holds a visitor's words (.docs/components.md, "Contact form")
const SUBJECT = 'New VpnHood contact form message';

const LANGS = ['en', 'ar', 'de', 'es', 'fa', 'fr', 'hi', 'it', 'pt', 'pt-BR', 'ru', 'tr', 'zh'];
const MAX_BODY = 32 * 1024;

export default {
  async fetch(request, env) {
    const origin = request.headers.get('Origin') || '';
    const cors = env.ALLOWED_ORIGINS.split(',').includes(origin)
      ? { 'Access-Control-Allow-Origin': origin, 'Vary': 'Origin' }
      : { 'Vary': 'Origin' };
    if (request.method === 'OPTIONS')
      return new Response(null, { status: 204, headers: { ...cors, 'Access-Control-Allow-Methods': 'POST', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400' } });
    if (request.method !== 'POST') return reply(405, cors);
    if (Number(request.headers.get('Content-Length')) > MAX_BODY) return reply(413, cors);

    let input;
    try { input = JSON.parse(await request.text()); } catch { return reply(400, cors); }
    const message = readMessage(input);
    if (!message || typeof input.token !== 'string') return reply(400, cors);

    const ip = request.headers.get('CF-Connecting-IP') || '';
    if (!(await env.VISITOR_LIMIT.limit({ key: ip })).success) return reply(429, cors);
    if (!(await turnstilePassed(env, input.token, ip))) return reply(403, cors);

    try {
      await sendToSupport(env, message);
    } catch (e) {
      console.error(`Mail failed: ${e.code || ''} ${e.message}`);
      return reply(502, cors);
    }
    return reply(204, cors);
  }
};

function reply(status, cors) {
  return new Response(null, { status, headers: { ...cors, 'Cache-Control': 'no-store' } });
}

// The page's own limits, checked again here; null for anything the page would not have sent
function readMessage(input) {
  const line = value => typeof value === 'string' ? value.replace(/[\p{Cc}\p{Zl}\p{Zp}\s]+/gu, ' ').trim() : '';
  const email = line(input?.email);
  const name = line(input?.name).replace(/["<>\\]/g, '');
  const text = typeof input?.message === 'string' ? input.message.replace(/\r\n?/g, '\n').trim() : '';
  if (email.length > 200 || !/^[^\s@"<>(),:;[\]\\]+@[^\s@"<>(),:;[\]\\]+\.[^\s@"<>(),:;[\]\\]+$/.test(email)) return null;
  if (name.length > 100 || !text || text.length > 5000) return null;
  return { email, name, text, lang: LANGS.includes(input.lang) ? input.lang : 'en' };
}

async function turnstilePassed(env, token, ip) {
  try {
    const response = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'POST',
      body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: token, remoteip: ip }),
      signal: AbortSignal.timeout(10000)
    });
    const result = await response.json();
    // A test key's answer has no action and the hostname example.com (.dev.vars)
    return result.success === true
      && (result.action || '') === env.TURNSTILE_ACTION
      && env.TURNSTILE_HOSTNAMES.split(',').includes(result.hostname);
  } catch {
    return false;
  }
}

async function sendToSupport(env, { email, name, text, lang }) {
  await env.SUPPORT_EMAIL.send({
    from: { email: env.MAIL_FROM, name: 'VpnHood website' },
    to: env.MAIL_TO,
    replyTo: name ? { email, name } : email,
    subject: SUBJECT,
    text: [
      `Email: ${email}`,
      ...(name ? [`Name: ${name}`] : []),
      `Page: https://www.vpnhood.com${lang === 'en' ? '' : `/${lang}`}/contact-us/`,
      '',
      text
    ].join('\n')
  });
}
