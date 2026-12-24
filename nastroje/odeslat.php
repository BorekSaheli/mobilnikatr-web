<?php
// Enquiry form of mobilnikatr.cz: checks the fields and sends one plain-text e-mail. Stores nothing.
declare(strict_types=1);
const KOMU = 'novotny@mobilnikatr.cz';

$json = strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
function konec(int $kod, bool $ok, string $text, bool $json): void {
    http_response_code($kod);
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'text' => $text], JSON_UNESCAPED_UNICODE);
    } else {
        header('Content-Type: text/html; charset=utf-8');
        echo '<!DOCTYPE html><html lang="cs"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Poptávka</title><p>'
            . htmlspecialchars($text, ENT_QUOTES, 'UTF-8') . '</p><p><a href="./">Zpět na mobilnikatr.cz</a></p></html>';
    }
    exit;
}
function pole(string $n, int $max, bool $radky = false): string {
    $v = $_POST[$n] ?? '';
    if (!is_string($v) || !preg_match('//u', $v)) return '';                       // not text or not valid UTF-8
    $v = preg_replace($radky ? '/[^\P{C}\n]+/u' : '/\p{C}+/u', $radky ? '' : ' ', str_replace("\r\n", "\n", $v));
    preg_match('/^.{0,' . $max . '}/us', trim($v), $m);
    return $m[0];
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: ./#poptavka', true, 303); exit; }
$diky = 'Děkujeme, poptávka je odeslaná. Ozveme se vám na uvedené telefonní číslo.';
if (pole('web', 100) !== '') konec(200, true, $diky, $json);                          // hidden field filled = robot
$jmeno = pole('jmeno', 120);
$telefon = pole('telefon', 40);
if ($jmeno === '' || $telefon === '') konec(422, false, 'Vyplňte prosím jméno a telefon.', $json);

$objem = pole('objem', 30);
$text = "Nová poptávka z webu mobilnikatr.cz\n\n"
    . "Jméno / firma:  $jmeno\nTelefon:        $telefon\n"
    . 'Místo pořezu:   ' . (pole('misto', 200) ?: '-') . "\n"
    . 'Objem kulatiny: ' . ($objem !== '' ? "$objem m³" : '-') . "\n"
    . 'Termín:         ' . (pole('termin', 100) ?: '-') . "\n\n"
    . "Jaké řezivo potřebuje:\n" . (pole('poznamka', 4000, true) ?: '-') . "\n";
$predmet = '=?UTF-8?B?' . base64_encode('Poptávka z webu – ' . pole('jmeno', 25)) . '?=';
$hlavicky = "From: Web mobilnikatr.cz <" . KOMU . ">\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64";
$ok = mail(KOMU, $predmet, chunk_split(base64_encode($text)), $hlavicky, '-f' . KOMU);
$ok ? konec(200, true, $diky, $json)
    : konec(500, false, 'Poptávku se nepodařilo odeslat. Zavolejte prosím na 777 683 851.', $json);
