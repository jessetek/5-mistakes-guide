/* Header: hides on scroll down, slides back on scroll up.
   Always shown at the top of the page, while the mobile menu or a dropdown is open, and when it has keyboard focus.
   The nav is position:fixed, so hiding it moves nothing else on the page. Uses the CSS `translate` property so it
   stacks with each page's own nav transform, and keeps each page's own transitions. */
/* Scroll fade-in for .reveal / .reveal-s (QC 2026-11-20). 47 pages used these classes with no script to show them,
   so their booking calendar and headings stayed invisible. This adds .on as each one scrolls into view; pages with
   their own observer just get the same class twice. html.rv-on tells kb.css the script is running: without it,
   kb.css shows every .reveal, so a failed script never hides the calendar again. */
(function () {
  'use strict';
  var els = document.querySelectorAll('.reveal,.reveal-s');
  var root = document.documentElement;
  if (!els.length) return;
  if (!('IntersectionObserver' in window)) { for (var j = 0; j < els.length; j++) els[j].classList.add('on'); return; }
  var vh = window.innerHeight || root.clientHeight;
  for (var i = 0; i < els.length; i++) {            // already on screen: show now, in the same frame, so nothing blinks
    var r = els[i].getBoundingClientRect();
    if (r.top < vh && r.bottom > 0) els[i].classList.add('on');
  }
  root.classList.add('rv-on');
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
  }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
  for (var k = 0; k < els.length; k++) if (!els[k].classList.contains('on')) io.observe(els[k]);
})();

(function () {
  'use strict';
  var nav = document.getElementById('nav');
  if (!nav || !window.requestAnimationFrame) return;
  var THRESHOLD = 8, TOP = 8;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  var st = document.createElement('style');
  st.textContent = '.nav.nav-autohide{translate:0 calc(-100% - 40px);pointer-events:none}' +
    '@media (prefers-reduced-motion: reduce){.nav.nav-autohide{translate:none;opacity:0;visibility:hidden}}';   // no sliding: it just goes away and comes back
  document.head.appendChild(st);
  function setTransition() {
    var base = (getComputedStyle(nav).transition || '').replace(/,?\s*translate [^,]*/g, '');
    if (!base || /^all 0s/.test(base)) base = '';
    nav.style.transition = (reduce && reduce.matches) ? base : (base ? base + ', ' : '') + 'translate .32s cubic-bezier(.2,.8,.2,1)';
  }
  setTransition();
  if (reduce && reduce.addEventListener) reduce.addEventListener('change', setTransition);
  function menuOpen() {
    var m = document.getElementById('mobNav');
    return (m && m.classList.contains('open')) || !!nav.querySelector('.nav-dropdown.open') || nav.contains(document.activeElement) && document.activeElement !== document.body;
  }
  var last = window.pageYOffset || 0, ticking = false;
  var root = document.documentElement;
  function show() { nav.classList.remove('nav-autohide'); root.classList.remove('nav-hidden'); }
  function hide() { nav.classList.add('nav-autohide'); root.classList.add('nav-hidden'); }
  function update() {
    ticking = false;
    var y = Math.max(window.pageYOffset || document.documentElement.scrollTop || 0, 0);
    if (y <= TOP || menuOpen()) { show(); last = y; return; }
    var d = y - last;
    if (Math.abs(d) < THRESHOLD) return;          // ignore jitter, keep measuring from the last real move
    if (d > 0 && y > nav.offsetHeight + 24) hide();
    else if (d < 0) show();
    last = y;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
  }, { passive: true });
  nav.addEventListener('focusin', show);
  // The header never changes size on scroll: hide and show only move it. Drop any old shrink state a cached page script adds.
  if (window.MutationObserver) {
    nav.classList.remove('nav-mini');
    new MutationObserver(function () { if (nav.classList.contains('nav-mini')) nav.classList.remove('nav-mini'); }).observe(nav, { attributes: true, attributeFilter: ['class'] });
  }
  var m = document.getElementById('mobNav');
  if (m && window.MutationObserver) new MutationObserver(function () { if (m.classList.contains('open')) show(); }).observe(m, { attributes: true, attributeFilter: ['class'] });
})();

/* Phones (2026-12-23): long lists start short, answers open on tap, and calculators keep the result on screen.
   Everything stays in the HTML; this only folds it, so search engines and a failed script still show it all. */
(function () {
  'use strict';
  if (!window.matchMedia) return;
  var phone = matchMedia('(max-width:760px)').matches;

  var tablet = !phone && matchMedia('(max-width:1023px)').matches;

  /* 1. Long lists: [list, item, how many to start with, how many each tap adds (0 = all), button text, how many on a tablet (0 = no fold)] */
  var LISTS = [
    ['.sa-grid', '.sa-card', 24, 0, 'Show all {n} cities', 45],
    ['.insights-list', '.insights-card', 12, 12, 'Show more articles', 16],
    ['.rv-wall', '.rv-card', 6, 0, 'Show all {n} reviews', 0],
    ['.lh-grid', ':scope > *', 5, 0, 'Show all {n}', 0]
  ];
  var folds = [];
  if ((phone || tablet) && !/[?&]q=/.test(location.search)) LISTS.forEach(function (L) {
    if (tablet) L[2] = L[5];
    if (!L[2]) return;
    [].forEach.call(document.querySelectorAll(L[0]), function fold(list) {
      if (!list.children.length && window.MutationObserver) {    // reviews arrive after this script runs
        new MutationObserver(function (m, o) { if (list.children.length) { o.disconnect(); fold(list); } }).observe(list, { childList: true });
        return;
      }
      var items = [].slice.call(list.querySelectorAll(L[1])), shown = L[2];
      if (items.length < L[2] + 3) return;                       // never hide just one or two
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'fold-more'; b.textContent = L[4].replace('{n}', items.length);
      function paint() {
        items.forEach(function (el, i) { el.classList.toggle('folded', i >= shown); });
        if (shown >= items.length && b.parentNode) b.parentNode.removeChild(b);
      }
      b.addEventListener('click', function () {
        var first = items[shown]; shown = L[3] ? shown + L[3] : items.length; paint();
        if (first) { var f = first.matches('a,button') ? first : first.querySelector('a,button'); if (f) f.focus({ preventScroll: true }); }
      });
      if (list.tagName === 'SECTION') list.appendChild(b); else list.insertAdjacentElement('afterend', b);
      folds.push(function () { shown = items.length; paint(); });
      paint();
    });
  });
  function openAll() { folds.splice(0).forEach(function (f) { f(); }); }
  if (folds.length) {
    document.addEventListener('input', function (e) { if (/search/i.test(e.target.type + e.target.id)) openAll(); });
    document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.lh-pills button,.lh-pills a')) openAll(); }, true);
  }

  /* 2. Question and answer cards: tap a question to open it, the first one starts open */
  if (phone) [].forEach.call(document.querySelectorAll('.ca-card'), function (card) {
    var qs = card.querySelectorAll('.ca-q');
    if (qs.length < 2) return;
    card.classList.add('ca-fold');
    [].forEach.call(qs, function (q, i) {
      var h = q.querySelector('h3'); if (!h) return;
      var b = document.createElement('button'); b.type = 'button'; b.className = 'ca-t';
      while (h.firstChild) b.appendChild(h.firstChild);
      h.appendChild(b);
      function set(on) { q.classList.toggle('open', on); b.setAttribute('aria-expanded', on ? 'true' : 'false'); }
      b.addEventListener('click', function () { set(!q.classList.contains('open')); });
      set(i === 0);
    });
  });

  /* 3. Calculators: a small bar holds the answer while the sliders are on screen and the result card is not */
  var CALC = [['.calc-grid', '.calc-result', '#cMonthly', 'Monthly payment'], ['.nx-grid', '.nx-result-card', '#nxNet', 'You walk away with'], ['.rb-grid', '.rb-result', '#rbHeadline', '']];
  if ('IntersectionObserver' in window && window.MutationObserver) CALC.forEach(function (C) {
    var grid = document.querySelector(C[0]), res = document.querySelector(C[1]), num = document.querySelector(C[2]);
    if (!grid || !res || !num) return;
    var bar = document.createElement('button'); bar.type = 'button'; bar.className = 'calc-bar'; bar.tabIndex = -1; bar.setAttribute('aria-hidden', 'true');
    var l = document.createElement('span'), n = document.createElement('b'), a = document.createElement('i'); l.textContent = C[3]; a.textContent = '↓';
    if (C[3]) bar.appendChild(l); bar.appendChild(n); bar.appendChild(a); document.body.appendChild(bar);
    function sync() { n.textContent = num.textContent; }
    sync(); new MutationObserver(sync).observe(num, { childList: true, characterData: true, subtree: true });
    var seen = {};
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.target === num) seen.res = e.isIntersecting || e.boundingClientRect.top < 200; else seen.grid = e.isIntersecting; });
      bar.classList.toggle('on', !!seen.grid && !seen.res);
    }, { rootMargin: '-60px 0px -80px 0px' });
    io.observe(grid); io.observe(num);
    bar.addEventListener('click', function () { res.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); });
  });
})();
