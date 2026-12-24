/* Kali Villas · reserva directa (panel integrado en la web). Sin dependencias.
   Datos: /data/pricing.json (precios, temporadas, PayPal) y /data/availability.json (sincronizado con Airbnb). */
(function () {
  'use strict';
  if (window.__kvb) return; window.__kvb = true;

  var FORM_URL = 'https://formspree.io/f/mjykzoqw';
  var WA = 'https://wa.me/34685387928';
  var T = {
    en: {
      kicker: 'Direct booking', h_a: 'Your hideaway', h_b: 'awaits.', perk1: '10% less than on Airbnb', perk2: 'Pay online and secure your dates', perk3: 'We reply personally',
      s1: 'Villa', s2: 'Dates', s3: 'Pay', t1: 'Choose your villa', t2: 'Choose your dates', t3: 'Your details',
      guests2: '2 guests', studio: 'Studio villa', onebr: 'One-bedroom villa', night: 'night', nights: 'nights', from: 'from', vs: '−{d}% vs Airbnb',
      back: 'Back', next: 'Continue', close: 'Close', pick_villa: 'Choose a villa to continue.', pick_dates: 'Pick your check-in date, then your check-out date.', pick_out: 'Check-in {d}. Now pick your check-out.',
      busy_range: 'Those dates include nights that are not available.', dow: ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'], prev: 'Previous month', nextm: 'Next month',
      l_sel: 'Your stay', l_busy: 'Not available', subtotal: 'Regular price · {n}', disc: 'Direct booking discount ({d}%)', total: 'Total', now: 'Pay now', later: 'On arrival',
      name: 'Full name', email: 'Email', wa: 'WhatsApp (optional)', guests: 'Guests', msg: 'Anything we should know? (optional)', g1: '1 guest', g2: '2 guests',
      pay_h: 'Pay now', pay_p: 'Secure payment with PayPal or card. We confirm your booking personally by email.', or: 'or', req: 'Send request without paying now', send: 'Send booking request',
      req_note: 'We confirm availability and send you the payment details. You pay nothing until we confirm.', sending: 'Sending…', fill: 'Please complete your name and a valid email.',
      ok_h: 'Request received', ok_p: 'Thank you! We will reply personally, usually within a day, to confirm your dates and send the payment details.',
      paid_h: 'Payment received', paid_p: 'Thank you! Your payment went through. We will confirm your booking personally by email very soon.', ok_wa: 'Chat on WhatsApp', done: 'Done', wait_h: 'One last step: complete your payment', wait_p: 'We opened PayPal in a new tab. Your dates are NOT reserved yet: they are reserved once your payment of {a} is received and we confirm by email.', wait_btn: 'Open PayPal to pay {a}', wait_note: 'If you already paid, you do not need to do anything else: we will confirm your booking by email.', price_when: 'Price shown when you choose your dates', bank_btn: 'Pay {a} by bank transfer', bank_note: 'We email you the bank details right after your request. Your dates are reserved once the transfer is received.', bank_h: 'Request received', bank_p: 'Thank you! We will send you the bank details by email or WhatsApp very soon, usually within a few hours. Your dates are reserved once we receive your transfer of {a}, and we will send you a payment receipt.', pay_now: 'Pay {a} now · PayPal or card', pay_note: 'You will pay on PayPal’s secure page, with or without a PayPal account. We confirm your dates personally by email.', pay_opt: 'Want to secure your dates now?', pay_opt_p: 'Optional: pay the total of {a} here. We will confirm availability by email; if the dates are no longer available we will refund you in full.', pay_with: 'Pay {a} with {m}', pay_ref: 'Add your name and dates in the payment note.', pay_type: 'On the PayPal page, type the amount: {a}.',
      err: 'We could not send your request. Please try again or message us on WhatsApp.', payerr: 'The payment did not go through. You have not been charged. Please try again or message us on WhatsApp.',
      load_err: 'We could not load the calendar. Please message us on WhatsApp to book.', wa_msg: 'Hi! I would like to book {v} from {a} to {b}.', fine: 'We only use your details to reply to you.',
      loading: 'Loading calendar…'
    },
    es: {
      kicker: 'Reserva directa', h_a: 'Tu refugio', h_b: 'te espera.', perk1: '10 % menos que en Airbnb', perk2: 'Pagas online y aseguras tus fechas', perk3: 'Te respondemos personalmente',
      s1: 'Villa', s2: 'Fechas', s3: 'Pago', t1: 'Elige tu villa', t2: 'Elige tus fechas', t3: 'Tus datos',
      guests2: '2 huéspedes', studio: 'Villa estudio', onebr: 'Villa de un dormitorio', night: 'noche', nights: 'noches', from: 'desde', vs: '−{d} % vs Airbnb',
      back: 'Atrás', next: 'Continuar', close: 'Cerrar', pick_villa: 'Elige una villa para continuar.', pick_dates: 'Elige el día de entrada y luego el de salida.', pick_out: 'Entrada el {d}. Ahora elige la salida.',
      busy_range: 'Esas fechas incluyen noches no disponibles.', dow: ['L', 'M', 'X', 'J', 'V', 'S', 'D'], prev: 'Mes anterior', nextm: 'Mes siguiente',
      l_sel: 'Tu estancia', l_busy: 'No disponible', subtotal: 'Precio normal · {n}', disc: 'Descuento reserva directa ({d} %)', total: 'Total', now: 'Pagas ahora', later: 'Al llegar',
      name: 'Nombre completo', email: 'Email', wa: 'WhatsApp (opcional)', guests: 'Huéspedes', msg: '¿Algo que debamos saber? (opcional)', g1: '1 huésped', g2: '2 huéspedes',
      pay_h: 'Paga ahora', pay_p: 'Pago seguro con PayPal o tarjeta. Confirmamos tu reserva personalmente por email.', or: 'o', req: 'Enviar solicitud sin pagar ahora', send: 'Enviar solicitud de reserva',
      req_note: 'Confirmamos la disponibilidad y te enviamos los datos de pago. No pagas nada hasta que confirmemos.', sending: 'Enviando…', fill: 'Completa tu nombre y un email válido.',
      ok_h: 'Solicitud recibida', ok_p: '¡Gracias! Te responderemos personalmente, normalmente en un día, para confirmar tus fechas y enviarte los datos de pago.',
      paid_h: 'Pago recibido', paid_p: '¡Gracias! Tu pago se ha realizado. Confirmaremos tu reserva personalmente por email muy pronto.', ok_wa: 'Escribir por WhatsApp', done: 'Listo', wait_h: 'Último paso: completa tu pago', wait_p: 'Hemos abierto PayPal en otra pestaña. Tus fechas AÚN NO están reservadas: se reservan cuando recibimos tu pago de {a} y te lo confirmamos por email.', wait_btn: 'Abrir PayPal para pagar {a}', wait_note: 'Si ya has pagado, no tienes que hacer nada más: te confirmaremos la reserva por email.', price_when: 'El precio se muestra al elegir tus fechas', bank_btn: 'Pagar {a} por transferencia bancaria', bank_note: 'Te enviamos los datos bancarios por email justo después de tu solicitud. Tus fechas se reservan cuando recibimos la transferencia.', bank_h: 'Solicitud recibida', bank_p: '¡Gracias! Te enviaremos los datos bancarios por email o WhatsApp muy pronto, normalmente en pocas horas. Tus fechas se reservan cuando recibimos tu transferencia de {a} y te enviaremos un justificante de pago.', pay_now: 'Pagar {a} ahora · PayPal o tarjeta', pay_note: 'Pagarás en la página segura de PayPal, con o sin cuenta de PayPal. Confirmamos tus fechas personalmente por email.', pay_opt: '¿Quieres asegurar tus fechas ya?', pay_opt_p: 'Opcional: paga aquí el total ({a}). Confirmaremos la disponibilidad por email; si las fechas ya no estuvieran libres, te devolvemos el importe completo.', pay_with: 'Pagar {a} con {m}', pay_ref: 'Indica tu nombre y las fechas en la nota del pago.', pay_type: 'En la página de PayPal, escribe el importe: {a}.',
      err: 'No hemos podido enviar tu solicitud. Inténtalo de nuevo o escríbenos por WhatsApp.', payerr: 'El pago no se ha completado. No se te ha cobrado nada. Inténtalo de nuevo o escríbenos por WhatsApp.',
      load_err: 'No hemos podido cargar el calendario. Escríbenos por WhatsApp para reservar.', wa_msg: '¡Hola! Me gustaría reservar {v} del {a} al {b}.', fine: 'Solo usamos tus datos para responderte.',
      loading: 'Cargando calendario…'
    }
  };

  var st = { open: false, step: 1, villa: null, start: null, end: null, view: null, hint: '', P: null, A: null, blocked: {}, done: null, busy: false, loaded: false, ppLoaded: false };
  var root, lastFocus;

  function lang() {
    var l = (document.documentElement.lang || '').slice(0, 2);
    if (l !== 'es' && l !== 'en') { try { l = localStorage.getItem('kv-lang') } catch (e) {} }
    return l === 'es' ? 'es' : 'en';
  }
  function t(k, o) { var s = (T[lang()][k] != null ? T[lang()][k] : T.en[k]); if (o) s = s.replace(/\{(\w+)\}/g, function (_, x) { return o[x]; }); return s; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  // ---- días (UTC) ----
  function toDay(iso) { var p = iso.split('-'); return Math.floor(Date.UTC(+p[0], +p[1] - 1, +p[2]) / 864e5); }
  function iso(n) { return new Date(n * 864e5).toISOString().slice(0, 10); }
  var now = new Date(), TODAY = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 864e5), HORIZON = TODAY + 540;
  function fmt(n, o) { return new Date(n * 864e5).toLocaleDateString(lang() === 'es' ? 'es-ES' : 'en-GB', o || { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' }); }
  function blockedSet(v) { var set = {}, x = st.A && st.A.villas && st.A.villas[v]; ((x && x.blocked) || []).forEach(function (r) { for (var d = toDay(r.start); d < toDay(r.end); d++) set[d] = 1; }); return set; }
  function free(d) { return d >= TODAY && d <= HORIZON && !st.blocked[d]; }
  function maxEnd(s) { var d = s; while (d <= HORIZON && free(d)) d++; return d; }

  // ---- precios: directNight es lo que paga el cliente; el "precio normal" se calcula hacia arriba ----
  function night(v, day) {
    var P = st.P, base = P.villas[v].directNight, md = iso(day).slice(5), dstr = iso(day), ov = null;
    (P.overrides || []).forEach(function (o) { if (o.from && o.to && dstr >= o.from && dstr <= o.to && o.airbnb && o.airbnb[v]) ov = o.airbnb[v]; });
    if (ov) return { direct: Math.round(ov * (1 - P.discount)), regular: Math.round(ov) };
    (P.seasons || []).forEach(function (s) {
      var inside = s.from <= s.to ? (md >= s.from && md <= s.to) : (md >= s.from || md <= s.to);
      if (inside && s.villas && s.villas[v]) base = s.villas[v];
    });
    return { direct: base, regular: Math.round(base / (1 - P.discount)) };
  }
  function range(v) { var a = [st.P.villas[v].directNight]; (st.P.seasons || []).forEach(function (s) { if (s.villas && s.villas[v]) a.push(s.villas[v]); }); return [Math.min.apply(0, a), Math.max.apply(0, a)]; }
  function money(n) { return st.P.symbol + Math.round(n).toLocaleString('en-US'); }
  function totals() {
    if (!st.villa || !st.start || !st.end) return null;
    var r = 0, d = 0, n = st.end - st.start;
    for (var x = st.start; x < st.end; x++) { var p = night(st.villa, x); r += p.regular; d += p.direct; }
    var dep = Math.round(d * st.P.deposit);
    return { n: n, regular: r, direct: d, save: r - d, dep: dep, rest: d - dep };
  }
  function nm(n) { return n + ' ' + (n === 1 ? t('night') : t('nights')); }

  // ---- estilos ----
  var CSS = '#kvb{position:fixed;inset:0;z-index:2000;display:flex;align-items:center;justify-content:center;padding:16px;font-family:Manrope,system-ui,sans-serif;color:#232219;-webkit-font-smoothing:antialiased}#kvb[hidden]{display:none}' +
    '#kvb *{box-sizing:border-box}#kvb button{font-family:inherit}' +
    '.kvb-bd{position:absolute;inset:0;background:rgba(28,20,14,.62);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}#kvb.kvb-first .kvb-bd{animation:kvbF .35s both}' +
    '.kvb-sheet{position:relative;width:min(1140px,100%);height:min(780px,100%);display:grid;grid-template-columns:minmax(0,.82fr) minmax(0,1.18fr);border-radius:30px;overflow:hidden;background:#EDE6D6;box-shadow:0 50px 120px -30px rgba(0,0,0,.7)}#kvb.kvb-first .kvb-sheet{animation:kvbU .55s cubic-bezier(.16,1,.3,1) both}' +
    '@keyframes kvbF{from{opacity:0}to{opacity:1}}@keyframes kvbU{from{opacity:0;transform:translateY(28px) scale(.985)}to{opacity:1;transform:none}}' +
    '.kvb-side{position:relative;color:#EDE6D6;background:#232219 center/cover no-repeat;display:flex;flex-direction:column;justify-content:space-between;padding:clamp(26px,3vw,44px);transition:background-image .4s}' +
    '.kvb-side:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(46,30,20,.55) 0%,rgba(46,30,20,.35) 40%,rgba(35,34,25,.92) 100%)}.kvb-side>*{position:relative}' +
    '.kvb-logo{width:56px;height:56px;border-radius:50%;object-fit:cover;box-shadow:0 4px 18px rgba(0,0,0,.35)}' +
    '.kvb-k{margin:24px 0 12px;font-size:11px;letter-spacing:.34em;text-transform:uppercase;color:#EAD6C4;font-weight:700}' +
    '.kvb-h{margin:0;font:300 clamp(40px,4.6vw,66px)/.95 "Cormorant Garamond",serif;letter-spacing:-.01em}.kvb-h em{font-style:italic;font-weight:400}' +
    '.kvb-perks{list-style:none;padding:0;margin:26px 0 0;display:grid;gap:12px;font-size:14px;color:rgba(237,230,214,.92)}.kvb-perks li{display:flex;gap:12px;align-items:center}.kvb-perks i{flex:none;width:22px;height:22px;border-radius:50%;background:rgba(237,230,214,.16);border:1px solid rgba(237,230,214,.35);display:flex;align-items:center;justify-content:center;font-style:normal;font-size:11px}' +
    '.kvb-recap{margin-top:24px;padding:18px 20px;border-radius:20px;background:rgba(237,230,214,.1);border:1px solid rgba(237,230,214,.22);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}.kvb-recap small{display:block;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#EAD6C4;font-weight:700;margin-bottom:6px}.kvb-recap b{font:500 38px/1 "Cormorant Garamond",serif}.kvb-recap span{display:block;font-size:13px;color:rgba(237,230,214,.8);margin-top:6px}' +
    '.kvb-main{display:flex;flex-direction:column;min-width:0;min-height:0}' +
    '.kvb-top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:22px clamp(22px,3vw,40px) 0}' +
    '.kvb-steps{display:flex;align-items:center;gap:10px;font-size:11px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:rgba(35,34,25,.4)}.kvb-steps span{display:flex;align-items:center;gap:8px}.kvb-steps b{width:24px;height:24px;border-radius:50%;border:1.5px solid currentColor;display:flex;align-items:center;justify-content:center;font-size:11px}.kvb-steps .on{color:#6E3D28}.kvb-steps .on b{background:#A24E2C;border-color:#A24E2C;color:#EDE6D6}.kvb-steps .ok{color:#A24E2C}.kvb-steps hr{width:22px;border:0;border-top:1.5px solid rgba(35,34,25,.2);margin:0}' +
    '.kvb-x{appearance:none;border:0;background:rgba(35,34,25,.07);width:40px;height:40px;border-radius:50%;cursor:pointer;font-size:20px;line-height:1;color:#232219;flex:none}.kvb-x:hover{background:#A24E2C;color:#EDE6D6}' +
    '.kvb-body{flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:22px clamp(22px,3vw,40px) 10px}' +
    '.kvb-t{margin:0 0 20px;font:400 clamp(30px,3vw,42px)/1.02 "Cormorant Garamond",serif}' +
    '.kvb-foot{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:16px clamp(22px,3vw,40px) 22px;border-top:1px solid rgba(35,34,25,.08);background:rgba(251,248,241,.6)}' +
    '.kvb-btn{appearance:none;border:0;cursor:pointer;padding:17px 34px;border-radius:100px;background:#A24E2C;color:#EDE6D6;font-size:11px;letter-spacing:.2em;text-transform:uppercase;font-weight:700;transition:background .2s,transform .15s}.kvb-btn:hover:not(:disabled){background:#6E3D28}.kvb-btn:active:not(:disabled){transform:scale(.98)}.kvb-btn:disabled{opacity:.35;cursor:default}' +
    '.kvb-btn.ghost{background:none;border:1px solid rgba(35,34,25,.25);color:#232219}.kvb-btn.ghost:hover:not(:disabled){background:#232219;color:#EDE6D6}.kvb-btn.link{background:none;color:#6E3D28;padding:10px;letter-spacing:.14em;text-decoration:underline;text-underline-offset:4px}' +
    '.kvb-mini{font-size:13px;color:#4A4A3E}.kvb-mini b{font:500 26px "Cormorant Garamond",serif;color:#232219;margin-left:6px}' +
    '.kvb-villas{display:grid;grid-template-columns:1fr 1fr;gap:16px}' +
    '.kvb-v{appearance:none;text-align:left;cursor:pointer;background:#FBF8F1;border:1.5px solid rgba(35,34,25,.1);border-radius:22px;padding:0;overflow:hidden;color:inherit;transition:transform .25s,box-shadow .25s,border-color .25s}.kvb-v:hover{transform:translateY(-3px);box-shadow:0 22px 40px -24px rgba(46,30,20,.55)}.kvb-v.on{border-color:#A24E2C;box-shadow:0 0 0 3px rgba(162,78,44,.18)}' +
    '.kvb-v .ph{display:block;position:relative;aspect-ratio:4/3;background:#6E3D28 center/cover no-repeat}.kvb-v .ck{position:absolute;top:12px;right:12px;width:30px;height:30px;border-radius:50%;background:#A24E2C;color:#EDE6D6;display:none;align-items:center;justify-content:center;font-size:15px}.kvb-v.on .ck{display:flex}' +
    '.kvb-v .tx{display:flex;flex-direction:column;gap:4px;padding:16px 18px 18px}.kvb-v strong{font:500 32px/1 "Cormorant Garamond",serif}.kvb-v small{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#6E3D28;font-weight:700}' +
    '.kvb-v .pr{margin-top:10px;font-size:13px;color:#4A4A3E}.kvb-v .pr b{font:500 26px "Cormorant Garamond",serif;color:#232219}.kvb-v .dc{margin-top:2px;font-size:12px;font-weight:700;color:#2d6a3e}' +
    '.kvb-cal{position:relative}.kvb-nav{display:flex;justify-content:space-between;position:absolute;left:0;right:0;top:0;z-index:1}.kvb-nav button{appearance:none;border:1px solid rgba(35,34,25,.16);background:#FBF8F1;border-radius:50%;width:38px;height:38px;cursor:pointer;font-size:16px;color:#232219}.kvb-nav button:hover:not(:disabled){background:#EAD6C4}.kvb-nav button:disabled{opacity:.3;cursor:default}' +
    '.kvb-months{display:grid;grid-template-columns:1fr 1fr;gap:30px}.kvb-m h3{margin:0 0 14px;height:38px;display:flex;align-items:center;justify-content:center;font:500 25px "Cormorant Garamond",serif;text-transform:capitalize}' +
    '.kvb-g{display:grid;grid-template-columns:repeat(7,1fr);gap:3px 0}.kvb-w{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#6A6A5C;text-align:center;padding:2px 0 8px;font-weight:700}' +
    '.kvb-d{appearance:none;border:0;background:none;font-size:14px;font-weight:600;aspect-ratio:1;border-radius:50%;cursor:pointer;color:#232219}.kvb-d:hover:not(:disabled):not(.s):not(.e){background:#EAD6C4}.kvb-d:disabled{cursor:default;font-weight:400;color:rgba(35,34,25,.25)}' +
    '.kvb-d.busy:disabled{background:repeating-linear-gradient(135deg,transparent 0 4px,rgba(35,34,25,.08) 4px 5px);border-radius:8px;color:rgba(35,34,25,.35);text-decoration:line-through}.kvb-d.m{background:#EAD6C4;border-radius:0}.kvb-d.s{background:#A24E2C;color:#EDE6D6;border-radius:50% 0 0 50%}.kvb-d.e{background:#A24E2C;color:#EDE6D6;border-radius:0 50% 50% 0}.kvb-d.s.solo{border-radius:50%}' +
    '.kvb-leg{display:flex;gap:18px;flex-wrap:wrap;margin:18px 0 0;font-size:12px;color:#6A6A5C}.kvb-leg i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:6px;vertical-align:-1px;background:#A24E2C}.kvb-leg i.b{background:rgba(35,34,25,.2)}' +
    '.kvb-hint{margin:16px 0 0;font-size:14px;color:#4A4A3E}.kvb-warn{color:#b3261e}' +
    '.kvb-card{background:#FBF8F1;border:1px solid rgba(35,34,25,.08);border-radius:20px;padding:18px 20px;margin-bottom:18px}.kvb-when{font:400 24px/1.15 "Cormorant Garamond",serif;margin:0 0 12px}.kvb-when span{display:block;font:700 11px Manrope,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#6E3D28;margin-top:4px}' +
    '.kvb-dl{display:grid;grid-template-columns:1fr auto;gap:8px 0;margin:0;font-size:14px}.kvb-dl dt{color:#4A4A3E}.kvb-dl dd{margin:0;text-align:right;padding-left:16px}.kvb-dl .dc{color:#2d6a3e;font-weight:700}.kvb-dl .tt{padding-top:10px;border-top:1px solid rgba(35,34,25,.1);font-weight:700;color:#232219}.kvb-dl dd.tt{font:500 30px/1 "Cormorant Garamond",serif}' +
    '.kvb-pay{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}.kvb-pay div{background:#EDE6D6;border-radius:14px;padding:11px 14px}.kvb-pay span{display:block;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#6E3D28;font-weight:700}.kvb-pay b{font:500 24px "Cormorant Garamond",serif}' +
    '.kvb-f{display:grid;gap:12px}.kvb-f label{display:grid;gap:5px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:#6E3D28;min-width:0}.kvb-f input,.kvb-f select,.kvb-f textarea{width:100%;min-width:0;font:inherit;font-size:15px;letter-spacing:0;text-transform:none;font-weight:400;color:#232219;background:#FBF8F1;border:1.5px solid rgba(35,34,25,.12);border-radius:12px;padding:13px 14px}.kvb-f input:focus,.kvb-f select:focus,.kvb-f textarea:focus{outline:none;border-color:#A24E2C;box-shadow:0 0 0 3px rgba(162,78,44,.14)}.kvb-r{display:grid;grid-template-columns:1fr 1fr;gap:12px}' +
    '.kvb-paybox{margin-top:18px;padding:18px 20px;border-radius:20px;background:#232219;color:#EDE6D6}.kvb-paybox h3{margin:0 0 4px;font:400 26px "Cormorant Garamond",serif}.kvb-paybox p{margin:0 0 14px;font-size:13px;color:rgba(237,230,214,.8)}#kvb-pp{min-height:48px}' +
    '.kvb-sep{display:flex;align-items:center;gap:12px;margin:14px 0;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#6A6A5C}.kvb-sep:before,.kvb-sep:after{content:"";flex:1;border-top:1px solid rgba(35,34,25,.12)}' +
    '.kvb-note{font-size:12px;color:#6A6A5C;margin:10px 0 0}.kvb-err{color:#b3261e;font-size:14px;margin:10px 0 0}' +
    '.kvb-done{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:14px;min-height:100%;padding-bottom:30px}.kvb-done .tick{width:64px;height:64px;border-radius:50%;background:#A24E2C;color:#EDE6D6;display:flex;align-items:center;justify-content:center;font-size:30px}.kvb-done p{margin:0;max-width:44ch;color:#4A4A3E}' +
    '.kvb-done .kvb-paybox p{color:rgba(237,230,214,.88);max-width:none}.kvb-done .kvb-paybox .kvb-note{color:rgba(237,230,214,.7)}' +
    '.kvb-load{padding:60px 0;text-align:center;color:#6A6A5C}' +
    '@media(max-width:880px){#kvb{padding:0}.kvb-sheet{grid-template-columns:1fr;height:100%;border-radius:0}.kvb-side{display:none}.kvb-months{grid-template-columns:1fr}.kvb-months .kvb-m+.kvb-m{display:none}.kvb-villas{grid-template-columns:1fr}.kvb-v{display:grid;grid-template-columns:120px 1fr}.kvb-v .ph{aspect-ratio:auto;height:100%;min-height:120px}.kvb-steps span:not(.on) em{display:none}.kvb-r{grid-template-columns:1fr}.kvb-foot{padding:14px 18px max(18px,env(safe-area-inset-bottom));gap:10px}.kvb-btn{padding:15px 22px;letter-spacing:.14em}.kvb-mini{white-space:nowrap;font-size:12px}.kvb-mini b{font-size:22px;margin-left:4px}.kvb-body,.kvb-top{padding-left:18px;padding-right:18px}}';

  function build() {
    var st_ = document.createElement('style'); st_.textContent = CSS; document.head.appendChild(st_);
    root = document.createElement('div'); root.id = 'kvb'; root.hidden = true;
    root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true');
    document.body.appendChild(root);
    root.addEventListener('click', function (e) { if (e.target.classList.contains('kvb-bd')) close(); });
    document.addEventListener('keydown', function (e) { if (st.open && e.key === 'Escape') close(); });
    new MutationObserver(function () { if (st.open) paint(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  }

  // ---- carga de datos ----
  function get(u, n) { return fetch(u + '?v=' + Date.now(), { cache: 'no-store' }).then(function (r) { if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); }).catch(function (e) { if ((n || 0) < 2) return new Promise(function (ok) { setTimeout(ok, 700); }).then(function () { return get(u, (n || 0) + 1); }); throw e; }); }
  function load() {
    if (st.loaded) return Promise.resolve();
    return Promise.all([get('/data/pricing.json'), get('/data/availability.json').catch(function () { return null; })]).then(function (a) {
      st.P = a[0]; st.A = a[1] || { villas: {} }; st.loaded = true;
    });
  }

  // ---- abrir / cerrar ----
  function open(villa) {
    if (!root) build();
    lastFocus = document.activeElement; st.open = true; root.hidden = false;
    document.documentElement.style.overflow = 'hidden'; document.body.style.overflow = 'hidden';
    st.done = null; st.hint = '';
    root.classList.add('kvb-first'); clearTimeout(st.firstT); st.firstT = setTimeout(function () { root.classList.remove('kvb-first'); }, 900);
    root.innerHTML = '<div class="kvb-bd"></div><div class="kvb-sheet"><div class="kvb-main"><div class="kvb-body"><p class="kvb-load">' + t('loading') + '</p></div></div></div>';
    st.lastStep = null;
    load().then(function () {
      if (villa && st.P.villas[villa]) { st.villa = villa; st.blocked = blockedSet(villa); st.start = st.end = null; st.step = 2; }
      else if (!st.villa) st.step = 1;
      if (!st.view) viewStart();
      paint();
    }).catch(function (e) {
      try { console.error('[kvb]', e); } catch (x) {}
      var why = e && e.message ? String(e.message).replace(/[<>&]/g, '').slice(0, 120) : '';
      root.querySelector('.kvb-body').innerHTML = '<p class="kvb-load">' + t('load_err') + '</p>' + (why ? '<p class="kvb-load" style="font-size:12px;opacity:.7">(' + why + ')</p>' : '') + '<p class="kvb-load"><a class="kvb-btn" style="display:inline-block;text-decoration:none" href="' + WA + '">WhatsApp</a></p>';
    });
    var b = root.querySelector('.kvb-bd'); if (b) b.addEventListener('click', close);
  }
  function close() {
    if (!st.open) return; st.open = false; root.hidden = true;
    document.documentElement.style.overflow = ''; document.body.style.overflow = '';
    if (lastFocus && lastFocus.focus) try { lastFocus.focus({ preventScroll: true }); } catch (e) {}
  }
  function viewStart() { var d = new Date(); st.view = { y: d.getFullYear(), m: d.getMonth() }; if (st.start) { var s = new Date(st.start * 864e5); st.view = { y: s.getUTCFullYear(), m: s.getUTCMonth() }; } }

  // ---- render ----
  function sideHtml() {
    var tt = totals(), v = st.villa && st.P.villas[st.villa];
    var recap = tt ? '<div class="kvb-recap"><small>' + esc(v.name) + ' · ' + nm(tt.n) + '</small><b>' + money(tt.direct) + '</b><span>' + fmt(st.start) + ' → ' + fmt(st.end) + '</span></div>' : '';
    return '<aside class="kvb-side" style="' + (v && v.photo ? 'background-image:url(\'' + v.photo + '\')' : (st.P.heroPhoto ? 'background-image:url(\'' + st.P.heroPhoto + '\')' : '')) + '">' +
      '<div><img class="kvb-logo" src="' + (st.P.logo || '/uploads/LOGOS%20VILLAS_Mesa%20de%20trabajo%201%20copia%207.png') + '" alt="Kali Villas"><p class="kvb-k">' + t('kicker') + '</p><h2 class="kvb-h">' + t('h_a') + ' <em>' + t('h_b') + '</em></h2>' +
      '<ul class="kvb-perks"><li><i>✓</i>' + t('perk1') + '</li><li><i>✓</i>' + t('perk2') + '</li><li><i>✓</i>' + t('perk3') + '</li></ul></div>' + recap + '</aside>';
  }
  function stepsHtml() {
    var names = [t('s1'), t('s2'), t('s3')], h = '';
    names.forEach(function (n, i) { var k = i + 1; h += (i ? '<hr>' : '') + '<span class="' + (k === st.step ? 'on' : (k < st.step ? 'ok' : '')) + '"><b>' + (k < st.step ? '✓' : k) + '</b><em style="font-style:normal">' + n + '</em></span>'; });
    return '<div class="kvb-steps">' + h + '</div>';
  }
  function paint() {
    if (!root || !st.P) return;
    var tt = totals(), body = '', foot = '';
    if (st.done) {
      if (st.done === 'wait') body = '<div class="kvb-done"><div class="tick" style="background:#6E3D28;font-size:26px">₱</div><h3 class="kvb-t" style="margin:0">' + t('wait_h') + '</h3><p>' + t('wait_p', { a: money(st.lastDep) }) + '</p>' +
        '<a class="kvb-btn" style="display:block;width:100%;max-width:460px;text-align:center;text-decoration:none" target="_blank" rel="noopener" href="' + st.payUrl + '">' + t('wait_btn', { a: money(st.lastDep) }) + '</a>' +
        '<p class="kvb-note" style="max-width:460px">' + t('wait_note') + (st.payUrl && st.payUrl.indexOf(String(st.lastDep)) < 0 ? ' ' + t('pay_type', { a: money(st.lastDep) }) : '') + '</p>' +
        '<div><a class="kvb-btn ghost" style="display:inline-block;text-decoration:none" href="' + WA + '" rel="noopener">' + t('ok_wa') + '</a> <button class="kvb-btn link" data-a="close">' + t('done') + '</button></div></div>';
      else if (st.done === 'bank') body = '<div class="kvb-done"><div class="tick">✓</div><h3 class="kvb-t" style="margin:0">' + t('bank_h') + '</h3><p>' + t('bank_p', { a: money(st.lastDep) }) + '</p>' +
        '<div><a class="kvb-btn" style="display:inline-block;text-decoration:none" href="' + WA + '" rel="noopener">' + t('ok_wa') + '</a> <button class="kvb-btn link" data-a="close">' + t('done') + '</button></div></div>';
      else body = '<div class="kvb-done"><div class="tick">✓</div><h3 class="kvb-t" style="margin:0">' + t(st.done === 'paid' ? 'paid_h' : 'ok_h') + '</h3><p>' + t(st.done === 'paid' ? 'paid_p' : 'ok_p') + '</p>' + payLinks() +
        '<div><a class="kvb-btn" style="display:inline-block;text-decoration:none" href="' + WA + '" rel="noopener">' + t('ok_wa') + '</a> <button class="kvb-btn link" data-a="close">' + t('done') + '</button></div></div>';
    } else if (st.step === 1) {
      body = '<h3 class="kvb-t">' + t('t1') + '</h3><div class="kvb-villas">' + Object.keys(st.P.villas).map(villaCard).join('') + '</div>';
      foot = '<span class="kvb-mini">' + (st.villa ? '' : t('pick_villa')) + '</span><button class="kvb-btn" data-a="next"' + (st.villa ? '' : ' disabled') + '>' + t('next') + '</button>';
    } else if (st.step === 2) {
      body = '<h3 class="kvb-t">' + t('t2') + '</h3>' + calHtml() + '<p class="kvb-hint' + (st.hint ? ' kvb-warn' : '') + '">' + (st.hint || (st.start && !st.end ? t('pick_out', { d: fmt(st.start) }) : (tt ? '' : t('pick_dates')))) + '</p>';
      foot = '<button class="kvb-btn ghost" data-a="back">' + t('back') + '</button>' + (tt ? '<span class="kvb-mini">' + nm(tt.n) + '<b>' + money(tt.direct) + '</b></span>' : '<span></span>') + '<button class="kvb-btn" data-a="next"' + (tt ? '' : ' disabled') + '>' + t('next') + '</button>';
    } else {
      body = '<h3 class="kvb-t">' + t('t3') + '</h3>' + summaryHtml(tt) + formHtml();
      foot = '<button class="kvb-btn ghost" data-a="back">' + t('back') + '</button><span></span>';
    }
    var sheet = root.querySelector('.kvb-sheet'), ob = root.querySelector('.kvb-body'), keep = ob && st.lastStep === st.step + (st.done ? 'd' : '') ? ob.scrollTop : 0;
    sheet.innerHTML = sideHtml() + '<div class="kvb-main"><div class="kvb-top">' + (st.done ? '<span></span>' : stepsHtml()) +
      '<button class="kvb-x" data-a="close" aria-label="' + t('close') + '">×</button></div><div class="kvb-body">' + body + '</div>' + (foot && !st.done ? '<div class="kvb-foot">' + foot + '</div>' : '') + '</div>';
    var nb = root.querySelector('.kvb-body'); if (nb && keep) nb.scrollTop = keep; st.lastStep = st.step + (st.done ? 'd' : '');
    root.setAttribute('aria-label', t('kicker') + ' · Kali Villas');
    wire();
  }
  function mainLink() {
    var L = (st.P.payLinks || []).filter(function (l) { return l.url; });
    var l = L.filter(function (x) { return /paypal/i.test(x.label); })[0] || L[0];
    return l ? { label: l.label, url: l.url } : null;
  }
  function linkUrl(l, amt) { return l.url.replace('{amount}', amt).replace('{currency}', st.P.currency || 'PHP'); }
  function payLinks() {
    var L = (st.P.payLinks || []).filter(function (l) { return l.url; });
    if (st.done !== 'ok' || !L.length || !st.lastDep) return '';
    var a = money(st.lastDep);
    return '<div class="kvb-paybox" style="width:100%;max-width:460px"><h3>' + t('pay_opt') + '</h3><p>' + t('pay_opt_p', { a: a }) + '</p>' +
      L.map(function (l) {
        var u = linkUrl(l, st.lastDep);
        return '<a class="kvb-btn" style="display:block;text-align:center;text-decoration:none;margin-top:8px;background:#EDE6D6;color:#6E3D28" target="_blank" rel="noopener" href="' + u + '">' + t('pay_with', { a: a, m: esc(l.label) }) + '</a>';
      }).join('') + '<p class="kvb-note" style="color:rgba(237,230,214,.7);margin-top:10px">' + t('pay_ref') + (L.some(function (l) { return l.url.indexOf('{amount}') < 0; }) ? ' ' + t('pay_type', { a: a }) : '') + '</p></div>';
  }
  function villaCard(k) {
    var v = st.P.villas[k];
    return '<button class="kvb-v' + (st.villa === k ? ' on' : '') + '" data-villa="' + k + '" aria-pressed="' + (st.villa === k) + '"><span class="ph" style="background-image:url(\'' + (v.photo || '') + '\')"><span class="ck">✓</span></span><span class="tx"><strong>' + esc(v.name) + '</strong><small>' + t(k === 'kali' ? 'studio' : 'onebr') + ' · ' + t('guests2') + '</small>' +
      '<span class="pr">' + t('price_when') + '</span><span class="dc">' + t('vs', { d: Math.round(st.P.discount * 100) }) + '</span></span></button>';
  }
  function monthHtml(y, m) {
    var first = Date.UTC(y, m, 1) / 864e5, dow = (new Date(first * 864e5).getUTCDay() + 6) % 7, days = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    var title = new Date(Date.UTC(y, m, 1)).toLocaleDateString(lang() === 'es' ? 'es-ES' : 'en-GB', { month: 'long', year: 'numeric', timeZone: 'UTC' });
    var h = '<div class="kvb-m"><h3>' + title + '</h3><div class="kvb-g">'; T[lang()].dow.forEach(function (x) { h += '<span class="kvb-w">' + x + '</span>'; });
    for (var i = 0; i < dow; i++) h += '<span></span>';
    var minN = st.P.villas[st.villa].minNights || 1, endPhase = st.start && !st.end, lim = endPhase ? maxEnd(st.start) : 0;
    for (var d = 1; d <= days; d++) {
      var n = first + d - 1, fr = free(n), dis, c = 'kvb-d';
      if (endPhase) { if (n > st.start) dis = !(n <= lim && n - st.start >= minN); else if (n < st.start) dis = !fr; else dis = true; } else dis = !fr;
      if (!fr && n >= TODAY) c += ' busy';
      if (n === st.start) c += ' s' + (st.end ? '' : ' solo'); if (n === st.end) c += ' e'; if (st.start && st.end && n > st.start && n < st.end) c += ' m';
      h += '<button type="button" class="' + c + '" data-d="' + n + '"' + (dis ? ' disabled' : '') + ' aria-label="' + fmt(n) + '">' + d + '</button>';
    }
    return h + '</div></div>';
  }
  function calHtml() {
    var v = st.view, v2 = { y: v.m === 11 ? v.y + 1 : v.y, m: (v.m + 1) % 12 };
    return '<div class="kvb-cal"><div class="kvb-nav"><button data-a="prev" aria-label="' + t('prev') + '">←</button><button data-a="nextm" aria-label="' + t('nextm') + '">→</button></div><div class="kvb-months">' + monthHtml(v.y, v.m) + monthHtml(v2.y, v2.m) + '</div>' +
      '<p class="kvb-leg"><span><i></i>' + t('l_sel') + '</span><span><i class="b"></i>' + t('l_busy') + '</span></p></div>';
  }
  function summaryHtml(tt) {
    var v = st.P.villas[st.villa];
    return '<div class="kvb-card"><p class="kvb-when">' + esc(v.name) + ' · ' + fmt(st.start, { day: 'numeric', month: 'short', timeZone: 'UTC' }) + ' → ' + fmt(st.end) + '<span>' + nm(tt.n) + ' · ' + t('guests2') + '</span></p><dl class="kvb-dl">' +
      '<dt>' + t('subtotal', { n: nm(tt.n) }) + '</dt><dd>' + money(tt.regular) + '</dd><dt class="dc">' + t('disc', { d: Math.round(st.P.discount * 100) }) + '</dt><dd class="dc">−' + money(tt.save) + '</dd><dt class="tt">' + t('total') + '</dt><dd class="tt">' + money(tt.direct) + '</dd></dl>' +
      '<div class="kvb-pay"' + (tt.rest > 0 ? '' : ' style="grid-template-columns:1fr"') + '><div><span>' + t('now') + '</span><b>' + money(tt.dep) + '</b></div>' + (tt.rest > 0 ? '<div><span>' + t('later') + '</span><b>' + money(tt.rest) + '</b></div>' : '') + '</div></div>';
  }
  var pp = function () { return st.P && st.P.paypal && st.P.paypal.clientId; };
  function formHtml() {
    return '<form class="kvb-f" id="kvb-f" novalidate><label>' + t('name') + '<input name="name" autocomplete="name" required></label>' +
      '<div class="kvb-r"><label>' + t('email') + '<input name="email" type="email" autocomplete="email" required></label><label>' + t('wa') + '<input name="whatsapp" type="tel" autocomplete="tel"></label></div>' +
      '<label>' + t('guests') + '<select name="guests"><option>1</option><option selected>2</option></select></label>' +
      '<label>' + t('msg') + '<textarea name="message" rows="2"></textarea></label><input type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;opacity:0">' +
      (!pp() && mainLink() ? '<button type="button" class="kvb-btn" style="width:100%;margin-top:6px" id="kvb-bank">' + t('bank_btn', { a: money(totals().dep) }) + '</button><p class="kvb-note" style="margin-top:8px">' + t('bank_note') + '</p><div class="kvb-sep">' + t('or') + '</div>' +
        '<button type="button" class="kvb-btn ghost" style="width:100%" id="kvb-payfirst">' + t('pay_now', { a: money(totals().dep) }) + '</button><p class="kvb-note" style="margin-top:8px">' + t('pay_note') + '</p>' :
      pp() ? '<div class="kvb-paybox"><h3>' + t('pay_h') + '</h3><p>' + t('pay_p') + '</p><div id="kvb-pp"></div></div><div class="kvb-sep">' + t('or') + '</div><button type="submit" class="kvb-btn ghost" style="width:100%" id="kvb-send">' + t('req') + '</button>'
             : '<button type="submit" class="kvb-btn" style="width:100%;margin-top:6px" id="kvb-send">' + t('send') + '</button>') +
      '<p class="kvb-note">' + t('req_note') + ' ' + t('fine') + '</p><p class="kvb-err" id="kvb-err" role="alert" hidden></p></form>';
  }

  // ---- eventos ----
  function wire() {
    var $ = function (s) { return root.querySelector(s); }, all = function (s) { return [].slice.call(root.querySelectorAll(s)); };
    all('[data-a]').forEach(function (b) { b.onclick = function () { act(b.getAttribute('data-a')); }; });
    all('[data-villa]').forEach(function (b) { b.onclick = function () { var k = b.getAttribute('data-villa'); if (k !== st.villa) { st.villa = k; st.start = st.end = null; st.blocked = blockedSet(k); st.hint = ''; } paint(); }; });
    all('.kvb-d').forEach(function (b) { b.onclick = function () { pick(+b.getAttribute('data-d')); }; });
    var bk = $('#kvb-bank');
    if (bk) bk.onclick = function () { if (!valid()) return; submit({ payment_started: 'no', pay_method: 'bank_transfer', amount_to_pay_PHP: totals().dep }, null, 'bank'); };
    var pf = $('#kvb-payfirst');
    if (pf) pf.onclick = function () {
      if (!valid()) return; var l = mainLink(), dep = totals().dep, w = null;
      try { w = window.open('about:blank', '_blank'); } catch (e) {}
      submit({ payment_started: 'yes', pay_method: l.label, deposit_to_pay_PHP: dep }, { win: w, url: linkUrl(l, dep) });
    };
    var f = $('#kvb-f'); if (f) { f.addEventListener('submit', function (e) { e.preventDefault(); submit(null); }); if (pp()) mountPayPal(); }
    var x = $('.kvb-x'); if (x && !st.focused) { st.focused = true; x.focus({ preventScroll: true }); }
  }
  function act(a) {
    if (a === 'close') { st.focused = false; close(); }
    else if (a === 'next') { if (st.step === 1 && st.villa) { st.step = 2; viewStart(); } else if (st.step === 2 && totals()) st.step = 3; paint(); }
    else if (a === 'back') { st.step = Math.max(1, st.step - 1); paint(); }
    else if (a === 'prev') { st.view = { y: st.view.m === 0 ? st.view.y - 1 : st.view.y, m: (st.view.m + 11) % 12 }; var d = new Date(); if (st.view.y * 12 + st.view.m < d.getFullYear() * 12 + d.getMonth()) st.view = { y: d.getFullYear(), m: d.getMonth() }; paint(); }
    else if (a === 'nextm') { st.view = { y: st.view.m === 11 ? st.view.y + 1 : st.view.y, m: (st.view.m + 1) % 12 }; paint(); }
  }
  function pick(n) {
    st.hint = '';
    if (!st.start || st.end || n < st.start) { st.start = n; st.end = null; }
    else if (n > st.start) { var ok = true; for (var d = st.start; d < n; d++) if (!free(d)) ok = false; if (ok) st.end = n; else { st.start = free(n) ? n : null; st.end = null; st.hint = t('busy_range'); } }
    paint();
  }

  // ---- envío y pago ----
  function formData(extra) {
    var f = root.querySelector('#kvb-f'), tt = totals(), fd = new FormData(f), v = st.P.villas[st.villa];
    fd.set('_subject', 'Direct booking · ' + v.name + ' · ' + iso(st.start) + (extra && extra.paid ? ' · DEPOSIT PAID' : ''));
    fd.set('villa', v.name); fd.set('check_in', iso(st.start)); fd.set('check_out', iso(st.end)); fd.set('nights', tt.n);
    fd.set('total_PHP', tt.direct); fd.set('deposit_PHP', tt.dep); fd.set('regular_price_PHP', tt.regular); fd.set('language', lang());
    if (extra) Object.keys(extra).forEach(function (k) { fd.set(k, extra[k]); });
    return fd;
  }
  function valid() {
    var f = root.querySelector('#kvb-f'), n = f.elements.name.value.trim(), e = f.elements.email.value.trim();
    var ok = n.length > 1 && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e);
    var err = root.querySelector('#kvb-err'); if (!ok) { err.textContent = t('fill'); err.hidden = false; } else err.hidden = true;
    return ok;
  }
  function submit(extra, pay, kind) {
    if (st.busy) return; if (!extra && !valid()) return;
    st.busy = true; var btn = root.querySelector('#kvb-send') || (kind === 'bank' ? root.querySelector('#kvb-bank') : null), err = root.querySelector('#kvb-err'); if (btn) { btn.disabled = true; btn.textContent = t('sending'); }
    return fetch(FORM_URL, { method: 'POST', body: formData(extra), headers: { Accept: 'application/json' } }).then(function (r) {
      if (!r.ok) throw new Error('http'); st.busy = false; st.lastDep = totals().dep; st.payUrl = pay && pay.url; st.done = kind || (extra && extra.paid ? 'paid' : (pay ? 'wait' : 'ok')); st.start = st.end = null; paint(); if (pay && pay.win && !pay.win.closed) pay.win.location.href = pay.url;
    }).catch(function () {
      st.busy = false; if (pay && pay.win) try { pay.win.close(); } catch (e) {}
      if (extra && extra.paid) { st.done = 'paid'; paint(); return; } // el pago ya se hizo: PayPal te avisa por email
      if (btn) { btn.disabled = false; btn.textContent = kind === 'bank' ? t('bank_btn', { a: money(totals().dep) }) : (pp() ? t('req') : t('send')); } err.textContent = t('err'); err.hidden = false;
    });
  }
  function loadPayPal() {
    if (window.paypal) return Promise.resolve();
    if (st.ppLoaded) return st.ppLoaded;
    st.ppLoaded = new Promise(function (res, rej) {
      var s = document.createElement('script');
      s.src = 'https://www.paypal.com/sdk/js?client-id=' + encodeURIComponent(st.P.paypal.clientId) + '&currency=' + encodeURIComponent(st.P.currency || 'PHP') + '&intent=capture&components=buttons';
      s.onload = res; s.onerror = function () { st.ppLoaded = false; rej(); }; document.head.appendChild(s);
    });
    return st.ppLoaded;
  }
  function mountPayPal() {
    var box = root.querySelector('#kvb-pp'); if (!box) return;
    loadPayPal().then(function () {
      if (!document.body.contains(box)) return;
      window.paypal.Buttons({
        style: { layout: 'vertical', shape: 'pill', color: 'gold', label: 'pay', height: 46 },
        onClick: function (d, a) { return valid() ? a.resolve() : a.reject(); },
        createOrder: function (d, a) {
          var tt = totals(), v = st.P.villas[st.villa];
          return a.order.create({ purchase_units: [{ description: 'Kali Villas booking · ' + v.name + ' · ' + iso(st.start) + ' → ' + iso(st.end), custom_id: v.name + ' ' + iso(st.start) + ' ' + iso(st.end),
            amount: { currency_code: st.P.currency || 'PHP', value: tt.dep.toFixed(2) } }] });
        },
        onApprove: function (d, a) {
          return a.order.capture().then(function (o) { return submit({ paid: 'yes', paypal_order_id: o.id, paypal_status: o.status, paid_PHP: totals().dep }); });
        },
        onError: function () { var err = root.querySelector('#kvb-err'); if (err) { err.textContent = t('payerr'); err.hidden = false; } }
      }).render(box);
    }).catch(function () { box.innerHTML = '<p class="kvb-note" style="color:rgba(237,230,214,.8)">' + t('payerr') + '</p>'; });
  }

  // ---- enganches en la web ----
  function hook(e) {
    try {
      var el = e.target, a = el && el.closest ? el.closest('a[href="#reservar"],a[data-kvb]') : null;
      if (!a || e.defaultPrevented || e.button > 0 || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      var v = a.getAttribute('data-kvb') || null; setTimeout(function () { try { open(v === '' || v === 'open' ? null : v); } catch (x) {} }, 0);
    } catch (err) { /* nunca debe bloquear otros enlaces */ }
  }
  window.addEventListener('click', hook, true);
  window.kvBooking = { open: open, close: close };
  document.addEventListener('DOMContentLoaded', function () {
    var h = location.hash === '#reservar', q = new URLSearchParams(location.search), auto = document.documentElement.hasAttribute('data-kvb-auto');
    if (h || auto) open(q.get('villa'));
  });
})();
