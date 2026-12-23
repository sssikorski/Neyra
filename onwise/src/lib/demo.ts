// The product demo: a muted preview while on screen, the full video with sound on request, chapters as the timeline.
const POSTER_AT = 10.6; // the poster is this frame, so the preview starts without a jump

export function initDemo() {
  const root = document.querySelector<HTMLElement>('[data-demo]');
  const v = root?.querySelector('video');
  if (!root || !v) return;
  const q = <T extends Element = HTMLButtonElement>(s: string) => root.querySelector<T>(s)!;
  const frame = q<HTMLElement>('[data-demo-frame]');
  const stage = q<HTMLElement>('[data-demo-stage]');
  const pauseB = q('[data-demo-pause]');
  const muteB = q('[data-demo-mute]');
  const label = q<HTMLElement>('[data-demo-label]');
  const chaps = Array.from(root.querySelectorAll<HTMLButtonElement>('[data-demo-chap]'));
  const bars = chaps.map((c) => c.querySelector<HTMLElement>('i')!);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches || Boolean((navigator as { connection?: { saveData?: boolean } }).connection?.saveData);
  let held = false; // paused by the visitor
  let inView = false;
  let raf = 0;

  const load = () => {
    if (v.src) return;
    v.src = frame.clientWidth * devicePixelRatio > 1400 ? v.dataset.hi! : v.dataset.lo!;
  };
  // Seek now, or as soon as the length is known.
  const seek = (t: number) => {
    load();
    if (v.readyState >= 1) v.currentTime = t;
    else v.addEventListener('loadedmetadata', () => { v.currentTime = t; }, { once: true });
  };
  const play = () => { v.play().catch(() => { paint(); }); };
  const state = (s: 'idle' | 'preview' | 'full' | 'ended') => {
    root.dataset.state = s;
    label.textContent = s === 'ended' ? 'Play again' : 'Play with sound';
  };
  const paint = () => {
    root.classList.toggle('is-paused', v.paused);
    root.classList.toggle('is-muted', v.muted);
    pauseB.setAttribute('aria-label', v.paused ? 'Play' : 'Pause');
    muteB.setAttribute('aria-label', v.muted ? 'Turn sound on' : 'Turn sound off');
  };
  const tick = () => {
    const t = v.currentTime;
    chaps.forEach((c, i) => {
      const a = Number(c.dataset.demoChap);
      const k = Math.min(1, Math.max(0, (t - a) / (Number(c.dataset.end) - a)));
      bars[i].style.transform = `scaleX(${k.toFixed(4)})`;
      if (k > 0 && k < 1) c.setAttribute('aria-current', 'true'); else c.removeAttribute('aria-current');
    });
    raf = v.paused ? 0 : requestAnimationFrame(tick);
  };
  const run = () => { if (!raf) raf = requestAnimationFrame(tick); };

  const watch = () => {
    held = false;
    v.muted = false;
    state('full');
    seek(0);
    play();
  };
  const preview = () => {
    if (calm || held || root.dataset.state === 'full' || root.dataset.state === 'ended') return;
    if (root.dataset.state === 'idle') { v.muted = true; state('preview'); seek(POSTER_AT); }
    play();
  };
  const toggle = () => {
    if (v.paused) { held = false; if (root.dataset.state === 'idle') { v.muted = true; state('preview'); seek(POSTER_AT); } play(); }
    else { held = true; v.pause(); }
  };

  (['play', 'pause', 'volumechange'] as const).forEach((e) => v.addEventListener(e, () => { paint(); run(); }));
  v.addEventListener('seeked', run);
  v.addEventListener('ended', () => {
    if (root.dataset.state === 'preview') { v.currentTime = 0; play(); } else state('ended');
  });
  v.addEventListener('click', () => { if (root.dataset.state === 'full') toggle(); else watch(); });
  q('[data-demo-watch]').addEventListener('click', watch);
  pauseB.addEventListener('click', toggle);
  muteB.addEventListener('click', () => { if (v.muted) { v.muted = false; if (root.dataset.state !== 'full') state('full'); if (v.paused) play(); } else v.muted = true; });
  q('[data-demo-full]').addEventListener('click', () => {
    const iv = v as HTMLVideoElement & { webkitEnterFullscreen?: () => void };
    if (document.fullscreenElement) document.exitFullscreen();
    else if (stage.requestFullscreen) stage.requestFullscreen().catch(() => {});
    else iv.webkitEnterFullscreen?.();
  });
  chaps.forEach((c) => c.addEventListener('click', () => {
    held = false;
    if (root.dataset.state === 'idle') { v.muted = true; state('preview'); }
    if (root.dataset.state === 'ended') state('full');
    seek(Number(c.dataset.demoChap) + 0.05);
    play();
  }));
  document.querySelectorAll<HTMLElement>('[data-demo-open]').forEach((a) => a.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    watch();
    frame.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    opening = Date.now();
  }));
  let opening = 0;

  new IntersectionObserver((es, io) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); if (!calm && root.dataset.state === 'idle') { v.preload = 'auto'; seek(POSTER_AT); } } }, { rootMargin: '500px' }).observe(frame);
  new IntersectionObserver((es) => {
    const r = es[es.length - 1].intersectionRatio;
    inView = r >= 0.3;
    if (inView) preview();
    // Leaving the video pauses it; the scroll down from the hero button does not.
    else if (r < 0.1 && !v.paused && Date.now() - opening > 2500) v.pause();
  }, { threshold: [0, 0.1, 0.3, 0.35] }).observe(frame);
  document.addEventListener('visibilitychange', () => { if (document.hidden && root.dataset.state === 'preview') v.pause(); else if (inView) preview(); });
  paint();
}
