"""Generates the sub-pages of the redesigned mobilnikatr.cz in the style of the new home page.
Content comes from the original site (sluzby/info/cenik/formular/kontakt/fotogalerie/GDPR)."""
OUT = '/Users/borek/mobilnikatr-nahledy/'
FOTO = 'https://mobilnikatr.cz/images/'
UVOD = 'nahled-5-velka-3d-pila.html'
# the site is one scrolling page now: menu items jump to its sections
MENU = [(UVOD, 'Úvod'), (UVOD + '#sluzby', 'Služby'), (UVOD + '#cenik', 'Ceník'), (UVOD + '#info', 'Technické info'),
        (UVOD + '#galerie', 'Fotogalerie'), (UVOD + '#poptavka', 'Poptávka'), (UVOD + '#kontakt', 'Kontakt')]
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
<link rel="stylesheet" href="styl.css?v=2">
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
      Čapkova 487, 582 91 Světlá nad Sázavou
    </div>
    <div>
      <h4>Stránky</h4>
      <ul style="list-style:none;margin:0;padding:0">{menu_pata}</ul>
    </div>
    <div class="male">Zdeněk Novotný · IČ 45951438 · <a href="gdpr.html">Ochrana osobních údajů (GDPR)</a></div>
  </div>
</footer>
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}}}</script>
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
        <li>délka kmene 13 m, po dohodě i delší</li>
        <li>maximální průměr kmene 60 cm</li>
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
    <div class="parametr"><b>13 m</b><span>délka kmene, po dohodě i delší</span></div>
    <div class="parametr"><b>60 cm</b><span>maximální průměr kmene</span></div>
    <div class="parametr"><b>4 kWh</b><span>průměrná spotřeba na 1 m³ kulatiny (v hrubém stavu)</span></div>
    <div class="parametr"><b>380 V</b><span>třífázová přípojka</span></div>
  </div>
</div></section>
<section class="sekce bila"><div class="wrap dve">
  <div>
    <h2>Připojení k elektrické síti</h2>
    <p class="uvod">Pro pořez kulatiny mobilním katrem potřebujeme:</p>
    <ul class="seznam">
      <li>přípojku třífázového proudu 380 V</li>
      <li>jistič 16 A s motorovou charakteristikou označený písmenem D, nebo jakýkoliv jistič 25 A</li>
      <li>průměrná spotřeba stroje je 4 kWh na 1 m³ kulatiny (v hrubém stavu)</li>
    </ul>
  </div>
  <div>
    <h2>Jak se připravit na pořez</h2>
    <p class="uvod">Když bude vše nachystané, začneme hned po příjezdu.</p>
    <ol class="kroky">
      <li>Rovné místo pro postavení katru s dobrým příjezdem.</li>
      <li>Kulatinu složenou tak, aby šla dobře navalit na katr.</li>
      <li>Místo, kam budeme skládat hotové řezivo.</li>
      <li>Přípojku 380 V s jističem 16 A (charakteristika D) nebo 25 A.</li>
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
    <div class="velka">od <span class="doplnit">___</span> Kč/m³</div>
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
    <label class="cela souhlas"><input type="checkbox" name="gdpr" required> <span>Seznámil(a) jsem se se zásadami <a href="gdpr.html">ochrany osobních údajů</a>.</span></label>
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
    if (!f.jmeno.value.trim() || !f.telefon.value.trim() || !f.gdpr.checked) {
      h.textContent = 'Vyplňte prosím jméno, telefon a potvrďte seznámení se zásadami ochrany osobních údajů.';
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
      <li><b>Místo podnikání:</b> Čapkova 487, 582 91 Světlá nad Sázavou</li>
      <li><b>GDPR:</b> <a href="gdpr.html">prohlášení o ochraně osobních údajů</a></li>
    </ul>
    <p style="margin-top:22px"><a class="btn" href="https://mapy.cz/zakladni?source=coor&amp;id=15.40822%2C49.67119&amp;x=15.40822&amp;y=49.67119&amp;z=16" target="_blank" rel="noopener">Zobrazit na Mapy.cz</a></p>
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

# ---------------------------------------------------------------- GDPR (text of the original page, obvious typos fixed)
stranka('gdpr.html', 'Ochrana osobních údajů', 'GDPR', 'Ochrana osobních údajů',
        'Zásady zpracování osobních údajů platné od 1. 12. 2021.', 'foto1.jpg', '''
<section class="sekce"><div class="wrap"><div class="pravni"><ol>
<li>Zdeněk Novotný, podnikatel OSVČ, IČ 45951438, DIČ CZ6505061387, se sídlem Čapkova 487, 582 91 Světlá nad Sázavou, živnostenský list vystaven OŽÚ MÚ Světlá nad Sázavou dne 25. 8. 1992 (dále jen „Správce“), správce osobních údajů, které mu budou zákazníkem poskytnuty, se zavazuje, že bude tyto osobní údaje zpracovávat v souladu s právními předpisy, především s Nařízením Evropského parlamentu a Rady (EU) 2016/679 ze dne 27. dubna 2016 o ochraně fyzických osob v souvislosti se zpracováním osobních údajů a o volném pohybu těchto údajů a o zrušení směrnice 95/46/ES.</li>
<li>Správce zpracovává při provozu webové stránky zejména následující osobní údaje: jméno, příjmení, adresa, telefonní číslo, e-mailová adresa.</li>
<li>Osobní údaje jsou zpracovávány na základě právního základu plnění smluvní povinnosti Správce vůči zákazníkům a dále na základě právního základu hájení oprávněných zájmů Správce.</li>
<li>Správce zpracovává pouze osobní údaje nezbytně nutné k naplnění účelů jejich zpracovávání, tedy pro splnění svých smluvních povinností a hájení svých oprávněných zájmů včetně přímého marketingu.</li>
<li>Jméno a příjmení a adresní údaje je nutno zpracovat ze zákonných důvodů za účelem řádné identifikace a vystavení daňového dokladu. Takové zpracování umožňuje článek 6 odst. 1 písm. c) obecného nařízení o ochraně osobních údajů, neboť toto je nezbytné pro splnění právní povinnosti, která se na Správce vztahuje. Telefonní číslo a e-mailovou adresu je nutno zpracovat za účelem potvrzení objednávky a případného informování o důležitých skutečnostech majících vliv na smluvní vztah či na plnění ze smlouvy uzavřené mezi Správcem a zákazníkem. Takové zpracování umožňuje článek 6 odst. 1 písm. b) obecného nařízení o ochraně osobních údajů, neboť toto je nezbytné pro splnění smlouvy. Tyto osobní údaje budou zpracovávány po dobu nezbytně nutnou k zajištění vzájemných práv a povinností vyplývajících ze smlouvy, tj. vždy minimálně po dobu trvání smlouvy a dále po dobu, po kterou je Správce povinen tyto údaje uchovávat podle obecně závazných právních předpisů. To samé platí, nedojde-li k uzavření smlouvy. Neposkytnutí některého z těchto údajů může mít za důsledek neuzavření smlouvy.</li>
<li>Zpracování osobních údajů je prováděno Správcem, osobní údaje pro Správce však mohou zpracovávat i tito zpracovatelé:<ul><li>Google</li><li>poskytovatelé externích služeb, zejména daňového a právního poradenství</li><li>provozovatelé vybraných nástrojů přímého marketingu.</li></ul></li>
<li>Osobní údaje budou zpracovávány po dobu nezbytně nutnou k plnění smluvních povinností a ochraně oprávněných zájmů a po jejím skončení s nimi bude naloženo dle platné právní úpravy, zákona č. 499/2004 Sb. (zákon o archivnictví a spisové službě a o změně některých zákonů) a Nařízení Evropského parlamentu a Rady (EU) 2016/679 ze dne 27. dubna 2016 o ochraně fyzických osob v souvislosti se zpracováním osobních údajů a o volném pohybu těchto údajů a o zrušení směrnice 95/46/ES (Nařízení GDPR).</li>
<li>Správce prohlašuje, že přijal veškerá vhodná technická a organizační opatření k zabezpečení osobních údajů.</li>
<li>Zákazník má ve vztahu ke svým osobním údajům zejména následující práva:<ul>
<li>právo na přístup k osobním údajům znamená, že zákazník má právo od Správce získat informace o tom, zda zpracovává jeho osobní údaje, a pokud ano, o jaké údaje se jedná a jakým způsobem jsou zpracovávány; zákazník má také právo, aby Správce bez zbytečného odkladu opravil či aktualizoval na jeho žádost nepřesné osobní údaje, které se ho týkají; neúplné osobní údaje má zákazník právo kdykoli doplnit,</li>
<li>právo na výmaz osobních údajů představuje jinými slovy vyjádřenou povinnost Správce zlikvidovat osobní údaje, které o zákazníkovi zpracovává, pokud jsou splněny určité podmínky a zákazník o to požádá,</li>
<li>právo, aby Správce v určitých případech omezil zpracování jeho osobních údajů; proti zpracování, které je založeno na oprávněných zájmech Správce, třetí strany nebo je nezbytné pro splnění úkolu prováděného ve veřejném zájmu nebo při výkonu veřejné moci, má zákazník právo kdykoli vznést námitku,</li>
<li>právo na přenositelnost údajů dává zákazníkovi možnost získat osobní údaje, které Správci poskytl, v běžném a strojově čitelném formátu; tyto údaje může následně předat jinému správci, nebo pokud je to technicky možné, žádat, aby si je správci předali mezi sebou,</li>
<li>právo kdykoli odvolat souhlas se zpracováním osobních údajů se neuplatní, jelikož osobní údaje zákazníka jsou zpracovávány z důvodu plnění smlouvy uzavřené se zákazníkem, nikoli na základě souhlasu se zpracováním,</li>
<li>v případě, že bude zákazník jakkoli nespokojen se zpracováním svých osobních údajů prováděným Správcem, může podat stížnost přímo jemu osobně, písemně na adresu sídla Správce či prostřednictvím e-mailu novotny@mobilnikatr.cz, nebo se obrátit na Úřad pro ochranu osobních údajů.</li></ul></li>
<li>Seznámení s těmito zásadami potvrzuje zákazník zaškrtnutím políčka prostřednictvím internetového formuláře před dokončením objednávky. Zaškrtnutím políčka zákazník potvrzuje, že je seznámen se zásadami zpracování osobních údajů a že je v celém rozsahu přijímá.</li>
<li>Správce je oprávněn tyto zásady změnit. Novou verzi zásad zpracování osobních údajů zveřejní na svých internetových stránkách a zároveň zákazníkovi zašle novou verzi těchto zásad na e-mailovou adresu, kterou zákazník správci poskytl.</li>
</ol><p><b>Tyto zásady nabývají platnosti a účinnosti dnem 1. 12. 2021.</b></p></div></div></section>''')

print('ok')
