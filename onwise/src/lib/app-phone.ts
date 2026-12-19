// Interactive phone demo: hotspots over real app screens, iOS-like transitions, a self-running tour.

type Kind = 'tab' | 'push' | 'back' | 'seg' | 'toast';
interface Hot { id: string; label: string; rect: [number, number, number, number]; go?: string; kind: Kind; toast?: string }
interface Config {
  screens: Record<string, { bg: string; alt: string }>;
  hotspots: Record<string, Hot[]>;
  tour: [string, string][];
  start: string;
}
export interface PhoneApi { go: (id: string, kind?: Kind) => void }

// The preview build can swap in its own image source (for example data URIs).
const screenSrc = (id: string) => (window as unknown as { __screenSrc?: (id: string) => string }).__screenSrc?.(id) ?? `/screens/${id}.webp`;

const W = 390;
const H = 844;
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const EASE = 'cubic-bezier(.2,.9,.25,1)';

function initPhone(root: HTMLElement) {
  const cfgEl = root.querySelector<HTMLScriptElement>('[data-app-config]');
  if (!cfgEl) return;
  const cfg = JSON.parse(cfgEl.textContent || '{}') as Config;
  const stage = root.querySelector<HTMLElement>('.app-stage')!;
  const screenEl = root.querySelector<HTMLElement>('.device-screen')!;
  const hotLayer = root.querySelector<HTMLElement>('.app-hotspots')!;
  const tap = root.querySelector<HTMLElement>('.app-tap')!;
  const toast = root.querySelector<HTMLElement>('.app-toast')!;
  const toggle = root.querySelector<HTMLButtonElement>('[data-tour-toggle]');

  let current = cfg.start;
  let stack: string[] = [cfg.start];
  let busy = false;
  let pending: [string, Kind] | null = null;

  const pct = (v: number, of: number) => `${(v / of) * 100}%`;

  function renderHotspots() {
    hotLayer.textContent = '';
    for (const h of cfg.hotspots[current] || []) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'app-hot';
      b.dataset.hot = h.id;
      b.setAttribute('aria-label', h.label);
      const [x, y, w, hh] = h.rect;
      Object.assign(b.style, { left: pct(x, W), top: pct(y, H), width: pct(w, W), height: pct(hh, H) });
      b.addEventListener('click', () => {
        userActed();
        act(h);
      });
      hotLayer.appendChild(b);
    }
  }

  function layerFor(id: string) {
    const layer = document.createElement('div');
    layer.className = 'app-layer';
    layer.dataset.screen = id;
    const img = new Image(W, H);
    img.src = screenSrc(id);
    img.alt = cfg.screens[id]?.alt || '';
    img.decoding = 'async';
    layer.appendChild(img);
    return { layer, img };
  }

  let toastTimer = 0;
  function showToast(text: string) {
    toast.textContent = text;
    toast.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => toast.classList.remove('is-on'), 1900);
  }

  async function go(id: string, kind: Kind = 'tab') {
    if (!cfg.screens[id]) return;
    if (busy) { pending = [id, kind]; return; }
    if (id === current && kind !== 'back') return;
    busy = true;
    const old = stage.querySelector<HTMLElement>('.app-layer.is-current')!;
    const { layer, img } = layerFor(id);
    try { await img.decode(); } catch { /* show anyway */ }
    if (kind === 'push') old.after(layer); else if (kind === 'back') old.before(layer); else old.after(layer);
    layer.classList.add('is-current');
    old.classList.remove('is-current');
    screenEl.style.setProperty('--screen-bg', cfg.screens[id].bg);
    current = id;
    renderHotspots();
    const motion = !reduced() && typeof layer.animate === 'function';
    if (motion) {
      const d = kind === 'seg' ? 260 : kind === 'tab' ? 320 : 480;
      let a: Animation;
      if (kind === 'push') {
        layer.style.boxShadow = '-12px 0 32px rgb(10 11 15 / .12)';
        old.animate([{ transform: 'translateX(0)', filter: 'brightness(1)' }, { transform: 'translateX(-28%)', filter: 'brightness(.92)' }], { duration: d, easing: EASE, fill: 'forwards' });
        a = layer.animate([{ transform: 'translateX(100%)' }, { transform: 'translateX(0)' }], { duration: d, easing: EASE });
      } else if (kind === 'back') {
        old.style.boxShadow = '-12px 0 32px rgb(10 11 15 / .12)';
        layer.animate([{ transform: 'translateX(-28%)', filter: 'brightness(.92)' }, { transform: 'translateX(0)', filter: 'brightness(1)' }], { duration: d, easing: EASE });
        a = old.animate([{ transform: 'translateX(0)' }, { transform: 'translateX(100%)' }], { duration: d, easing: EASE, fill: 'forwards' });
      } else {
        a = layer.animate([{ opacity: 0, transform: kind === 'tab' ? 'scale(1.015)' : 'none' }, { opacity: 1, transform: 'none' }], { duration: d, easing: 'ease-out' });
      }
      await a.finished.catch(() => undefined);
      layer.style.boxShadow = '';
    }
    old.remove();
    busy = false;
    if (pending) { const [pid, pk] = pending; pending = null; go(pid, pk); }
  }

  function act(h: Hot) {
    if (h.kind === 'toast') return showToast(h.toast || 'Done');
    if (h.kind === 'back') {
      if (stack.length > 1) stack.pop();
      const target = stack[stack.length - 1] || 'chats';
      return go(target, 'back');
    }
    if (h.kind === 'tab') stack = [h.go!];
    else if (h.kind === 'seg') stack[stack.length - 1] = h.go!;
    else if (h.kind === 'push') stack.push(h.go!);
    return go(h.go!, h.kind);
  }

  // --- Tour -------------------------------------------------------------
  let step = 0;
  let timer = 0;
  let visible = false;
  let pausedByUser = false;
  let idleUntil = 0;

  function showTap(h: Hot) {
    const [x, y, w, hh] = h.rect;
    tap.style.left = pct(x + w / 2, W);
    tap.style.top = pct(y + hh / 2, H);
    tap.classList.remove('is-on');
    void tap.offsetWidth;
    tap.classList.add('is-on');
  }

  function schedule(ms: number) {
    clearTimeout(timer);
    timer = window.setTimeout(tick, ms);
  }

  function tick() {
    if (!cfg.tour.length || pausedByUser || !visible || document.hidden || reduced()) return;
    if (Date.now() < idleUntil) return schedule(idleUntil - Date.now());
    const [screen, hotId] = cfg.tour[step % cfg.tour.length];
    if (current !== screen) {
      stack = [screen];
      go(screen, 'seg');
      return schedule(700);
    }
    const h = (cfg.hotspots[current] || []).find((x) => x.id === hotId);
    step++;
    if (!h) return schedule(300);
    showTap(h);
    window.setTimeout(() => act(h), 260);
    schedule(h.kind === 'toast' ? 2100 : 2600);
  }

  function userActed() {
    idleUntil = Date.now() + 14000;
    schedule(14000);
  }

  stage.addEventListener('pointerdown', userActed);
  toggle?.addEventListener('click', () => {
    pausedByUser = !pausedByUser;
    toggle.setAttribute('aria-pressed', String(pausedByUser));
    toggle.querySelector('.sr-only')!.textContent = pausedByUser ? 'Play the tour' : 'Pause the tour';
    if (!pausedByUser) { idleUntil = 0; schedule(400); }
  });

  let preloaded = false;
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      visible = e.isIntersecting;
      if (visible && !preloaded) {
        preloaded = true;
        const ids = Object.keys(cfg.screens);
        const load = () => ids.forEach((id) => { const i = new Image(); i.src = screenSrc(id); });
        if ('requestIdleCallback' in window) window.requestIdleCallback(load, { timeout: 2500 });
        else setTimeout(load, 600);
      }
      if (visible && cfg.tour.length) schedule(step === 0 ? 2200 : 1200);
      else clearTimeout(timer);
    }
  }, { threshold: 0.35 });
  io.observe(root);
  document.addEventListener('visibilitychange', () => { if (!document.hidden && visible) schedule(1200); });

  renderHotspots();
  (root as HTMLElement & { __app?: PhoneApi }).__app = {
    go: (id, kind = 'seg') => { stack = [id]; go(id, kind); },
  };
}

export function initAppPhones() {
  document.querySelectorAll<HTMLElement>('[data-app-phone]').forEach(initPhone);
}
