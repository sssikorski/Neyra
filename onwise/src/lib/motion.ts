// Motion on the home page: the all-in-one conversation, the agent limit, and the story with a phone.
import { setMood } from './agents';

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
      setMood(root.querySelector('[data-agent]'), ['listening', 'searching', 'excited'][n - 1]);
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
    setMood(root.querySelector('[data-agent]'), ['loves', 'gotit', 'working', 'tired'][mine]);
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
  const shots = Array.from(story.querySelectorAll<HTMLElement>('[data-shot]'));
  const screen = story.querySelector<HTMLElement>('.device-screen');
  /** A dark top of the screen needs a light status bar. */
  const fgFor = (hex: string) => (parseInt(hex.slice(1, 3), 16) * 0.3 + parseInt(hex.slice(3, 5), 16) * 0.6 + parseInt(hex.slice(5, 7), 16) * 0.1 < 120 ? '#FFFFFF' : '#0A0B0F');
  const loaded = (i: number) => Array.from(shots[i].querySelectorAll('img')).some((m) => m.naturalWidth > 0);
  const pauseBtn = story.querySelector<HTMLButtonElement>('[data-story-pause]');
  let active = 0;
  let timer = 0;
  let visible = false;
  let paused = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let waited = 0;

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
    shots.forEach((s, j) => { s.classList.toggle('is-on', j === active); if (j === active) s.removeAttribute('aria-hidden'); else s.setAttribute('aria-hidden', 'true'); });
    const { bg, dbg } = shots[active].dataset as { bg: string; dbg: string };
    Object.entries({ '--bl': bg, '--bd': dbg, '--fl': fgFor(bg), '--fd': fgFor(dbg) }).forEach(([k, v]) => screen?.style.setProperty(k, v));
  };
  const running = () => visible && !paused && !document.hidden;
  const syncPaused = () => story.classList.toggle('is-paused', !running());
  const schedule = (ms = STEP_MS) => {
    clearTimeout(timer);
    syncPaused();
    if (!visible || paused || document.hidden) return;
    timer = window.setTimeout(() => {
      // On a slow connection the step waits for its screen, for up to five seconds more.
      if (running() && !loaded((active + 1) % steps.length) && waited < 5000) {
        waited += 250;
        return schedule(250);
      }
      waited = 0;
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
  // Plan extras: side by side they open together, so the cards stay level and easy to compare.
  const extras = Array.from(document.querySelectorAll<HTMLDetailsElement>('[data-wp-more]'));
  extras.forEach((d) => d.addEventListener('toggle', () => {
    if (matchMedia('(min-width: 900px)').matches) extras.forEach((x) => { if (x.open !== d.open) x.open = d.open; });
  }));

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
