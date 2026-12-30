// Lightbox, gallery filters and the enquiry forms.

// ---- lightbox ----
(() => {
  const links = [...document.querySelectorAll('a[data-lb]')];
  if (!links.length) return;

  const box = document.createElement('dialog');
  box.className = 'lightbox';
  box.setAttribute('aria-label', 'Photo viewer');
  box.innerHTML = `<img alt=""><div class="lightbox__bar"><p aria-live="polite"></p>
    <button type="button" data-step="-1" aria-label="Previous photo">←</button>
    <button type="button" data-step="1" aria-label="Next photo">→</button>
    <button type="button" data-close>Close</button></div>`;
  document.body.append(box);
  const picture = box.querySelector('img');
  const caption = box.querySelector('p');
  let set = [];
  let at = 0;

  function show(i) {
    at = (i + set.length) % set.length;
    const link = set[at];
    // Fall back to the thumbnail if the original upload is missing.
    picture.onerror = () => { picture.onerror = null; picture.src = link.dataset.thumb || link.querySelector('img').src; };
    picture.src = link.href;
    picture.alt = link.querySelector('img').alt;
    caption.textContent = `${link.dataset.caption}  (${at + 1} of ${set.length})`;
  }

  links.forEach((link) => link.addEventListener('click', (e) => {
    e.preventDefault();
    // Arrows move through whatever is visible, so they respect the gallery filter.
    set = links.filter((l) => l.offsetParent);
    box.showModal();
    show(set.indexOf(link));
  }));
  box.addEventListener('click', (e) => {
    const step = e.target.closest('[data-step]');
    if (step) show(at + Number(step.dataset.step));
    else if (e.target === box || e.target.closest('[data-close]')) box.close();
  });
  box.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') show(at - 1);
    if (e.key === 'ArrowRight') show(at + 1);
  });
})();

// ---- gallery filters ----
(() => {
  const buttons = [...document.querySelectorAll('[data-filter]')];
  buttons.forEach((button) => button.addEventListener('click', () => {
    const key = button.dataset.filter;
    buttons.forEach((b) => b.setAttribute('aria-pressed', b === button));
    document.querySelectorAll('[data-group]').forEach((item) => {
      item.hidden = key !== 'all' && item.dataset.group !== key;
    });
    const shown = document.querySelectorAll('[data-group]:not([hidden])').length;
    document.querySelector('[data-filter-status]').textContent = `Showing ${shown} photos`;
  }));
})();

// ---- forms: there is no server yet, so they prepare an email in the visitor's mail app ----
(() => {
  document.querySelectorAll('form[data-mail]').forEach((form) => {
    const about = new URLSearchParams(location.search).get('about');
    const select = form.querySelector('select[name="Interest"]');
    if (about && select) select.value = [...select.options].some((o) => o.text === about) ? about : '';

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const lines = [...new FormData(form)].filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`);
      const subject = `${form.dataset.subject}${select && select.value ? ` - ${select.value}` : ''}`;
      location.href = `mailto:${form.dataset.mail}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
      form.querySelector('.form__status').textContent =
        `Your email app should now open with this message. It isn’t sent until you send it there. If nothing opens, email ${form.dataset.mail}.`;
    });
  });
})();
