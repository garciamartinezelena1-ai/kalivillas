/* Kali Villas · menú de la portada: lleva a cada sección de forma fiable.
   En ordenador la web se desplaza en horizontal controlada por el scroll vertical; aquí calculamos
   la posición exacta de cada sección en lugar de depender del salto nativo del navegador. */
(function () {
  'use strict';
  var mq = window.matchMedia('(max-width:820px)');
  function go(e) {
    try {
      var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a || e.defaultPrevented || e.button > 0 || e.metaKey || e.ctrlKey || e.shiftKey) return;
      var id = (a.getAttribute('href') || '').slice(1);
      if (!id || id === 'reservar') return;
      var el = document.getElementById(id), track = document.getElementById('kvTrack');
      if (!el || !track || mq.matches) return; // móvil: scroll nativo vertical
      e.preventDefault();
      var x = el.getBoundingClientRect().left - track.getBoundingClientRect().left;
      var max = Math.max(0, track.scrollWidth - window.innerWidth);
      var vp = document.getElementById('kvViewport'); if (vp) vp.scrollLeft = 0;
      window.scrollTo({ top: Math.max(0, Math.min(x, max)), left: 0, behavior: 'instant' });
    } catch (err) { /* nunca bloquear la navegación */ }
  }
  window.addEventListener('click', go, true);
})();
