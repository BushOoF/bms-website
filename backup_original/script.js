/* ============================================
   BMS Smart Home — Landing Page Scripts
   ============================================ */

(function () {
  'use strict';

  /* ---------- Header: shadow on scroll ---------- */
  const header = document.getElementById('header');
  const onScroll = () => {
    if (window.scrollY > 50) {
      header.classList.add('is-scrolled');
    } else {
      header.classList.remove('is-scrolled');
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- Smooth-scroll fallback for anchor links ---------- */
  const supportsSmoothScroll = 'scrollBehavior' in document.documentElement.style;

  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.addEventListener('click', (e) => {
      const href = link.getAttribute('href');
      if (!href || href === '#') return;

      const target = document.querySelector(href);
      if (!target) return;

      e.preventDefault();
      closeMobileMenu();

      const offset = header.offsetHeight;
      const top = target.getBoundingClientRect().top + window.pageYOffset - offset + 1;

      if (supportsSmoothScroll) {
        window.scrollTo({ top, behavior: 'smooth' });
      } else {
        smoothScrollTo(top, 600);
      }
    });
  });

  function smoothScrollTo(targetY, duration) {
    const startY = window.pageYOffset;
    const diff = targetY - startY;
    let start;
    function step(timestamp) {
      if (!start) start = timestamp;
      const elapsed = timestamp - start;
      const t = Math.min(elapsed / duration, 1);
      const eased = t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
      window.scrollTo(0, startY + diff * eased);
      if (elapsed < duration) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  /* ---------- Mobile hamburger menu ---------- */
  const hamburger = document.getElementById('hamburger');
  const mobileMenu = document.getElementById('mobileMenu');

  function openMobileMenu() {
    hamburger.classList.add('is-active');
    mobileMenu.classList.add('is-open');
    mobileMenu.setAttribute('aria-hidden', 'false');
    hamburger.setAttribute('aria-expanded', 'true');
    document.body.classList.add('is-locked');
  }

  function closeMobileMenu() {
    hamburger.classList.remove('is-active');
    mobileMenu.classList.remove('is-open');
    mobileMenu.setAttribute('aria-hidden', 'true');
    hamburger.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('is-locked');
  }

  hamburger.addEventListener('click', () => {
    if (mobileMenu.classList.contains('is-open')) {
      closeMobileMenu();
    } else {
      openMobileMenu();
    }
  });

  /* ---------- FAQ accordion (single-open) ---------- */
  const faqList = document.getElementById('faqList');
  if (faqList) {
    faqList.addEventListener('click', (e) => {
      const btn = e.target.closest('.faq__q');
      if (!btn) return;

      const item = btn.closest('.faq__item');
      const isOpen = item.classList.contains('is-open');

      faqList.querySelectorAll('.faq__item.is-open').forEach((openItem) => {
        openItem.classList.remove('is-open');
        openItem.querySelector('.faq__q').setAttribute('aria-expanded', 'false');
      });

      if (!isOpen) {
        item.classList.add('is-open');
        btn.setAttribute('aria-expanded', 'true');
      }
    });
  }

  /* ---------- Modal popup with focus trap ---------- */
  const modal = document.getElementById('modal');
  const openModalBtn = document.getElementById('openModalBtn');
  const form = document.getElementById('leadForm');
  const formSuccess = document.getElementById('formSuccess');
  const phoneInput = document.getElementById('phoneInput');

  let lastFocused = null;
  let closeTimer = null;

  function getFocusable(container) {
    return Array.from(
      container.querySelectorAll(
        'a[href], button:not([disabled]), input:not([disabled]), select, textarea, [tabindex]:not([tabindex="-1"])'
      )
    );
  }

  function openModal() {
    lastFocused = document.activeElement;
    modal.classList.add('is-open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('is-locked');

    const focusables = getFocusable(modal);
    if (focusables.length) {
      setTimeout(() => focusables[0].focus(), 50);
    }

    document.addEventListener('keydown', onModalKey);
  }

  function closeModal() {
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('is-locked');
    document.removeEventListener('keydown', onModalKey);

    if (closeTimer) {
      clearTimeout(closeTimer);
      closeTimer = null;
    }

    if (form) form.reset();
    if (formSuccess) formSuccess.hidden = true;

    if (lastFocused && typeof lastFocused.focus === 'function') {
      lastFocused.focus();
    }
  }

  function onModalKey(e) {
    if (e.key === 'Escape') {
      e.preventDefault();
      closeModal();
      return;
    }
    if (e.key === 'Tab') {
      const focusables = getFocusable(modal);
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    }
  }

  if (openModalBtn) {
    openModalBtn.addEventListener('click', openModal);
  }

  modal.addEventListener('click', (e) => {
    if (e.target.matches('[data-close]')) {
      closeModal();
    }
  });

  /* ---------- Phone input mask: +998 ## ### ## ## ---------- */
  if (phoneInput) {
    phoneInput.addEventListener('input', () => {
      const digits = phoneInput.value.replace(/\D/g, '').replace(/^998/, '');
      const trimmed = digits.slice(0, 9);
      let out = '+998';
      if (trimmed.length > 0) out += ' ' + trimmed.slice(0, 2);
      if (trimmed.length > 2) out += ' ' + trimmed.slice(2, 5);
      if (trimmed.length > 5) out += ' ' + trimmed.slice(5, 7);
      if (trimmed.length > 7) out += ' ' + trimmed.slice(7, 9);
      phoneInput.value = out;
    });

    phoneInput.addEventListener('focus', () => {
      if (!phoneInput.value) phoneInput.value = '+998 ';
    });

    phoneInput.addEventListener('blur', () => {
      if (phoneInput.value.trim() === '+998') phoneInput.value = '';
    });
  }

  /* ---------- Form submit ---------- */
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();

      const name = form.name.value.trim();
      const phone = form.phone.value.trim();
      const phoneDigits = phone.replace(/\D/g, '');

      if (name.length < 2) {
        form.name.focus();
        return;
      }
      if (phoneDigits.length < 12) {
        form.phone.focus();
        return;
      }

      // TODO: send to backend
      // Example: fetch('/api/lead', { method: 'POST', body: JSON.stringify({ name, phone }) })

      formSuccess.hidden = false;

      closeTimer = setTimeout(() => {
        closeModal();
      }, 2000);
    });
  }

  /* ---------- Reveal on scroll (IntersectionObserver) ---------- */
  const revealEls = document.querySelectorAll('.reveal');

  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
    );

    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  }
})();
