/* Kali Villas · solicitud de reserva directa. JS sin dependencias.
   Lee /data/pricing.json y /data/availability.json (generado desde los iCal de Airbnb). */
(function () {
  var I = window.KV_I18N || {}, LANG = window.KV_LANG || 'en';
  var FORM_URL = 'https://formspree.io/f/mjykzoqw';
  var WA = 'https://wa.me/34685387928';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  var st = { pricing: null, avail: null, villa: null, start: null, end: null, view: null, hint: '' };

  // ---- fechas como número de día (UTC) ----
  function toDay(iso) { var p = iso.split('-'); return Math.floor(Date.UTC(+p[0], +p[1] - 1, +p[2]) / 86400000); }
  function iso(n) { return new Date(n * 86400000).toISOString().slice(0, 10); }
  var now = new Date();
  var TODAY = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000);
  var HORIZON = TODAY + 540;

  function blockedSet(villa) {
    var set = {}, v = st.avail && st.avail.villas && st.avail.villas[villa];
    ((v && v.blocked) || []).forEach(function (r) {
      for (var d = toDay(r.start); d < toDay(r.end); d++) set[d] = 1;
    });
    return set;
  }
  function freeNight(d) { return d >= TODAY && d <= HORIZON && !st.blocked[d]; }
  function maxEnd(start) { var d = start; while (d <= HORIZON && freeNight(d)) d++; return d; } // primer día no libre = último check-out posible

  // ---- precios ----
  function nightPrice(villa, day) {
    var p = st.pricing, base = p.villas[villa].directNight;
    var md = iso(day).slice(5);
    (p.seasons || []).forEach(function (s) {
      var inside = s.from <= s.to ? (md >= s.from && md <= s.to) : (md >= s.from || md <= s.to);
      if (inside && s.villas && s.villas[villa]) base = s.villas[villa];
    });
    return { airbnb: Math.round(base / (1 - p.discount)), direct: base };
  }
  function money(n) { return st.pricing.symbol + Math.round(n).toLocaleString('en-US'); }
  function f(s, o) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }

  function totals() {
    if (!st.start || !st.end) return null;
    var a = 0, d = 0, nights = st.end - st.start;
    for (var n = st.start; n < st.end; n++) { var pr = nightPrice(st.villa, n); a += pr.airbnb; d += pr.direct; }
    return { nights: nights, airbnb: a, direct: d, deposit: Math.round(d * st.pricing.deposit), rest: d - Math.round(d * st.pricing.deposit) };
  }

  // ---- UI ----
  function fmtDate(n) {
    return new Date(n * 86400000).toLocaleDateString(LANG === 'es' ? 'es-ES' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });
  }

  function renderVillas() {
    var box = $('#bk-villas'); box.innerHTML = '';
    Object.keys(st.pricing.villas).forEach(function (k) {
      var v = st.pricing.villas[k], pr = v.directNight, reg = Math.round(pr / (1 - st.pricing.discount));
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'bk-villa' + (st.villa === k ? ' on' : ''); b.setAttribute('aria-pressed', st.villa === k);
      b.innerHTML = '<span class="ph" style="background-image:url(\'' + (v.photo || '') + '\')"><i class="chk" aria-hidden="true">✓</i></span>' +
        '<span class="tx"><strong>' + v.name + '</strong><small>' + I['type_' + k] + '</small>' +
        '<span class="pr"><b>' + money(pr) + '</b> / ' + I.night_word + ' <s>' + money(reg) + '</s></span>' +
        '<span class="dc">' + f(I.then_direct, { d: Math.round(st.pricing.discount * 100) }) + '</span></span>';
      b.onclick = function () { st.villa = k; st.start = st.end = null; st.hint = ''; st.blocked = blockedSet(k); setView(); render(); };
      box.appendChild(b);
    });
  }

  function setView() {
    var d = new Date(); st.view = { y: d.getFullYear(), m: d.getMonth() };
    if (st.start) { var s = new Date(st.start * 86400000); st.view = { y: s.getUTCFullYear(), m: s.getUTCMonth() }; }
  }

  function monthHtml(y, m) {
    var first = Date.UTC(y, m, 1) / 86400000, dow = (new Date(first * 86400000).getUTCDay() + 6) % 7;
    var days = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    var title = new Date(Date.UTC(y, m, 1)).toLocaleDateString(LANG === 'es' ? 'es-ES' : 'en-GB', { month: 'long', year: 'numeric', timeZone: 'UTC' });
    var h = '<div class="bk-month"><h3>' + title + '</h3><div class="bk-grid">';
    I.dow.forEach(function (x) { h += '<span class="bk-dow">' + x + '</span>'; });
    for (var i = 0; i < dow; i++) h += '<span></span>';
    var minN = st.pricing.villas[st.villa].minNights || 1;
    var endPhase = st.start && !st.end, lim = endPhase ? maxEnd(st.start) : 0;
    for (var d = 1; d <= days; d++) {
      var n = first + d - 1, cls = 'bk-day', dis = false;
      var free = freeNight(n);
      if (endPhase) {
        if (n > st.start) dis = !(n <= lim && n - st.start >= minN);
        else if (n < st.start) dis = !free;
        else dis = true;
      } else dis = !free;
      if (!free && n >= TODAY) cls += ' busy'; if (n < TODAY) cls += ' past';
      if (n === st.start) cls += ' start';
      if (n === st.end) cls += ' end';
      if (st.start && st.end && n > st.start && n < st.end) cls += ' mid';
      h += '<button type="button" class="' + cls + '" data-d="' + n + '"' + (dis ? ' disabled' : '') + ' aria-label="' + fmtDate(n) + '">' + d + '</button>';
    }
    return h + '</div></div>';
  }

  function renderCal() {
    var box = $('#bk-cal');
    if (!st.villa) { box.innerHTML = '<p class="bk-muted">' + I.pick_villa + '</p>'; return; }
    var v = st.view, v2 = { y: v.m === 11 ? v.y + 1 : v.y, m: (v.m + 1) % 12 };
    box.innerHTML = '<div class="bk-nav"><button type="button" id="bk-prev" aria-label="' + I.prev + '">←</button><button type="button" id="bk-next" aria-label="' + I.next + '">→</button></div>' +
      '<div class="bk-months">' + monthHtml(v.y, v.m) + monthHtml(v2.y, v2.m) + '</div>' +
      '<p class="bk-legend"><span class="sw sel"></span>' + I.legend_sel + ' <span class="sw busy"></span>' + I.legend_busy + '</p>';
    var cur = new Date(); var minV = cur.getFullYear() * 12 + cur.getMonth();
    $('#bk-prev').disabled = (v.y * 12 + v.m) <= minV;
    $('#bk-prev').onclick = function () { st.view = { y: v.m === 0 ? v.y - 1 : v.y, m: (v.m + 11) % 12 }; renderCal(); };
    $('#bk-next').onclick = function () { st.view = { y: v2.y, m: v2.m }; renderCal(); };
    $$('.bk-day', box).forEach(function (b) { b.onclick = function () { pick(+b.getAttribute('data-d')); }; });
  }

  function pick(n) {
    st.hint = '';
    if (!st.start || (st.start && st.end) || n < st.start) { st.start = n; st.end = null; }
    else if (n > st.start) {
      var ok = true; for (var d = st.start; d < n; d++) if (!freeNight(d)) ok = false;
      if (ok) st.end = n; else { st.start = freeNight(n) ? n : null; st.end = null; st.hint = I.range_busy; }
    }
    render();
  }

  function renderSummary() {
    var t = totals(), box = $('#bk-sum'), btn = $('#bk-send');
    if (!st.villa) { box.innerHTML = '<p class="bk-muted">' + I.pick_villa + '</p>'; btn.disabled = true; return; }
    if (!t) {
      box.innerHTML = '<p class="bk-muted">' + (st.start ? f(I.pick_out, { d: fmtDate(st.start) }) : I.pick_dates) + '</p>' + (st.hint ? '<p class="bk-warn">' + st.hint + '</p>' : '');
      btn.disabled = true; return;
    }
    var save = t.airbnb - t.direct, pct = Math.round(st.pricing.discount * 100);
    var nightly = Math.round(t.airbnb / t.nights);
    box.innerHTML = '<p class="bk-when"><strong>' + fmtDate(st.start) + '</strong> → <strong>' + fmtDate(st.end) + '</strong><span>' + f(t.nights === 1 ? I.night : I.nights, { n: t.nights }) + '</span></p>' +
      '<dl class="bk-dl">' +
      '<dt>' + money(nightly) + ' × ' + f(t.nights === 1 ? I.night : I.nights, { n: t.nights }) + '</dt><dd>' + money(t.airbnb) + '</dd>' +
      '<dt class="disc">' + f(I.disc_label, { d: pct }) + '</dt><dd class="disc">−' + money(save) + '</dd>' +
      '<dt class="tot">' + I.direct_total + '</dt><dd class="tot">' + money(t.direct) + '</dd></dl>' +
      '<div class="bk-pay"><div><span>' + I.deposit + '</span><b>' + money(t.deposit) + '</b></div><div><span>' + I.on_arrival + '</span><b>' + money(t.rest) + '</b></div></div>';
    btn.disabled = false;
  }

  function render() { renderVillas(); renderCal(); renderSummary(); renderWA(); }

  function renderWA() {
    var t = totals(), a = $('#bk-wa'), msg;
    if (st.villa && t) msg = f(I.wa_full, { v: st.pricing.villas[st.villa].name, a: fmtDate(st.start), b: fmtDate(st.end), g: $('#bk-guests').value });
    else msg = st.villa ? f(I.wa_villa, { v: st.pricing.villas[st.villa].name }) : I.wa_any;
    a.href = WA + '?text=' + encodeURIComponent(msg);
  }

  function submit(e) {
    e.preventDefault();
    var t = totals(); if (!t) return;
    var form = e.target, btn = $('#bk-send'), out = $('#bk-result');
    var fd = new FormData(form);
    fd.set('_subject', 'Direct booking request · ' + st.pricing.villas[st.villa].name + ' · ' + iso(st.start));
    fd.set('villa', st.pricing.villas[st.villa].name);
    fd.set('check_in', iso(st.start)); fd.set('check_out', iso(st.end)); fd.set('nights', t.nights);
    fd.set('total_direct_PHP', t.direct); fd.set('deposit_50pct_PHP', t.deposit); fd.set('airbnb_equivalent_PHP', t.airbnb);
    fd.set('language', LANG);
    btn.disabled = true; btn.textContent = I.sending; out.className = 'bk-msg'; out.textContent = '';
    fetch(FORM_URL, { method: 'POST', body: fd, headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw new Error('http ' + r.status);
        form.reset(); st.start = st.end = null; render();
        out.className = 'bk-msg ok'; out.textContent = I.ok; btn.textContent = I.send;
      })
      .catch(function () {
        out.className = 'bk-msg err'; out.textContent = I.err; btn.disabled = false; btn.textContent = I.send;
      });
  }

  function init(pricing, avail) {
    st.pricing = pricing; st.avail = avail || { villas: {} };
    var q = new URLSearchParams(location.search).get('villa');
    if (q && pricing.villas[q]) { st.villa = q; st.blocked = blockedSet(q); }
    setView(); render();
    $('#bk-guests').onchange = renderWA;
    $('#bk-form').addEventListener('submit', submit);
    $('#bk-loading').hidden = true; $('#bk-app').hidden = false;
  }

  function get(u) { return fetch(u, { cache: 'no-store' }).then(function (r) { if (!r.ok) throw new Error(u); return r.json(); }); }
  Promise.all([get('/data/pricing.json'), get('/data/availability.json').catch(function () { return null; })])
    .then(function (a) { init(a[0], a[1]); })
    .catch(function () { $('#bk-loading').textContent = I.load_err; });
})();
