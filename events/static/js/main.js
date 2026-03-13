const dom = {
  html: document.documentElement,
  mobileMenuButton: document.querySelector('[data-nav-toggle]'),
  mobileMenu: document.querySelector('[data-mobile-menu]'),
  themeToggle: document.querySelector('[data-theme-toggle]'),
  themeIcon: document.querySelector('[data-theme-icon]'),
};

function setTheme(theme) {
  if (!dom.html) return;
  dom.html.classList.toggle('dark', theme === 'dark');
  localStorage.setItem('theme', theme);
  updateThemeIcon(theme);
}

function updateThemeIcon(theme) {
  if (!dom.themeIcon) return;
  dom.themeIcon.textContent = theme === 'dark' ? '🌙' : '☀️';
}

function initTheme() {
  const saved = localStorage.getItem('theme');
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const theme = saved || (prefersDark ? 'dark' : 'light');
  setTheme(theme);
}

function toggleTheme() {
  const current = dom.html.classList.contains('dark') ? 'dark' : 'light';
  setTheme(current === 'dark' ? 'light' : 'dark');
}

function initMobileMenu() {
  if (!dom.mobileMenuButton || !dom.mobileMenu) return;

  dom.mobileMenuButton.addEventListener('click', () => {
    dom.mobileMenu.classList.toggle('open');
    dom.mobileMenuButton.setAttribute(
      'aria-expanded',
      dom.mobileMenu.classList.contains('open'),
    );
  });

  document.addEventListener('click', (event) => {
    if (!dom.mobileMenu.contains(event.target) && !dom.mobileMenuButton.contains(event.target)) {
      dom.mobileMenu.classList.remove('open');
      dom.mobileMenuButton.setAttribute('aria-expanded', 'false');
    }
  });
}

function initScrollReveal() {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('fade-in');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15 },
  );

  document.querySelectorAll('[data-reveal]').forEach((el) => observer.observe(el));
}

function init() {
  initTheme();
  initMobileMenu();
  initScrollReveal();
}

document.addEventListener('DOMContentLoaded', init);
