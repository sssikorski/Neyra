// Scroll motion on the home page: the statement that lights up word by word, and the story with a pinned phone.
import type { PhoneApi } from './app-phone';

export function initStatement() {
  const el = document.querySelector<HTMLElement>('[data-statement]');
  if (!el) return;
  const words = Array.from(el.querySelectorAll<HTMLElement>('.w'));
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    words.forEach((w) => w.classList.add('is-lit'));
    return;
  }
  let raf = 0;
  const update = () => {
    raf = 0;
    const r = el.getBoundingClientRect();
    const vh = window.innerHeight;
    // 0 when the block's top reaches 85% of the viewport, 1 when its bottom reaches 45%
    const start = vh * 0.85;
    const end = vh * 0.45;
    const p = Math.min(1, Math.max(0, (start - r.top) / (start - end + r.height)));
    const lit = Math.round(p * words.length);
    words.forEach((w, i) => w.classList.toggle('is-lit', i < lit));
  };
  const onScroll = () => { if (!raf) raf = requestAnimationFrame(update); };
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
}

export function initStory() {
  const story = document.querySelector<HTMLElement>('[data-story]');
  if (!story) return;
  const STEP_MS = 3000;
  story.style.setProperty('--story-ms', `${STEP_MS}ms`);
  const steps = Array.from(story.querySelectorAll<HTMLElement>('[data-step]'));
  const bars = Array.from(story.querySelectorAll<HTMLElement>('.story-bars span'));
  const phone = story.querySelector<HTMLElement & { __app?: PhoneApi }>('[data-app-phone]');
  const pauseBtn = story.querySelector<HTMLButtonElement>('[data-story-pause]');
  let active = 0;
  let timer = 0;
  let visible = false;
  let paused = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let holdUntil = 0;

  const restart = (el: Element | undefined) => {
    if (!el) return;
    el.classList.remove('is-on');
    void (el as HTMLElement).offsetWidth;
    el.classList.add('is-on');
  };
  const setActive = (i: number) => {
    active = (i + steps.length) % steps.length;
    steps.forEach((s, j) => {
      s.classList.toggle('is-on', j === active);
      s.querySelector('.story-head')?.setAttribute('aria-expanded', String(j === active));
    });
    bars.forEach((b, j) => { b.classList.remove('is-on'); b.classList.toggle('is-done', j < active); });
    restart(steps[active]);
    restart(bars[active]);
    phone?.__app?.go(steps[active].dataset.step!, 'seg');
  };
  const running = () => visible && !paused && !document.hidden && Date.now() >= holdUntil;
  const syncPaused = () => story.classList.toggle('is-paused', !running());
  const schedule = (ms = STEP_MS) => {
    clearTimeout(timer);
    syncPaused();
    if (!visible || paused || document.hidden) return;
    timer = window.setTimeout(() => {
      if (running()) setActive(active + 1);
      schedule(running() ? STEP_MS : 500);
    }, ms);
  };

  steps.forEach((s, i) => s.querySelector('.story-head')?.addEventListener('click', () => {
    setActive(i);
    schedule();
  }));
  bars.forEach((b, j) => b.addEventListener('click', () => { setActive(j); schedule(); }));
  // Swipe the step card on phones.
  const list = story.querySelector<HTMLElement>('.story-steps');
  let x0 = 0;
  list?.addEventListener('pointerdown', (e) => { x0 = e.clientX; });
  list?.addEventListener('pointerup', (e) => {
    const dx = e.clientX - x0;
    if (Math.abs(dx) > 40) { setActive(active + (dx < 0 ? 1 : -1)); schedule(); }
  });
  // Tapping the phone holds the story so the visitor can look around.
  phone?.addEventListener('pointerdown', () => { holdUntil = Date.now() + 10000; syncPaused(); schedule(10000); });
  pauseBtn?.addEventListener('click', () => {
    paused = !paused;
    pauseBtn.setAttribute('aria-pressed', String(paused));
    pauseBtn.querySelector('.sr-only')!.textContent = paused ? 'Play' : 'Pause';
    schedule();
  });
  if (paused) pauseBtn?.setAttribute('aria-pressed', 'true');
  new IntersectionObserver((entries) => {
    for (const e of entries) { visible = e.isIntersecting; schedule(); }
  }, { threshold: 0.4 }).observe(story);
  document.addEventListener('visibilitychange', () => schedule());
}


// Wise Office page: app tiles, use-case tabs and plan buttons that pick a plan in the order form.
export function initOffice() {
  const tabs = (root: Element | null, btnSel: string, key: string, panelAttr: string) => {
    if (!root) return;
    const btns = Array.from(root.querySelectorAll<HTMLElement>(btnSel));
    btns.forEach((b) => b.addEventListener('click', () => {
      const id = b.dataset[key]!;
      btns.forEach((x) => x.setAttribute('aria-selected', String(x === b)));
      root.querySelectorAll<HTMLElement>(`[${panelAttr}]`).forEach((p) => { p.hidden = p.getAttribute(panelAttr) !== id; });
      if (key === 'app' && window.matchMedia('(max-width: 1023px)').matches) {
        root.querySelector('.apps-detail')?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    }));
  };
  document.querySelectorAll('[data-apps]').forEach((r) => tabs(r, '[data-app]', 'app', 'data-panel'));
  document.querySelectorAll('[data-cases]').forEach((r) => tabs(r, '[data-case]', 'case', 'data-case-panel'));
  document.addEventListener('click', (e) => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-order-plan]');
    if (!b) return;
    const r = document.querySelector<HTMLInputElement>(`input[data-plan-id="${b.dataset.orderPlan}"]`);
    if (r) r.checked = true;
  });
}
