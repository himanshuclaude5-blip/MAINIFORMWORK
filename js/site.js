// Lightbox, gallery filters and the enquiry and careers forms.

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

// ---- forms: send.php emails them, so the page stays put and reports the result ----
(() => {
  document.querySelectorAll('form[data-mail]').forEach((form) => {
    const about = new URLSearchParams(location.search).get('about');
    const select = form.querySelector('select[name="Interest"]');
    if (about && select) select.value = [...select.options].some((o) => o.text === about) ? about : '';

    const button = form.querySelector('button[type="submit"]');
    const status = form.querySelector('.form__status');
    const file = form.querySelector('input[type="file"]');
    const say = (message, failed) => {
      status.textContent = message;
      status.classList.toggle('is-error', Boolean(failed));
    };

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (file && file.files[0] && file.files[0].size > 5 * 1024 * 1024) {
        say('Your CV must be 5 MB or smaller.', true);
        return;
      }
      const data = new FormData(form);
      button.disabled = true;
      say('Sending…');
      try {
        const response = await fetch(form.getAttribute('action'), { method: 'POST', body: data, headers: { Accept: 'application/json' } });
        // A server without PHP, or an error page, is not JSON and lands in the catch.
        const reply = await response.json();
        if (reply.ok) form.reset();
        say(reply.message, !reply.ok);
      } catch {
        say(`We couldn’t send this just now. Please email ${form.dataset.mail} instead.`, true);
      } finally {
        button.disabled = false;
      }
    });
  });
})();
