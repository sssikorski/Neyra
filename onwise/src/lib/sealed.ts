// The seal: a line between readable text and cipher, and short texts that decode when they come into view.
import { glyph } from './cipher';

const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

export function initSealed() {
  const root = document.querySelector<HTMLElement>('[data-seal]');
  const range = root?.querySelector<HTMLInputElement>('input[type="range"]');
  if (!root || !range) return;
  const draw = () => {
    root.style.setProperty('--x', `${range.value}%`);
    root.classList.toggle('is-locked', Number(range.value) <= 50);
    range.setAttribute('aria-valuetext', `${Math.round(Number(range.value))}% readable`);
  };
  let touched = false;
  range.addEventListener('input', () => { touched = true; range.step = '1'; draw(); });
  range.addEventListener('pointerdown', () => { touched = true; root.classList.add('is-held'); });
  ['pointerup', 'pointercancel', 'blur'].forEach((e) => range.addEventListener(e, () => root.classList.remove('is-held')));
  draw();
  if (calm()) return;

  // Cipher text keeps shifting a little while it is on screen.
  const texts = Array.from(root.querySelectorAll<HTMLElement>('[data-cipher]'));
  let timer = 0;
  const shift = () => texts.forEach((t) => {
    const s = t.textContent!.split('');
    for (let k = 0; k < Math.ceil(s.length / 12); k++) { const i = Math.floor(Math.random() * s.length); if (s[i] !== ' ') s[i] = glyph(); }
    t.textContent = s.join('');
  });
  new IntersectionObserver(([e]) => { clearInterval(timer); if (e.isIntersecting) timer = window.setInterval(() => { if (!document.hidden) shift(); }, 110); }).observe(root);

  // The line crosses the chat once, so it is clear that it moves.
  const stops = [100, 100, 20, 50];
  const at = [0, 500, 1900, 3000];
  const ease = (k: number) => (k < 0.5 ? 4 * k ** 3 : 1 - (-2 * k + 2) ** 3 / 2);
  const io = new IntersectionObserver((es) => {
    if (!es.some((e) => e.isIntersecting)) return;
    io.disconnect();
    if (touched) return;
    range.step = 'any';
    const t0 = performance.now();
    const frame = (now: number) => {
      if (touched) return;
      const t = now - t0;
      const i = at.findIndex((a, j) => j > 0 && t < a);
      if (i < 0) { range.step = '1'; range.value = '50'; draw(); return; }
      range.value = String(stops[i - 1] + (stops[i] - stops[i - 1]) * ease((t - at[i - 1]) / (at[i] - at[i - 1])));
      draw();
      requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }, { threshold: 0.45 });
  io.observe(root);
}

/** [data-decode]: the text arrives as cipher and becomes readable, left to right. */
export function initDecode() {
  if (calm()) return;
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    io.unobserve(e.target);
    const el = e.target as HTMLElement;
    const full = el.textContent!;
    el.style.minWidth = `${el.offsetWidth}px`;
    const t0 = performance.now() + Number(el.dataset.decode || 0);
    let last = 0;
    const step = (now: number) => {
      const k = Math.max(0, (now - t0) / (420 + full.length * 22));
      if (k >= 1) { el.textContent = full; el.style.minWidth = ''; return; }
      if (now - last > 45) { last = now; const n = Math.floor(k * full.length); el.textContent = full.slice(0, n) + full.slice(n).replace(/[^\s/+]/g, glyph); }
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }), { threshold: 0.6 });
  document.querySelectorAll('[data-decode]').forEach((el) => io.observe(el));
}
