// Lead validation, shared by the API route and the local preview server.
// Plain TypeScript (no Astro imports) so Node can load it directly.

export type LeadKind = 'waitlist' | 'demo' | 'signin' | 'order';

export interface Lead {
  kind: LeadKind;
  name: string;
  email: string;
  company: string;
  country: string;
  role?: string;
  teamSize?: string;
  goal?: string;
  plan?: string;
  people?: string;
  about?: string;
  audience?: 'company' | 'bank' | 'government';
  deployment?: string;
  buying?: string;
}

export type LeadResult =
  | { ok: true; lead: Lead; spam: false }
  | { ok: true; spam: true }
  | { ok: false; error: string; fields?: string[] };

const LIMITS: Record<string, number> = {
  name: 120, email: 200, company: 160, country: 80, role: 80, teamSize: 20, goal: 2000, plan: 40, people: 20, about: 2000,
  audience: 20, deployment: 80, buying: 80,
};

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

function clean(v: unknown, max: number): string {
  return typeof v === 'string' ? v.replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max) : '';
}

export function validateLead(input: Record<string, unknown>): LeadResult {
  // Honeypot: real people leave "website" empty. Pretend success for bots.
  if (typeof input.website === 'string' && input.website.trim() !== '') return { ok: true, spam: true };

  const kind = input.kind === 'demo' || input.kind === 'waitlist' || input.kind === 'signin' || input.kind === 'order' ? input.kind : null;
  if (!kind) return { ok: false, error: 'Unknown form.' };

  // Banks and government offices get their own questions, with no plan or team size.
  const institution = (kind === 'demo' || kind === 'order') && (input.audience === 'bank' || input.audience === 'government');
  const required = institution
    ? ['name', 'email', 'company', 'role', 'deployment', 'goal', input.audience === 'bank' ? 'country' : 'buying']
    : kind === 'demo'
    ? ['name', 'email', 'company', 'teamSize', 'country', 'goal']
    : kind === 'signin'
      ? ['email']
      : kind === 'order'
        ? ['plan', 'name', 'email', 'company']
      : ['name', 'email', 'company', 'country', 'role'];

  const lead: Record<string, string> = {};
  for (const key of Object.keys(LIMITS)) {
    const v = clean(input[key], LIMITS[key]);
    if (v) lead[key] = v;
  }

  const missing = required.filter((k) => !lead[k]);
  if (lead.email && !EMAIL.test(lead.email)) missing.push('email');
  if (missing.length) return { ok: false, error: 'Please check the highlighted fields.', fields: [...new Set(missing)] };

  return { ok: true, spam: false, lead: { kind, ...lead } as Lead };
}
