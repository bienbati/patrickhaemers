# Contenus longs propres à certaines pages d'œuvre (FR / NL / UK)
SRC_SOLDOUT = [
    ('https://www.rtbf.be/article/soldout-de-retour-le-duo-electro-belge-signe-la-bande-originale-de-la-serie-haemers-11816881', 'RTBF (Jam), 17/11/2026'),
    ('https://www.parismatch.be/culture/musique/2018/03/27/soldout-la-fin-dune-histoire-ZJ3DXFBARRBJ3PFUPA2BCCT3FM/', 'Paris Match Belgique, 27/03/2018'),
    ('https://www.abconcerts.be/en/news/abtv/stay-at-home-and-rewatch-the-full-concert-of-soldout-on-ab-canape/3013/', 'Ancienne Belgique — concert du 11/12/2018'),
    ('https://www.dhnet.be/medias/cinema/2015/02/07/magritte-2015-les-dardenne-meilleurs-realisateurs-emilie-dequenne-meilleure-actrice-JS5DATCF6BHRRH5ZLWE5NA57GY/', 'La DH, 07/02/2015 — Magritte du cinéma'),
]

def _src(title):
    return '<h3>%s</h3><ul>' % title + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, t) for u, t in SRC_SOLDOUT) + '</ul>'

STORIES = {
 'le-paradis-perdu-soldout': {
  'fr': '''<section class="story"><h2>Le retour de Soldout</h2>
<p>Pendant quinze ans, Soldout a été l'un des noms phares de la scène électro belge. Formé à Bruxelles en 2003, le duo réunit Charlotte Maison, à la voix et aux textes, et David Baboulis, au son et à la production. Cinq albums, des concerts à travers le monde et, en 2015, le Magritte de la meilleure musique originale pour <i>Puppylove</i>, le film de Delphine Lehericey.</p>
<p>En mars 2018, le groupe annonce la fin de l'aventure. Le 11 décembre 2018, jour de ses quinze ans, Soldout fait ses adieux dans une Ancienne Belgique complète.</p>
<p>Près de huit ans plus tard, Delphine Lehericey réalise la série <i>Haemers – L'ennemi public n°1</i> et veut retrouver le son de Soldout : sombre, mélodique, électronique, nourri des années 80 et 90. Charlotte et David acceptent de ressortir le nom, pour cette seule occasion. Avec un défi lancé par la réalisatrice : chanter en français, une première pour Charlotte, qui chantait jusque-là en anglais.</p>
<p>Le 17 novembre 2026, la radio Jam de la RTBF dévoile en exclusivité deux titres : « Pourquoi », un électropop qui renoue avec les débuts du groupe, et « La nuit », une ballade dream-pop coécrite avec Sophie D'aubreby. L'album <i>Le Paradis Perdu (Soundtrack from Haemers)</i> sort le 20 novembre 2026, quelques jours avant la série : en intégralité sur RTBF Auvio le 26 novembre, puis sur La Une à partir du 30 novembre.</p>
''' + _src('Sources') + '</section>',
  'nl': '''<section class="story"><h2>De terugkeer van Soldout</h2>
<p>Vijftien jaar lang was Soldout een van de grote namen van de Belgische elektroscene. Het duo werd in 2003 in Brussel opgericht door Charlotte Maison, zang en teksten, en David Baboulis, klank en productie. Vijf albums, concerten over de hele wereld en, in 2015, de Magritte voor de beste originele muziek voor <i>Puppylove</i>, de film van Delphine Lehericey.</p>
<p>In maart 2018 kondigt de groep het einde aan. Op 11 december 2018, de dag van haar vijftiende verjaardag, neemt Soldout afscheid in een uitverkochte Ancienne Belgique.</p>
<p>Bijna acht jaar later regisseert Delphine Lehericey de reeks <i>Haemers – L'ennemi public n°1</i> en wil ze de sound van Soldout terug: donker, melodieus, elektronisch, gevoed door de jaren 80 en 90. Charlotte en David halen de naam opnieuw boven, alleen voor deze gelegenheid. Met een uitdaging van de regisseur: zingen in het Frans, een primeur voor Charlotte, die tot dan in het Engels zong.</p>
<p>Op 17 november 2026 stelt de RTBF-zender Jam in exclusiviteit twee nummers voor: „Pourquoi”, elektropop die teruggrijpt naar de beginjaren van de groep, en „La nuit”, een dreampopballade geschreven met Sophie D'aubreby. Het album <i>Le Paradis Perdu (Soundtrack from Haemers)</i> verschijnt op 20 november 2026, enkele dagen voor de reeks: volledig op RTBF Auvio op 26 november, daarna op La Une vanaf 30 november.</p>
''' + _src('Bronnen') + '</section>',
  'uk': '''<section class="story"><h2>Повернення Soldout</h2>
<p>П'ятнадцять років Soldout був одним із головних імен бельгійської електронної сцени. Дует заснували в Брюсселі 2003 року Шарлотта Мезон (вокал і тексти) та Давид Бабуліс (звук і продюсування). П'ять альбомів, концерти по всьому світу, а 2015 року — бельгійська кінопремія «Магрітт» за найкращу оригінальну музику до фільму <i>Puppylove</i> режисерки Дельфін Леерісе.</p>
<p>У березні 2018 року гурт оголосив про завершення. 11 грудня 2018 року, у день свого п'ятнадцятиріччя, Soldout попрощався з публікою в аншлаговому залі Ancienne Belgique.</p>
<p>Майже через вісім років Дельфін Леерісе знімає серіал <i>Haemers – L'ennemi public n°1</i> і хоче повернути звучання Soldout: темне, мелодійне, електронне, натхненне 80-ми та 90-ми. Шарлотта й Давид погоджуються знову взяти цю назву — лише заради цієї нагоди. Режисерка поставила їм виклик: співати французькою, уперше для Шарлотти, яка доти співала англійською.</p>
<p>17 листопада 2026 року радіо Jam (RTBF) ексклюзивно представило дві композиції: «Pourquoi» — електропоп у дусі перших років гурту, і «La nuit» — балада в стилі dream pop, написана разом із Софі Добребі. Альбом <i>Le Paradis Perdu (Soundtrack from Haemers)</i> вийшов 20 листопада 2026 року, за кілька днів до серіалу: повністю на RTBF Auvio 26 листопада, а з 30 листопада — на каналі La Une.</p>
''' + _src('Джерела') + '</section>',
 },
}

NEWS = {
 'fr': ("Être prévenu des nouveautés", "Laissez votre adresse e-mail : nous vous écrirons quand le site s'enrichit (une nouvelle œuvre, une correction, un document). Rien d'autre, et désinscription en un clic.", "Votre adresse e-mail", "M'inscrire", "Votre adresse ne sert qu'à ces messages et n'est jamais partagée.", "Un instant…"),
 'nl': ("Op de hoogte blijven", "Laat uw e-mailadres achter: we schrijven u wanneer er iets nieuws op de website staat (een nieuw werk, een correctie, een document). Niets anders, en uitschrijven met één klik.", "Uw e-mailadres", "Inschrijven", "Uw adres wordt alleen voor deze berichten gebruikt en nooit gedeeld.", "Even geduld…"),
 'uk': ("Отримувати новини сайту", "Залиште свою електронну адресу — ми напишемо, коли на сайті з'явиться щось нове (новий твір, виправлення, документ). Нічого іншого, відписатися можна одним кліком.", "Ваша електронна адреса", "Підписатися", "Адресу використовують лише для цих листів і ніколи нікому не передають.", "Зачекайте…"),
}

def newsletter_block(lang):
    h, p, ph, btn, small, wait = NEWS[lang]
    return ('<section class="news" id="nouveautes"><div class="wrap"><h2>' + h + '</h2><p>' + p + '</p>'
            '<form class="nl-form" novalidate><input type="hidden" name="lang" value="' + lang + '">'
            '<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">'
            '<input type="email" name="email" required autocomplete="email" placeholder="' + ph + '" aria-label="' + ph + '">'
            '<button type="submit">' + btn + '</button></form><p class="nl-msg" role="status" aria-live="polite"></p>'
            '<p class="nl-small">' + small + '</p></div></section>'
            '<script>(function(){var f=document.querySelector(".nl-form"),m=document.querySelector(".nl-msg");if(!f)return;'
            'f.addEventListener("submit",function(e){e.preventDefault();var b=f.querySelector("button");b.disabled=true;m.textContent="' + wait + '";'
            'fetch("/newsletter.php?a=subscribe",{method:"POST",body:new FormData(f)}).then(function(r){return r.json();})'
            '.then(function(d){m.textContent=d.message;if(d.ok){f.reset();}else{b.disabled=false;}})'
            '.catch(function(){m.textContent="Erreur / Fout / Помилка";b.disabled=false;});});})();</script>')

NEWS_CSS = ('.news{border-top:1px solid var(--line);padding:44px 0 8px}.news h2{font-family:Oswald,sans-serif;font-weight:500;font-size:26px;margin:0 0 10px}'
            '.news p{max-width:640px;color:var(--soft);margin:0 0 14px}.nl-form{display:flex;gap:10px;flex-wrap:wrap;max-width:560px}'
            '.nl-form input[type=email]{flex:1 1 240px;background:var(--panel);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:12px 14px;font:inherit}'
            '.nl-form button{background:var(--red);color:#fff;border:0;border-radius:8px;padding:12px 20px;font:inherit;cursor:pointer}.nl-form button:disabled{opacity:.6}'
            '.nl-form .hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}.nl-msg{min-height:1.2em;color:var(--ink)!important;margin:10px 0 4px!important}.nl-small{font-size:13px;color:var(--mute)!important}\n')

SHARE = {
 'fr': ("Partager un témoignage ou une information",
        "Vous avez connu cette période, vous avez été témoin d'un fait, ou vous avez une information, une précision, une photo ou un document ? Vous pouvez l'écrire ici. Chaque message est lu par la famille et n'est jamais publié sans l'accord de son auteur. Pour une photo ou un document, laissez votre adresse : nous vous recontacterons.",
        "Votre nom (facultatif)", "Votre e-mail (facultatif, pour une réponse)", "Votre message", "Envoyer à la famille", "Envoi…"),
 'nl': ("Een getuigenis of informatie delen",
        "Hebt u die periode meegemaakt, was u getuige van een gebeurtenis, of hebt u informatie, een verduidelijking, een foto of een document? U kunt het hier schrijven. Elk bericht wordt door de familie gelezen en wordt nooit gepubliceerd zonder toestemming van de auteur. Voor een foto of document: laat uw e-mailadres achter, dan nemen we contact met u op.",
        "Uw naam (optioneel)", "Uw e-mail (optioneel, voor een antwoord)", "Uw bericht", "Naar de familie sturen", "Bezig…"),
 'uk': ("Поділитися свідченням або інформацією",
        "Ви пам'ятаєте ті часи, були свідком певних подій або маєте інформацію, уточнення, фото чи документ? Напишіть нам тут. Кожне повідомлення читає родина, і воно ніколи не публікується без згоди автора. Якщо маєте фото чи документ, залиште свою адресу — ми з вами зв'яжемося.",
        "Ваше ім'я (необов'язково)", "Ваш e-mail (необов'язково, для відповіді)", "Ваше повідомлення", "Надіслати родині", "Надсилання…"),
}

def share_block(lang):
    h, p, ln, le, lm, btn, wait = SHARE[lang]
    return ('<section class="news share" id="temoignage"><div class="wrap"><h2>' + h + '</h2><p>' + p + '</p>'
            '<form class="sh-form" novalidate><input type="hidden" name="lang" value="' + lang + '"><input type="hidden" name="page" value="">'
            '<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">'
            '<div class="sh-row"><input type="text" name="nom" maxlength="120" autocomplete="name" placeholder="' + ln + '" aria-label="' + ln + '">'
            '<input type="email" name="email" autocomplete="email" placeholder="' + le + '" aria-label="' + le + '"></div>'
            '<textarea name="message" required maxlength="5000" rows="5" placeholder="' + lm + '" aria-label="' + lm + '"></textarea>'
            '<button type="submit">' + btn + '</button></form><p class="sh-msg" role="status" aria-live="polite"></p></div></section>'
            '<script>(function(){var f=document.querySelector(".sh-form"),m=document.querySelector(".sh-msg");if(!f)return;'
            'f.page.value=location.pathname;f.addEventListener("submit",function(e){e.preventDefault();var b=f.querySelector("button");b.disabled=true;m.textContent="' + wait + '";'
            'fetch("/newsletter.php?a=message",{method:"POST",body:new FormData(f)}).then(function(r){return r.json();})'
            '.then(function(d){m.textContent=d.message;if(d.ok){f.reset();f.page.value=location.pathname;}b.disabled=false;})'
            '.catch(function(){m.textContent="Erreur / Fout / Помилка";b.disabled=false;});});})();</script>')

SHARE_CSS = ('.sh-form{display:flex;flex-direction:column;gap:10px;max-width:640px}.sh-row{display:flex;gap:10px;flex-wrap:wrap}'
             '.sh-row input{flex:1 1 220px}.sh-form input,.sh-form textarea{background:var(--panel);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:12px 14px;font:inherit}'
             '.sh-form textarea{resize:vertical;min-height:120px}.sh-form button{align-self:flex-start;background:var(--red);color:#fff;border:0;border-radius:8px;padding:12px 20px;font:inherit;cursor:pointer}'
             '.sh-form button:disabled{opacity:.6}.sh-form .hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}.sh-msg{min-height:1.2em;color:var(--ink)!important;margin:10px 0 0!important}\n')
