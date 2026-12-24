/* Visit counter: tells pocitadlo.php that somebody came, from which website, and whether they used a phone number, e-mail or the form.
   No cookie, no identifier. Nothing is sent when the browser asks not to be tracked, or after opening the page with ?nepocitat. */
(function () {
  var klic = 'mobilnikatr-nepocitat', q = new URLSearchParams(location.search);
  try {
    if (q.has('nepocitat')) {
      localStorage.setItem(klic, '1');
      history.replaceState(null, '', location.pathname);
      alert('Hotovo. Návštěvy z tohoto zařízení se už nebudou počítat.');
    }
    if (localStorage.getItem(klic)) return;
  } catch (e) {}
  if (navigator.doNotTrack === '1' || navigator.globalPrivacyControl || navigator.webdriver) return;
  var posli = function (udaje) {
    var d = new URLSearchParams(udaje);
    try { fetch('pocitadlo.php', { method: 'POST', body: d, keepalive: true, credentials: 'omit' }).catch(function () {}); } catch (e) {}
  };
  var web = '', nav = (performance.getEntriesByType('navigation')[0] || {}).type;
  try { web = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
  var vlastni = web.replace(/^www\./, '') === location.hostname.replace(/^www\./, '');
  if (!vlastni && nav !== 'reload' && nav !== 'back_forward')       // coming back or reloading is not a new visit
    posli({ druh: 'navsteva', web: web, reklama: q.has('gclid') || q.has('gbraid') || q.has('wbraid') ? '1' : '0', zarizeni: matchMedia('(pointer:coarse)').matches ? 'telefon' : 'pocitac' });
  var hotovo = {}, akce = function (druh) { if (!hotovo[druh]) { hotovo[druh] = 1; posli({ druh: druh }); } };     // each once per visit
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"], a[href^="mailto:"], .n-kopie');
    if (a) akce((a.getAttribute('href') || '').indexOf('tel:') === 0 ? 'telefon' : 'email');
  }, true);
  document.addEventListener('poptavka-odeslana', function () { akce('poptavka'); });
})();
