/* ============================================
   BMS Smart Home — Landing Page Scripts
   Intro preview video + lead capture
   ============================================ */

(function () {
  'use strict';

  /* ---------- i18n for dynamic (JS) strings — keyed by <html lang> ---------- */
  const LANG = (document.documentElement.lang || 'ru').slice(0, 2).toLowerCase();
  const STRINGS = {
    ru: {
      needName: 'Пожалуйста, укажите ваше имя.',
      needPhone: 'Введите номер телефона полностью.',
      sending: 'Отправляем…',
      thanks: 'Спасибо! Мы свяжемся с вами в ближайшее время.',
      failed: 'Не удалось отправить заявку. Позвоните нам: +998 50 577 77 57 — или попробуйте ещё раз.'
    },
    uz: {
      needName: 'Iltimos, ismingizni kiriting.',
      needPhone: 'Telefon raqamini to‘liq kiriting.',
      sending: 'Yuborilmoqda…',
      thanks: 'Rahmat! Tez orada siz bilan bog‘lanamiz.',
      failed: 'Ariza yuborilmadi. Bizga qo‘ng‘iroq qiling: +998 50 577 77 57 — yoki qayta urinib ko‘ring.'
    },
    en: {
      needName: 'Please enter your name.',
      needPhone: 'Please enter your full phone number.',
      sending: 'Sending…',
      thanks: 'Thank you! We will contact you shortly.',
      failed: 'Could not send your request. Call us: +998 50 577 77 57 — or try again.'
    }
  };
  const T = STRINGS[LANG] || STRINGS.ru;

  /* =========================================================
     HEADER: shadow on scroll
     ========================================================= */
  const header = document.getElementById('header');
  const onScroll = () => {
    if (window.scrollY > 50) header.classList.add('is-scrolled');
    else header.classList.remove('is-scrolled');
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* =========================================================
     SMOOTH-SCROLL for in-page anchors + [data-scroll]
     ========================================================= */
  const supportsSmoothScroll = 'scrollBehavior' in document.documentElement.style;

  function scrollToTarget(target) {
    if (!target) return;
    const offset = document.body.classList.contains('at-intro') ? 0 : header.offsetHeight;
    const top = target.getBoundingClientRect().top + window.pageYOffset - offset + 1;
    if (supportsSmoothScroll) window.scrollTo({ top, behavior: 'smooth' });
    else smoothScrollTo(top, 600);
  }

  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.addEventListener('click', (e) => {
      const href = link.getAttribute('href');
      if (!href || href === '#') return;
      const target = document.querySelector(href);
      if (!target) return;
      e.preventDefault();
      closeMobileMenu();
      if (link.hasAttribute('data-open-modal')) { openModal(); return; }
      scrollToTarget(target);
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

  /* =========================================================
     INTRO: preview video → enter site
     ========================================================= */
  const intro = document.getElementById('intro');
  const introVideo = document.getElementById('introVideo');
  const enterBtn = document.getElementById('enterBtn');
  const scrollCue = document.getElementById('scrollCue');
  const heroSection = document.getElementById('hero');

  function enterSite() {
    if (heroSection) scrollToTarget(heroSection);
  }
  if (enterBtn) enterBtn.addEventListener('click', enterSite);
  if (scrollCue) scrollCue.addEventListener('click', enterSite);

  // Fall back to the animated poster if the video can't play.
  if (introVideo) {
    introVideo.addEventListener('error', () => intro.classList.add('is-fallback'), true);
    const src = introVideo.querySelector('source');
    if (src) src.addEventListener('error', () => intro.classList.add('is-fallback'));
    // Some browsers block autoplay; nudge it.
    const tryPlay = introVideo.play();
    if (tryPlay && typeof tryPlay.catch === 'function') tryPlay.catch(() => {});
  }

  // Toggle the cinematic state (hide the header while the intro fills the screen).
  if (intro && 'IntersectionObserver' in window) {
    const introIO = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.intersectionRatio >= 0.55) {
            document.body.classList.add('at-intro');
          } else {
            document.body.classList.remove('at-intro');
          }
        });
      },
      { threshold: [0, 0.55, 1] }
    );
    introIO.observe(intro);
  } else {
    document.body.classList.remove('at-intro');
  }

  /* =========================================================
     MOBILE hamburger menu
     ========================================================= */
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
  if (hamburger) {
    hamburger.addEventListener('click', () => {
      if (mobileMenu.classList.contains('is-open')) closeMobileMenu();
      else openMobileMenu();
    });
  }

  /* =========================================================
     FAQ accordion (single-open)
     ========================================================= */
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

  /* =========================================================
     MODAL popup (lead form) with focus trap
     ========================================================= */
  const modal = document.getElementById('modal');
  const openModalBtn = document.getElementById('openModalBtn');
  const form = document.getElementById('leadForm');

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
    if (focusables.length) setTimeout(() => focusables[0].focus(), 50);
    document.addEventListener('keydown', onModalKey);
  }
  function closeModal() {
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('is-locked');
    document.removeEventListener('keydown', onModalKey);
    if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
    if (form) form.reset();
    const modalStatus = modal.querySelector('.lead-form__status');
    if (modalStatus) modalStatus.hidden = true;
    if (lastFocused && typeof lastFocused.focus === 'function') lastFocused.focus();
  }
  function onModalKey(e) {
    if (e.key === 'Escape') { e.preventDefault(); closeModal(); return; }
    if (e.key === 'Tab') {
      const focusables = getFocusable(modal);
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  }
  if (openModalBtn) openModalBtn.addEventListener('click', openModal);
  if (modal) modal.addEventListener('click', (e) => { if (e.target.matches('[data-close]')) closeModal(); });

  /* ---------- Phone input mask: +998 ## ### ## ## (every .form__input--phone) ---------- */
  function maskPhone(el) {
    el.addEventListener('input', () => {
      const digits = el.value.replace(/\D/g, '').replace(/^998/, '');
      const trimmed = digits.slice(0, 9);
      let out = '+998';
      if (trimmed.length > 0) out += ' ' + trimmed.slice(0, 2);
      if (trimmed.length > 2) out += ' ' + trimmed.slice(2, 5);
      if (trimmed.length > 5) out += ' ' + trimmed.slice(5, 7);
      if (trimmed.length > 7) out += ' ' + trimmed.slice(7, 9);
      el.value = out;
    });
    el.addEventListener('focus', () => { if (!el.value) el.value = '+998 '; });
    el.addEventListener('blur', () => { if (el.value.trim() === '+998') el.value = ''; });
  }
  document.querySelectorAll('.form__input--phone').forEach(maskPhone);

  /* ---------- Lead capture: shared submit → backend → Google Sheets ---------- */
  const LEAD_ENDPOINT = 'api/lead';

  function setLeadStatus(formEl, type, text) {
    const status = formEl.querySelector('.lead-form__status');
    if (!status) return;
    status.hidden = false;
    status.textContent = text;
    status.className = 'lead-form__status ' + (type === 'ok' ? 'lead-form__status--ok' : 'lead-form__status--err');
  }

  async function sendLead(formEl, source) {
    const nameEl = formEl.querySelector('[name="name"]');
    const phoneEl = formEl.querySelector('[name="phone"]');
    const submit = formEl.querySelector('.lead-form__submit');
    const name = (nameEl && nameEl.value || '').trim();
    const phone = (phoneEl && phoneEl.value || '').trim();
    const phoneDigits = phone.replace(/\D/g, '');

    if (name.length < 2) { if (nameEl) nameEl.focus(); setLeadStatus(formEl, 'err', T.needName); return; }
    if (phoneDigits.length < 12) { if (phoneEl) phoneEl.focus(); setLeadStatus(formEl, 'err', T.needPhone); return; }

    if (submit) { submit.classList.add('is-loading'); submit.disabled = true; }
    setLeadStatus(formEl, 'ok', T.sending);

    try {
      const resp = await fetch(LEAD_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: name, phone: phone, source: source || 'site' })
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok || !data.ok) throw new Error((data && data.error) || 'request failed');

      setLeadStatus(formEl, 'ok', T.thanks);
      if (formEl.reset) formEl.reset();
      if (formEl === form) { closeTimer = setTimeout(closeModal, 2400); }
    } catch (err) {
      setLeadStatus(formEl, 'err', T.failed);
    } finally {
      if (submit) { submit.classList.remove('is-loading'); submit.disabled = false; }
    }
  }

  if (form) {
    form.addEventListener('submit', (e) => { e.preventDefault(); sendLead(form, 'modal'); });
  }
  const contactForm = document.getElementById('contactForm');
  if (contactForm) {
    contactForm.addEventListener('submit', (e) => { e.preventDefault(); sendLead(contactForm, 'contact-section'); });
  }

  /* =========================================================
     REVEAL on scroll
     ========================================================= */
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
