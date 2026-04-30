
/* ── GSAP SETUP ── */
gsap.registerPlugin(ScrollTrigger);

/* ── SCROLL PROGRESS ── */
const progressBar = document.getElementById('progress');
window.addEventListener('scroll', () => {
  const scrolled = (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100;
  progressBar.style.width = scrolled + '%';
}, { passive: true });

/* ── NAVBAR ── */
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 60);
}, { passive: true });

/* ── ACTIVE NAV LINK ── */
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-links a');
const sObs = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting)
      navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + e.target.id));
  });
}, { rootMargin: '-40% 0px -55% 0px' });
sections.forEach(s => sObs.observe(s));

/* ── MOBILE MENU ── */
const burger     = document.getElementById('burger');
const mobileMenu = document.getElementById('mobile-menu');
const bars       = burger ? burger.querySelectorAll('span') : [];
burger && burger.addEventListener('click', () => {
  const open = mobileMenu.classList.toggle('open');
  if (bars[0]) bars[0].style.transform = open ? 'translateY(7px) rotate(45deg)' : '';
  if (bars[1]) bars[1].style.opacity   = open ? '0' : '1';
  if (bars[2]) bars[2].style.transform = open ? 'translateY(-7px) rotate(-45deg)' : '';
  document.body.style.overflow = open ? 'hidden' : '';
  mobileMenu.setAttribute('aria-hidden', String(!open));
});
mobileMenu && mobileMenu.querySelectorAll('a').forEach(l => {
  l.addEventListener('click', () => {
    mobileMenu.classList.remove('open');
    if (bars[0]) bars[0].style.transform = '';
    if (bars[1]) bars[1].style.opacity   = '1';
    if (bars[2]) bars[2].style.transform = '';
    document.body.style.overflow = '';
    mobileMenu.setAttribute('aria-hidden', 'true');
  });
});

/* ── HERO ENTRANCE (GSAP timeline) ── */
const heroTl = gsap.timeline({ delay: 0.25 });
heroTl
  .to('.hero-badge',    { opacity:1, y:0, duration:0.7, ease:'power3.out' })
  .to('.hero-name',     { opacity:1, y:0, duration:0.9, ease:'power3.out' }, '-=0.35')
  .to('.hero-role-row', { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.45')
  .to('.hero-desc',     { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.35')
  .to('.hero-ctas',     { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.3')
  .to('.hero-stats',    { opacity:1, y:0, duration:0.6, ease:'power3.out' }, '-=0.25');

/* ── SCROLL REVEALS ── */
gsap.utils.toArray('.reveal').forEach(el => {
  const delay = parseFloat(el.style.transitionDelay || '0') * 1000;
  gsap.fromTo(el,
    { opacity: 0, y: 28 },
    {
      opacity: 1, y: 0, duration: 0.75, ease: 'power3.out',
      delay: delay / 1000,
      scrollTrigger: { trigger: el, start: 'top 88%', toggleActions: 'play none none none' }
    }
  );
});

/* ── SKILL BARS ── */
document.querySelectorAll('.sb-fill').forEach(bar => {
  ScrollTrigger.create({
    trigger: bar, start: 'top 90%',
    onEnter: () => { bar.style.width = bar.dataset.w + '%'; }
  });
});

/* ── COUNTER ANIMATION ── */
document.querySelectorAll('.hero-stat-num[data-count]').forEach(el => {
  ScrollTrigger.create({
    trigger: el, start: 'top 90%',
    onEnter: () => {
      const target   = parseFloat(el.dataset.count);
      const decimals = parseInt(el.dataset.dec || '0');
      const suffix   = el.dataset.suffix || '';
      const dur      = 1800;
      const t0       = performance.now();
      const tick = now => {
        const t   = Math.min((now - t0) / dur, 1);
        const ease = 1 - Math.pow(1 - t, 3);
        el.textContent = (target * ease).toFixed(decimals) + suffix;
        if (t < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }
  });
});

/* ── TIMELINE LINE DRAW ── */
const tlLine = document.getElementById('tlLine');
if (tlLine) {
  const container = tlLine.parentElement;
  ScrollTrigger.create({
    trigger: container,
    start: 'top 80%',
    end: 'bottom 30%',
    onEnter: () => {
      const h = container.scrollHeight - 24;
      tlLine.style.height = h + 'px';
    }
  });
}

/* ── MARQUEE CLONE (seamless loop) ── */
['marq1','marq2'].forEach(id => {
  const track = document.getElementById(id);
  if (!track) return;
  const clone = track.cloneNode(true);
  clone.setAttribute('aria-hidden', 'true');
  track.parentElement.appendChild(clone);
});

/* ── PROJECT CARD GLOW (mouse follow) ── */
document.querySelectorAll('.proj-card').forEach(card => {
  card.addEventListener('mousemove', e => {
    const r = card.getBoundingClientRect();
    card.style.setProperty('--mx', ((e.clientX - r.left) / r.width  * 100) + '%');
    card.style.setProperty('--my', ((e.clientY - r.top ) / r.height * 100) + '%');
  });
});

/* ── MAGNETIC BUTTONS ── */
document.querySelectorAll('.magnetic').forEach(el => {
  el.addEventListener('mousemove', e => {
    const r = el.getBoundingClientRect();
    const x = (e.clientX - r.left - r.width  / 2) * 0.28;
    const y = (e.clientY - r.top  - r.height / 2) * 0.28;
    gsap.to(el, { x, y, duration: 0.35, ease: 'power2.out' });
  });
  el.addEventListener('mouseleave', () => {
    gsap.to(el, { x: 0, y: 0, duration: 0.6, ease: 'elastic.out(1.1,0.5)' });
  });
});
