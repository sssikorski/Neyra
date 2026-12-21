import type { APIRoute } from 'astro';
import { validateLead } from '../../lib/lead';

// This route runs as a serverless function (Vercel). The rest of the site is static.
export const prerender = false;

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json' } });

export const POST: APIRoute = async ({ request, redirect }) => {
  const type = request.headers.get('content-type') || '';
  const wantsJson = (request.headers.get('accept') || '').includes('application/json');

  let input: Record<string, unknown> = {};
  try {
    if (type.includes('application/json')) {
      input = await request.json();
    } else {
      input = Object.fromEntries((await request.formData()).entries());
    }
  } catch {
    return json({ ok: false, error: 'Could not read the form.' }, 400);
  }

  const result = validateLead(input);
  if (!result.ok) return wantsJson ? json(result, 422) : redirect('/start?error=1', 303);

  if (!result.spam) {
    // TODO(destination): send the lead to the team inbox and CRM.
    //   e.g. email via Resend/Postmark, or POST to the CRM API, using a secret from env.
    //   Until then, leads are only written to the function logs.
    console.log('[lead]', JSON.stringify({ at: new Date().toISOString(), ...result.lead }));
  }

  return wantsJson ? json({ ok: true }) : redirect(input.kind === 'demo' ? '/start?sent=1' : input.kind === 'order' ? '/office?sent=1#order' : '/start?sent=1', 303);
};

export const ALL: APIRoute = () => json({ ok: false, error: 'Method not allowed.' }, 405);
