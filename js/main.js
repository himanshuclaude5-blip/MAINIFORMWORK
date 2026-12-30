const burger = document.querySelector('.burger');
const nav = document.querySelector('.nav');
const drops = [...document.querySelectorAll('.drop')];

function setDrop(drop, open) {
  drop.classList.toggle('is-open', open);
  drop.querySelector('button').setAttribute('aria-expanded', open);
}

function setMenu(open) {
  nav.classList.toggle('is-open', open);
  burger.setAttribute('aria-expanded', open);
  if (!open) drops.forEach((d) => setDrop(d, false));
}

burger.addEventListener('click', () => setMenu(!nav.classList.contains('is-open')));

// Mouse users on the full-width nav get hover; touch, keyboard and the drawer use click.
const hoverNav = matchMedia('(hover: hover) and (min-width: 1081px)');
const only = (target) => drops.forEach((d) => setDrop(d, d === target));

drops.forEach((drop) => {
  const button = drop.querySelector('button');
  let closing;

  drop.addEventListener('pointerenter', (e) => {
    if (!hoverNav.matches || e.pointerType !== 'mouse') return;
    clearTimeout(closing);
    only(drop);
  });
  drop.addEventListener('pointerleave', (e) => {
    if (!hoverNav.matches || e.pointerType !== 'mouse') return;
    closing = setTimeout(() => setDrop(drop, false), 180);
  });
  drop.addEventListener('focusout', (e) => {
    if (hoverNav.matches && !drop.contains(e.relatedTarget)) setDrop(drop, false);
  });

  button.addEventListener('click', (e) => {
    // A mouse click on an already hovered menu must not close it. detail is 0 for keyboard clicks.
    const mouse = hoverNav.matches && e.detail > 0;
    only(mouse || !drop.classList.contains('is-open') ? drop : null);
  });
});

document.addEventListener('click', (e) => {
  if (!e.target.closest('.drop')) drops.forEach((d) => setDrop(d, false));
  if (e.target.closest('.nav a') || !e.target.closest('.header')) setMenu(false);
});

document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  const openDrop = drops.find((d) => d.classList.contains('is-open'));
  if (openDrop) {
    setDrop(openDrop, false);
    openDrop.querySelector('button').focus();
  } else if (nav.classList.contains('is-open')) {
    setMenu(false);
    burger.focus();
  }
});

document.getElementById('year').textContent = new Date().getFullYear();
