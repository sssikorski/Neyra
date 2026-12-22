// Motion on the home page: the all-in-one conversation, the agent limit, and the story with a phone.
import type { PhoneApi } from './app-phone';

/** All in one: ten tool tiles fly in and dock, then one conversation plays, one tool per message. */
export function initAllInOne() {
  const root = document.querySelector<HTMLElement>('[data-aio]');
  if (!root) return;
  const STEP_MS = 2600;
  const FIND_MS = 6200; // the first step tells a small story of its own: ask, compare, meet
  const tools = Array.from(root.querySelectorAll<HTMLButtonElement>('[data-aio-tool]'));
  const msgs = Array.from(root.querySelectorAll<HTMLElement>('[data-aio-msg]'));
  const caps = Array.from(root.querySelectorAll<HTMLElement>('[data-aio-cap]'));
  const pauseBtn = root.querySelector<HTMLButtonElement>('[data-aio-pause]');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let active = -1;
  let timer = 0;
  let visible = false;
  let paused = reduced;

  const show = (i: number) => {
    active = i;
    root.classList.toggle('is-finding', i === 0);
    tools.forEach((t, j) => {
      t.setAttribute('aria-pressed', String(j === i));
      t.classList.toggle('is-done', j < i);
    });
    msgs.forEach((m, j) => { m.classList.toggle('is-in', j <= i); m.classList.toggle('is-now', j === i); });
    caps.forEach((c, j) => { c.hidden = j !== i; });
  };
  const schedule = (ms = STEP_MS) => {
    clearTimeout(timer);
    root.classList.toggle('is-paused', paused);
    if (!visible || paused || document.hidden) return;
    timer = window.setTimeout(() => {
      show((active + 1) % tools.length);
      schedule(active === tools.length - 1 ? STEP_MS * 2 : active === 0 ? FIND_MS : STEP_MS);
    }, ms);
  };

  show(reduced ? tools.length - 1 : 0);
  root.classList.add(reduced ? 'is-docked' : 'is-ready');
  tools.forEach((t, i) => t.addEventListener('click', () => { root.classList.add('is-playing'); show(i); schedule(STEP_MS * 2.5); }));
  pauseBtn?.setAttribute('aria-pressed', String(paused));
  pauseBtn?.addEventListener('click', () => {
    paused = !paused;
    pauseBtn.setAttribute('aria-pressed', String(paused));
    pauseBtn.querySelector('.sr-only')!.textContent = paused ? 'Play' : 'Pause';
    schedule(600);
  });
  // Dock as soon as the block peeks in, or if a fast scroll or an anchor already went past it.
  const dock = new IntersectionObserver((entries) => {
    if (!entries.some((e) => e.isIntersecting || e.boundingClientRect.top < 0)) return;
    dock.disconnect();
    root.classList.add('is-docked');
  }, { rootMargin: '0px 0px -12% 0px' });
  dock.observe(root);
  let played = false;
  new IntersectionObserver((entries) => {
    visible = entries[entries.length - 1].isIntersecting;
    schedule(active === 0 ? FIND_MS : STEP_MS);
    root.classList.toggle('is-playing', played || visible);
    if (visible) played = true;
  }, { threshold: 0.3 }).observe(root);
  document.addEventListener('visibilitychange', () => schedule());
}

/** Network finder: pick a need, the agent compares companies on the radar and one match comes forward. */
export function initFinder() {
  document.querySelectorAll<HTMLElement>('[data-finder]').forEach((root) => {
    const tabs = Array.from(root.querySelectorAll<HTMLButtonElement>('[data-need]'));
    const panels = Array.from(root.querySelectorAll<HTMLElement>('[data-need-panel]'));
    const asks = Array.from(root.querySelectorAll<HTMLElement>('[data-need-ask]'));
    const dots = Array.from(root.querySelectorAll<HTMLElement>('[data-co]'));
    const steps = Array.from(root.querySelectorAll<HTMLElement>('[data-find-step]'));
    const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let timers: number[] = [];
    const phase = (n: number) => {
      root.dataset.phase = String(n);
      steps.forEach((s, i) => s.classList.toggle('is-on', i === n - 1));
    };
    const pick = (i: number) => {
      timers.forEach(clearTimeout);
      timers = [];
      tabs.forEach((t, j) => t.setAttribute('aria-pressed', String(j === i)));
      [asks, panels].forEach((set) => set.forEach((p, j) => { p.hidden = j !== i; }));
      dots.forEach((d) => d.classList.toggle('is-hit', d.dataset.co === tabs[i].dataset.need));
      if (reduced) { phase(3); return; }
      phase(1);
      timers.push(window.setTimeout(() => phase(2), 1300), window.setTimeout(() => phase(3), 3500));
    };
    tabs.forEach((t, i) => t.addEventListener('click', () => pick(i)));
    pick(0);
    if (reduced) return;
    timers.forEach(clearTimeout);
    const io = new IntersectionObserver((entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      io.disconnect();
      pick(tabs.findIndex((t) => t.getAttribute('aria-pressed') === 'true'));
    }, { threshold: 0.35 });
    io.observe(root);
  });
}

/** Agent limit: the visitor moves the limit and sees who answers each request. */
export function initLimit() {
  const root = document.querySelector<HTMLElement>('[data-limit]');
  const range = root?.querySelector<HTMLInputElement>('input[type="range"]');
  if (!root || !range) return;
  const out = root.querySelector<HTMLElement>('[data-limit-out]')!;
  const asks = Array.from(root.querySelectorAll<HTMLElement>('[data-ask]'));
  const sum = root.querySelector<HTMLElement>('[data-limit-sum]')!;
  let touched = false;
  const draw = () => {
    const v = Number(range.value);
    out.textContent = String(v);
    range.style.setProperty('--p', `${(v / Number(range.max)) * 100}%`);
    let mine = 0;
    asks.forEach((a) => {
      const ok = Number(a.dataset.ask) <= v;
      a.classList.toggle('is-ok', ok);
      if (!ok) mine += 1;
    });
    sum.textContent = mine === 0 ? 'Your agent settles all three.' : `Agent settles ${asks.length - mine}, you decide ${mine}.`;
  };
  range.addEventListener('input', () => { touched = true; draw(); });
  draw();
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  // One short demo when it scrolls into view, so it is clear the slider moves.
  const io = new IntersectionObserver((entries) => {
    if (!entries.some((e) => e.isIntersecting)) return;
    io.disconnect();
    const path = [0, 1, 2, 3, 4, 5];
    path.forEach((v, i) => setTimeout(() => { if (!touched) { range.value = String(v); draw(); } }, 400 + i * 260));
  }, { threshold: 0.55 });
  io.observe(root);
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

/** Wise Office price: pick a team size, see the price per person first and the company total under it. */
export function initSeats() {
  document.querySelectorAll<HTMLElement>('[data-seats]').forEach((root) => {
    const range = root.querySelector<HTMLInputElement>('input[type="range"]');
    if (!range) return;
    const plans: { name: string; max: number; usd: number; sgd: number }[] = JSON.parse(root.dataset.plans!);
    const stops: number[] = JSON.parse(root.dataset.stops!);
    const money = (sym: string, n: number) => sym + n.toLocaleString('en-US', { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 });
    const put = (sel: string, text: string) => root.querySelectorAll<HTMLElement>(sel).forEach((el) => { el.textContent = text; });
    // Both currencies are kept on the element, so the currency switch keeps working.
    const price = (sel: string, usd: number, sgd: number) => root.querySelectorAll<HTMLElement>(sel).forEach((el) => {
      const isSgd = el.textContent!.startsWith('S$');
      el.dataset.usd = money('US$', usd);
      el.dataset.sgd = money('S$', sgd);
      el.textContent = isSgd ? el.dataset.sgd : el.dataset.usd;
    });
    const r2 = (n: number) => Math.round(n * 100) / 100;
    const draw = () => {
      const n = stops[Number(range.value)];
      const p = plans.find((x) => x.max >= n)!;
      price('[data-seat-each]', r2(p.usd / n), r2(p.sgd / n));
      price('[data-seat-day]', r2((p.usd * 12) / 365 / n), r2((p.sgd * 12) / 365 / n));
      price('[data-seat-total]', p.usd, p.sgd);
      put('[data-seat-n]', String(n));
      put('[data-seat-plan]', p.name);
      put('[data-seat-max]', String(p.max));
      range.style.setProperty('--p', `${(Number(range.value) / Number(range.max)) * 100}%`);
      range.setAttribute('aria-valuetext', `${n} people`);
    };
    range.addEventListener('input', draw);
    draw();
  });
}
