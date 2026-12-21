// Interactive phone demo: hotspots over real app screens, iOS-like transitions, a self-running tour.

type Kind = 'tab' | 'push' | 'back' | 'seg' | 'toast' | 'expand' | 'collapse';
// expand/collapse: the screen opens a block in place. split = [y where it opens, height it adds].
interface Hot { id: string; label: string; rect: [number, number, number, number]; go?: string; kind: Kind; toast?: string; split?: [number, number] }
type Rect = [number, number, number, number];
interface FxSwitch { type: 'switch'; id: string; label: string; rect: Rect; on: boolean; toastOn: string; toastOff: string }
interface FxStepper { type: 'stepper'; id: string; label: string; value: Rect; minus: Rect; plus: Rect; values: string[]; index: number; bg: string; toast: string }
interface FxRadar { type: 'radar'; cx: number; cy: number; r: number }
type Fx = FxSwitch | FxStepper | FxRadar;
interface Config {
  screens: Record<string, { bg: string; alt: string; fxKey?: string }>;
  hotspots: Record<string, Hot[]>;
  fx: Record<string, Fx[]>;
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
  let pending: [string, Kind, [number, number]?] | null = null;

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

  // Live overlays drawn over a screenshot: switches, steppers and the radar.
  const fxState = new Map<string, boolean | number>();
  const place = (el: HTMLElement, [x, y, w, hh]: Rect) => Object.assign(el.style, { left: pct(x, W), top: pct(y, H), width: pct(w, W), height: pct(hh, H) });

  function buildFx(layer: HTMLElement, id: string) {
    for (const f of cfg.fx?.[id] || []) {
      if (f.type === 'radar') {
        const r = document.createElement('div');
        r.className = 'fx-radar';
        r.setAttribute('aria-hidden', 'true');
        place(r, [f.cx - f.r, f.cy - f.r, f.r * 2, f.r * 2]);
        r.innerHTML = '<span class="fx-radar-sweep"></span><span class="fx-radar-ring"></span><span class="fx-radar-ring fx-radar-ring-2"></span>';
        layer.appendChild(r);
      } else if (f.type === 'switch') {
        const key = `${cfg.screens[id]?.fxKey || id}:${f.id}`;
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'fx-switch';
        b.dataset.fx = f.id;
        b.setAttribute('role', 'switch');
        b.setAttribute('aria-label', f.label);
        const on = () => (fxState.has(key) ? (fxState.get(key) as boolean) : f.on);
        const paint = () => b.setAttribute('aria-checked', String(on()));
        paint();
        place(b, f.rect);
        b.addEventListener('click', () => {
          fxState.set(key, !on());
          paint();
          showToast(on() ? f.toastOn : f.toastOff);
        });
        layer.appendChild(b);
      } else if (f.type === 'stepper') {
        const key = `${cfg.screens[id]?.fxKey || id}:${f.id}`;
        const idx = () => (fxState.has(key) ? (fxState.get(key) as number) : f.index);
        const val = document.createElement('span');
        val.className = 'fx-value';
        val.style.background = f.bg;
        val.setAttribute('aria-live', 'polite');
        place(val, f.value);
        const paint = () => { val.textContent = f.values[idx()]; };
        paint();
        layer.appendChild(val);
        for (const dir of ['minus', 'plus'] as const) {
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'fx-step';
          b.dataset.fx = `${f.id}:${dir}`;
          b.setAttribute('aria-label', `${dir === 'plus' ? 'Raise' : 'Lower'} ${f.label}`);
          place(b, f[dir]);
          b.addEventListener('click', () => {
            const n = Math.max(0, Math.min(f.values.length - 1, idx() + (dir === 'plus' ? 1 : -1)));
            fxState.set(key, n);
            paint();
            val.animate?.([{ transform: 'scale(1.18)' }, { transform: 'scale(1)' }], { duration: 260, easing: 'ease-out' });
            showToast(f.toast.replace('{v}', f.values[n]));
          });
          layer.appendChild(b);
        }
      }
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
    buildFx(layer, id);
    return { layer, img };
  }

  let toastTimer = 0;
  function showToast(text: string) {
    toast.textContent = text;
    toast.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => toast.classList.remove('is-on'), 1900);
  }

  async function go(id: string, kind: Kind = 'tab', split?: [number, number]) {
    if (!cfg.screens[id]) return;
    if (busy) { pending = [id, kind, split]; return; }
    if (id === current && kind !== 'back') return;
    busy = true;
    const old = stage.querySelector<HTMLElement>('.app-layer.is-current')!;
    const { layer, img } = layerFor(id);
    try { await img.decode(); } catch { /* show anyway */ }
    if (kind === 'back' || kind === 'expand') old.before(layer); else old.after(layer);
    layer.classList.add('is-current');
    old.classList.remove('is-current');
    screenEl.style.setProperty('--screen-bg', cfg.screens[id].bg);
    current = id;
    renderHotspots();
    const motion = !reduced() && typeof layer.animate === 'function';
    if (motion) {
      const d = kind === 'seg' ? 260 : kind === 'tab' ? 320 : 480;
      let a: Animation;
      if ((kind === 'expand' || kind === 'collapse') && split) {
        // The lower part of the screen slides down to make room (or back up to close it).
        const top = pct(split[0], H);
        const dy = pct(split[1], H);
        const mover = kind === 'expand' ? old : layer;
        mover.style.clipPath = `inset(${top} 0 0 0)`;
        const frames = [{ transform: 'translateY(0)' }, { transform: `translateY(${dy})` }];
        a = mover.animate(kind === 'expand' ? frames : frames.reverse(), { duration: 440, easing: EASE, fill: kind === 'expand' ? 'forwards' : 'none' });
        if (kind === 'expand') layer.animate([{ opacity: 0.4 }, { opacity: 1 }], { duration: 300, easing: 'ease-out' });
        await a.finished.catch(() => undefined);
        layer.style.clipPath = '';
      } else if (kind === 'push') {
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
    if (pending) { const [pid, pk, ps] = pending; pending = null; go(pid, pk, ps); }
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
    else stack[stack.length - 1] = h.go!;
    return go(h.go!, h.kind, h.split);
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
    step++;
    if (hotId.startsWith('switch:') || hotId.startsWith('stepper:')) {
      const [, fid, dir] = hotId.split(':');
      const el = stage.querySelector<HTMLElement>(`.app-layer.is-current [data-fx="${dir ? `${fid}:${dir}` : fid}"]`);
      if (!el) return schedule(300);
      const sr = stage.getBoundingClientRect();
      const er = el.getBoundingClientRect();
      tap.style.left = `${((er.left + er.width / 2 - sr.left) / sr.width) * 100}%`;
      tap.style.top = `${((er.top + er.height / 2 - sr.top) / sr.height) * 100}%`;
      tap.classList.remove('is-on');
      void tap.offsetWidth;
      tap.classList.add('is-on');
      window.setTimeout(() => el.click(), 260);
      return schedule(2400);
    }
    const h = (cfg.hotspots[current] || []).find((x) => x.id === hotId);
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

  const first = stage.querySelector<HTMLElement>('.app-layer.is-current');
  if (first) buildFx(first, cfg.start);
  renderHotspots();
  (root as HTMLElement & { __app?: PhoneApi }).__app = {
    go: (id, kind = 'seg') => { stack = [id]; go(id, kind); },
  };
}

export function initAppPhones() {
  document.querySelectorAll<HTMLElement>('[data-app-phone]').forEach(initPhone);
}
