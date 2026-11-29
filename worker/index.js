// Choga site Worker. Static pages come from site/ (the ASSETS binding).
// The Worker only runs for /api/* (see run_worker_first in wrangler.jsonc).
//
// POST /api/contact  ->  emails the message to the inbox in the CONTACT binding
//                        (a verified Email Routing destination), then sends the
//                        visitor to /contact/thanks/.
import { EmailMessage } from 'cloudflare:email';

const FROM = 'website@thechogachannel.com';
const TOPICS = ['Live classes', 'Private class', 'Choga at Work', 'Teacher training', 'Retreats', 'Something else'];
const LIMITS = { name: 100, email: 200, message: 5000 };

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/contact') {
      if (request.method !== 'POST') return new Response('Method not allowed', { status: 405, headers: { Allow: 'POST' } });
      return handleContact(request, env, url);
    }
    return env.ASSETS.fetch(request);
  },
};

async function handleContact(request, env, url) {
  const back = (q) => Response.redirect(new URL('/contact/' + q, url), 303);
  let form;
  try { form = await request.formData(); } catch { return back('?error=form#write'); }
  const get = (k) => String(form.get(k) || '').trim();

  // Honeypot: real people never see or fill this field.
  if (get('website')) return Response.redirect(new URL('/contact/thanks/', url), 303);

  const name = get('name').slice(0, LIMITS.name);
  const email = get('email').slice(0, LIMITS.email);
  const message = get('message').slice(0, LIMITS.message);
  const topic = TOPICS.includes(get('topic')) ? get('topic') : 'Something else';
  const consent = get('consent') === 'yes';

  if (!name || !message || !consent || !/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(email)) return back('?error=missing#write');

  const clean = (s) => s.replace(/[\r\n]+/g, ' ');
  const when = new Date().toISOString();
  const body = [
    `New message from the contact form on thechogachannel.com`,
    ``,
    `Name: ${name}`,
    `Email: ${email}`,
    `Topic: ${topic}`,
    `Consent to privacy notice: yes (${when})`,
    ``,
    message,
    ``,
    `--`,
    `Reply to this email to answer ${name} directly.`,
  ].join('\r\n');

  const raw = [
    `From: Choga website <${FROM}>`,
    `To: ${env.CONTACT_TO || 'inbox'}`,
    `Reply-To: ${clean(email)}`,
    `Subject: =?UTF-8?B?${b64(`Choga contact: ${clean(topic)} from ${clean(name)}`)}?=`,
    `Message-ID: <${crypto.randomUUID()}@thechogachannel.com>`,
    `Date: ${new Date().toUTCString()}`,
    `MIME-Version: 1.0`,
    `Content-Type: text/plain; charset=UTF-8`,
    `Content-Transfer-Encoding: base64`,
    ``,
    b64(body).replace(/.{76}/g, '$&\r\n'),
  ].join('\r\n');

  try {
    await env.CONTACT.send(new EmailMessage(FROM, env.CONTACT_TO, raw));
  } catch (e) {
    console.error('contact send failed', e && e.message);
    return back('?error=send#write');
  }
  return Response.redirect(new URL('/contact/thanks/', url), 303);
}

function b64(s) {
  const bytes = new TextEncoder().encode(s);
  let bin = '';
  for (const b of bytes) bin += String.fromCharCode(b);
  return btoa(bin);
}
