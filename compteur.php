<?php
// Compteur de visites de patrickhaemers.be
// - aucun cookie, aucune adresse IP ni donnée personnelle enregistrée
// - une visite = une session de navigateur (le script de la page n'appelle ?hit=1 qu'une fois par session)
// - les robots connus ne sont pas comptés
// Les chiffres sont gardés hors du dossier www, pour ne pas être effacés par un déploiement Git.

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

$dir = dirname(__DIR__) . '/compteur-patrickhaemers';
if (!is_dir($dir) && !@mkdir($dir, 0700, true)) {
    $dir = __DIR__ . '/.compteur';            // repli si le dossier parent n'est pas accessible
    if (!is_dir($dir)) { @mkdir($dir, 0700, true); }
}
$file = $dir . '/visites.json';

$fp = @fopen($file, 'c+');
if (!$fp) { http_response_code(500); echo '{"error":"stockage"}'; exit; }
flock($fp, LOCK_EX);
$raw = stream_get_contents($fp);
$data = $raw ? json_decode($raw, true) : null;
if (!is_array($data)) { $data = ['depuis' => date('Y-m-d'), 'total' => 0, 'jours' => [], 'langues' => []]; }

$ua = isset($_SERVER['HTTP_USER_AGENT']) ? $_SERVER['HTTP_USER_AGENT'] : '';
$isBot = $ua === '' || preg_match('/bot|crawl|spider|slurp|preview|headless|lighthouse|monitor|curl|wget|python/i', $ua);

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_GET['hit']) && !$isBot) {
    $data['total']++;
    $d = date('Y-m-d');
    $data['jours'][$d] = (isset($data['jours'][$d]) ? $data['jours'][$d] : 0) + 1;
    $l = isset($_GET['l']) && in_array($_GET['l'], ['fr', 'nl', 'uk'], true) ? $_GET['l'] : 'fr';
    $data['langues'][$l] = (isset($data['langues'][$l]) ? $data['langues'][$l] : 0) + 1;
    ftruncate($fp, 0);
    rewind($fp);
    fwrite($fp, json_encode($data, JSON_PRETTY_PRINT));
    fflush($fp);
}
flock($fp, LOCK_UN);
fclose($fp);

if (isset($_GET['detail'])) {               // patrickhaemers.be/compteur.php?detail : visites par jour et par langue
    echo json_encode($data, JSON_PRETTY_PRINT);
} else {
    echo json_encode(['total' => $data['total'], 'depuis' => $data['depuis']]);
}
