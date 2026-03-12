/* ===================================================
   FIROZ DENTAL HOSPITAL — MAIN JS
   =================================================== */

// ── Navbar scroll effect ──
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  if (!navbar) return;
  if (window.scrollY > 40) {
    navbar.classList.add('scrolled');
  } else {
    navbar.classList.remove('scrolled');
  }
  // Back to top visibility
  const btt = document.getElementById('backToTop');
  if (btt) {
    btt.classList.toggle('visible', window.scrollY > 400);
  }
}, { passive: true });

// ── Mobile menu toggle ──
function toggleMenu() {
  const links = document.getElementById('navLinks');
  const btn = document.getElementById('hamburger');
  if (!links) return;
  const isOpen = links.classList.toggle('open');
  if (btn) btn.setAttribute('aria-expanded', isOpen);
}

// Close menu on outside click
document.addEventListener('click', (e) => {
  const links = document.getElementById('navLinks');
  const ham = document.getElementById('hamburger');
  if (links && links.classList.contains('open') && !links.contains(e.target) && !ham.contains(e.target)) {
    links.classList.remove('open');
  }
});

// ── FAQ toggle ──
function toggleFaq(el) {
  const isOpen = el.classList.contains('open');
  document.querySelectorAll('.faq-item.open').forEach(f => f.classList.remove('open'));
  if (!isOpen) el.classList.add('open');
}

// ── Counter animation ──
function animateCounter(el) {
  const target = parseInt(el.dataset.target || el.textContent.replace(/\D/g, '')) || 0;
  if (target === 0) return;
  const duration = 1800;
  const start = performance.now();
  const easeOut = t => 1 - Math.pow(1 - t, 3);
  const step = (now) => {
    const progress = Math.min((now - start) / duration, 1);
    el.textContent = Math.floor(easeOut(progress) * target);
    if (progress < 1) requestAnimationFrame(step);
    else el.textContent = target;
  };
  requestAnimationFrame(step);
}

// ── Intersection Observer for scroll animations ──
const io = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (!entry.isIntersecting) return;
    const el = entry.target;
    // Animate elements
    if (el.classList.contains('animate-on-scroll')) {
      el.classList.add('visible');
    }
    // Counters
    if (el.classList.contains('hstat-num')) {
      animateCounter(el);
    }
    if (el.classList.contains('sbar-num')) {
      animateCounter(el);
    }
    io.unobserve(el);
  });
}, { threshold: 0.15, rootMargin: '0px 0px -50px 0px' });

// ── Auto-dismiss messages ──
function initMessages() {
  document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'all .35s ease';
      alert.style.opacity = '0';
      alert.style.transform = 'translateX(110%)';
      setTimeout(() => alert.remove(), 350);
    }, 5500);
  });
}

// ── Stagger animation for grid children ──
function staggerGrid(selector, delay = 80) {
  document.querySelectorAll(selector).forEach((el, i) => {
    el.style.transitionDelay = `${i * delay}ms`;
  });
}

// ── Active nav link ──
function setActiveNav() {
  const path = window.location.pathname;
  document.querySelectorAll('.nav-links a').forEach(link => {
    const href = link.getAttribute('href');
    if (href === path || (href !== '/' && path.startsWith(href))) {
      link.classList.add('active');
    }
  });
}

// ── Smooth scroll for anchor links ──
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', (e) => {
    const target = document.querySelector(a.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// ── Initialize on DOM ready ──
document.addEventListener('DOMContentLoaded', () => {
  initMessages();
  setActiveNav();

  // Observe animate-on-scroll elements
  document.querySelectorAll('.animate-on-scroll').forEach(el => io.observe(el));

  // Observe stat counters
  document.querySelectorAll('.hstat-num[data-target], .sbar-num').forEach(el => io.observe(el));

  // Stagger service cards
  staggerGrid('.services-grid .svc-card', 70);
  staggerGrid('.testi-grid .testi-card', 80);
  staggerGrid('.why-grid .why-card', 90);
  document.querySelectorAll('.svc-card, .testi-card').forEach(el => {
    el.classList.add('animate-on-scroll');
    io.observe(el);
  });

  // Hamburger animation
  const ham = document.getElementById('hamburger');
  if (ham) {
    ham.addEventListener('click', function() {
      const spans = this.querySelectorAll('span');
      const isOpen = document.getElementById('navLinks').classList.contains('open');
      if (isOpen) {
        spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
        spans[1].style.opacity = '0';
        spans[2].style.transform = 'rotate(-45deg) translate(5px, -5px)';
      } else {
        spans[0].style.transform = '';
        spans[1].style.opacity = '';
        spans[2].style.transform = '';
      }
    });
  }
});
