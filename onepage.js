// One-page behaviour: sticky menu with the active section, gallery lightbox,
// enquiry form (preview only), background theme switch.
(function () {
  // ---- background theme (also set early by an inline script to avoid a flash) ----
  window.nastavMenu = function (m) {
    document.documentElement.dataset.menu = m;
    localStorage.setItem('mobilnikatr-menu', m);
    if (window.zmerList) setTimeout(window.zmerList, 50);
  };
  // bar colour: hue 0–360, darkness 0 = very light … 100 = very dark (lightness 92 % … 14 %)
  window.nastavTmavostListy = function (v, hue, vlastni) {
    var h = document.documentElement, l = 92 - v * 0.78;
    hue = 105;                                                  // always the olive green of the site
    h.style.setProperty('--lista-l', l + '%');
    h.style.setProperty('--lista-hue', hue);
    if (l > 58) h.dataset.listaSvetla = ''; else delete h.dataset.listaSvetla;   // dark letters on a light bar
    if (vlastni) localStorage.setItem('mobilnikatr-lista-tmavost2', v);   // saved only when moved in the panel
    if (vlastni) { h.dataset.listaVlastni = ''; localStorage.setItem('mobilnikatr-lista-vlastni', '1'); }
  };
  window.puvodniLista = function () {
    delete document.documentElement.dataset.listaVlastni;
    localStorage.setItem('mobilnikatr-lista-vlastni', '0');
  };
  if (localStorage.getItem('mobilnikatr-lista-vlastni') !== '0') document.documentElement.dataset.listaVlastni = '';   // owner's bar colour is the default
  window.nastavTmavostListy(+(localStorage.getItem('mobilnikatr-lista-tmavost2') || 21));
  // own background colour: the rest (cards, text, lines) is derived from it
  var VLASTNI = ['--op-bg1','--op-bg2','--op-karta','--op-text','--op-text2','--op-nadpis','--op-cara','--op-pole','--op-dlazdice','--op-odkaz','--op-stin'];
  function hexRgb(h) { h = h.replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(h.substr(i, 2), 16); }); }
  function mix(a, b, t) { return 'rgb(' + a.map(function (v, i) { return Math.round(v + (b[i] - v) * t); }).join(',') + ')'; }
  // saved only when changed in the tuning panel: an ordinary visit stores nothing
  window.nastavVlastniBarvu = function (hex, neukladat) {
    if (!neukladat) localStorage.setItem('mobilnikatr-tema-barva', hex);
    var c = hexRgb(hex), W = [255, 255, 255], K = [0, 0, 0];
    // pick light or dark letters by real contrast (WCAG relative luminance)
    var lin = function (x) { x /= 255; return x <= .03928 ? x / 12.92 : Math.pow((x + .055) / 1.055, 2.4); };
    var Y = .2126 * lin(c[0]) + .7152 * lin(c[1]) + .0722 * lin(c[2]);
    var kBila = 1.05 / (Y + .05), kTmava = (Y + .05) / (.0144 + .05), tmava = kBila >= kTmava;
    var stred = Y > .12 && Y < .4;                                  // mid tones: secondary text needs more contrast
    var v = tmava
      ? [hex, mix(c, W, .05), mix(c, W, .1), '#f4f6f1', stred ? '#e6ebe1' : '#c3ccbf', '#ffffff', mix(c, W, .18), mix(c, K, .25), mix(c, W, .14), '#ffb27a', '0 10px 30px rgba(0,0,0,.3)']
      : [hex, mix(c, W, .45), mix(c, W, .7), '#1c1f19', stred ? '#2f332b' : '#55594f', '#1a2316', mix(c, K, .14), mix(c, W, .8), '#1f2a1c', '#8a3a0c', '0 8px 24px rgba(31,42,28,.12)'];
    if (document.documentElement.dataset.tema === 'vlastni') VLASTNI.forEach(function (k, i) { document.documentElement.style.setProperty(k, v[i]); });
  };
  window.nastavTema = function (t) {
    document.documentElement.dataset.tema = t;
    localStorage.setItem('mobilnikatr-tema', t);
    if (t === 'vlastni') window.nastavVlastniBarvu(localStorage.getItem('mobilnikatr-tema-barva') || '#c8cab1');
    else VLASTNI.forEach(function (k) { document.documentElement.style.removeProperty(k); });
  };
  if (document.documentElement.dataset.tema === 'vlastni') window.nastavVlastniBarvu(localStorage.getItem('mobilnikatr-tema-barva') || '#c8cab1', true);
  window.nastavGalerii = function (g) {
    document.documentElement.dataset.galerie = g;
    localStorage.setItem('mobilnikatr-galerie', g);
  };


  // ---- sticky menu: appears once the hero has scrolled away, highlights the section in view ----
  var menu = document.querySelector('.op-menu'), hero = document.querySelector('.hero');
  // real height of the fixed bar, so the hero content can start below it on phones
  var zmerList = function () { if (!menu) return; document.documentElement.style.setProperty('--vyska-listy', (menu.offsetHeight + 14) + 'px');
    document.documentElement.style.setProperty('--lista-h', menu.offsetHeight + 'px'); };
  window.zmerList = zmerList;
  addEventListener('resize', zmerList); addEventListener('load', zmerList); zmerList();
  if (menu && hero) {
    new IntersectionObserver(function (e) {
      menu.classList.toggle('videt', !e[0].isIntersecting);       // original style: bar appears after the hero
      menu.classList.toggle('nahore', e[0].isIntersecting);       // other styles: bar sits over the hero
    }, { rootMargin: '-120px 0px 0px 0px' }).observe(hero);
    var odkazy = [].slice.call(menu.querySelectorAll('nav a[href^="#"]'));
    var sekce = odkazy.map(function (a) { return document.querySelector(a.getAttribute('href')); }).filter(Boolean);
    var spy = new IntersectionObserver(function (zaznamy) {
      zaznamy.forEach(function (z) {
        if (!z.isIntersecting) return;
        odkazy.forEach(function (a) { a.classList.toggle('aktivni', a.getAttribute('href') === '#' + z.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sekce.forEach(function (s) { spy.observe(s); });
  }

  // ---- "Menu" button (style 9): opens / closes the list, closes after choosing ----
  var mt = document.querySelector('.hero .menu-tlacitko');
  if (mt) {
    var top = mt.parentNode;
    mt.addEventListener('click', function () { var o = top.classList.toggle('otevreno'); mt.setAttribute('aria-expanded', o); });
    top.querySelectorAll('nav a').forEach(function (a) { a.addEventListener('click', function () { top.classList.remove('otevreno'); mt.setAttribute('aria-expanded', 'false'); }); });
    document.addEventListener('click', function (e) { if (!top.contains(e.target)) { top.classList.remove('otevreno'); mt.setAttribute('aria-expanded', 'false'); } });
  }

  // ---- gallery lightbox ----
  var tl = [].slice.call(document.querySelectorAll('#galerie-mrizka button')), lb = document.getElementById('lightbox');
  if (tl.length && lb) {
    var im = lb.querySelector('img'), po = lb.querySelector('.popisek'), i = 0;
    var ukaz = function (n) { i = (n + tl.length) % tl.length; im.src = tl[i].querySelector('img').src; po.textContent = (i + 1) + ' / ' + tl.length; lb.classList.add('otevreno'); };
    var zavri = function () { lb.classList.remove('otevreno'); };
    tl.forEach(function (b, n) { b.onclick = function () { ukaz(n); }; });
    lb.querySelector('.zavrit').onclick = zavri;
    lb.querySelector('.predchozi').onclick = function () { ukaz(i - 1); };
    lb.querySelector('.dalsi').onclick = function () { ukaz(i + 1); };
    lb.addEventListener('click', function (e) { if (e.target === lb) zavri(); });
    addEventListener('keydown', function (e) {
      if (!lb.classList.contains('otevreno')) return;
      if (e.key === 'Escape') zavri();
      if (e.key === 'ArrowLeft') ukaz(i - 1);
      if (e.key === 'ArrowRight') ukaz(i + 1);
    });
  }

  // ---- photo strip: arrows move by one photo, counter shows which one is centred ----
  var pas = document.getElementById('pas-fotek');
  if (pas) {
    var fig = [].slice.call(pas.querySelectorAll('figure')), pocitadlo = document.getElementById('pas-pocitadlo');
    var aktualni = function () {
      var stred = pas.scrollLeft + pas.clientWidth / 2, best = 0, d = Infinity;
      fig.forEach(function (f, n) { var c = f.offsetLeft + f.offsetWidth / 2, x = Math.abs(c - stred); if (x < d) { d = x; best = n; } });
      return best;
    };
    var jdi = function (n) { n = Math.max(0, Math.min(fig.length - 1, n)); var f = fig[n];
      pas.scrollTo({ left: f.offsetLeft + f.offsetWidth / 2 - pas.clientWidth / 2, behavior: 'smooth' }); };
    var obal = pas.parentNode;
    obal.querySelector('.vlevo').onclick = function () { jdi(aktualni() - 1); };
    obal.querySelector('.vpravo').onclick = function () { jdi(aktualni() + 1); };
    pas.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); jdi(aktualni() - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); jdi(aktualni() + 1); }
    });
    var t; pas.addEventListener('scroll', function () {
      clearTimeout(t); t = setTimeout(function () { if (pocitadlo) pocitadlo.textContent = (aktualni() + 1) + ' / ' + fig.length + ' · posouvejte do stran'; }, 80);
    });
  }

  // ---- copy the e-mail address (mailto: does nothing on computers without a mail program) ----
  [].slice.call(document.querySelectorAll('.n-kopie')).forEach(function (b) {
    var stav = b.parentNode.querySelector('[role="status"]'), odkaz = b.parentNode.querySelector('a'), cas;
    var rekni = function (t, ok) {
      stav.textContent = t; b.classList.toggle('hotovo', ok);
      clearTimeout(cas); cas = setTimeout(function () { stav.textContent = ''; b.classList.remove('hotovo'); }, 2500);
    };
    var nahradne = function () {                                // older browsers: select the address and copy the selection
      var vyber = getSelection(), r = document.createRange(), ok = false;
      r.selectNodeContents(odkaz); vyber.removeAllRanges(); vyber.addRange(r);
      try { ok = document.execCommand('copy'); } catch (e) {}
      if (ok) { vyber.removeAllRanges(); rekni('Zkopírováno', true); } else rekni('Adresa je označená', false);   // stays selected for Ctrl+C
    };
    b.addEventListener('click', function () {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(b.dataset.kopie).then(function () { rekni('Zkopírováno', true); }, nahradne);
      else nahradne();
    });
  });

  // ---- enquiry form: sends through odeslat.php on the real site (data-odesila); the preview only says so ----
  var f = document.getElementById('poptavka-formular');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var h = document.getElementById('hlaska');
    if (f.web.value) return;                                   // honeypot filled = bot
    var rekni = function (t) { h.textContent = t; h.classList.add('videt'); };
    if (!f.jmeno.value.trim() || !f.telefon.value.trim()) {
      rekni('Vyplňte prosím jméno a telefon.');
      (f.jmeno.value.trim() ? f.telefon : f.jmeno).focus();
      return;
    }
    if (!('odesila' in f.dataset)) { rekni('Toto je náhled webu – formulář zatím nic neodesílá. Zavolejte prosím na 777 683 851.'); return; }
    var tl = f.querySelector('button[type="submit"]');
    tl.disabled = true; rekni('Odesíláme…');
    fetch(f.getAttribute('action'), { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (o) { if (!o.ok) throw 0; f.reset(); document.dispatchEvent(new Event('poptavka-odeslana')); rekni('Děkujeme, poptávka je odeslaná. Ozveme se vám na uvedené telefonní číslo.'); })
      .catch(function () { rekni('Poptávku se nepodařilo odeslat. Zavolejte prosím na 777 683 851.'); })
      .then(function () { tl.disabled = false; });
  });
})();

// ---- videos: clips play muted while on screen, click opens a full-screen player, silent until the visitor turns the sound on ----
(function () {
  var karty = [].slice.call(document.querySelectorAll('.video-karta'));
  var okno = document.getElementById('video-okno');
  if (!karty.length || !okno) return;
  var klid = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hraj = function (v, ano) { if (ano) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); };
  if (!klid && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (z) {
      z.forEach(function (e) { hraj(e.target.querySelector('video'), e.isIntersecting && !okno.classList.contains('otevreno')); });
    }, { threshold: 0.35 });
    karty.forEach(function (k) { io.observe(k); });
  }
  var ov = okno.querySelector('video'), po = okno.querySelector('.popisek'), i = 0;
  var ukaz = function (n) {
    i = (n + karty.length) % karty.length;
    var k = karty[i], src = k.querySelector('source').getAttribute('src');
    ov.poster = k.querySelector('video').getAttribute('poster');
    ov.src = src;
    po.innerHTML = '';
    var b = document.createElement('strong'); b.textContent = k.querySelector('figcaption strong').textContent; po.appendChild(b);
    var s = document.createElement('span'); s.textContent = (i + 1) + ' / ' + karty.length; po.appendChild(s);
    okno.classList.add('otevreno');
    karty.forEach(function (x) { x.querySelector('video').pause(); });
    var p = ov.play(); if (p && p.catch) p.catch(function () {});
  };
  var zavri = function () {
    ov.pause(); ov.removeAttribute('src'); ov.load(); okno.classList.remove('otevreno');
    if (!klid) karty.forEach(function (k) { var r = k.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight) hraj(k.querySelector('video'), true); });
    var t = karty[i].querySelector('.vk-play'); if (t) t.focus({ preventScroll: true });
  };
  karty.forEach(function (k, n) { k.addEventListener('click', function () { ov.muted = true; ov.volume = .5; ukaz(n); }); });   // always opens silent; next / previous keep the visitor's choice
  okno.querySelector('.zavrit').onclick = function (e) { e.stopPropagation(); zavri(); };
  okno.querySelector('.predchozi').onclick = function (e) { e.stopPropagation(); ukaz(i - 1); };
  okno.querySelector('.dalsi').onclick = function (e) { e.stopPropagation(); ukaz(i + 1); };
  okno.addEventListener('click', function (e) { if (e.target === okno) zavri(); });
  ov.addEventListener('ended', function () { ukaz(i + 1); });
  addEventListener('keydown', function (e) {
    if (!okno.classList.contains('otevreno')) return;
    if (e.key === 'Escape') zavri();
    else if (e.key === 'ArrowRight') ukaz(i + 1);
    else if (e.key === 'ArrowLeft') ukaz(i - 1);
  });
})();
