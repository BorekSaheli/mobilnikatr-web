"""Generates the sub-pages of the redesigned mobilnikatr.cz in the style of the new home page.
Content comes from the original site (sluzby/info/cenik/formular/kontakt/fotogalerie/GDPR)."""
OUT = '/Users/borek/mobilnikatr-nahledy/'
FOTO = 'https://mobilnikatr.cz/images/'
UVOD = 'nahled-5-velka-3d-pila.html'
# the site is one scrolling page now: menu items jump to its sections
MENU = [(UVOD, 'Úvod'), (UVOD + '#sluzby', 'Služby a ceny'), (UVOD + '#info', 'Technické info'),
        (UVOD + '#galerie', 'Fotky a videa'), (UVOD + '#kontakt', 'Kontakt')]
TEL = '<a href="tel:+420777683851">777 683 851</a>'


def stranka(soubor, titulek, mini, h1, perex, foto, obsah, skript=''):
    menu = ''.join(f'<a href="{h}"{" class=\"aktivni\"" if h == soubor else ""}>{t}</a>' for h, t in MENU)
    menu_pata = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in MENU)
    html = f'''<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulek} | Mobilní katr – Zdeněk Novotný</title>
<link rel="stylesheet" href="styl.css?v=5">
</head>
<body>
<header class="hero">
  <img class="hero-photo" src="{FOTO}{foto}" alt="">
  <div class="hero-in">
    <div class="lista">
      <a class="znacka" href="{UVOD}"><img src="nazev-svetly.svg?v=1" alt="Mobilní katr – Zdeněk Novotný"></a>
      <nav class="menu" aria-label="Hlavní menu">{menu}</nav>
    </div>
    <div class="titulek">
      <p class="nadpis-mini">{mini}</p>
      <h1>{h1}</h1>
      <p>{perex}</p>
    </div>
  </div>
  <div id="pila3d" data-vyska="12" data-posun="0" data-extra="4" data-zuby="16" aria-hidden="true"></div>
</header>
<div class="pas"></div>
<main>
{obsah}
</main>
<footer>
  <div class="wrap">
    <div>
      <img src="nazev-svetly.svg?v=1" alt="Mobilní katr – Zdeněk Novotný">
      <div>Pořez kulatiny mobilním katrem, energetická štěpka a zpracování dřeva. Od roku 1999.</div>
    </div>
    <div>
      <h4>Kontakt</h4>
      Mobil: {TEL}<br>Telefon: <a href="tel:+420569452743">569 452 743</a><br>
      <a href="mailto:novotny@mobilnikatr.cz">novotny@mobilnikatr.cz</a><br>
      Dolní 419, 582 91 Světlá nad Sázavou
    </div>
    <div>
      <h4>Stránky</h4>
      <ul style="list-style:none;margin:0;padding:0">{menu_pata}</ul>
    </div>
    <div class="male">Zdeněk Novotný · IČ 45951438 · plátce DPH · zapsán v živnostenském rejstříku · <a href="gdpr.html">Ochrana osobních údajů (GDPR)</a></div>
  </div>
</footer>
<script type="importmap">{{"imports":{{"three":"./knihovny/three/three.module.min.js","three/addons/":"./knihovny/three/"}}}}</script>
<script type="module" src="pila3d.js?v=18"></script>
{skript}
</body>
</html>
'''
    open(OUT + soubor, 'w').write(html)


CTA = f'''<section class="cta"><div class="wrap">
  <div><h2>Potřebujete nařezat dřevo?</h2><p>Zavolejte nebo pošlete krátkou poptávku – ozveme se vám zpět.</p></div>
  <div class="tlacitka"><a class="btn" href="tel:+420777683851">📞 777 683 851</a><a class="btn obrys" href="{UVOD}#poptavka">Domluvit pořez</a></div>
</div></section>'''

# ---------------------------------------------------------------- služby
stranka('sluzby.html', 'Nabízené služby', 'Co pro vás uděláme', 'Nabízené služby',
        'Pořez kulatiny přímo u vás, energetická štěpka a další práce se dřevem.', 'foto9.jpg', f'''
<section class="sekce"><div class="wrap">
  <h2>Naše služby</h2>
  <p class="uvod">Přijedeme s mobilním katrem až k vám a vše zpracujeme na místě.</p>
  <div class="karty">
    <article class="karta"><img src="{FOTO}foto3.jpg" alt="Mobilní katr při pořezu">
      <div class="obsah"><h3>Pořez kulatiny mobilním katrem u zákazníka</h3><ul>
        <li>délka kmene do 10 m</li>
        <li>maximální průměr kmene 100 cm</li>
        <li>jakýkoliv sortiment včetně hranění</li>
        <li>zpracováváme i tvrdé dřevo</li>
        <li>doprava stroje na místo pořezu zdarma</li></ul></div></article>
    <article class="karta"><img src="{FOTO}foto4.jpg" alt="Energetická štěpka">
      <div class="obsah"><h3>Zpracování těžebních zbytků</h3><ul>
        <li>výroba zelené ekologické štěpky pro spalování v elektrárnách – označení O2</li>
        <li>nákup a prodej štěpky</li>
        <li>úklid mýtiny po těžbě</li></ul></div></article>
    <article class="karta"><img src="{FOTO}foto1.jpg" alt="Hotové řezivo">
      <div class="obsah"><h3>Další služby</h3><ul>
        <li>kvalitní sušení truhlářského řeziva v kondenzační sušárně – do délky 4 m</li>
        <li>strojní krácení a štípání palivového dřeva (možné u domu i v lese)</li>
        <li>pronájem strojů</li></ul></div></article>
  </div>
</div></section>
<section class="sekce bila"><div class="wrap">
  <h2>Co z vaší kulatiny nařežeme</h2>
  <p class="uvod">Řezivo nařežeme přesně na rozměry, které potřebujete.</p>
  <div class="chips"><span>Trámy</span><span>Krokve</span><span>Hranoly</span><span>Fošny</span><span>Prkna</span><span>Latě</span><span>Hraněné řezivo</span><span>Tvrdé dřevo</span></div>
</div></section>
{CTA}''')

# ---------------------------------------------------------------- technické info
stranka('technicke-info.html', 'Technické informace', 'Než přijedeme', 'Technické informace',
        'Co katr potřebuje a jak se na pořez připravit, abychom mohli hned začít.', 'foto3.jpg', f'''
<section class="sekce"><div class="wrap">
  <h2>Parametry pořezu</h2>
  <p class="uvod">Co zvládneme nařezat přímo u vás.</p>
  <div class="parametry">
    <div class="parametr"><b>10 m</b><span>max. délka kmene</span></div>
    <div class="parametr"><b>100 cm</b><span>maximální průměr kmene</span></div>
    <div class="parametr"><b>1,5–2,5 kWh</b><span>průměrná spotřeba na 1 m³ kulatiny (v hrubém stavu)</span></div>
    <div class="parametr"><b>380 V</b><span>třífázová přípojka, jistič min. 20 A</span></div>
  </div>
</div></section>
<section class="sekce bila"><div class="wrap dve">
  <div>
    <h2>Připojení k elektrické síti</h2>
    <p class="uvod">Pro pořez kulatiny mobilním katrem potřebujeme:</p>
    <ul class="seznam">
      <li>přípojku třífázového proudu 380 V</li>
      <li>jistič 20 A s motorovou charakteristikou označený písmenem D, nebo jakýkoliv jistič 25 A</li>
      <li>průměrná spotřeba stroje je 1,5–2,5 kWh na 1 m³ kulatiny (v hrubém stavu)</li>
    </ul>
  </div>
  <div>
    <h2>Jak se připravit na pořez</h2>
    <p class="uvod">Když bude vše nachystané, začneme hned po příjezdu.</p>
    <ol class="kroky">
      <li>Rovné místo pro postavení katru s dobrým příjezdem.</li>
      <li>Kulatinu složenou tak, aby šla dobře navalit na katr.</li>
      <li>Místo, kam budeme skládat hotové řezivo.</li>
      <li>Přípojku 380 V s jističem 20 A (charakteristika D) nebo 25 A.</li>
      <li>Seznam, jaké řezivo a v jakých rozměrech chcete.</li>
    </ol>
  </div>
</div></section>
{CTA}''')

# ---------------------------------------------------------------- ceník
stranka('cenik.html', 'Ceník', 'Kolik to stojí', 'Ceník',
        'Férové ceny, věrnostní slevy a doprava stroje zdarma.', 'foto1.jpg', f'''
<section class="sekce"><div class="wrap dve">
  <div class="cena">
    <b>Ceník pořezu kulatiny</b>
    <div class="velka">od 1&nbsp;100 Kč/m³</div>
    <ul class="seznam">
      <li>poskytujeme věrnostní slevy na opakovaný pořez</li>
      <li>doprava stroje na místo pořezu je zdarma</li>
      <li>pro aktuální ceník volejte, prosím, {TEL}, nebo nás kontaktujte prostřednictvím <a href="poptavka.html">poptávkového formuláře</a></li>
    </ul>
  </div>
  <div class="cena" style="border-color:var(--zelena)">
    <b>Ceník úklidu po těžbě</b>
    <div class="velka" style="color:var(--zelena)">za těžební zbytky</div>
    <ul class="seznam">
      <li>za úklid mýtiny si odvezeme těžební zbytky</li>
      <li>ze zbytků vyrobíme energetickou štěpku O2</li>
    </ul>
  </div>
</div></section>
<section class="sekce bila"><div class="wrap">
  <h2>Na co se můžete spolehnout</h2>
  <p class="uvod">Za svou práci ručíme.</p>
  <div class="parametry">
    <div class="parametr"><b>od 1999</b><span>zkušenosti s pořezem</span></div>
    <div class="parametr"><b>0 Kč</b><span>doprava stroje na místo</span></div>
    <div class="parametr"><b>100 %</b><span>nespokojenost = pořez zdarma</span></div>
  </div>
  <p class="pozn" style="margin-top:18px">Cena za m³ v náhledu zatím chybí (žlutě označené místo) – doplní se podle skutečného ceníku.</p>
</div></section>
{CTA}''')

# ---------------------------------------------------------------- poptávka
stranka('poptavka.html', 'Poptávkový formulář', 'Nezávazná poptávka', 'Domluvit pořez',
        'Vyplňte pár údajů a ozveme se vám na uvedené telefonní číslo.', 'foto2.jpg', f'''
<section class="sekce"><div class="wrap dve">
  <form class="poptavka" id="poptavka" novalidate>
    <label><span>Jméno / název firmy <span class="povinne">*</span></span><input name="jmeno" required autocomplete="name"></label>
    <label><span>Telefonní číslo <span class="povinne">*</span></span><input name="telefon" type="tel" required autocomplete="tel"></label>
    <label class="cela"><span>Místo pořezu (obec, okres)</span><input name="misto"></label>
    <label><span>Přibližný objem kulatiny</span><span class="jednotka"><input name="objem" inputmode="decimal"> m³</span></label>
    <label><span>Nejzazší termín pořezu</span><input name="termin"></label>
    <label class="cela"><span>Dotaz / poznámka</span><textarea name="poznamka" rows="5"></textarea></label>
    <input class="hp" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p class="cela souhlas-info">Údaje z formuláře použijeme jen k vyřízení vaší poptávky. Podrobnosti najdete v <a href="gdpr.html">zásadách ochrany osobních údajů</a>.</p>
    <div class="cela"><button class="btn" type="submit">Odeslat poptávku</button> <span class="pozn" style="white-space:nowrap">&nbsp; <span class="povinne">*</span> povinný údaj</span></div>
    <div class="hlaska" id="hlaska" role="status"></div>
  </form>
  <div>
    <h2>Raději zavoláte?</h2>
    <p class="uvod">Domluvíme se rovnou po telefonu.</p>
    <p><a class="btn" href="tel:+420777683851">📞 777 683 851</a></p>
    <p class="pozn">Po odeslání formuláře se vám ozveme na vámi uvedené telefonní číslo.</p>
    <h2 style="margin-top:34px">Co se hodí uvést</h2>
    <ul class="seznam">
      <li>kolik je zhruba kulatiny a jak je dlouhá</li>
      <li>jaké řezivo potřebujete (trámy, fošny, prkna…)</li>
      <li>kde se bude řezat a jak je to místo přístupné</li>
    </ul>
  </div>
</div></section>''', skript='''<script>
  // preview only: nothing is sent anywhere yet (needs a server-side handler)
  document.getElementById('poptavka').addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target, h = document.getElementById('hlaska');
    if (f.web.value) return;                       // honeypot filled = bot
    if (!f.jmeno.value.trim() || !f.telefon.value.trim()) {
      h.textContent = 'Vyplňte prosím jméno a telefon.';
    } else {
      h.textContent = 'Toto je náhled webu – formulář zatím nic neodesílá. Zavolejte prosím na 777 683 851.';
    }
    h.classList.add('videt');
  });
</script>''')

# ---------------------------------------------------------------- kontakt
stranka('kontakt.html', 'Kontakt', 'Jsme tu pro vás', 'Kontakt',
        'Zavolejte, napište nebo nás najděte ve Světlé nad Sázavou.', 'foto11.jpg', f'''
<section class="sekce"><div class="wrap">
  <div class="kontakt-karty">
    <div class="karta"><div class="obsah"><h3>Mobil</h3><a class="velky" href="tel:+420777683851">777 683 851</a></div></div>
    <div class="karta"><div class="obsah"><h3>Telefon</h3><a class="velky" href="tel:+420569452743">569 452 743</a></div></div>
    <div class="karta"><div class="obsah"><h3>E-mail</h3><a class="velky" style="font-size:19px" href="mailto:novotny@mobilnikatr.cz?subject=MOBILNI%20KATR%20-%20Zdenek%20Novotny">novotny@mobilnikatr.cz</a></div></div>
  </div>
</div></section>
<section class="sekce bila"><div class="wrap dve">
  <div>
    <h2>Kontaktní údaje</h2>
    <ul class="seznam">
      <li><b>Podnikatel:</b> Zdeněk Novotný</li>
      <li><b>IČ:</b> 45951438</li>
      <li><b>Místo podnikání:</b> Dolní 419, 582 91 Světlá nad Sázavou</li>
      <li><b>GDPR:</b> <a href="gdpr.html">prohlášení o ochraně osobních údajů</a></li>
    </ul>
    <p style="margin-top:22px"><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query=Doln%C3%AD%20419%2C%20582%2091%20Sv%C4%9Btl%C3%A1%20nad%20S%C3%A1zavou" target="_blank" rel="noopener">Zobrazit na Google Maps</a></p>
  </div>
  <div>
    <h2>Domluvte si pořez</h2>
    <p class="uvod">Nejrychleji to vyřešíme po telefonu, nebo nám pošlete poptávku.</p>
    <p><a class="btn" href="tel:+420777683851">📞 Zavolat</a> <a class="btn obrys" style="color:var(--zelena)" href="poptavka.html">Poslat poptávku</a></p>
  </div>
</div></section>''')

# ---------------------------------------------------------------- fotogalerie
fotky = ['foto9.jpg', 'foto2.jpg', 'foto1.jpg', 'foto4.jpg', 'foto5.jpg', 'foto6.jpg', 'foto7.jpg', 'foto8.jpg', 'foto10.jpg', 'foto11.jpg']
galerie = ''.join(f'<button type="button" data-i="{i}"><img src="{FOTO}{f}" alt="Fotografie {i + 1}" loading="lazy"></button>' for i, f in enumerate(fotky))
stranka('fotogalerie.html', 'Fotogalerie', 'Z naší práce', 'Fotogalerie',
        'Mobilní katr, kulatina, řezivo, štěpka a technika, se kterou pracujeme.', 'foto10.jpg', f'''
<section class="sekce"><div class="wrap">
  <div class="galerie" id="galerie">{galerie}</div>
</div></section>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Fotografie">
  <img alt=""><button class="zavrit" aria-label="Zavřít">×</button>
  <button class="predchozi" aria-label="Předchozí">‹</button><button class="dalsi" aria-label="Další">›</button>
  <div class="popisek"></div>
</div>
{CTA}''', skript='''<script>
  (function () {
    var tl = [].slice.call(document.querySelectorAll('#galerie button')), lb = document.getElementById('lightbox'),
        im = lb.querySelector('img'), po = lb.querySelector('.popisek'), i = 0;
    function ukaz(n) { i = (n + tl.length) % tl.length; im.src = tl[i].querySelector('img').src; po.textContent = (i + 1) + ' / ' + tl.length; lb.classList.add('otevreno'); }
    tl.forEach(function (b, n) { b.onclick = function () { ukaz(n); }; });
    lb.querySelector('.zavrit').onclick = function () { lb.classList.remove('otevreno'); };
    lb.querySelector('.predchozi').onclick = function () { ukaz(i - 1); };
    lb.querySelector('.dalsi').onclick = function () { ukaz(i + 1); };
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.classList.remove('otevreno'); });
    addEventListener('keydown', function (e) {
      if (!lb.classList.contains('otevreno')) return;
      if (e.key === 'Escape') lb.classList.remove('otevreno');
      if (e.key === 'ArrowLeft') ukaz(i - 1);
      if (e.key === 'ArrowRight') ukaz(i + 1);
    });
  })();
</script>''')

# ---------------------------------------------------------------- GDPR (rewritten to cover the information required by Art. 13 GDPR)
stranka('gdpr.html', 'Ochrana osobních údajů', 'GDPR', 'Ochrana osobních údajů',
        'Jak zacházíme s vašimi osobními údaji. Platné od 24. 12. 2026.', 'foto1.jpg', '''
<section class="sekce"><div class="wrap"><div class="pravni">
<p>Vážíme si vaší důvěry. Na této stránce najdete srozumitelně a na jednom místě, jaké osobní údaje zpracováváme, proč, jak dlouho a jaká máte práva. Řídíme se Nařízením Evropského parlamentu a Rady (EU) 2016/679 (obecné nařízení o ochraně osobních údajů, „GDPR“) a zákonem č. 110/2019 Sb., o zpracování osobních údajů.</p>

<h2>1. Kdo je správce</h2>
<p>Správcem osobních údajů je <b>Zdeněk Novotný</b>, fyzická osoba podnikající, IČ 45951438, se sídlem Dolní 419, 582 91 Světlá nad Sázavou, zapsaná v živnostenském rejstříku (dále „my“).</p>
<p>Ve všech věcech ochrany osobních údajů nás kontaktujte na e-mailu <a href="mailto:novotny@mobilnikatr.cz">novotny@mobilnikatr.cz</a>, na telefonu <a href="tel:+420777683851">777 683 851</a> nebo písemně na adrese sídla. Pověřence pro ochranu osobních údajů jmenovaného nemáme, zákon nám to neukládá.</p>

<h2>2. Jaké údaje zpracováváme, proč a jak dlouho</h2>
<div class="tabulka"><table>
<thead><tr><th>Účel</th><th>Údaje</th><th>Právní základ</th><th>Jak dlouho</th></tr></thead>
<tbody>
<tr><td data-l="Účel"><b>Vyřízení poptávky</b> – když nám zavoláte, napíšete e-mail nebo vyplníte formulář</td><td data-l="Údaje">jméno, telefon, e-mail, místo pořezu, popis zakázky a další údaje, které nám sami sdělíte</td><td data-l="Právní základ">jednání o smlouvě na vaši žádost – čl. 6 odst. 1 písm. b) GDPR</td><td data-l="Jak dlouho">do vyřízení poptávky; pokud zakázka nevznikne, nejpozději 1 rok od posledního kontaktu</td></tr>
<tr><td data-l="Účel"><b>Provedení zakázky</b> – domluva termínu, příjezd, pořez, komunikace</td><td data-l="Údaje">jméno, telefon, e-mail, adresa místa pořezu</td><td data-l="Právní základ">plnění smlouvy – čl. 6 odst. 1 písm. b) GDPR</td><td data-l="Jak dlouho">po dobu trvání zakázky</td></tr>
<tr><td data-l="Účel"><b>Vystavení a uchování dokladů</b></td><td data-l="Údaje">jméno, adresa, u podnikatelů IČ a DIČ, údaje o zakázce a platbě</td><td data-l="Právní základ">splnění právní povinnosti – čl. 6 odst. 1 písm. c) GDPR (daňové a účetní předpisy)</td><td data-l="Jak dlouho">po dobu, kterou nám ukládají daňové a účetní předpisy (zpravidla 10 let)</td></tr>
<tr><td data-l="Účel"><b>Vyřízení reklamací a ochrana našich nároků</b></td><td data-l="Údaje">údaje o zakázce a vzájemná komunikace</td><td data-l="Právní základ">oprávněný zájem – čl. 6 odst. 1 písm. f) GDPR</td><td data-l="Jak dlouho">po dobu promlčecí lhůty, zpravidla 3 roky od dokončení zakázky</td></tr>
<tr><td data-l="Účel"><b>Provoz a zabezpečení webu</b></td><td data-l="Údaje">IP adresa, typ prohlížeče, datum a čas návštěvy (technické záznamy serveru)</td><td data-l="Právní základ">oprávněný zájem – čl. 6 odst. 1 písm. f) GDPR</td><td data-l="Jak dlouho">krátkodobě podle nastavení poskytovatele webhostingu</td></tr>
</tbody></table></div>
<p>Zpracováváme jen údaje, které ke každému účelu opravdu potřebujeme. Poskytnutí údajů je dobrovolné, bez kontaktu na vás ale nemůžeme poptávku vyřídit ani zakázku provést. Údaje u nás nepodléhají automatizovanému rozhodování ani profilování. Nezasíláme obchodní sdělení ani newslettery.</p>

<h2>3. Cookies a podobné technologie</h2>
<p>Web <b>nepoužívá cookies</b> ani analytické a reklamní nástroje jiných firem (například Google Analytics nebo Facebook Pixel). Proto po vás nežádáme souhlas s cookies.</p>
<p><b>Počítadlo návštěv.</b> Abychom věděli, zda web někomu slouží, počítáme na vlastním webu návštěvy. Ukládáme jen týdenní součty: kolik návštěv bylo který den, z jakého webu přišly (například z vyhledávače), zda šlo o telefon nebo počítač a kolikrát někdo klepl na telefonní číslo nebo e-mail či odeslal poptávku. Do počítadla <b>neukládáme IP adresu</b> ani nic, podle čeho by šlo poznat konkrétního člověka, a do vašeho zařízení nic nezapisujeme. Součty uchováváme nejdéle 60 týdnů a nikomu je nepředáváme. Když máte v prohlížeči zapnutý požadavek „Nesledovat“ (Do Not Track nebo Global Privacy Control), vaši návštěvu nepočítáme. Počítání můžete vypnout i sami otevřením odkazu <a href="https://mobilnikatr.cz/?nepocitat">mobilnikatr.cz/?nepocitat</a>. Tato volba se pak uloží jen do vašeho prohlížeče.</p>
<p>Když si na webu sami zvolíte jazyk, uloží se tato volba do úložiště vašeho prohlížeče (localStorage), abyste ji nemuseli zadávat při každé návštěvě. Zůstává jen ve vašem zařízení, nám ani nikomu jinému se neodesílá a kdykoli ji smažete vymazáním dat webu v prohlížeči. Bez vaší volby se neukládá nic.</p>
<p>Odkaz „Zobrazit na Google Maps“ vede na web společnosti Google. Ta zpracovává údaje podle vlastních zásad, teprve když odkaz otevřete.</p>

<h2>4. Komu údaje předáváme</h2>
<p>Vaše údaje neprodáváme ani je nepředáváme za účelem reklamy. Přístup k nim mohou mít jen:</p>
<ul>
<li>poskytovatel webhostingu a e-mailových služeb, který pro nás provozuje web a schránku,</li>
<li>účetní nebo daňový poradce, pokud jej využíváme pro vedení účetnictví a daní,</li>
<li>orgány veřejné moci (například finanční úřad), pokud nám to ukládá zákon.</li>
</ul>
<p>Se zpracovateli máme uzavřené smlouvy, které je zavazují údaje chránit a používat jen podle našich pokynů.</p>

<h2>5. Jak údaje chráníme</h2>
<p>Údaje uchováváme v zabezpečených zařízeních a účtech chráněných heslem. Přístup k nim máme jen my a osoby, které je nezbytně potřebují pro výše uvedené účely. Po uplynutí doby zpracování údaje smažeme nebo skartujeme.</p>

<h2>6. Vaše práva</h2>
<p>V souvislosti se zpracováním osobních údajů máte tato práva:</p>
<ul>
<li><b>právo na přístup</b> – zjistit, zda a jaké údaje o vás zpracováváme, a dostat jejich kopii (čl. 15 GDPR),</li>
<li><b>právo na opravu</b> nepřesných nebo doplnění neúplných údajů (čl. 16 GDPR),</li>
<li><b>právo na výmaz</b> – pokud údaje už nepotřebujeme nebo je zpracováváme neoprávněně (čl. 17 GDPR),</li>
<li><b>právo na omezení zpracování</b> – například po dobu, než ověříme přesnost údajů (čl. 18 GDPR),</li>
<li><b>právo na přenositelnost</b> údajů, které jste nám poskytl(a) pro uzavření smlouvy, v běžném strojově čitelném formátu (čl. 20 GDPR),</li>
<li><b>právo podat stížnost</b> u dozorového úřadu: Úřad pro ochranu osobních údajů, Pplk. Sochora 27, 170 00 Praha 7, <a href="https://uoou.gov.cz" target="_blank" rel="noopener">uoou.gov.cz</a>.</li>
</ul>
<div class="namitka"><h3>Právo vznést námitku</h3><p>Údaje, které zpracováváme na základě <b>oprávněného zájmu</b> (reklamace a ochrana nároků, provoz a zabezpečení webu), můžete kdykoli napadnout námitkou podle čl. 21 GDPR. Stačí nám napsat nebo zavolat. Údaje pak pro tento účel přestaneme zpracovávat, ledaže prokážeme závažné oprávněné důvody nebo je potřebujeme pro právní nároky.</p></div>
<p>Svá práva můžete uplatnit e-mailem, telefonicky nebo písemně na kontaktech uvedených v bodě 1. Odpovíme bez zbytečného odkladu, nejpozději do jednoho měsíce. Vyřízení je zdarma. Abychom údaje nevydali někomu jinému, můžeme vás požádat o ověření totožnosti.</p>

<h2>7. Změny těchto zásad</h2>
<p>Zásady můžeme upravit, například když změníme způsob zpracování nebo poskytovatele služeb. Aktuální znění najdete vždy na této stránce.</p>
<p><b>Tyto zásady platí od 24. 12. 2026.</b></p>
</div></div></section>''')

print('ok')
