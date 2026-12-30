// Démo écran par écran : onglets accessibles, défilement automatique toutes les 5 s,
// arrêté dès que le visiteur choisit un onglet ou si les animations sont réduites.
(function () {
  var demo = document.querySelector('.demo');
  if (!demo) return;
  var tabs = Array.prototype.slice.call(demo.querySelectorAll('[role=tab]'));
  var panes = Array.prototype.slice.call(demo.querySelectorAll('[role=tabpanel]'));
  var cur = 0, timer = null;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function show(i, focus) {
    cur = (i + tabs.length) % tabs.length;
    tabs.forEach(function (t, k) {
      var on = k === cur;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      // relance la barre de progression
      if (on) { t.style.animation = 'none'; void t.offsetWidth; t.style.animation = ''; }
    });
    panes.forEach(function (p, k) { p.hidden = k !== cur; });
    if (focus) tabs[cur].focus();
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; } demo.classList.add('paused'); }
  function start() { if (reduce) { demo.classList.add('paused'); return; } timer = setInterval(function () { show(cur + 1); }, 5000); }

  tabs.forEach(function (t, k) {
    t.addEventListener('click', function () { stop(); show(k); });
    t.addEventListener('keydown', function (ev) {
      var rtl = document.documentElement.dir === 'rtl';
      var next = { ArrowDown: 1, ArrowRight: rtl ? -1 : 1, ArrowUp: -1, ArrowLeft: rtl ? 1 : -1 }[ev.key];
      if (next) { ev.preventDefault(); stop(); show(cur + next, true); }
      if (ev.key === 'Home') { ev.preventDefault(); stop(); show(0, true); }
      if (ev.key === 'End') { ev.preventDefault(); stop(); show(tabs.length - 1, true); }
    });
  });
  show(0);

  // Ne défile que lorsque la démo est visible.
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (demo.classList.contains('paused') && timer === null && !e.isIntersecting) return;
        if (e.isIntersecting && timer === null && !demo.classList.contains('paused')) start();
        if (!e.isIntersecting && timer !== null) { clearInterval(timer); timer = null; }
      });
    }, { threshold: 0.3 }).observe(demo);
  } else { start(); }

  // La vidéo du héros ne joue que si elle est visible (économie de batterie).
  var v = document.querySelector('.hero video');
  if (v && 'IntersectionObserver' in window) {
    if (reduce) { v.removeAttribute('autoplay'); v.pause(); v.controls = true; }
    else new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); });
    }, { threshold: 0.2 }).observe(v);
  }
})();
