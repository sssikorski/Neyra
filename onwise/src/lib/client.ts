// Small client script shared by all pages. No framework.

import { initAppPhones } from './app-phone';
import { initStatement, initStory } from './motion';

type PlausibleFn = (event: string, opts?: { props?: Record<string, string> }) => void;

export function track(event: string, props?: Record<string, string>) {
  const p = (window as unknown as { plausible?: PlausibleFn }).plausible;
  if (typeof p === 'function') p(event, props ? { props } : undefined);
}

function initWaitlist() {
  const dialog = document.getElementById('waitlist-dialog') as HTMLDialogElement | null;
  if (!dialog || typeof dialog.showModal !== 'function') return; // fallback: links go to /start
  let opener: HTMLElement | null = null;

  document.addEventListener('click', (e) => {
    const trigger = (e.target as HTMLElement).closest<HTMLElement>('[data-waitlist]');
    if (!trigger) return;
    e.preventDefault();
    opener = trigger;
    // close any other open dialog (e.g. the network "join" sheet)
    document.querySelectorAll<HTMLDialogElement>('dialog[open]').forEach((d) => d !== dialog && d.close());
    dialog.showModal();
    dialog.querySelector<HTMLInputElement>('input[name="name"]')?.focus();
  });

  dialog.addEventListener('click', (e) => {
    const t = e.target as HTMLElement;
    if (t === dialog || t.closest('[data-close]')) dialog.close();
  });
  dialog.addEventListener('close', () => opener?.focus());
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
  document.querySelectorAll<HTMLDialogElement>('dialog:not(#waitlist-dialog)').forEach((d) => {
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
  form.querySelectorAll<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>('[required]').forEach((el) => {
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
        const data = Object.fromEntries(new FormData(form).entries());
        const res = await fetch(form.action, {
          method: 'POST',
          headers: { 'content-type': 'application/json', accept: 'application/json' },
          body: JSON.stringify(data),
        });
        const json = await res.json().catch(() => ({}));
        if (!res.ok || !json.ok) throw new Error(json.error || 'Could not send. Please try again.');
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
  initAppPhones();
  initStatement();
  initStory();
  initWaitlist();
  initDialogs();
  initEvents();
  initForms();
  initReveal();
  initCurrency();
}
