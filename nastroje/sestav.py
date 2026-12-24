"""Builds web-ostry/ – the files to upload to mobilnikatr.cz. The preview pages stay the source;
here the tuning panel goes away, photos are small local copies and the form really sends."""
import json, os, re, shutil, subprocess
Z = '/Users/borek/mobilnikatr-nahledy/'; C = Z + 'web-ostry/'
STARE = Z + 'zaloha-stary-web/images/'; HLAVNI = 'nahled-5-velka-3d-pila.html'
POPIS = 'Mobilní pásová pila přijede k vám a nařeže kulatinu na trámy, prkna, fošny i latě. Pořez od 1 100 Kč/m³ bez DPH, doprava stroje zdarma. Energetická štěpka, sušení řeziva.'
# business facts for search engines – the same as on the page
FIRMA = json.dumps({'@context': 'https://schema.org', '@type': 'LocalBusiness', '@id': 'https://mobilnikatr.cz/#firma',
    'name': 'Mobilní katr Zdeněk Novotný', 'url': 'https://mobilnikatr.cz/', 'image': 'https://mobilnikatr.cz/fotky/nahled.jpg',
    'description': 'Pořez kulatiny mobilním katrem přímo u zákazníka, energetická štěpka a zpracování dřeva.',
    'telephone': '+420777683851', 'email': 'novotny@mobilnikatr.cz', 'foundingDate': '1999', 'priceRange': 'od 1 100 Kč/m³ bez DPH',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Dolní 419', 'postalCode': '582 91', 'addressLocality': 'Světlá nad Sázavou', 'addressCountry': 'CZ'},
    'geo': {'@type': 'GeoCoordinates', 'latitude': 49.66705, 'longitude': 15.39805}, 'areaServed': {'@type': 'Country', 'name': 'Česká republika'},
    'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n}} for n in ('Pořez kulatiny mobilním katrem', 'Výroba energetické štěpky',
        'Úklid mýtiny po těžbě', 'Sušení řeziva', 'Krácení a štípání palivového dřeva', 'Pronájem strojů')]}, ensure_ascii=False)
shutil.rmtree(C, ignore_errors=True)          # generated folder only
for d in ('', 'fotky', 'videa'): os.makedirs(C + d, exist_ok=True)

def nahrad(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)

for f in ('sekce.css', 'styl.css', 'preklad.js', 'onepage.js', 'pila3d.js', 'nazev-svetly.svg', 'nazev-tmavy.svg', 'stromek-zajic-4.svg'):
    shutil.copy(Z + f, C + f)
shutil.copy(Z + 'ikona-6c.svg', C + 'ikona.svg')
shutil.copytree(Z + 'knihovny', C + 'knihovny')
for f in os.listdir(Z + 'videa'): shutil.copy(Z + 'videa/' + f, C + 'videa/' + f)
shutil.copy(Z + 'nastroje/odeslat.php', C); shutil.copy(Z + 'nastroje/htaccess.txt', C + '.htaccess')

# --- main page ---
s = open(Z + HLAVNI).read()
s = nahrad(s, '<link rel="canonical" href="https://mobilnikatr.cz/">\n', '')      # the preview points search engines here; the real page gets its own below
s = re.sub(r'<div id="ladeni".*?(?=<script src="onepage\.js)', '<script type="module" src="pila3d.js?v=18"></script>\n', s, flags=re.S)
s = re.sub(r'<script>\s*// background theme.*?</script>\n', '', s, flags=re.S)
s = nahrad(s, '<html lang="cs">', '<html lang="cs" data-tema="vlastni" data-menu="svetla" data-galerie="karusel" data-lista-vlastni data-lista-svetla>')
s = re.sub(r"      var q = new URLSearchParams\(location\.search\)\.get\('zajic'\);\n.*?\n", "      window.nactiZajice('4');\n", s)
s = nahrad(s, "        if (ulozit) localStorage.setItem('mobilnikatr-zajic2', n);\n", '')
s = nahrad(s, """p = p || JSON.parse(localStorage.getItem('mobilnikatr-zajic-poloha') || '{"velikost":11.5,"dole":-0.8,"vpravo":6}');""", 'p = p || { velikost: 11.5, dole: -0.8, vpravo: 6 };')
s = re.sub(r'<title>.*?</title>', f'''<title>Mobilní katr Zdeněk Novotný | Pořez kulatiny přímo u vás</title>
<meta name="description" content="{POPIS}">
<link rel="canonical" href="https://mobilnikatr.cz/">
<link rel="icon" href="ikona.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:url" content="https://mobilnikatr.cz/"><meta property="og:locale" content="cs_CZ">
<meta property="og:title" content="Mobilní katr Zdeněk Novotný"><meta property="og:description" content="{POPIS}">
<meta property="og:image" content="https://mobilnikatr.cz/fotky/nahled.jpg">
<script type="application/ld+json">{FIRMA}</script>''', s)
s = nahrad(s, 'id="poptavka-formular" novalidate', 'id="poptavka-formular" action="odeslat.php" method="post" data-odesila novalidate')
s = nahrad(s, '<img class="hero-photo" src="https://mobilnikatr.cz/images/foto9.jpg"',
           '<img class="hero-photo" fetchpriority="high" src="fotky/foto9.jpg" srcset="fotky/foto9-1200.jpg 1200w, fotky/foto9.jpg 2400w" sizes="(max-width:900px) 200vw, 100vw"')
s = s.replace('https://mobilnikatr.cz/images/', 'fotky/').replace(HLAVNI, './')
open(C + 'index.html', 'w').write(s)

g = open(Z + 'gdpr.html').read().replace('https://mobilnikatr.cz/images/', 'fotky/').replace(HLAVNI, './')
g = nahrad(g, '</title>', '</title>\n<link rel="canonical" href="https://mobilnikatr.cz/gdpr.html">\n<link rel="icon" href="ikona.svg" type="image/svg+xml">')
open(C + 'gdpr.html', 'w').write(g)

# --- photos ---
def foto(z, do, *a): subprocess.run(['sips', '-s', 'format', 'jpeg', *a, STARE + z, '--out', C + 'fotky/' + do], check=True, capture_output=True)
for n in sorted(set(re.findall(r'fotky/(foto\d+)\.jpg', s + g))):
    v = int(subprocess.run(['sips', '-g', 'pixelHeight', STARE + n + '.jpg'], capture_output=True, text=True).stdout.split()[-1])
    foto(n + '.jpg', n + '.jpg', '-s', 'formatOptions', '70', *(['--resampleWidth', '2400'] if n == 'foto9' else ['--resampleHeight', str(min(v, 880))]))
foto('foto9.jpg', 'foto9-1200.jpg', '-s', 'formatOptions', '68', '--resampleWidth', '1200')
foto('foto9.jpg', 'nahled.jpg', '-s', 'formatOptions', '72', '--resampleWidth', '1200')
GOOGLE = 'google3c41197f4c761344.html'       # ownership check for Search Console, must stay on the site
open(C + GOOGLE, 'w').write('google-site-verification: ' + GOOGLE)
open(C + 'robots.txt', 'w').write('User-agent: *\nAllow: /\nSitemap: https://mobilnikatr.cz/sitemap.xml\n')
open(C + 'sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://mobilnikatr.cz/</loc></url><url><loc>https://mobilnikatr.cz/gdpr.html</loc></url></urlset>\n')

# --- every local file the pages ask for must be there ---
for jm, t in (('index', s), ('gdpr', g)):
    for a in re.findall(r'(?:src|href|poster|action)="([^"#:]+?)(?:\?[^"]*)?"', t):
        if a != './' and not os.path.exists(C + a): print('CHYBI', jm, a)
    for z in ('ladeni', 'Nastavení', 'Náhled', 'jsdelivr', 'mobilnikatr.cz/images', 'nahled-5'):
        if z in t: print('ZBYLO', jm, z)
print(round(sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(C) for f in fs) / 1e6, 1), 'MB')
