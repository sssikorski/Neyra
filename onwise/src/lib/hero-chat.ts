// Plays the hero chat: message, order, agent at work, contract, Face ID, signed. Only while it is on screen.
import { setMood } from './agents';

const HOLD = [500, 1300, 1200, 2300, 2300, 700, 7000]; // how long each step stays

export function initHeroChat() {
  const root = document.querySelector<HTMLElement>('[data-hero-chat]');
  if (!root || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const small = root.querySelector('[data-agent]');
  const big = document.querySelector('.hero-agent [data-agent]');
  let step = 0;
  let timer = 0;
  const show = () => {
    root.dataset.step = String(step);
    const mood = step >= 6 ? 'done' : step >= 4 ? 'needs' : 'working';
    setMood(small, mood);
    setMood(big, step >= 6 ? 'happy' : step === 3 ? 'working' : step >= 4 ? 'curious' : 'listening');
  };
  const next = () => { timer = window.setTimeout(() => { step = (step + 1) % HOLD.length; show(); next(); }, HOLD[step]); };
  show();
  new IntersectionObserver((es) => { const e = es[es.length - 1]; clearTimeout(timer); if (e.isIntersecting) next(); }, { threshold: 0.15 }).observe(root);
}
