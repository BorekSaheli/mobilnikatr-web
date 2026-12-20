"""Builds the one-page content (all sections below the hero) into the home page
between the markers <!-- OBSAH START --> and <!-- OBSAH KONEC -->."""
import re
OUT = '/Users/borek/mobilnikatr-nahledy/'
F = OUT + 'nahled-5-velka-3d-pila.html'
FOTO = 'https://mobilnikatr.cz/images/'
TEL = '<a href="tel:+420777683851">777 683 851</a>'
MENU = [('#sluzby', 'Služby'), ('#cenik', 'Ceník'), ('#info', 'Technické info'), ('#galerie', 'Fotogalerie'),
        ('#videa', 'Videa'), ('#poptavka', 'Poptávka'), ('#kontakt', 'Kontakt')]
# videos of our work (taken from the business's Google Maps profile), web copies in videa/
VIDEA = [  # file, orientation class, title, description, length
    ('stepkovani', 'siroke hlavni', 'Výroba energetické štěpky', 'Traktor s hydraulickou rukou podává větve rovnou do štěpkovače.', '0:21'),
    ('rez-kmene', 'vysoke', 'Řez kulatiny', 'Pásová pila projíždí kmenem a odřezává jedno prkno za druhým.', '0:17'),
    ('kmen-na-katru', 'siroke', 'Kmen připravený k řezu', 'Kulatina upnutá na loži katru přímo u zákazníka.', '0:13'),
    ('ovladani', 'siroke', 'Přesné nastavení rozměru', 'Tloušťku řeziva nastavujeme na ovládacím panelu.', '0:17'),
]
VID_V = '2'
def video_karta(n, v):
    f, tr, nazev, popis, delka = v
    return (f'<figure class="video-karta {tr}" data-i="{n}">'
            f'<video muted loop playsinline preload="none" poster="videa/{f}.jpg?v={VID_V}" aria-label="{nazev}">'
            f'<source src="videa/{f}.mp4?v={VID_V}" type="video/mp4"></video>'
            f'<button class="vk-play" type="button" aria-label="Přehrát video {nazev} se zvukem"><span>▶</span></button>'
            f'<figcaption><strong>{nazev}</strong><span class="vk-popis">{popis}</span></figcaption>'
            f'<span class="vk-delka">{delka}</span></figure>')

fotky = ['foto9.jpg', 'foto2.jpg', 'foto1.jpg', 'foto4.jpg', 'foto5.jpg', 'foto6.jpg', 'foto7.jpg', 'foto8.jpg', 'foto10.jpg', 'foto11.jpg']

menu_html = ''.join(f'<a href="{h}">{t}</a>' for h, t in MENU)
obsah = f'''<!-- OBSAH START -->
<div class="op-menu" aria-label="Menu">
  <div class="owrap">
    <a href="#top"><img class="logo-svetle" src="nazev-svetly.svg?v=1" alt="Mobilní katr – Zdeněk Novotný"><img class="logo-tmave" src="nazev-tmavy.svg?v=1" alt="Mobilní katr – Zdeněk Novotný"></a>
    <nav>{menu_html}</nav>
    <a class="tel" href="tel:+420777683851" aria-label="Zavolat 777 683 851"><span aria-hidden="true">📞</span><span class="tel-cislo"> 777 683 851</span></a>
    <div class="jazyky" role="group" aria-label="Volba jazyka"><button type="button" data-j="cs" lang="cs" title="Čeština">CZ</button><button type="button" data-j="en" lang="en" title="English">EN</button><button type="button" data-j="ja" lang="ja" title="日本語">JA</button></div>
  </div>
</div>
<div class="op">

<section class="sekce" id="sluzby"><div class="owrap">
  <p class="nadpis-mini">Co pro vás uděláme</p>
  <h2>Nabízené služby</h2>
  <p class="uvod">Přijedeme s mobilním katrem až k vám a vše zpracujeme na místě.</p>
  <div class="karty">
    <article class="karta"><img src="{FOTO}foto3.jpg" alt="Mobilní katr při pořezu" loading="lazy">
      <div class="obsah"><h3>Pořez kulatiny mobilním katrem u zákazníka</h3><ul>
        <li>délka kmene do 10 m</li><li>maximální průměr kmene 100 cm</li>
        <li>jakýkoliv sortiment včetně hranění</li><li>zpracováváme i tvrdé dřevo</li>
        <li>doprava stroje na místo pořezu zdarma</li></ul></div></article>
    <article class="karta"><img src="{FOTO}foto4.jpg" alt="Energetická štěpka" loading="lazy">
      <div class="obsah"><h3>Zpracování těžebních zbytků</h3><ul>
        <li>výroba zelené ekologické štěpky pro spalování v elektrárnách – označení O2</li>
        <li>nákup a prodej štěpky</li><li>úklid mýtiny po těžbě</li></ul></div></article>
    <article class="karta"><img src="{FOTO}foto1.jpg" alt="Hotové řezivo" loading="lazy">
      <div class="obsah"><h3>Další služby</h3><ul>
        <li>kvalitní sušení truhlářského řeziva v kondenzační sušárně – do délky 4 m</li>
        <li>strojní krácení a štípání palivového dřeva (možné u domu i v lese)</li><li>pronájem strojů</li></ul></div></article>
  </div>
  <h3 style="margin:40px 0 14px;font-size:22px">Co z vaší kulatiny nařežeme</h3>
  <div class="chips"><span>Trámy</span><span>Krokve</span><span>Hranoly</span><span>Fošny</span><span>Prkna</span><span>Latě</span><span>Hraněné řezivo</span><span>Tvrdé dřevo</span></div>
</div></section>

<section class="sekce b2"><div class="owrap">
  <h2>Proč mobilní katr</h2>
  <p class="uvod">Nevozíte dřevo na pilu, pila přijede za vámi.</p>
  <div class="duvody">
    <div><b>Žádný převoz dřeva</b><span>Ušetříte za odvoz kulatiny na pilu a řeziva zpátky.</span></div>
    <div><b>Doprava stroje zdarma</b><span>Katr přivezeme na místo pořezu bez příplatku.</span></div>
    <div><b>Vše zůstane vám</b><span>Odřezky a piliny vám zůstanou na topení či podestýlku.</span></div>
    <div><b>Pořez zdarma, když nebudete spokojeni</b><span>Za svou práci ručíme. Řežeme od roku 1999.</span></div>
  </div>
</div></section>

<section class="sekce" id="cenik"><div class="owrap">
  <p class="nadpis-mini">Kolik to stojí</p>
  <h2>Ceník</h2>
  <p class="uvod">Férové ceny, věrnostní slevy a doprava stroje zdarma.</p>
  <div class="dve">
    <div class="cena">
      <b>Ceník pořezu kulatiny</b>
      <div class="velka">od 1&nbsp;100 Kč/m³</div>
      <ul class="seznam">
        <li>poskytujeme věrnostní slevy na opakovaný pořez</li>
        <li>doprava stroje na místo pořezu je zdarma</li>
        <li>pro aktuální ceník volejte, prosím, {TEL}, nebo nám pošlete <a href="#poptavka">poptávku</a></li>
      </ul>
    </div>
    <div class="cena" style="border-color:#8fd27a">
      <b>Ceník úklidu po těžbě</b>
      <div class="velka" style="color:#8fd27a">za těžební zbytky</div>
      <ul class="seznam"><li>za úklid mýtiny si odvezeme těžební zbytky</li><li>ze zbytků vyrobíme energetickou štěpku O2</li></ul>
    </div>
  </div>
</div></section>

<section class="sekce b2" id="info"><div class="owrap">
  <p class="nadpis-mini">Než přijedeme</p>
  <h2>Technické informace</h2>
  <p class="uvod">Co katr potřebuje a jak se na pořez připravit, abychom mohli hned začít.</p>
  <div class="parametry" style="margin-bottom:40px">
    <div class="parametr"><b>10 m</b><span>max. délka kmene</span></div>
    <div class="parametr"><b>100 cm</b><span>maximální průměr kmene</span></div>
    <div class="parametr"><b>1,5–2,5 kWh</b><span>průměrná spotřeba na 1 m³ kulatiny (v hrubém stavu)</span></div>
    <div class="parametr"><b>380 V</b><span>třífázová přípojka, jistič min. 20 A</span></div>
  </div>
  <div class="dve">
    <div>
      <h3 style="font-size:22px;margin:0 0 12px">Připojení k elektrické síti</h3>
      <ul class="seznam">
        <li>přípojka třífázového proudu 380 V</li>
        <li>jistič 20 A s motorovou charakteristikou označený písmenem D, nebo jakýkoliv jistič 25 A</li>
        <li>průměrná spotřeba stroje je 1,5–2,5 kWh na 1 m³ kulatiny (v hrubém stavu)</li>
      </ul>
    </div>
    <div>
      <h3 style="font-size:22px;margin:0 0 12px">Jak se připravit na pořez</h3>
      <ol class="kroky">
        <li>Rovné místo pro postavení katru s dobrým příjezdem.</li>
        <li>Kulatinu složenou tak, aby šla dobře navalit na katr.</li>
        <li>Místo, kam budeme skládat hotové řezivo.</li>
        <li>Přípojku 380 V s jističem 20 A (charakteristika D) nebo 25 A.</li>
        <li>Seznam, jaké řezivo a v jakých rozměrech chcete.</li>
      </ol>
    </div>
  </div>
</div></section>

<section class="sekce" id="galerie"><div class="owrap">
  <p class="nadpis-mini">Z naší práce</p>
  <h2>Fotogalerie</h2>
  <p class="uvod">Mobilní katr, kulatina, řezivo, štěpka a technika, se kterou pracujeme.</p>
</div>
  <div class="pas-fotek-obal">
    <button class="pas-sipka vlevo" type="button" aria-label="Předchozí fotografie">‹</button>
    <div class="pas-fotek" id="pas-fotek" tabindex="0" aria-label="Fotografie – posouvejte do stran">{''.join(f'<figure><img src="{FOTO}{f}" alt="Fotografie {i + 1} z naší práce" loading="lazy"></figure>' for i, f in enumerate(fotky))}</div>
    <button class="pas-sipka vpravo" type="button" aria-label="Další fotografie">›</button>
  </div>
  <div class="owrap"><p class="pozn pas-pocitadlo" id="pas-pocitadlo" style="margin:12px 0 0">1 / {len(fotky)} · posouvejte do stran</p>
</div></section>

<section class="sekce videa-pas" id="videa"><div class="owrap">
  <p class="nadpis-mini">Jak pracujeme</p>
  <h2 class="videa-nadpis">Videa</h2>
  <div class="videa-mrizka">{''.join(video_karta(n, v) for n, v in enumerate(VIDEA))}</div>
</div></section>

<section class="sekce b2" id="poptavka"><div class="owrap">
  <p class="nadpis-mini">Nezávazná poptávka</p>
  <h2>Domluvit pořez</h2>
  <p class="uvod">Vyplňte pár údajů a ozveme se vám na uvedené telefonní číslo.</p>
  <div class="dve">
    <form class="poptavka" id="poptavka-formular" novalidate>
      <label><span>Jméno / název firmy <span class="povinne">*</span></span><input name="jmeno" required autocomplete="name"></label>
      <label><span>Telefonní číslo <span class="povinne">*</span></span><input name="telefon" type="tel" required autocomplete="tel"></label>
      <label class="cela"><span>Místo pořezu (obec, okres)</span><input name="misto"></label>
      <label><span>Přibližný objem kulatiny</span><span class="jednotka"><input name="objem" inputmode="decimal"> m³</span></label>
      <label><span>Nejzazší termín pořezu</span><input name="termin"></label>
      <label class="cela"><span>Dotaz / poznámka</span><textarea name="poznamka" rows="5"></textarea></label>
      <input class="hp" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p class="cela souhlas-info">Údaje z formuláře použijeme jen k vyřízení vaší poptávky. Podrobnosti najdete v <a href="gdpr.html">zásadách ochrany osobních údajů</a>.</p>
      <div class="cela"><button class="obtn" type="submit">Odeslat poptávku</button> <span class="pozn" style="white-space:nowrap">&nbsp; <span class="povinne">*</span> povinný údaj</span></div>
      <div class="hlaska" id="hlaska" role="status"></div>
    </form>
    <div>
      <h3 style="font-size:22px;margin:0 0 8px">Raději zavoláte?</h3>
      <p class="pozn" style="margin:0 0 14px">Domluvíme se rovnou po telefonu.</p>
      <p><a class="obtn" href="tel:+420777683851">📞 777 683 851</a></p>
      <h3 style="font-size:22px;margin:30px 0 12px">Co se hodí uvést</h3>
      <ul class="seznam">
        <li>kolik je zhruba kulatiny a jak je dlouhá</li>
        <li>jaké řezivo potřebujete (trámy, fošny, prkna…)</li>
        <li>kde se bude řezat a jak je to místo přístupné</li>
      </ul>
    </div>
  </div>
</div></section>

<section class="sekce" id="kontakt"><div class="owrap">
  <p class="nadpis-mini">Jsme tu pro vás</p>
  <h2>Kontakt</h2>
  <p class="uvod">Zavolejte, napište nebo nás najděte ve Světlé nad Sázavou.</p>
  <div class="kontakt-karty">
    <div class="karta"><div class="obsah"><h3>Mobil</h3><a class="velky" href="tel:+420777683851">777 683 851</a></div></div>
    <div class="karta"><div class="obsah"><h3>Telefon</h3><a class="velky" href="tel:+420569452743">569 452 743</a></div></div>
    <div class="karta"><div class="obsah"><h3>E-mail</h3><a class="velky" style="font-size:19px" href="mailto:novotny@mobilnikatr.cz?subject=MOBILNI%20KATR%20-%20Zdenek%20Novotny">novotny@mobilnikatr.cz</a></div></div>
  </div>
  <div class="dve">
    <ul class="seznam">
      <li><b>Podnikatel:</b> Zdeněk Novotný</li>
      <li><b>IČ:</b> 45951438</li>
      <li><b>Místo podnikání:</b> Čapkova 487, 582 91 Světlá nad Sázavou</li>
      <li><b>Kam jezdíme:</b> celá Česká republika, po dohodě kamkoliv</li>
      <li><b>GDPR:</b> <a href="gdpr.html">prohlášení o ochraně osobních údajů</a></li>
    </ul>
    <div><a class="obtn" href="https://mapy.cz/zakladni?source=coor&amp;id=15.40822%2C49.67119&amp;x=15.40822&amp;y=49.67119&amp;z=16" target="_blank" rel="noopener">Zobrazit na Mapy.cz</a></div>
  </div>
</div></section>
</div>

<footer class="op-pata">
  <div class="owrap">
    <div><img src="nazev-svetly.svg?v=1" alt="Mobilní katr – Zdeněk Novotný"><div>Pořez kulatiny mobilním katrem, energetická štěpka a zpracování dřeva. Od roku 1999.</div></div>
    <div><h4>Kontakt</h4>Mobil: {TEL}<br>Telefon: <a href="tel:+420569452743">569 452 743</a><br><a href="mailto:novotny@mobilnikatr.cz">novotny@mobilnikatr.cz</a><br>Čapkova 487, 582 91 Světlá nad Sázavou</div>
    <div><h4>Na stránce</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in MENU)}</ul></div>
    <div class="male">Zdeněk Novotný · IČ 45951438 · <a href="gdpr.html">Ochrana osobních údajů (GDPR)</a></div>
  </div>
</footer>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Fotografie">
  <img alt=""><button class="zavrit" aria-label="Zavřít">×</button>
  <button class="predchozi" aria-label="Předchozí">‹</button><button class="dalsi" aria-label="Další">›</button>
  <div class="popisek"></div>
</div>
<div class="video-okno" id="video-okno" role="dialog" aria-modal="true" aria-label="Video">
  <video controls playsinline></video><button class="zavrit" aria-label="Zavřít">×</button>
  <button class="predchozi" aria-label="Předchozí video">‹</button><button class="dalsi" aria-label="Další video">›</button>
  <div class="popisek"></div>
</div>
<!-- OBSAH KONEC -->'''

s = open(F).read()
if '<!-- OBSAH START -->' in s:
    s = re.sub(r'<!-- OBSAH START -->.*?<!-- OBSAH KONEC -->', lambda m: obsah, s, flags=re.S)
else:
    a = s.index('<section class="services wrap">')
    b = s.index('</footer>', a) + len('</footer>')
    s = s[:a] + obsah + s[b:]
open(F, 'w').write(s)
print('ok')
