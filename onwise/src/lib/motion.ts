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
  const steps = Array.from(story.querySelectorAll<HTMLElement>('[data-step]'));
  const phone = story.querySelector<HTMLElement & { __app?: PhoneApi }>('[data-app-phone]');
  const dots = Array.from(story.querySelectorAll<HTMLElement>('.story-dots li'));
  let active = -1;
  const setActive = (i: number) => {
    if (i === active) return;
    active = i;
    steps.forEach((s, j) => s.classList.toggle('is-on', j === i));
    dots.forEach((d, j) => d.classList.toggle('is-on', j === i));
    phone?.__app?.go(steps[i].dataset.step!, 'seg');
  };
  // Desktop: steps scroll past a sticky phone. Phones: steps are a swipe
  // carousel under one phone, so there is a single phone on the page.
  const list = story.querySelector<HTMLElement>('.story-steps');
  const mobile = window.matchMedia('(max-width: 767px)');
  let io: IntersectionObserver | null = null;
  const observe = () => {
    io?.disconnect();
    io = new IntersectionObserver((entries) => {
      for (const e of entries) if (e.isIntersecting) setActive(Number((e.target as HTMLElement).dataset.i));
    }, mobile.matches ? { root: list, threshold: 0.6 } : { rootMargin: '-45% 0px -45% 0px' });
    steps.forEach((s) => io!.observe(s));
  };
  observe();
  mobile.addEventListener('change', observe);
  steps.forEach((s) => s.addEventListener('click', () => {
    if (mobile.matches && list) list.scrollTo({ left: s.offsetLeft - (list.clientWidth - s.clientWidth) / 2, behavior: 'smooth' });
  }));
  steps[0]?.classList.add('is-on');
}

