// Mobile nav toggle
document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.nav-toggle');
  const links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', () => {
      links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', links.classList.contains('open'));
    });
    links.querySelectorAll('a').forEach(a => {
      a.addEventListener('click', () => links.classList.remove('open'));
    });
  }

  // Dashboards: hidden by default, toggle to show/hide
  const dashToggle = document.getElementById('dashToggle');
  const dashGrid = document.getElementById('dashGrid');
  if (dashToggle && dashGrid) {
    const label = dashToggle.querySelector('.dash-toggle-label');
    const setOpen = (open) => {
      dashGrid.hidden = !open;
      dashToggle.setAttribute('aria-expanded', String(open));
      label.textContent = open ? 'Esconder dashboards' : 'Ver dashboards';
      if (open) {
        dashGrid.querySelectorAll('.reveal').forEach(el => el.classList.add('in'));
      }
    };
    dashToggle.addEventListener('click', () => setOpen(dashGrid.hidden));

    // Se alguém chegar direto em #dashboards (link do menu ou externo), abre já expandido
    if (window.location.hash === '#dashboards') setOpen(true);
    document.querySelectorAll('a[href="#dashboards"]').forEach(a => {
      a.addEventListener('click', () => setOpen(true));
    });
  }

  // Scroll reveal
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('in'));
  }
});
