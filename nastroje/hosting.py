"""FTP to mobilnikatr.cz. The password is typed by the owner here in the terminal and is never stored or printed.
  python3 nastroje/hosting.py zaloha    download everything from the server (changes nothing there)
  python3 nastroje/hosting.py nahraj    back up the old site, then upload web-ostry/ (.htaccess last; old files stay)"""
import ftplib, getpass, io, json, os, re, ssl, sys, time
Z = '/Users/borek/mobilnikatr-nahledy/'
_u = json.load(open(Z + 'nastroje/hosting.local.json'))      # server and account name: local file, not in the public repository
SERVER, UZIVATEL = _u['server'], _u['uzivatel']

class FTPS(ftplib.FTP_TLS):
    def ntransfercmd(self, cmd, rest=None):            # data channel must reuse the TLS session on many servers
        conn, size = ftplib.FTP.ntransfercmd(self, cmd, rest)
        if self._prot_p: conn = self.context.wrap_socket(conn, server_hostname=self.host, session=self.sock.session)
        return conn, size

def zeptej_se():
    """Pasted passwords are easy to get wrong: show length and the first two characters, then wipe them from the screen."""
    while True:
        h = getpass.getpass(f'Vložte heslo k FTP účtu {UZIVATEL} a stiskněte Enter (při vkládání nic neuvidíte): ').strip()
        if not h: print('Nic se nevložilo, zkuste to znovu.'); continue
        o = input(f'Znaků: {len(h)}, začíná: {h[:2]}***  Enter = sedí, n = znovu: ')
        print('\033[1A\033[2K', end='')               # remove that line again
        if o.strip().lower() not in ('n', 'ne'): print(f'Heslo vloženo ({len(h)} znaků).', flush=True); return h

def pripoj(heslo):
    ctx = ssl.create_default_context()                 # certificate is verified; the server forgets to send
    ctx.load_verify_locations(Z + 'nastroje/ftp-mezicertifikat.pem')   # its intermediate (Let's Encrypt YR2), so add it
    for pokus in range(1, 10):                         # a new password takes up to 15 minutes to work
        f = FTPS(SERVER, timeout=30, context=ctx, encoding='utf-8')
        try: f.login(UZIVATEL, heslo); break
        except ftplib.error_perm:
            f.close()
            if pokus == 9: sys.exit('Heslo ani po 16 minutách neplatí. Nic se nezměnilo, zkuste ho v administraci nastavit znovu.')
            print(f'Heslo zatím neplatí (pokus {pokus} z 9). Zkusím to znovu za 2 minuty, nechte okno otevřené…', flush=True); time.sleep(120)
    print('Přihlášeno.', flush=True)
    f.prot_p(); return f

def vypis(f, d):
    f.cwd(d); r = []; f.retrlines('LIST -a', r.append)
    for x in r:
        c = x.split(None, 8)
        if len(c) == 9 and c[8] not in ('.', '..') and x[0] in 'd-': yield x[0] == 'd', c[8]

def zaloha(f, d='/', cil=None):
    n = 0; cil = cil or Z + 'zaloha-stary-web/ftp'; os.makedirs(cil, exist_ok=True)
    for slozka, j in list(vypis(f, d)):
        if slozka: n += zaloha(f, d.rstrip('/') + '/' + j, cil + '/' + j)
        elif j != '.ftpquota':                         # the server's own quota counter, never readable
            with open(cil + '/' + j, 'wb') as o: f.retrbinary('RETR ' + d.rstrip('/') + '/' + j, o.write)
            n += 1
    if d.count('/') < 2: print('  ', d, n, 'souborů', flush=True)
    return n

def koren(f):
    """The web root is the folder that holds the old index.htm (or the new index.html)."""
    for d in ('/mobilnikatr.cz', '/www/mobilnikatr.cz', '/'):
        try: soubory = {j for slozka, j in vypis(f, d) if not slozka}
        except ftplib.error_perm: continue
        if soubory & {'index.htm', 'index.html'}: return d.rstrip('/')
    raise OSError('Nenašel jsem složku webu. Nic se nezměnilo.')

def nahraj(f):
    if not os.path.exists(Z + 'zaloha-stary-web/ftp/HOTOVO'):          # old site first, complete, including PHP and .htaccess
        print('Zálohuji starý web…', flush=True); n = zaloha(f)
        open(Z + 'zaloha-stary-web/ftp/HOTOVO', 'w').write(f'{n}\n'); print('Zálohováno', n, 'souborů.', flush=True)
    k = koren(f); C = Z + 'web-ostry'; vse = []
    while True:                                        # a stray Enter must neither start nor cancel it
        o = input('\nZáloha je hotová. Nahrát nový web na mobilnikatr.cz? Napište slovo ano (nebo ne) a Enter: ').strip(' .!').lower()
        if o == 'ano': break
        if o == 'ne': print('Nenahráno, starý web běží dál.'); return
        print('Čekám na slovo ano nebo ne.')
    f.voidcmd('NOOP')
    for d, _, fs in os.walk(C): vse += [os.path.relpath(os.path.join(d, j), C) for j in fs if j != '.DS_Store']
    poradi = {'index.html': 1, '.htaccess': 2}         # files first, then the page that uses them
    for r in sorted(vse, key=lambda r: (poradi.get(r, 0), r)):
        d = k
        for c in r.split('/')[:-1]:
            d += '/' + c
            try: f.mkd(d)
            except ftplib.error_perm: pass             # already there
        data = open(C + '/' + r, 'rb').read()
        if r == '.htaccess':                           # keep the hosting's PHP settings from the old file, if there were any
            st = Z + 'zaloha-stary-web/ftp' + k + '/.htaccess'
            php = [x for x in (open(st, 'rb').read().splitlines() if os.path.exists(st) else []) if re.match(rb'\s*(AddHandler|SetHandler|php_)', x)]
            data = b'\n'.join(php + [data])
        f.storbinary('STOR ' + k + '/' + r, io.BytesIO(data))
        print('  ', r, flush=True)
    print(len(vse), 'souborů nahráno do', k or '/')

def prace(co, heslo):
    f = pripoj(heslo)
    if co == 'zaloha': print('Hotovo, zálohováno', zaloha(f), 'souborů. Na serveru se nic nezměnilo.')
    else: nahraj(f)
    f.quit()

if __name__ == '__main__':
    import importlib, hosting                          # reloaded before each try, so a fix does not need the password again
    co = sys.argv[1] if len(sys.argv) > 1 else ''
    if co not in ('zaloha', 'nahraj'): sys.exit(__doc__)
    heslo = zeptej_se()
    while True:
        try: importlib.reload(hosting).prace(co, heslo); break
        except (ftplib.Error, OSError, EOFError) as e:
            print(f'\nZastavilo se to: {type(e).__name__}: {e}\nŘekněte to Claudovi a nechte okno otevřené.', flush=True)
            input('Až bude opraveno, stiskněte Enter a zkusí se to znovu: ')
