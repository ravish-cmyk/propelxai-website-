/* Propelxai homepage interactions */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = (t) => 1 - Math.pow(1 - t, 3);

  /* ---------- reveal on scroll ---------- */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  /* ---------- word-by-word colour reveal ---------- */
  const wordEls = [...document.querySelectorAll('.word-reveal')].map((el) => {
    const words = el.textContent.trim().split(/\s+/);
    el.setAttribute('aria-label', el.textContent.trim());
    el.innerHTML = words.map((w) => `<span class="w" aria-hidden="true">${w}</span>`).join(' ');
    return { el, spans: [...el.querySelectorAll('.w')] };
  });

  /* ---------- count-up ---------- */
  const counters = document.querySelectorAll('[data-count]');
  const cio = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target; const end = +el.dataset.count; const start = performance.now();
      const tick = (now) => {
        const t = clamp((now - start) / 1400);
        el.textContent = Math.round(end * ease(t));
        if (t < 1) requestAnimationFrame(tick);
      };
      if (!reduce) requestAnimationFrame(tick);
      cio.unobserve(el);
    });
  }, { threshold: 0.6 });
  counters.forEach((c) => cio.observe(c));

  /* ---------- nav hide on scroll down ---------- */
  const nav = document.getElementById('nav');
  let lastY = window.scrollY;

  /* ---------- parallax + sticky steps + word reveal (one rAF loop) ---------- */
  const parallaxEls = [...document.querySelectorAll('[data-parallax]')];
  // big section words that slide sideways as their section scrolls past
  const driftEls = [...document.querySelectorAll('[data-parallax-x]')].map((el) => ({
    el, speed: parseFloat(el.dataset.parallaxX) || 0.15, base: getComputedStyle(el).position === 'absolute' ? 'translateX(-50%) ' : '',
  }));
  const process = document.getElementById('process');
  const steps = [...document.querySelectorAll('.step')];
  const offsets = [0, 190, 380];
  const mqDesktop = window.matchMedia('(min-width: 1025px)');
  const footerEl = document.querySelector('.footer');
  const footMark = document.querySelector('.footer__watermark');
  const footHills = document.querySelector('.footer__hills');
  let footShift = 0;

  let ticking = false;
  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(update);
  };

  function update() {
    ticking = false;
    const y = window.scrollY;
    const vh = window.innerHeight;

    // nav
    if (Math.abs(y - lastY) > 6) {
      const menuOpen = burger.getAttribute('aria-expanded') === 'true';
      nav.classList.toggle('is-hidden', y > lastY && y > 300 && !menuOpen);
      lastY = y;
    }

    if (reduce) { wordEls.forEach(({ spans }) => spans.forEach((s) => s.classList.add('on'))); return; }

    // parallax
    parallaxEls.forEach((el) => {
      const speed = parseFloat(el.dataset.parallax);
      if (y < vh * 1.5) {
        const base = el.classList.contains('hero__watermark') && getComputedStyle(el).position === 'absolute' ? 'translateX(-50%) ' : '';
        el.style.transform = `${base}translate3d(0, ${y * speed}px, 0)`;
      }
    });

    // horizontal drift: +speed*vw when the section enters, -speed*vw when it leaves
    const vw = window.innerWidth;
    driftEls.forEach(({ el, speed, base }) => {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      const p = clamp((vh - r.top) / (vh + r.height));
      el.style.transform = `${base}translate3d(${((0.5 - p) * 2 * speed * vw).toFixed(1)}px, 0, 0)`;
    });

    // word reveal: progress as element moves from 85% to 35% of viewport
    wordEls.forEach(({ el, spans }) => {
      const r = el.getBoundingClientRect();
      const p = clamp((vh * 0.88 - r.top) / (vh * 0.55));
      const n = Math.round(p * spans.length);
      spans.forEach((s, i) => s.classList.toggle('on', i < n));
    });

    // footer watermark: starts fully hidden behind the grass, rises out over the last stretch of scroll
    if (footerEl && footMark && footHills) {
      const wr = footMark.getBoundingClientRect();
      const hr = footHills.getBoundingClientRect();
      const restTop = wr.top - footShift;                       // position without our transform
      const grassLine = hr.top + hr.height * 0.8;               // below the lowest valley of the hills image
      const travel = Math.max(0, grassLine - restTop);
      const remaining = document.documentElement.scrollHeight - vh - y;
      // 0 while the grass edge is still below the screen, 1 at the end of the page
      const range = vh - (grassLine - remaining);
      const lin = range > 0 ? clamp((vh - grassLine) / range) : 1;
      const p = lin * lin * (3 - 2 * lin);
      footShift = travel * (1 - p);
      footMark.style.transform = `translate3d(0, ${footShift.toFixed(1)}px, 0)`;
    }

    // sticky process steps
    if (process && mqDesktop.matches) {
      const r = process.getBoundingClientRect();
      const total = process.offsetHeight - vh;
      const p = clamp(-r.top / total);
      steps.forEach((s, i) => {
        const tMove = i === 0 ? 1 : ease(clamp((p - (i - 1) * 0.28 - 0.08) / 0.3));
        const tBody = ease(clamp((p - i * 0.24 - 0.02) / 0.26));
        s.style.setProperty('--off', offsets[i] + 'px');
        s.style.setProperty('--t', tMove.toFixed(4));
        s.style.setProperty('--b', tBody.toFixed(4));
      });
    } else {
      steps.forEach((s) => { s.style.setProperty('--t', 1); s.style.setProperty('--b', 1); });
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);

  /* ---------- mobile menu ---------- */
  const burger = document.getElementById('burger');
  const menu = document.getElementById('mobileMenu');
  burger.addEventListener('click', () => {
    const open = burger.getAttribute('aria-expanded') === 'true';
    burger.setAttribute('aria-expanded', String(!open));
    burger.setAttribute('aria-label', open ? 'Open menu' : 'Close menu');
    menu.hidden = open;
  });
  menu.addEventListener('click', (e) => { if (e.target.tagName === 'A') burger.click(); });

  update();

  /* ---------- services accordion ---------- */
  document.querySelectorAll('.svc__head').forEach((head) => {
    head.addEventListener('click', () => {
      const item = head.closest('.svc');
      const open = !item.classList.contains('is-open');
      item.classList.toggle('is-open', open);
      head.setAttribute('aria-expanded', String(open));
    });
  });

  /* ---------- FAQ: one open at a time, smooth height ---------- */
  const qas = [...document.querySelectorAll('.qa')];
  qas.forEach((d) => {
    const summary = d.querySelector('summary');
    const body = d.querySelector('.qa__a');
    summary.addEventListener('click', (e) => {
      e.preventDefault();
      if (d.open) return close(d);
      qas.filter((o) => o !== d && o.open).forEach(close);
      d.open = true;
      if (reduce) return;
      const h = body.scrollHeight;
      body.animate([{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }], { duration: 500, easing: 'cubic-bezier(.22,1,.36,1)' });
    });
  });
  function close(d) {
    const body = d.querySelector('.qa__a');
    if (reduce) { d.open = false; return; }
    const a = body.animate([{ height: body.offsetHeight + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 380, easing: 'cubic-bezier(.22,1,.36,1)' });
    a.onfinish = () => { d.open = false; };
  }

  /* ---------- frameworks carousel ---------- */
  const car = document.getElementById('carousel');
  if (car) {
    const track = car.querySelector('.carousel__track');
    const slides = [...track.children];
    let idx = 0; let timer;
    const go = (i) => {
      idx = (i + slides.length) % slides.length;
      track.style.transform = `translateX(-${idx * 100}%)`;
      slides.forEach((s, k) => { s.classList.toggle('is-active', k === idx); s.setAttribute('aria-hidden', String(k !== idx)); });
    };
    const auto = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => go(idx + 1), 6000); };
    car.querySelector('.carousel__btn--prev').addEventListener('click', () => { go(idx - 1); auto(); });
    car.querySelector('.carousel__btn--next').addEventListener('click', () => { go(idx + 1); auto(); });
    let sx = null;
    track.addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; }, { passive: true });
    track.addEventListener('touchend', (e) => {
      if (sx === null) return;
      const dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 40) { go(idx + (dx < 0 ? 1 : -1)); auto(); }
      sx = null;
    });
    go(0); auto();
  }

  /* ---------- quote stack ---------- */
  const stack = document.getElementById('quoteStack');
  if (stack) {
    const qs = [...stack.children];
    let order = qs.map((_, i) => i);
    const paint = () => order.forEach((qi, pos) => { qs[qi].dataset.pos = pos; qs[qi].setAttribute('aria-hidden', String(pos !== 0)); });
    paint();
    const next = () => {
      const top = qs[order[0]];
      top.dataset.pos = 'out';
      setTimeout(() => { order.push(order.shift()); paint(); }, 450);
    };
    if (!reduce) setInterval(next, 5000);
    stack.addEventListener('click', next);
  }

  /* ---------- laurel badges ---------- */
  const leaves = (side) => {
    // a branch curving up one side of the badge, leaves pointing outward/up
    let out = '';
    const n = 7, r = 38;
    for (let i = 0; i < n; i++) {
      const deg = 245 - i * 20;                       // 245° (bottom) -> 125° (top) on the left side
      const a = deg * Math.PI / 180;
      const x = 50 + side * -Math.cos(a) * r * -1;
      const y = 52 - Math.sin(a) * r;
      const tilt = side === 1 ? (deg - 180 + 20) : -(deg - 180 + 20);
      const s = 1 - i * 0.045;
      out += `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${(3.6*s).toFixed(2)}" ry="${(8.2*s).toFixed(2)}" transform="rotate(${tilt.toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)})"/>`;
    }
    out += `<path d="M${50 + side * -Math.cos(245*Math.PI/180) * r * -1} ${52 - Math.sin(245*Math.PI/180)*r} Q ${50 - side*44} 52 ${50 + side * -Math.cos(125*Math.PI/180) * r * -1} ${52 - Math.sin(125*Math.PI/180)*r}" fill="none" stroke="currentColor" stroke-width="1.2"/>`;
    return out;
  };
  document.querySelectorAll('.laurel').forEach((el) => {
    const [a, b] = (el.dataset.text || '').split('|');
    el.innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true"><g fill="currentColor" opacity=".9">${leaves(1)}${leaves(-1)}</g>
      <text x="50" y="50" text-anchor="middle" font-family="Inter Tight, Inter, sans-serif" font-weight="800" font-size="${a.length > 5 ? 12 : 16}" fill="currentColor">${a}</text>
      <text x="50" y="62" text-anchor="middle" font-family="Inter, sans-serif" font-weight="700" font-size="${b.length > 8 ? 6.4 : 8}" letter-spacing=".3" fill="currentColor">${b}</text>
      <path d="M41 70h18" stroke="currentColor" stroke-width="1.2"/><path d="m50 18 1.6 3.3 3.6.5-2.6 2.5.6 3.6-3.2-1.7-3.2 1.7.6-3.6-2.6-2.5 3.6-.5Z" fill="currentColor"/></svg>`;
  });

  /* ---------- plans toggle ---------- */
  const sw = document.getElementById('planSwitch');
  if (sw) {
    const labels = document.querySelectorAll('.plans__toggle [data-mode]');
    const swappables = document.querySelectorAll('[data-single][data-multi]');
    sw.addEventListener('click', () => {
      const multi = sw.getAttribute('aria-pressed') !== 'true';
      sw.setAttribute('aria-pressed', String(multi));
      labels.forEach((l) => l.classList.toggle('is-active', (l.dataset.mode === 'multi') === multi));
      swappables.forEach((el) => {
        el.classList.add('is-swapping');
        setTimeout(() => { el.innerHTML = multi ? el.dataset.multi : el.dataset.single; el.classList.remove('is-swapping'); }, 250);
      });
    });
  }

  /* ---------- hide floating WhatsApp over the footer bar ---------- */
  const wa = document.querySelector('.wa-float');
  const bar = document.querySelector('.footer__bar');
  if (wa) {
    const atTop = () => wa.classList.toggle('is-top', window.scrollY < 240);
    atTop(); window.addEventListener('scroll', atTop, { passive: true });
  }
  if (wa && bar) new IntersectionObserver(([e]) => wa.classList.toggle('is-away', e.isIntersecting)).observe(bar);

  /* ---------- footer audit form -> WhatsApp ---------- */
  const form = document.getElementById('audit');
  if (form) {
    // "Free SEO audit" buttons scroll here; put the cursor in the field once we arrive
    document.querySelectorAll('a[href="#audit"]').forEach((a) => a.addEventListener('click', () => {
      setTimeout(() => form.site.focus({ preventScroll: true }), reduce ? 0 : 900);
    }));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const v = form.site.value.trim();
      if (!v) return;
      const msg = `Hi Ravish, I'd like a free SEO audit for: ${v}`;
      window.open(`https://wa.me/919860353534?text=${encodeURIComponent(msg)}`, '_blank', 'noopener');
    });
  }
})();
