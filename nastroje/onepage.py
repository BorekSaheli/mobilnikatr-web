"""Builds the one-page content (all sections below the hero) into the home page
between the markers <!-- OBSAH START --> and <!-- OBSAH KONEC -->.
Rule agreed with the owner: every fact appears once below the hero (the footer overview is the one exception)."""
import re
OUT = '/Users/borek/mobilnikatr-nahledy/'
SOUBOR = OUT + 'nahled-5-velka-3d-pila.html'
FOTO = 'https://mobilnikatr.cz/images/'
MAPA = 'https://www.google.com/maps/search/?api=1&amp;query=Doln%C3%AD%20419%2C%20582%2091%20Sv%C4%9Btl%C3%A1%20nad%20S%C3%A1zavou'
VIDEA = {
    'stepkovani': ('Výroba energetické štěpky', '0:21'), 'rez-kmene': ('Řez kulatiny', '0:17'),
    'kmen-na-katru': ('Kmen připravený k řezu', '0:13'), 'ovladani': ('Přesné nastavení rozměru', '0:17')}

# handset drawn as SVG: same look on every device (the emoji differs per system)
IKONA = ('<svg class="ikona-tel" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>')
def video(f, trida=''):
    n, d = VIDEA[f]
    return (f'<figure class="video-karta {trida}"><video muted loop playsinline preload="none" poster="videa/{f}.jpg?v=2" aria-label="{n}">'
            f'<source src="videa/{f}.mp4?v=2" type="video/mp4"></video>'
            f'<button class="vk-play" type="button" aria-label="Přehrát video {n}"><span>▶</span></button>'
            f'<figcaption><strong>{n}</strong></figcaption><span class="vk-delka">{d}</span></figure>')

def pas(fotky):
    figs = ''.join(f'<figure><img src="{FOTO}foto{n}.jpg" alt="{alt}" loading="lazy"></figure>' for n, alt in fotky)
    return (f'<div class="pas-fotek-obal"><button class="pas-sipka vlevo" type="button" aria-label="Předchozí fotografie">‹</button>'
            f'<div class="pas-fotek" id="pas-fotek" tabindex="0" aria-label="Fotografie – posouvejte do stran">{figs}</div>'
            f'<button class="pas-sipka vpravo" type="button" aria-label="Další fotografie">›</button></div>')

ALT = {1: 'Hotové hranoly', 2: 'Složená kulatina', 4: 'Štěpka s metrem', 6: 'Štěpkovač při práci na dvoře', 7: 'Traktor s drapákem',
       8: 'Štěpkovač za traktorem', 9: 'Mobilní pásová pila při pořezu kulatiny', 10: 'Štěpkování do přívěsu', 11: 'Vyvážečka v lese'}
F = lambda *n: [(i, ALT[i]) for i in n]

# language choice: small flag button that opens a list (flags as SVG – Windows does not draw flag emoji)
VLAJKY = {
    'cs': '<path fill="#fff" d="M0 0h60v40H0z"/><path fill="#d7141a" d="M0 20h60v20H0z"/><path fill="#11457e" d="M0 0l30 20L0 40z"/>',
    'en': '<path fill="#012169" d="M0 0h60v40H0z"/><path stroke="#fff" stroke-width="8" d="M0 0l60 40M60 0L0 40"/><path stroke="#c8102e" stroke-width="3" d="M0 0l60 40M60 0L0 40"/><path stroke="#fff" stroke-width="13" d="M30 0v40M0 20h60"/><path stroke="#c8102e" stroke-width="8" d="M30 0v40M0 20h60"/>',
    'ja': '<path fill="#fff" d="M0 0h60v40H0z"/><circle cx="30" cy="20" r="12" fill="#bc002d"/>'}
vlajka = lambda j: f'<svg class="vlajka" viewBox="0 0 60 40" aria-hidden="true" focusable="false">{VLAJKY[j]}</svg>'
JAZYK = (f'<details class="jazyk"><summary aria-label="Jazyk / Language">{vlajka("cs")}<span class="jazyk-sipka" aria-hidden="true"></span></summary><div class="jazyk-seznam">'
         + ''.join(f'<button type="button" data-j="{j}" lang="{j}">{vlajka(j)}<span>{n}</span></button>' for j, n in (('cs', 'Čeština'), ('en', 'English'), ('ja', '日本語'))) + '</div></details>')

def menu(polozky):
    nav = ''.join(f'<a href="{h}">{t}</a>' for h, t in polozky)
    return f'''<div class="op-menu" aria-label="Menu"><div class="owrap">
    <a href="#top"><img class="logo-svetle" src="nazev-svetly.svg?v=1" alt="Mobilní katr – Zdeněk Novotný"><img class="logo-tmave" src="nazev-tmavy.svg?v=1" alt="Mobilní katr – Zdeněk Novotný"></a>
    <nav>{nav}</nav>
    <a class="tel" href="tel:+420777683851" aria-label="Zavolat 777 683 851">{IKONA}<span class="tel-cislo">777 683 851</span></a>
    {JAZYK}
  </div></div>'''

# technical data: the look the owner likes, each value once
PARAMETRY = '''<div class="parametry">
    <div class="parametr"><b>10 m</b><span>nejdelší kmen</span></div>
    <div class="parametr"><b>100 cm</b><span>největší průměr kmene</span></div>
    <div class="parametr"><b>380 V</b><span>třífázová přípojka, jistič 20&nbsp;A typu&nbsp;D nebo jakýkoliv 25&nbsp;A</span></div>
    <div class="parametr"><b>1,5–2,5 kWh</b><span>spotřeba elektřiny na 1 m³ kulatiny</span></div>
  </div>'''
TECH = f'''<section class="sekce b2" id="info"><div class="owrap">
  <h2 class="n-tech">Pořez kulatiny mobilním katrem <span>Technické informace</span></h2>
  {PARAMETRY}
  <h3 class="n-pod">Co připravit, než přijedeme</h3>
  <ol class="kroky n-kroky">
    <li>Rovné místo pro katr s dobrým příjezdem.</li>
    <li>Kulatinu složenou tak, aby šla dobře navalit.</li>
    <li>Místo na hotové řezivo.</li>
    <li>Seznam řeziva a rozměrů, které chcete.</li>
  </ol>
</div></section>'''

# copy symbol; turns into a tick for a moment after copying
KOPIE = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><g class="k-list"><rect x="9" y="9" width="11" height="11" rx="2"/>'
         '<path d="M5.5 15H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v.5"/></g><path class="k-hotovo" d="M5 12.5l4.5 4.5L19 7.5"/></svg>')

KONTAKT = f'''<section class="sekce n-kontakt" id="kontakt"><div class="owrap n-kontakt-mrizka">
  <div>
    <h2>Domluvme se</h2>
    <div class="n-telefony">
      <div><span>Mobil</span><a class="n-telefon" href="tel:+420777683851" aria-label="Zavolat 777 683 851">{IKONA}777 683 851</a></div>
      <div><span>Pevná linka</span><a class="n-telefon" href="tel:+420569452743" aria-label="Zavolat 569 452 743">{IKONA}569 452 743</a></div>
    </div>
    <dl class="n-udaje">
      <div><dt>E-mail</dt><dd class="n-email"><a href="mailto:novotny@mobilnikatr.cz">novotny@mobilnikatr.cz</a><button class="n-kopie" type="button" data-kopie="novotny@mobilnikatr.cz" aria-label="Kopírovat e-mailovou adresu" title="Kopírovat">{KOPIE}</button><span class="n-stav" role="status"></span></dd></div>
      <div><dt>Adresa</dt><dd>Dolní 419, 582 91 Světlá nad Sázavou<br><a href="{MAPA}" target="_blank" rel="noopener">Zobrazit na Google Maps</a></dd></div>
      <div><dt>Kam jezdíme</dt><dd>celá Česká republika, po dohodě kamkoliv</dd></div>
    </dl>
  </div>
  <form class="poptavka" id="poptavka-formular" novalidate>
    <h3 class="cela" id="poptavka">Nezávazná poptávka</h3>
    <label><span>Jméno / název firmy <span class="povinne">*</span></span><input name="jmeno" required autocomplete="name"></label>
    <label><span>Telefonní číslo <span class="povinne">*</span></span><input name="telefon" type="tel" required autocomplete="tel"></label>
    <label class="cela"><span>Místo pořezu (obec, okres)</span><input name="misto"></label>
    <label><span>Přibližný objem kulatiny</span><span class="jednotka"><input name="objem" inputmode="decimal"> m³</span></label>
    <label><span>Nejzazší termín pořezu</span><input name="termin"></label>
    <label class="cela"><span>Jaké řezivo potřebujete</span><textarea name="poznamka" rows="3"></textarea></label>
    <input class="hp" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p class="cela souhlas-info">Údaje použijeme jen k vyřízení poptávky, více v <a href="gdpr.html">zásadách ochrany osobních údajů</a>.</p>
    <div class="cela"><button class="obtn" type="submit">Odeslat poptávku</button></div>
    <div class="hlaska" id="hlaska" role="status"></div>
  </form>
</div></section>'''

KONEC = '''</div>
<div class="video-okno" id="video-okno" role="dialog" aria-modal="true" aria-label="Video">
  <video controls playsinline></video><button class="zavrit" aria-label="Zavřít">×</button>
  <button class="predchozi" aria-label="Předchozí video">‹</button><button class="dalsi" aria-label="Další video">›</button>
  <div class="popisek"></div>
</div>'''

# ids cenik / videa stay as targets for older links
SEKCE = f'''<section class="sekce" id="sluzby"><div class="owrap">
  <h2>Služby a ceny</h2>
  <div class="a-list" id="cenik">
    <div class="a-radek a-hlavni"><h3>Pořez kulatiny</h3>
      <p>Trámy, krokve, hranoly, fošny, prkna i latě, také z tvrdého dřeva. Odřezky a piliny vám zůstanou na topení či podestýlku.</p>
      <div class="a-cena"><b>od 1&nbsp;100 Kč/m³</b><span class="a-dph">bez DPH</span><span>na opakovaný pořez věrnostní sleva</span></div></div>
    <div class="a-radek"><h3>Úklid po těžbě</h3>
      <p>Uklidíme mýtinu a ze zbytků vyrobíme energetickou štěpku O2 pro elektrárny. Štěpku také nakupujeme a prodáváme.</p>
      <div class="a-cena"><b>za těžební zbytky</b></div></div>
    <div class="a-radek"><h3>Sušení řeziva</h3>
      <p>Truhlářské řezivo do délky 4 m v kondenzační sušárně.</p><div class="a-cena"><b>na dotaz</b></div></div>
    <div class="a-radek"><h3>Palivové dřevo</h3>
      <p>Strojní krácení a štípání, u domu i v lese.</p><div class="a-cena"><b>na dotaz</b></div></div>
    <div class="a-radek"><h3>Pronájem strojů</h3><p>Zavolejte, co potřebujete a na jak dlouho.</p><div class="a-cena"><b>na dotaz</b></div></div>
  </div>
</div></section>
{TECH}
<section class="sekce videa-pas" id="galerie"><div class="owrap">
  <h2 class="videa-nadpis">Fotky a videa</h2>
  <div class="videa-mrizka" id="videa">{video('stepkovani','siroke hlavni')}{video('rez-kmene','vysoke')}{video('kmen-na-katru','siroke')}{video('ovladani','siroke')}</div>
</div><div class="n-pas">{pas(F(9,2,1,10,11,7,8,4,6))}</div></section>
{KONTAKT}'''

MENU = [('#sluzby', 'Služby a ceny'), ('#info', 'Technické info'), ('#galerie', 'Fotky a videa'), ('#kontakt', 'Kontakt')]
# overview of everything at the very bottom (owner's wish)
PATA = f'''<footer class="op-pata"><div class="owrap">
    <div><img src="nazev-svetly.svg?v=1" alt="Mobilní katr – Zdeněk Novotný"><div>Pořez kulatiny mobilním katrem, energetická štěpka a zpracování dřeva. Od roku 1999.</div></div>
    <div><h4>Kontakt</h4>Mobil: <a href="tel:+420777683851">777 683 851</a><br>Telefon: <a href="tel:+420569452743">569 452 743</a><br><a href="mailto:novotny@mobilnikatr.cz">novotny@mobilnikatr.cz</a><br>Dolní 419, 582 91 Světlá nad Sázavou</div>
    <div><h4>Na stránce</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in MENU + [("#poptavka", "Poptávka")])}</ul></div>
    <div class="male">Zdeněk Novotný · IČ 45951438 · plátce DPH · zapsán v živnostenském rejstříku · <a href="gdpr.html">Ochrana osobních údajů (GDPR)</a></div>
  </div></footer>'''

obsah = f'''<!-- OBSAH START -->
{menu(MENU)}
<div class="op">
{SEKCE}
{KONEC.replace('</div>', '</div>' + PATA, 1)}
<!-- OBSAH KONEC -->'''

s = open(SOUBOR).read()
s = re.sub(r'<!-- OBSAH START -->.*?<!-- OBSAH KONEC -->', lambda m: obsah, s, flags=re.S)
open(SOUBOR, 'w').write(s)
print('ok')
