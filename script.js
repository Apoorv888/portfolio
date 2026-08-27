/* ==========================================================================
   PREMIUM LUXURY SAAS PORTFOLIO - INTERACTIVE ENGINE
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  initAuroraCanvas();
  initCursorGlow();
  initScrollProgress();
  initNavbarBehavior();
  initMarqueeLoop();
  initScrollReveals();
  initCounters();
  initSkillBars();
  initMobileMenu();
  initProjectModals();
});

/* ── 1. AURORA MESH CANVAS BACKGROUND ── */
function initAuroraCanvas() {
  const canvas = document.getElementById('aurora-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  let width, height;

  function resize() {
    width = canvas.width = window.innerWidth;
    height = canvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resize);
  resize();

  const blobs = [
    { x: width * 0.2, y: height * 0.3, r: 350, color: 'rgba(124, 58, 237, 0.25)', vx: 0.4, vy: 0.3 },
    { x: width * 0.8, y: height * 0.6, r: 400, color: 'rgba(34, 211, 238, 0.18)', vx: -0.3, vy: 0.5 },
    { x: width * 0.5, y: height * 0.8, r: 300, color: 'rgba(139, 92, 246, 0.15)', vx: 0.5, vy: -0.4 }
  ];

  function animate() {
    ctx.clearRect(0, 0, width, height);

    blobs.forEach(b => {
      b.x += b.vx;
      b.y += b.vy;

      if (b.x < -100 || b.x > width + 100) b.vx *= -1;
      if (b.y < -100 || b.y > height + 100) b.vy *= -1;

      const grad = ctx.createRadialGradient(b.x, b.y, 0, b.x, b.y, b.r);
      grad.addColorStop(0, b.color);
      grad.addColorStop(1, 'transparent');

      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
      ctx.fill();
    });

    requestAnimationFrame(animate);
  }
  animate();
}

/* ── 2. CURSOR FOLLOW GLOW ── */
function initCursorGlow() {
  const glow = document.querySelector('.cursor-glow');
  if (!glow) return;

  window.addEventListener('mousemove', (e) => {
    glow.style.opacity = '1';
    glow.style.left = `${e.clientX}px`;
    glow.style.top = `${e.clientY}px`;
  });

  document.addEventListener('mouseleave', () => {
    glow.style.opacity = '0';
  });
}

/* ── 3. SCROLL PROGRESS BAR ── */
function initScrollProgress() {
  const progressBar = document.getElementById('scroll-progress');
  if (!progressBar) return;

  window.addEventListener('scroll', () => {
    const totalHeight = document.documentElement.scrollHeight - window.innerHeight;
    const progress = (window.scrollY / totalHeight) * 100;
    progressBar.style.width = `${progress}%`;
  });
}

/* ── 4. NAVBAR BEHAVIOR & ACTIVE LINK ── */
function initNavbarBehavior() {
  const navWrapper = document.querySelector('.navbar-wrapper');
  const navLinks = document.querySelectorAll('.nav-link');
  const sections = document.querySelectorAll('section[id]');

  window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
      navWrapper?.classList.add('scrolled');
    } else {
      navWrapper?.classList.remove('scrolled');
    }

    let current = '';
    sections.forEach(sec => {
      const secTop = sec.offsetTop - 150;
      if (window.scrollY >= secTop) {
        current = sec.getAttribute('id');
      }
    });

    navLinks.forEach(link => {
      link.classList.remove('active');
      if (link.getAttribute('href') === `#${current}`) {
        link.classList.add('active');
      }
    });
  });
}

/* ── 5. MARQUEE DUPLICATION FOR INFINITE LOOP ── */
function initMarqueeLoop() {
  const tracks = document.querySelectorAll('.marquee-track');
  tracks.forEach(track => {
    const clone = track.innerHTML;
    track.innerHTML += clone;
  });
}

/* ── 6. INTERSECTION OBSERVER SCROLL REVEALS ── */
function initScrollReveals() {
  const revealElements = document.querySelectorAll('.reveal-on-scroll');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
      }
    });
  }, { threshold: 0.15 });

  revealElements.forEach(el => observer.observe(el));
}

/* ── 7. ANIMATED COUNT-UP STATS ── */
function initCounters() {
  const counters = document.querySelectorAll('.stat-number[data-count]');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting && !entry.target.classList.contains('counted')) {
        entry.target.classList.add('counted');
        const targetNum = parseFloat(entry.target.getAttribute('data-count'));
        const decimals = parseInt(entry.target.getAttribute('data-dec') || '0', 10);
        const suffix = entry.target.getAttribute('data-suffix') || '';

        let start = 0;
        const duration = 1800;
        const startTime = performance.now();

        function update(currentTime) {
          const elapsed = currentTime - startTime;
          const progress = Math.min(elapsed / duration, 1);
          // Ease out cubic
          const easeProgress = 1 - Math.pow(1 - progress, 3);
          const currentVal = start + (targetNum - start) * easeProgress;

          entry.target.textContent = currentVal.toFixed(decimals) + suffix;

          if (progress < 1) {
            requestAnimationFrame(update);
          } else {
            entry.target.textContent = targetNum.toFixed(decimals) + suffix;
          }
        }
        requestAnimationFrame(update);
      }
    });
  }, { threshold: 0.5 });

  counters.forEach(c => observer.observe(c));
}

/* ── 8. ANIMATED SKILL BARS ── */
function initSkillBars() {
  const skillFills = document.querySelectorAll('.skill-bar-fill');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const targetWidth = entry.target.getAttribute('data-w');
        entry.target.style.width = `${targetWidth}%`;
      }
    });
  }, { threshold: 0.3 });

  skillFills.forEach(bar => observer.observe(bar));
}

/* ── 9. MOBILE MENU TRIGGER ── */
function initMobileMenu() {
  const burger = document.getElementById('burger');
  const mobileMenu = document.getElementById('mobile-menu');

  if (!burger || !mobileMenu) return;

  burger.addEventListener('click', () => {
    mobileMenu.classList.toggle('open');
    burger.classList.toggle('active');
  });

  mobileMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      mobileMenu.classList.remove('open');
      burger.classList.remove('active');
    });
  });
}

/* ── 10. PROJECT ARCHITECTURE MODALS ── */
function initProjectModals() {
  const triggers = document.querySelectorAll('[data-modal]');
  const modals = document.querySelectorAll('.project-modal');

  function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (!modal) return;
    modal.classList.add('is-open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('modal-open');
  }

  function closeModal(modal) {
    if (!modal) return;
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('modal-open');
  }

  triggers.forEach(trigger => {
    trigger.addEventListener('click', (e) => {
      e.stopPropagation();
      const modalId = trigger.getAttribute('data-modal');
      openModal(modalId);
    });
  });

  modals.forEach(modal => {
    // Backdrop click
    const backdrop = modal.querySelector('.project-modal-backdrop');
    if (backdrop) {
      backdrop.addEventListener('click', () => closeModal(modal));
    }

    // Close button
    const closeBtn = modal.querySelector('.modal-close-btn');
    if (closeBtn) {
      closeBtn.addEventListener('click', () => closeModal(modal));
    }
  });

  // Close on Escape key
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      modals.forEach(modal => {
        if (modal.classList.contains('is-open')) {
          closeModal(modal);
        }
      });
    }
  });
}
