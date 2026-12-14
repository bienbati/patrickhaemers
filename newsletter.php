<?php
// Liste « Être prévenu des nouveautés » de patrickhaemers.be
// - inscription avec confirmation par e-mail (double opt-in), désinscription en un clic
// - adresses gardées hors du dossier www (non publiques, non effacées par un déploiement)
// - envoi des nouvelles : /newsletter.php?admin=CLE (clé connue de la famille uniquement)

mb_internal_encoding('UTF-8');
header('X-Robots-Tag: noindex');

const SITE = 'https://patrickhaemers.be';
const FROM = 'nouvelles@patrickhaemers.be';
const FAMILY_TO = 'kevin.haemers@gmail.com';
const ADMIN_HASH = '3e54cb0ea861d875741a3eb86d035d911bdfc3c23e5c7bb507554e1b6e0b56e1';

$T = [
 'fr' => [
  'm_ok' => "Merci. Votre message a bien été transmis à la famille.",
  'm_empty' => "Le message est vide.",
  'm_long' => "Le message est trop long (5 000 caractères maximum).",
  'm_busy' => "Trop de messages reçus en peu de temps. Réessayez un peu plus tard.",
  'ok_sent' => "Merci ! Un e-mail de confirmation vient de vous être envoyé. Cliquez sur le lien qu'il contient pour valider l'inscription.",
  'ok_already' => "Cette adresse est déjà inscrite. Merci !",
  'bad_email' => "Cette adresse e-mail ne semble pas valide.",
  'err' => "L'inscription n'a pas pu être enregistrée. Réessayez plus tard.",
  'conf_subject' => "Confirmez votre inscription — patrickhaemers.be",
  'conf_body' => "Bonjour,\n\nVous avez demandé à être prévenu des nouveautés du site patrickhaemers.be.\nPour confirmer, cliquez sur ce lien :\n\n%s\n\nSi vous n'êtes pas à l'origine de cette demande, ignorez simplement ce message : vous ne recevrez rien.\n\nLa famille de Patrick Haemers",
  'confirmed_title' => "Inscription confirmée",
  'confirmed' => "Merci. Vous recevrez un e-mail à chaque nouveauté sur le site. Chaque message contient un lien pour vous désinscrire.",
  'unsub_title' => "Désinscription",
  'unsub' => "Votre adresse a été retirée de la liste. Vous ne recevrez plus de messages.",
  'invalid' => "Ce lien n'est pas ou plus valide.",
  'back' => "Retour au site",
  'footer' => "\n\n—\nVous recevez ce message car vous vous êtes inscrit sur patrickhaemers.be.\nSe désinscrire : %s",
 ],
 'nl' => [
  'm_ok' => "Bedankt. Uw bericht is aan de familie bezorgd.",
  'm_empty' => "Het bericht is leeg.",
  'm_long' => "Het bericht is te lang (maximaal 5 000 tekens).",
  'm_busy' => "Te veel berichten op korte tijd. Probeer het later opnieuw.",
  'ok_sent' => "Bedankt! U ontving zonet een bevestigingsmail. Klik op de link erin om uw inschrijving te bevestigen.",
  'ok_already' => "Dit adres is al ingeschreven. Bedankt!",
  'bad_email' => "Dit e-mailadres lijkt niet geldig.",
  'err' => "De inschrijving kon niet worden opgeslagen. Probeer het later opnieuw.",
  'conf_subject' => "Bevestig uw inschrijving — patrickhaemers.be",
  'conf_body' => "Hallo,\n\nU vroeg om op de hoogte te blijven van nieuws op patrickhaemers.be.\nKlik op deze link om te bevestigen:\n\n%s\n\nHebt u dit niet zelf aangevraagd? Negeer dan dit bericht: u ontvangt niets.\n\nDe familie van Patrick Haemers",
  'confirmed_title' => "Inschrijving bevestigd",
  'confirmed' => "Bedankt. U ontvangt een e-mail telkens als er iets nieuws op de website staat. Elk bericht bevat een link om u uit te schrijven.",
  'unsub_title' => "Uitschrijving",
  'unsub' => "Uw adres is van de lijst verwijderd. U ontvangt geen berichten meer.",
  'invalid' => "Deze link is niet (meer) geldig.",
  'back' => "Terug naar de website",
  'footer' => "\n\n—\nU ontvangt dit bericht omdat u zich inschreef op patrickhaemers.be.\nUitschrijven: %s",
 ],
 'uk' => [
  'm_ok' => "Дякуємо. Ваше повідомлення передано родині.",
  'm_empty' => "Повідомлення порожнє.",
  'm_long' => "Повідомлення задовге (максимум 5 000 символів).",
  'm_busy' => "Забагато повідомлень за короткий час. Спробуйте пізніше.",
  'ok_sent' => "Дякуємо! Ми надіслали вам лист для підтвердження. Перейдіть за посиланням у ньому, щоб завершити підписку.",
  'ok_already' => "Цю адресу вже підписано. Дякуємо!",
  'bad_email' => "Ця адреса електронної пошти виглядає неправильною.",
  'err' => "Не вдалося зберегти підписку. Спробуйте пізніше.",
  'conf_subject' => "Підтвердьте підписку — patrickhaemers.be",
  'conf_body' => "Вітаємо!\n\nВи попросили повідомляти вас про новини сайту patrickhaemers.be.\nЩоб підтвердити, перейдіть за посиланням:\n\n%s\n\nЯкщо ви цього не робили, просто проігноруйте цей лист — ви нічого не отримаєте.\n\nРодина Патріка Гамерса",
  'confirmed_title' => "Підписку підтверджено",
  'confirmed' => "Дякуємо. Ви отримуватимете лист щоразу, коли на сайті з'являтиметься щось нове. У кожному листі є посилання для відписки.",
  'unsub_title' => "Відписка",
  'unsub' => "Вашу адресу видалено зі списку. Ви більше не отримуватимете листів.",
  'invalid' => "Це посилання недійсне.",
  'back' => "Повернутися на сайт",
  'footer' => "\n\n—\nВи отримали цей лист, бо підписалися на patrickhaemers.be.\nВідписатися: %s",
 ],
];

function store_path() {
    $dir = dirname(__DIR__) . '/newsletter-patrickhaemers';
    if (!is_dir($dir) && !@mkdir($dir, 0700, true)) {
        $dir = __DIR__ . '/.newsletter';
        if (!is_dir($dir)) { @mkdir($dir, 0700, true); }
        @file_put_contents($dir . '/.htaccess', "Require all denied\nDeny from all\n");
    }
    return $dir . '/abonnes.json';
}
// Ouvre la liste verrouillée, applique $fn, réécrit si $fn renvoie true
function with_list(callable $fn) {
    $fp = @fopen(store_path(), 'c+');
    if (!$fp) return null;
    flock($fp, LOCK_EX);
    $raw = stream_get_contents($fp);
    $list = $raw ? json_decode($raw, true) : [];
    if (!is_array($list)) $list = [];
    $res = $fn($list);
    if ($res !== false) {
        ftruncate($fp, 0); rewind($fp);
        fwrite($fp, json_encode($list, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
        fflush($fp);
    }
    flock($fp, LOCK_UN); fclose($fp);
    return $list;
}
function send_mail($to, $subject, $body, $unsubUrl = null) {
    $h  = "From: =?UTF-8?B?" . base64_encode('Patrick Haemers — le site de la famille') . "?= <" . FROM . ">\r\n";
    $h .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
    if ($unsubUrl) $h .= "List-Unsubscribe: <" . $unsubUrl . ">\r\n";
    return @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $h);
}
function messages_html() {
    $all = json_decode((string)@file_get_contents(dirname(store_path()) . '/messages.json'), true);
    if (!is_array($all) || !$all) return '<h2>Messages reçus</h2><p><small>Aucun message pour l\'instant.</small></p>';
    $out = '<h2>Messages reçus (' . count($all) . ')</h2>';
    foreach (array_reverse($all) as $m) {
        $who = trim(($m['nom'] !== '' ? $m['nom'] : 'Anonyme') . ($m['email'] !== '' ? ' — ' . $m['email'] : ''));
        $out .= '<div class="r"><small>' . htmlspecialchars($m['date'] . ' · ' . strtoupper($m['langue']) . ' · ' . $m['page']) . '</small><br><b>' . htmlspecialchars($who) . '</b><br>' . nl2br(htmlspecialchars($m['message'])) . '</div>';
    }
    return $out;
}
function lang_of($l) { return in_array($l, ['fr', 'nl', 'uk'], true) ? $l : 'fr'; }
function page($lang, $title, $text) {
    global $T;
    $home = SITE . ($lang === 'fr' ? '/' : '/' . $lang . '/');
    header('Content-Type: text/html; charset=utf-8');
    echo '<!DOCTYPE html><html lang="' . $lang . '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>' . htmlspecialchars($title) . ' — Patrick Haemers</title>'
       . '<style>body{margin:0;background:#121314;color:#ece8df;font-family:system-ui,sans-serif;line-height:1.6;display:flex;min-height:100vh;align-items:center;justify-content:center}main{max-width:520px;padding:32px 24px}h1{font-weight:500;font-size:26px;margin:0 0 12px}a{color:#ece8df;text-decoration-color:#c2443a;text-underline-offset:3px}</style></head><body><main><h1>'
       . htmlspecialchars($title) . '</h1><p>' . htmlspecialchars($text) . '</p><p><a href="' . $home . '">' . htmlspecialchars($T[$lang]['back']) . '</a></p></main></body></html>';
    exit;
}
function json_out($ok, $msg) {
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    echo json_encode(['ok' => $ok, 'message' => $msg], JSON_UNESCAPED_UNICODE);
    exit;
}

$a = isset($_GET['a']) ? $_GET['a'] : '';

// ---------- Inscription (formulaire du site) ----------
if ($_SERVER['REQUEST_METHOD'] === 'POST' && $a === 'subscribe') {
    $lang = lang_of(isset($_POST['lang']) ? $_POST['lang'] : 'fr');
    $L = $T[$lang];
    if (!empty($_POST['website'])) json_out(true, $L['ok_sent']);           // piège à robots
    $email = strtolower(trim(isset($_POST['email']) ? $_POST['email'] : ''));
    if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 200) json_out(false, $L['bad_email']);
    $action = null; $token = null;
    $list = with_list(function (&$list) use ($email, $lang, &$action, &$token) {
        if (isset($list[$email]) && !empty($list[$email]['confirme'])) { $action = 'already'; return false; }
        if (isset($list[$email]) && time() - $list[$email]['demande'] < 600) { $action = 'recent'; return false; }
        $token = bin2hex(random_bytes(16));
        $list[$email] = ['jeton' => $token, 'langue' => $lang, 'confirme' => false, 'demande' => time()];
        $action = 'send';
        return true;
    });
    if ($list === null) json_out(false, $L['err']);
    if ($action === 'already') json_out(true, $L['ok_already']);
    if ($action === 'recent') json_out(true, $L['ok_sent']);
    $link = SITE . '/newsletter.php?a=confirm&t=' . $token;
    if (!send_mail($email, $L['conf_subject'], sprintf($L['conf_body'], $link))) json_out(false, $L['err']);
    json_out(true, $L['ok_sent']);
}

// ---------- Témoignage / information envoyée à la famille ----------
if ($_SERVER['REQUEST_METHOD'] === 'POST' && $a === 'message') {
    $lang = lang_of(isset($_POST['lang']) ? $_POST['lang'] : 'fr');
    $L = $T[$lang];
    if (!empty($_POST['website'])) json_out(true, $L['m_ok']);             // piège à robots
    $msg = trim(isset($_POST['message']) ? (string)$_POST['message'] : '');
    $name = mb_substr(trim(isset($_POST['nom']) ? (string)$_POST['nom'] : ''), 0, 120);
    $email = strtolower(trim(isset($_POST['email']) ? (string)$_POST['email'] : ''));
    $page = mb_substr(trim(isset($_POST['page']) ? (string)$_POST['page'] : ''), 0, 200);
    if ($msg === '') json_out(false, $L['m_empty']);
    if (mb_strlen($msg) > 5000) json_out(false, $L['m_long']);
    if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) json_out(false, $L['bad_email']);
    $file = dirname(store_path()) . '/messages.json';
    $fp = @fopen($file, 'c+');
    if (!$fp) json_out(false, $L['err']);
    flock($fp, LOCK_EX);
    $all = json_decode(stream_get_contents($fp), true);
    if (!is_array($all)) $all = [];
    $recent = 0;
    foreach ($all as $m) if (time() - $m['t'] < 3600) $recent++;
    if ($recent >= 30) { flock($fp, LOCK_UN); fclose($fp); json_out(false, $L['m_busy']); }
    $all[] = ['t' => time(), 'date' => date('Y-m-d H:i'), 'langue' => $lang, 'nom' => $name, 'email' => $email, 'page' => $page, 'message' => $msg];
    ftruncate($fp, 0); rewind($fp);
    fwrite($fp, json_encode($all, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
    fflush($fp); flock($fp, LOCK_UN); fclose($fp);
    $body = "Nouveau message reçu sur patrickhaemers.be\n\n"
          . "Nom : " . ($name !== '' ? $name : '(non indiqué)') . "\n"
          . "E-mail : " . ($email !== '' ? $email : '(non indiqué)') . "\n"
          . "Langue : " . strtoupper($lang) . "\nPage : " . $page . "\n\n" . $msg . "\n";
    $h  = "From: =?UTF-8?B?" . base64_encode('patrickhaemers.be') . "?= <" . FROM . ">\r\n";
    if ($email !== '') $h .= "Reply-To: " . $email . "\r\n";
    $h .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
    @mail(FAMILY_TO, '=?UTF-8?B?' . base64_encode('Nouveau message sur patrickhaemers.be' . ($name !== '' ? ' — ' . $name : '')) . '?=', $body, $h);
    json_out(true, $L['m_ok']);
}

// ---------- Confirmation / désinscription (liens des e-mails) ----------
if ($a === 'confirm' || $a === 'unsub') {
    $t = isset($_GET['t']) ? preg_replace('/[^a-f0-9]/', '', $_GET['t']) : '';
    $found = null;
    with_list(function (&$list) use ($t, $a, &$found) {
        if (strlen($t) !== 32) return false;
        foreach ($list as $em => $row) {
            if (hash_equals($row['jeton'], $t)) {
                $found = $row['langue'];
                if ($a === 'confirm') { $list[$em]['confirme'] = true; $list[$em]['confirme_le'] = date('Y-m-d'); }
                else { unset($list[$em]); }
                return true;
            }
        }
        return false;
    });
    $lang = $found ?: 'fr';
    $L = $T[$lang];
    if (!$found) page($lang, $L['unsub_title'], $L['invalid']);
    if ($a === 'confirm') page($lang, $L['confirmed_title'], $L['confirmed']);
    page($lang, $L['unsub_title'], $L['unsub']);
}

// ---------- Espace famille : envoyer une nouveauté ----------
if (isset($_GET['admin'])) {
    header('Content-Type: text/html; charset=utf-8');
    header('Cache-Control: no-store');
    $key = (string)$_GET['admin'];
    if (!hash_equals(ADMIN_HASH, hash('sha256', $key))) { http_response_code(404); exit('Not found'); }
    $list = with_list(function (&$l) { return false; }) ?: [];
    $conf = array_filter($list, function ($r) { return !empty($r['confirme']); });
    $count = ['fr' => 0, 'nl' => 0, 'uk' => 0];
    foreach ($conf as $r) $count[$r['langue']]++;
    $report = '';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $subj = trim(isset($_POST['sujet']) ? $_POST['sujet'] : '');
        $msgs = [];
        foreach (['fr', 'nl', 'uk'] as $l) $msgs[$l] = trim(isset($_POST['msg_' . $l]) ? $_POST['msg_' . $l] : '');
        $test = trim(isset($_POST['test']) ? $_POST['test'] : '');
        if ($subj === '' || $msgs['fr'] === '') { $report = "Le sujet et le message en français sont obligatoires."; }
        elseif ($test !== '') {
            $ok = filter_var($test, FILTER_VALIDATE_EMAIL) && send_mail($test, '[TEST] ' . $subj, $msgs['fr'] . sprintf($T['fr']['footer'], SITE . '/newsletter.php?a=unsub&t=test'));
            $report = $ok ? "Message de test envoyé à " . htmlspecialchars($test) . "." : "L'envoi du test a échoué.";
        } else {
            $sent = 0; $fail = 0;
            foreach ($conf as $em => $r) {
                $l = $r['langue'];
                $body = ($msgs[$l] !== '' ? $msgs[$l] : $msgs['fr']);
                $un = SITE . '/newsletter.php?a=unsub&t=' . $r['jeton'];
                if (send_mail($em, $subj, $body . sprintf($T[$l]['footer'], $un), $un)) $sent++; else $fail++;
                usleep(200000);
            }
            $report = "Envoyé à $sent abonné(s)" . ($fail ? ", $fail échec(s)" : '') . '.';
        }
    }
    $mailOk = function_exists('mail') ? 'oui' : 'non';
    echo '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Nouveautés — envoi</title>'
       . '<style>body{background:#121314;color:#ece8df;font-family:system-ui,sans-serif;line-height:1.5;margin:0}main{max-width:720px;margin:0 auto;padding:28px 18px}input,textarea{width:100%;box-sizing:border-box;background:#1c1e22;color:#ece8df;border:1px solid #2e3036;border-radius:8px;padding:10px;font:inherit;margin:4px 0 14px}textarea{min-height:140px}button{background:#c2443a;color:#fff;border:0;border-radius:8px;padding:12px 18px;font:inherit;cursor:pointer;margin-right:8px}.r{background:#23262c;border-left:3px solid #7fb7a3;padding:10px 12px;margin:0 0 16px}small{color:#8e8a82}</style></head><body><main>'
       . '<h1>Envoyer une nouveauté</h1>'
       . '<p>Abonnés confirmés : <b>' . count($conf) . '</b> (FR ' . $count['fr'] . ' · NL ' . $count['nl'] . ' · УКР ' . $count['uk'] . ') · en attente de confirmation : ' . (count($list) - count($conf)) . '<br><small>Fonction d\'envoi disponible sur le serveur : ' . $mailOk . '</small></p>'
       . ($report ? '<p class="r">' . $report . '</p>' : '')
       . '<form method="post"><label>Sujet</label><input name="sujet" required placeholder="Nouveau sur patrickhaemers.be : …">'
       . '<label>Message en français (obligatoire)</label><textarea name="msg_fr" required placeholder="Bonjour,&#10;&#10;Nous venons d\'ajouter … : https://patrickhaemers.be/…&#10;&#10;La famille de Patrick Haemers"></textarea>'
       . '<label>Message en néerlandais <small>(vide = la version française est envoyée)</small></label><textarea name="msg_nl"></textarea>'
       . '<label>Message en ukrainien <small>(vide = la version française est envoyée)</small></label><textarea name="msg_uk"></textarea>'
       . '<label>Envoyer d\'abord un test à <small>(laisser vide pour envoyer à tous les abonnés)</small></label><input name="test" type="email" placeholder="votre adresse">'
       . '<button type="submit">Envoyer</button></form>'
       . '<p><small>Le lien de désinscription est ajouté automatiquement en bas de chaque message.</small></p>'
       . messages_html() . '</main></body></html>';
    exit;
}

http_response_code(404);
echo 'Not found';
