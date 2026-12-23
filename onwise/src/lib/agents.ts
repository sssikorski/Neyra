// Our agents as characters: they look at the cursor, blink, and change mood with what happens on the page.
export type Mood = 'listening' | 'disabled' | 'thinking' | 'notsure' | 'confused' | 'excited' | 'happy' | 'gotit' | 'surprised' | 'curious'
  | 'searching' | 'working' | 'speaking' | 'needs' | 'done' | 'encrypted' | 'loves' | 'tired' | 'annoyed' | 'sad';

export function setMood(el: Element | null | undefined, mood: string) {
  const a = el as HTMLElement | null | undefined;
  if (!a || a.dataset.mood === mood || !a.querySelector(`[data-face="${mood}"]`)) return;
  a.dataset.mood = mood;
  a.querySelectorAll<SVGElement>('[data-face]').forEach((f) => f.classList.toggle('is-on', f.dataset.face === mood));
  a.querySelectorAll<SVGElement>('[data-glow]').forEach((g) => g.classList.toggle('is-on', g.dataset.glow!.split(' ').includes(mood)));
  a.classList.remove('is-pop');
  void a.offsetWidth;
  a.classList.add('is-pop');
}

export function initAgents() {
  const all = Array.from(document.querySelectorAll<HTMLElement>('[data-agent]'));
  if (!all.length) return;
  const live = new Set<HTMLElement>();
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Only the agents on screen move.
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    const a = e.target as HTMLElement;
    a.classList.toggle('is-live', e.isIntersecting);
    if (e.isIntersecting) live.add(a); else live.delete(a);
  }), { rootMargin: '40px' });
  all.forEach((a) => seen.observe(a));

  // Eyes follow the cursor.
  if (!reduced && matchMedia('(hover: hover)').matches) {
    let raf = 0;
    document.addEventListener('pointermove', (e) => {
      if (raf) return;
      raf = requestAnimationFrame(() => {
        raf = 0;
        const spots = [...live].filter((a) => !a.classList.contains('is-still')).map((a) => ({ a, r: a.getBoundingClientRect() }));
        spots.forEach(({ a, r }) => {
          const dx = e.clientX - (r.left + r.width / 2);
          const dy = e.clientY - (r.top + r.height / 2);
          const k = Math.min(1, Math.hypot(dx, dy) / 260) / (Math.hypot(dx, dy) || 1);
          a.style.setProperty('--lx', `${(dx * k * 9).toFixed(1)}px`);
          a.style.setProperty('--ly', `${(dy * k * 7).toFixed(1)}px`);
        });
      });
    }, { passive: true });
  }

  // Tap an agent to see its next mood.
  document.querySelectorAll<HTMLElement>('[data-agent-play]').forEach((b) => {
    const moods = b.dataset.agentPlay!.split(' ');
    let i = 0;
    b.addEventListener('click', () => { i = (i + 1) % moods.length; setMood(b.querySelector('[data-agent]'), moods[i]); });
  });

  // "Meet your agent": one tour through the states, then the visitor picks.
  document.querySelectorAll<HTMLElement>('[data-meet]').forEach((root) => {
    const big = root.querySelector('.meet-stage [data-agent]');
    const btns = Array.from(root.querySelectorAll<HTMLButtonElement>('[data-meet-mood]'));
    const texts = Array.from(root.querySelectorAll<HTMLElement>('[data-meet-text]'));
    let timer = 0;
    const pick = (i: number) => {
      btns.forEach((b, j) => b.setAttribute('aria-pressed', String(j === i)));
      texts.forEach((t, j) => { t.hidden = j !== i; });
      setMood(big, btns[i].dataset.meetMood!);
    };
    btns.forEach((b, i) => b.addEventListener('click', () => { clearInterval(timer); pick(i); }));
    if (reduced) return;
    const io = new IntersectionObserver((entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      io.disconnect();
      let i = 0;
      timer = window.setInterval(() => { i += 1; pick(i % btns.length); if (i === btns.length) clearInterval(timer); }, 2200);
    }, { threshold: 0.45 });
    io.observe(root);
  });

  // Departments: one tour through the characters, then the visitor picks.
  document.querySelectorAll<HTMLElement>('[data-crew]').forEach((root) => {
    const btns = Array.from(root.querySelectorAll<HTMLButtonElement>('[data-crew-pick]'));
    const panels = Array.from(root.querySelectorAll<HTMLElement>('[data-crew-panel]'));
    let timer = 0;
    const pick = (i: number) => {
      btns.forEach((b, j) => { b.setAttribute('aria-pressed', String(j === i)); b.classList.toggle('is-picked', j === i); });
      panels.forEach((p, j) => { p.hidden = j !== i; });
      const a = btns[i].querySelector<HTMLElement>('[data-agent]')!;
      a.classList.remove('is-pop');
      void a.offsetWidth;
      a.classList.add('is-pop');
    };
    btns.forEach((b, i) => b.addEventListener('click', () => { clearInterval(timer); pick(i); }));
    if (reduced) return;
    const io = new IntersectionObserver((entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      io.disconnect();
      let i = 0;
      timer = window.setInterval(() => { i += 1; pick(i % btns.length); if (i === btns.length) clearInterval(timer); }, 3200);
    }, { threshold: 0.4 });
    io.observe(root.querySelector('.crew-panels')!);
    root.addEventListener('pointerenter', () => clearInterval(timer));
  });

  // Get OnWise dialog: the agent reacts to the answer under the cursor.
  const dialog = document.getElementById('get-dialog');
  const face = dialog?.querySelector('[data-get-agent] [data-agent]');
  dialog?.querySelectorAll<HTMLElement>('.get-choice').forEach((c) => {
    const to = c.dataset.go === 'signin' ? 'happy' : 'curious';
    ['pointerenter', 'focus'].forEach((n) => c.addEventListener(n, () => setMood(face, to)));
    ['pointerleave', 'blur'].forEach((n) => c.addEventListener(n, () => setMood(face, 'listening')));
  });
}
