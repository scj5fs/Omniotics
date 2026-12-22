// Small progressive enhancements. The site works without JavaScript.
(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Email links are assembled here so the address is not sitting in the HTML for scrapers.
  document.querySelectorAll('[data-u][data-d]').forEach(function (el) {
    var addr = el.getAttribute('data-u') + '@' + el.getAttribute('data-d');
    if (el.tagName === 'A') el.href = 'mailto:' + addr;
    var t = el.querySelector('.addr');
    if (t) t.textContent = addr;
  });

  // Lightbox for case study galleries
  var dlg = document.querySelector('dialog.lightbox');
  if (dlg && typeof dlg.showModal === 'function') {
    var img = dlg.querySelector('img');
    var cap = dlg.querySelector('p');
    var last = null;
    document.querySelectorAll('[data-full]').forEach(function (b) {
      b.addEventListener('click', function () {
        last = b;
        img.src = b.getAttribute('data-full');
        img.alt = b.querySelector('img').alt;
        cap.textContent = b.getAttribute('data-caption') || '';
        dlg.showModal();
      });
    });
    dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.classList.contains('close')) dlg.close(); });
    dlg.addEventListener('close', function () { if (last) last.focus(); });
  } else {
    // No <dialog> support: open the full image instead.
    document.querySelectorAll('[data-full]').forEach(function (b) {
      b.addEventListener('click', function () { window.location.href = b.getAttribute('data-full'); });
    });
  }

  // Print button on the resume page
  var p = document.querySelector('[data-print]');
  if (p) p.addEventListener('click', function () { window.print(); });
})();
