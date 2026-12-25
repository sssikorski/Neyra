// Small client script shared by all pages. No framework.

import { initAgents } from './agents';
import { initSealed, initDecode } from './sealed';
import { initHeroChat } from './hero-chat';
import { initDemo } from './demo';
import { initAllInOne, initFinder, initLimit, initOffice, initStory } from './motion';

import { initAudience, initTheme } from './theme-audience';
import { validateLead } from './lead';

const WEB3FORMS_KEY = import.meta.env.PUBLIC_WEB3FORMS_KEY as string | undefined;
const SUBJECTS: Record<string, string> = {
  demo: 'OnWise: talk to us', order: 'OnWise: Wise Office order', signin: 'OnWise: sign-in request', waitlist: 'OnWise: waitlist',
};

/**
 * Sends a form. With PUBLIC_WEB3FORMS_KEY set (production), it posts to
 * Web3Forms, which emails the lead. Without it (local preview), it posts to
 * the preview server's /api/lead stub.
 */
async function sendLead(data: Record<string, string>): Promise<void> {
  const v = validateLead(data);
  if (!v.ok) throw new Error(v.error);
  if (v.spam) return;
  const lead = v.lead;
  const fail = 'Could not send. Please try again, or write to be@wisedata.sg.';
  const url = WEB3FORMS_KEY ? 'https://api.web3forms.com/submit' : '/api/lead';
  const body = WEB3FORMS_KEY
    ? { access_key: WEB3FORMS_KEY, subject: lead.audience === 'bank' ? 'OnWise: bank request' : lead.audience === 'government' ? 'OnWise: government request' : SUBJECTS[lead.kind] || 'OnWise: new lead', from_name: 'onwise.ai', botcheck: '', ...lead }
    : { ...lead };
  const res = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json', accept: 'application/json' }, body: JSON.stringify(body) }).catch(() => null);
  const json = res ? await res.json().catch(() => ({})) : {};
  if (!res || !res.ok || !(json.ok || json.success)) throw new Error(fail);
}

type PlausibleFn = (event: string, opts?: { props?: Record<string, string> }) => void;

export function track(event: string, props?: Record<string, string>) {
  const p = (window as unknown as { plausible?: PlausibleFn }).plausible;
  if (typeof p === 'function') p(event, props ? { props } : undefined);
}

// "Get OnWise" dialog: asks whether the company is on Wise Office first.
function initGetDialog() {
  const dialog = document.getElementById('get-dialog') as HTMLDialogElement | null;
  if (!dialog || typeof dialog.showModal !== 'function') return; // fallback: links go to /start
  let opener: HTMLElement | null = null;
  const back = dialog.querySelector<HTMLButtonElement>('[data-get-back]')!;
  const planChip = dialog.querySelector<HTMLElement>('[data-get-plan]')!;
  const planInput = dialog.querySelector<HTMLInputElement>('[data-get-plan-input]')!;
  const show = (view: string) => {
    dialog.querySelectorAll<HTMLElement>('.get-view').forEach((v) => (v.hidden = v.dataset.view !== view));
    back.hidden = view === 'ask';
    const focus = dialog.querySelector<HTMLElement>(`[data-view="${view}"] input:not([type=hidden]):not([tabindex="-1"]), [data-view="${view}"] .get-choice`);
    focus?.focus();
    track('Get OnWise', { step: view });
  };

  document.addEventListener('click', (e) => {
    const trigger = (e.target as HTMLElement).closest<HTMLElement>('[data-get-onwise]');
    if (!trigger) return;
    e.preventDefault();
    opener = trigger;
    const plan = trigger.dataset.plan || 'OnWise';
    planChip.textContent = plan;
    planInput.value = plan;
    document.querySelectorAll<HTMLDialogElement>('dialog[open]').forEach((d) => d !== dialog && d.close());
    const form = dialog.querySelector<HTMLFormElement>('[data-get-signin]')!;
    form.classList.remove('hidden');
    dialog.querySelector('.get-done')!.classList.add('hidden');
    dialog.showModal();
    show('ask');
  });

  dialog.addEventListener('click', (e) => {
    const t = e.target as HTMLElement;
    if (t === dialog || t.closest('[data-close]')) return dialog.close();
    if (t.closest('[data-close-nav]')) return dialog.close();
    if (t.closest('[data-get-back]')) return show('ask');
    const go = t.closest<HTMLElement>('[data-go]');
    if (go) show(go.dataset.go!);
  });
  dialog.addEventListener('close', () => opener?.focus());

  const form = dialog.querySelector<HTMLFormElement>('[data-get-signin]')!;
  const err = form.querySelector<HTMLElement>('.form-error')!;
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    err.classList.add('hidden');
    const problem = validate(form);
    if (problem) { err.textContent = 'Please enter your work email.'; err.classList.remove('hidden'); return; }
    const data = Object.fromEntries(new FormData(form).entries()) as Record<string, string>;
    const signInUrl = dialog.dataset.signinUrl;
    if (signInUrl) {
      location.href = `${signInUrl}${signInUrl.includes('?') ? '&' : '?'}email=${encodeURIComponent(data.email)}`;
      return;
    }
    const btn = form.querySelector<HTMLButtonElement>('button[type="submit"]')!;
    btn.disabled = true;
    try {
      await sendLead({ kind: 'signin', ...data });
      track('Sign In Sent', { plan: data.plan });
      form.classList.add('hidden');
      dialog.querySelector('.get-done')!.classList.remove('hidden');
    } catch (ex) {
      err.textContent = ex instanceof Error ? ex.message : 'Could not send. Please try again.';
      err.classList.remove('hidden');
    } finally {
      btn.disabled = false;
    }
  });
}

function initDialogs() {
  // Generic dialogs opened by [data-open="dialog-id"]
  document.addEventListener('click', (e) => {
    const t = (e.target as HTMLElement).closest<HTMLElement>('[data-open]');
    if (!t) return;
    const d = document.getElementById(t.dataset.open!) as HTMLDialogElement | null;
    if (d && typeof d.showModal === 'function') {
      e.preventDefault();
      d.showModal();
    }
  });
  document.querySelectorAll<HTMLDialogElement>('dialog:not(#get-dialog)').forEach((d) => {
    d.addEventListener('click', (e) => {
      const t = e.target as HTMLElement;
      if (t === d || t.closest('[data-close]')) d.close();
    });
  });
}

function initEvents() {
  document.addEventListener('click', (e) => {
    const t = (e.target as HTMLElement).closest<HTMLElement>('[data-event]');
    if (t && t.tagName !== 'FORM') track(t.dataset.event!);
  });
  const pageEvent = document.body.dataset.pageEvent;
  if (pageEvent) track(pageEvent);
}

function validate(form: HTMLFormElement): string | null {
  let first: HTMLElement | null = null;
  form.querySelectorAll<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>('[required]:not(:disabled)').forEach((el) => {
    const ok = el.checkValidity() && el.value.trim() !== '';
    el.setAttribute('aria-invalid', ok ? 'false' : 'true');
    if (!ok && !first) first = el;
  });
  if (first) {
    (first as HTMLElement).focus();
    return 'Please fill in the highlighted fields.';
  }
  return null;
}

function initForms() {
  document.querySelectorAll<HTMLFormElement>('form[data-lead-form]').forEach((form) => {
    const err = form.querySelector<HTMLElement>('.form-error')!;
    const btn = form.querySelector<HTMLButtonElement>('button[type="submit"]')!;
    form.addEventListener('input', (e) => (e.target as HTMLElement).removeAttribute('aria-invalid'));
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      err.classList.add('hidden');
      const problem = validate(form);
      if (problem) {
        err.textContent = problem;
        err.classList.remove('hidden');
        return;
      }
      btn.disabled = true;
      const label = btn.textContent;
      btn.textContent = 'Sending...';
      try {
        const data = Object.fromEntries(new FormData(form).entries()) as Record<string, string>;
        await sendLead(data);
        track(form.dataset.event!);
        form.classList.add('hidden');
        form.nextElementSibling?.classList.remove('hidden');
      } catch (ex) {
        err.textContent = ex instanceof Error ? ex.message : 'Could not send. Please try again.';
        err.classList.remove('hidden');
      } finally {
        btn.disabled = false;
        btn.textContent = label;
      }
    });
  });
}

function initReveal() {
  const els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    els.forEach((el) => el.classList.add('is-in'));
    return;
  }
  const io = new IntersectionObserver(
    (entries) => entries.forEach((en) => {
      if (en.isIntersecting) {
        en.target.classList.add('is-in');
        io.unobserve(en.target);
      }
    }),
    { rootMargin: '0px 0px -10% 0px' },
  );
  els.forEach((el) => io.observe(el));
}

function initCurrency() {
  const groups = document.querySelectorAll<HTMLElement>('[data-currency-toggle]');
  if (!groups.length) return;
  const set = (cur: string) => {
    const key = cur.toLowerCase();
    document.querySelectorAll<HTMLElement>('[data-price], [data-period]').forEach((el) => {
      const v = el.dataset[key];
      if (v !== undefined) el.textContent = v;
    });
    groups.forEach((g) => g.querySelectorAll<HTMLButtonElement>('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.cur === cur))));
  };
  groups.forEach((g) => g.addEventListener('click', (e) => {
    const b = (e.target as HTMLElement).closest<HTMLButtonElement>('button[data-cur]');
    if (b) set(b.dataset.cur!);
  }));
}

export function initSite() {
  initTheme();
  initAudience();
  initAllInOne();
  initFinder();
  initLimit();
  initSealed();
  initHeroChat();
  initDecode();
  initStory();
  initOffice();
  initAgents();
  initDemo();
  initGetDialog();
  initDialogs();
  initEvents();
  initForms();
  initReveal();
  initCurrency();
}
