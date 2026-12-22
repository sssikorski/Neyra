// Theme switch, and the company / bank / government switch in the forms.

/** Flips light and dark. Other parts of the page listen for the "themechange" event. */
export function initTheme() {
  const root = document.documentElement;
  const ios = CSS.supports('-webkit-touch-callout', 'none');
  // Safari on iPhone colours the status bar from the fixed element at the top and keeps that first colour
  // for as long as the element lives. A new strip each time makes it read the colour again.
  const paintBar = () => {
    const color = root.dataset.theme === 'dark' ? '#222326' : '#F4F5F7';
    const meta = document.createElement('meta');
    meta.name = 'theme-color';
    meta.content = color;
    document.querySelectorAll('meta[name="theme-color"]').forEach((m) => m.remove());
    document.head.appendChild(meta);
    const strip = document.createElement('div');
    strip.className = 'bar-tint';
    strip.setAttribute('aria-hidden', 'true');
    strip.style.backgroundColor = color;
    document.querySelectorAll('.bar-tint').forEach((s) => s.remove());
    document.body.prepend(strip);
  };
  const buttons = Array.from(document.querySelectorAll<HTMLButtonElement>('[data-theme-toggle]'));
  const paint = () => buttons.forEach((b) => b.setAttribute('aria-pressed', String(root.dataset.theme === 'dark')));
  const set = (t: string) => {
    root.dataset.theme = t;
    paintBar();
    paint();
    window.dispatchEvent(new CustomEvent('themechange', { detail: t }));
  };
  const saved = () => { try { return localStorage.getItem('theme'); } catch { return null; } };
  paint();
  buttons.forEach((b) => b.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('theme', next); } catch { /* private mode: the choice lasts for this page */ }
    const doc = document as Document & { startViewTransition?: (f: () => void) => unknown };
    // The circle reveal covers the page with a picture of the old theme, and iPhone would colour the bar from it.
    if (ios || !doc.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) return set(next);
    const r = b.getBoundingClientRect();
    const x = r.left + r.width / 2;
    const y = r.top + r.height / 2;
    root.style.setProperty('--tx', `${x}px`);
    root.style.setProperty('--ty', `${y}px`);
    root.style.setProperty('--tr', `${Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y))}px`);
    doc.startViewTransition(() => set(next));
  }));
  // Also after loading, and when the page comes back from the browser's history.
  addEventListener('pageshow', () => requestAnimationFrame(paintBar));
  // Follow the device until the visitor chooses.
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => { if (!saved()) set(e.matches ? 'dark' : 'light'); });
}

/** Shows the part of each form that fits who is writing, and turns the rest off so it is not required or sent. */
export function initAudience() {
  const kinds = ['company', 'bank', 'government'];
  const roots = Array.from(document.querySelectorAll<HTMLElement>('[data-aud-root]'));
  const keep = ['name', 'email', 'company', 'goal', 'country', 'role', 'deployment'];
  const apply = (root: HTMLElement, who: string, animate = true) => {
    const old = root.querySelector<HTMLElement>('[data-for]:not([hidden])');
    const next = root.querySelector<HTMLElement>(`[data-for="${who}"]`);
    if (!next) return;
    // carry over what is already typed
    if (old && old !== next) keep.forEach((n) => {
      const a = old.querySelector<HTMLInputElement>(`[name="${n}"]`);
      const b = next.querySelector<HTMLInputElement>(`[name="${n}"]`);
      if (a?.value && b && !b.value) b.value = a.value;
    });
    root.querySelectorAll<HTMLElement>('[data-for]').forEach((g) => {
      const on = g === next;
      g.hidden = !on;
      g.querySelectorAll<HTMLInputElement>('input, select, textarea').forEach((f) => (f.disabled = !on));
    });
    root.querySelectorAll<HTMLElement>('[data-aud-text]').forEach((el) => { el.textContent = el.dataset[who] || el.textContent; });
    root.parentElement?.querySelectorAll<HTMLElement>(':scope > .form-error').forEach((el) => el.classList.add('hidden'));
    root.querySelector('.form-error')?.classList.add('hidden');
    if (animate) {
      root.classList.remove('is-switching');
      void root.offsetWidth;
      root.classList.add('is-switching');
    }
  };
  roots.forEach((root) => root.addEventListener('change', (e) => {
    const t = e.target as HTMLInputElement;
    if (t.name === 'audience') apply(root, t.value);
  }));
  const pick = (who: string, wait: number) => {
    if (!kinds.includes(who)) return;
    // after the scroll, so the visitor sees the switch move
    window.setTimeout(() => roots.forEach((root) => {
      const r = root.querySelector<HTMLInputElement>(`input[name="audience"][value="${who}"]`);
      if (r && !r.checked) { r.checked = true; apply(root, who); }
    }), wait);
  };
  document.addEventListener('click', (e) => {
    const a = (e.target as HTMLElement).closest<HTMLElement>('[data-audience], [data-order-plan]');
    if (a) pick(a.dataset.audience || 'company', a.dataset.audience ? 650 : 0);
  });
  // The browser may restore the switch on back or reload.
  roots.forEach((root) => {
    const c = root.querySelector<HTMLInputElement>('input[name="audience"]:checked');
    if (c && c.value !== 'company') apply(root, c.value, false);
  });
  pick(new URLSearchParams(location.search).get('for') || '', 500);
}
