/**
 * NOVA landing page interactions
 * - Mobile navigation toggle
 * - Header scroll state
 * - FAQ accordion
 * - Reveal-on-scroll animations
 * - Animated stat counters
 * - Back-to-top button
 * - Footer year
 */
(() => {
  'use strict';

  const header = document.getElementById('site-header');
  const menuToggle = document.getElementById('menu-toggle');
  const navMenu = document.getElementById('nav-menu');
  const backToTop = document.getElementById('back-to-top');
  const yearEl = document.getElementById('footer-year');
  const copyNoteBtn = document.getElementById('copy-note-btn');

  /* -----------------------------
     Footer year
  ----------------------------- */
  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  /* -----------------------------
     Header scroll state
  ----------------------------- */
  const onScroll = () => {
    if (!header) return;
    const scrolled = window.scrollY > 10;
    header.classList.toggle('scrolled', scrolled);

    if (backToTop) {
      backToTop.classList.toggle('visible', window.scrollY > 600);
    }
  };

  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* -----------------------------
     Mobile menu
  ----------------------------- */
  const openMenu = () => {
    if (!menuToggle || !navMenu) return;
    menuToggle.classList.add('active');
    navMenu.classList.add('open');
    menuToggle.setAttribute('aria-expanded', 'true');
    menuToggle.setAttribute('aria-label', 'Close menu');
    document.body.classList.add('nav-open');
  };

  const closeMenu = () => {
    if (!menuToggle || !navMenu) return;
    menuToggle.classList.remove('active');
    navMenu.classList.remove('open');
    menuToggle.setAttribute('aria-expanded', 'false');
    menuToggle.setAttribute('aria-label', 'Open menu');
    document.body.classList.remove('nav-open');
  };

  if (menuToggle && navMenu) {
    menuToggle.addEventListener('click', () => {
      const isOpen = navMenu.classList.contains('open');
      if (isOpen) closeMenu();
      else openMenu();
    });

    // Close menu when a nav link is clicked
    navMenu.querySelectorAll('a[href^="#"]').forEach((link) => {
      link.addEventListener('click', () => {
        closeMenu();
      });
    });

    // Close on Escape
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && navMenu.classList.contains('open')) {
        closeMenu();
        menuToggle.focus();
      }
    });

    // Close when clicking outside the header
    document.addEventListener('click', (e) => {
      if (!navMenu.classList.contains('open')) return;
      const target = e.target;
      if (header && !header.contains(target)) {
        closeMenu();
      }
    });

    // Reset menu state on desktop resize
    let resizeTimer;
    window.addEventListener('resize', () => {
      window.clearTimeout(resizeTimer);
      resizeTimer = window.setTimeout(() => {
        if (window.innerWidth > 980) {
          closeMenu();
        }
      }, 100);
    });
  }

  /* -----------------------------
     Smooth anchor offset fix for fixed header
     (Native scroll-behavior handles the motion; this ensures focus.)
  ----------------------------- */
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (e) => {
      const href = anchor.getAttribute('href');
      if (!href || href === '#') return;
      const target = document.querySelector(href);
      if (!target) return;

      // Let native scroll happen, but move focus for accessibility
      window.setTimeout(() => {
        if (typeof target.focus === 'function') {
          target.setAttribute('tabindex', '-1');
          target.focus({ preventScroll: true });
        }
      }, 350);
    });
  });

  /* -----------------------------
     FAQ accordion
  ----------------------------- */
  const faqItems = Array.from(document.querySelectorAll('.faq-item'));

  const closeFaqItem = (item) => {
    const button = item.querySelector('.faq-question');
    const answer = item.querySelector('.faq-answer');
    if (!button || !answer) return;
    button.setAttribute('aria-expanded', 'false');
    answer.style.maxHeight = '0px';
    item.classList.remove('open');
  };

  const openFaqItem = (item) => {
    const button = item.querySelector('.faq-question');
    const answer = item.querySelector('.faq-answer');
    if (!button || !answer) return;
    button.setAttribute('aria-expanded', 'true');
    answer.style.maxHeight = answer.scrollHeight + 'px';
    item.classList.add('open');
  };

  faqItems.forEach((item) => {
    const button = item.querySelector('.faq-question');
    const answer = item.querySelector('.faq-answer');
    if (!button || !answer) return;

    // Ensure collapsed initial state
    answer.style.maxHeight = '0px';

    button.addEventListener('click', () => {
      const isOpen = button.getAttribute('aria-expanded') === 'true';

      // Close others (accordion behavior)
      faqItems.forEach((other) => {
        if (other !== item) closeFaqItem(other);
      });

      if (isOpen) {
        closeFaqItem(item);
      } else {
        openFaqItem(item);
      }
    });
  });

  // Recalculate open FAQ height on resize
  window.addEventListener('resize', () => {
    faqItems.forEach((item) => {
      const button = item.querySelector('.faq-question');
      const answer = item.querySelector('.faq-answer');
      if (!button || !answer) return;
      if (button.getAttribute('aria-expanded') === 'true') {
        answer.style.maxHeight = answer.scrollHeight + 'px';
      }
    });
  });

  /* -----------------------------
     Reveal on scroll
  ----------------------------- */
  const revealElements = Array.from(document.querySelectorAll('.reveal'));

  const showReveal = (el) => el.classList.add('visible');

  if ('IntersectionObserver' in window) {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            showReveal(entry.target);
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
    );

    revealElements.forEach((el) => revealObserver.observe(el));
  } else {
    // Fallback: show everything
    revealElements.forEach(showReveal);
  }

  /* -----------------------------
     Animated counters
  ----------------------------- */
  const counters = Array.from(document.querySelectorAll('.counter'));
  const statCards = Array.from(document.querySelectorAll('.stat-card'));

  const formatValue = (value, decimals) => {
    if (decimals > 0) return value.toFixed(decimals);
    return String(Math.round(value));
  };

  const animateCounter = (counter) => {
    if (counter.dataset.animated === 'true') return;
    counter.dataset.animated = 'true';

    const target = parseFloat(counter.dataset.target || '0');
    const decimals = parseInt(counter.dataset.decimals || '0', 10);
    const suffix = counter.dataset.suffix || '';
    const start = parseFloat(counter.dataset.start || '0');
    const duration = 1400;
    const startTime = performance.now();

    const tick = (now) => {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      // Ease out cubic
      const eased = 1 - Math.pow(1 - progress, 3);
      const current = start + (target - start) * eased;

      counter.textContent = formatValue(current, decimals) + suffix;

      if (progress < 1) {
        requestAnimationFrame(tick);
      } else {
        counter.textContent = formatValue(target, decimals) + suffix;
      }
    };

    requestAnimationFrame(tick);
  };

  const revealStatCard = (card) => {
    card.classList.add('visible');
    const counter = card.querySelector('.counter');
    if (counter) animateCounter(counter);
  };

  if ('IntersectionObserver' in window) {
    const statsObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            revealStatCard(entry.target);
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.35 }
    );

    statCards.forEach((card) => statsObserver.observe(card));
  } else {
    statCards.forEach(revealStatCard);
  }

  /* -----------------------------
     Back to top
  ----------------------------- */
  if (backToTop) {
    backToTop.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* -----------------------------
     CTA button: friendly action
  ----------------------------- */
  if (copyNoteBtn) {
    copyNoteBtn.addEventListener('click', () => {
      const original = copyNoteBtn.textContent;
      copyNoteBtn.textContent = 'Opening GitHub...';
      copyNoteBtn.style.minWidth = copyNoteBtn.offsetWidth + 'px';

      window.setTimeout(() => {
        copyNoteBtn.textContent = original;
        copyNoteBtn.style.minWidth = '';
      }, 1200);
    });
  }
})();
