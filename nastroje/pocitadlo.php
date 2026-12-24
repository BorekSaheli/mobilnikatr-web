<?php
// Visit counter of mobilnikatr.cz: keeps only weekly totals (no IP address, no cookie, no visitor identifier)
// and e-mails them to the owner once a week. Called by pocitadlo.js; the page works the same without it.
declare(strict_types=1);
const KOMU = 'novotny@mobilnikatr.cz';
const SLOZKA = __DIR__ . '/statistika';
const SOUBOR = SLOZKA . '/data.php';
const ZAMEK = "<?php exit; ?>\n";                     // first line of the data file: opening it in a browser shows nothing
const TYDNU = 60;
const ZDROJE = ['google' => 'Google (vyhledávání a firemní profil)', 'reklama' => 'Google (vaše reklama)', 'seznam' => 'Seznam', 'bing' => 'Bing',
    'mapy' => 'Google Mapy', 'facebook' => 'Facebook a Instagram', 'ai' => 'ChatGPT a jiné umělé inteligence', 'primo' => 'Přímo (napsaná adresa, záložka, neznámo)'];
date_default_timezone_set('Europe/Prague');

function konec(int $kod): void { http_response_code($kod); header('Cache-Control: no-store'); exit; }
function pole(string $n): string { $v = $_POST[$n] ?? ''; return is_string($v) ? substr($v, 0, 100) : ''; }

/** Where the visitor came from. $web is only the name of the previous website, never the full address. */
function zdroj(string $web, bool $reklama): string {
    if ($reklama) return 'reklama';
    $web = preg_replace('/^(www|m|l|lm)\./', '', strtolower($web));
    if ($web === '') return 'primo';
    if ($web === 'gemini.google.com') return 'ai';
    if (preg_match('/^(maps|business)\.google\./', $web)) return 'mapy';
    if (preg_match('/(^|\.)google\.[a-z.]+$/', $web) || $web === 'com.google.android.googlequicksearchbox') return 'google';
    if (preg_match('/(^|\.)(seznam|firmy|mapy|sbazar)\.(cz|com)$/', $web)) return 'seznam';
    if (preg_match('/(^|\.)bing\.com$/', $web)) return 'bing';
    if (preg_match('/(^|\.)(facebook|instagram|fb)\.com$/', $web)) return 'facebook';
    if (preg_match('/(^|\.)(chatgpt|openai|perplexity|claude)\.(com|ai)$/', $web)) return 'ai';
    return preg_match('/^[a-z0-9.-]{3,60}$/', $web) ? 'web:' . $web : 'primo';
}

function pricti(array &$kam, string $klic): void {
    if (!isset($kam[$klic]) && count($kam) >= 40) $klic = 'web:ostatni';      // nobody can fill the file with made-up names
    $kam[$klic] = min(($kam[$klic] ?? 0) + 1, 1000000);
}

function navstev(int $n): string { return $n . ' ' . ($n === 1 ? 'návštěva' : ($n >= 2 && $n <= 4 ? 'návštěvy' : 'návštěv')); }

function vypis(string $tyden, array $data): string {
    $t = $data['tydny'][$tyden] ?? [];
    $po = new DateTimeImmutable($tyden);
    $pred = array_sum($data['tydny'][$po->modify('-7 days')->format('Y-m-d')]['dny'] ?? []);
    $dny = $t['dny'] ?? [];
    $n = array_sum($dny);
    $x = "Návštěvnost webu mobilnikatr.cz\n" . $po->format('j. n.') . ' až ' . $po->modify('+6 days')->format('j. n. Y') . "\n\n"
        . 'CELKEM: ' . navstev($n) . "\nTýden předtím: " . navstev($pred) . "\n\nPO DNECH\n";
    foreach (['pondělí', 'úterý', 'středa', 'čtvrtek', 'pátek', 'sobota', 'neděle'] as $i => $den)
        $x .= '  ' . $den . ': ' . ($dny[$i + 1] ?? 0) . "\n";
    $x .= "\nODKUD PŘIŠLI\n";
    $z = $t['zdroje'] ?? [];
    arsort($z);
    foreach ($z as $k => $p) {
        $k = (string)$k;
        $x .= '  ' . (ZDROJE[$k] ?? ($k === 'web:ostatni' ? 'Ostatní weby' : 'Odkaz z webu ' . substr($k, 4))) . ": $p\n";
    }
    if (!$z) $x .= "  tento týden nikdo\n";
    $a = $t['akce'] ?? [];
    $x .= "\nCO UDĚLALI\n  Klepli na telefonní číslo: " . ($a['telefon'] ?? 0) . "\n  Klepli na e-mail nebo ho zkopírovali: " . ($a['email'] ?? 0)
        . "\n  Odeslali poptávku: " . ($a['poptavka'] ?? 0) . "\n";
    $s = $t['zarizeni'] ?? [];
    return $x . "\nNA ČEM SE DÍVALI\n  Telefon nebo tablet: " . ($s['telefon'] ?? 0) . "\n  Počítač: " . ($s['pocitac'] ?? 0) . "\n\n"
        . "Kdo konkrétně na webu byl, zjistit nejde. Jsou to jen součty.\n"
        . "Abyste nepočítal sám sebe, otevřete na svém telefonu i počítači jednou tento odkaz:\nhttps://mobilnikatr.cz/?nepocitat\n";
}

function posli(string $predmet, string $text): bool {
    $h = 'From: Web mobilnikatr.cz <' . KOMU . ">\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64";
    return mail(KOMU, '=?UTF-8?B?' . base64_encode($predmet) . '?=', chunk_split(base64_encode($text)), $h, '-f' . KOMU);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') konec(405);
$odkud = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($odkud !== '' && $odkud !== 'https://' . ($_SERVER['HTTP_HOST'] ?? '')) konec(403);
if (!is_dir(SLOZKA) && !@mkdir(SLOZKA, 0755)) konec(500);
$f = @fopen(SOUBOR, 'c+');
if (!$f || !flock($f, LOCK_EX)) konec(500);
$obsah = (string)stream_get_contents($f);
$data = json_decode(substr($obsah, strlen(ZAMEK)), true);
if (!is_array($data)) {
    if ($obsah !== '') @copy(SOUBOR, SLOZKA . '/poskozeno-' . date('Ymd-His') . '.php');       // never lose numbers silently
    $data = ['tydny' => [], 'poslano' => ''];
}

$ted = new DateTimeImmutable('now');
$tyden = $ted->modify('monday this week')->format('Y-m-d');
$minuly = $ted->modify('monday this week')->modify('-7 days')->format('Y-m-d');
$druh = pole('druh');
$robot = preg_match('/bot|crawl|spider|slurp|preview|headless|lighthouse|curl|wget|python/i', $_SERVER['HTTP_USER_AGENT'] ?? 'bot') === 1;
if (!$robot && in_array($druh, ['navsteva', 'telefon', 'email', 'poptavka'], true)) {
    $t = $data['tydny'][$tyden] ?? ['dny' => [], 'zdroje' => [], 'akce' => [], 'zarizeni' => []];
    if ($druh === 'navsteva') {
        pricti($t['dny'], $ted->format('N'));
        pricti($t['zdroje'], zdroj(pole('web'), pole('reklama') === '1'));
        pricti($t['zarizeni'], pole('zarizeni') === 'telefon' ? 'telefon' : 'pocitac');
    } else pricti($t['akce'], $druh);
    $data['tydny'][$tyden] = $t;
}

// the e-mail leaves with the first request after Monday 7:00 – no scheduled job on the hosting is needed
$zprava = null;
if ($data['poslano'] === '') {
    $data['poslano'] = $minuly;
    $zprava = ['Počítadlo návštěv na webu běží', "Dobrý den,\n\nna mobilnikatr.cz se od teď počítají návštěvy. Každé pondělí ráno vám sem přijde přehled za minulý týden.\n\n"
        . "Abyste nepočítal sám sebe, otevřete na svém telefonu i počítači jednou tento odkaz:\nhttps://mobilnikatr.cz/?nepocitat\n"];
} elseif ($data['poslano'] < $minuly && ($ted->format('N') !== '1' || (int)$ted->format('G') >= 7)) {
    $data['poslano'] = $minuly;
    $zprava = ['Návštěvnost webu za minulý týden: ' . navstev((int)array_sum($data['tydny'][$minuly]['dny'] ?? [])), vypis($minuly, $data)];
}
krsort($data['tydny']);
$data['tydny'] = array_slice($data['tydny'], 0, TYDNU, true);
$novy = ZAMEK . json_encode($data, JSON_UNESCAPED_UNICODE);
rewind($f);
if (fwrite($f, $novy) !== strlen($novy)) konec(500);
ftruncate($f, strlen($novy));
fflush($f);
flock($f, LOCK_UN);
fclose($f);
if ($zprava !== null) posli($zprava[0], $zprava[1]);
konec(204);
