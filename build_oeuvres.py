#!/usr/bin/env python3
"""Génère une page par œuvre (FR/NL/UK) à partir des fiches de la médiathèque,
et ajoute le lien « fiche complète » sur chaque fiche des pages d'accueil."""
import json, os, re, html, urllib.parse, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories import STORIES, newsletter_block, NEWS_CSS, share_block, SHARE_CSS

REPO = '/home/claude/ph-repo'
SITE = 'https://patrickhaemers.be'
SLUGS = ['ma-vie-avec-patrick-haemers', 'de-bende-haemers', 'serie-haemers-ennemi-public',
         'le-paradis-perdu-soldout', 'les-orages-de-la-vie', 'devoir-d-enquete', 'chasse-a-l-homme',
         'la-rancon-d-une-vie', 'bloed-zonder-tranen', 'baa-60-ans', 'affaires-sensibles-france-inter',
         'lacroix-ik-was-gangster', 'carte-rtbf-sur-les-traces', 'policier-eric-clavie',
         'avocat-trente-ans-apres', 'brussels-times-vdb', 'wikipedia', 'qui-brussels-sound-revolution']
EXTRA_LINKS = {  # liens qui ne figurent pas dans le bouton de la fiche
    'de-bende-haemers': ['https://web.archive.org/web/20131202223703/http://www.vier.be/debendehaemers/tijdslijn'],
    'serie-haemers-ennemi-public': ['https://auvio.rtbf.be/media/haemers-l-ennemi-public-numero-1-haemers-l-ennemi-public-numero-1-s01-3569128'],
    'carte-rtbf-sur-les-traces': ['https://www.google.com/maps/d/viewer?mid=1YuR7yP2V1aD42E751d-te59r2nt7Gpw'],
    'wikipedia': ['https://en.wikipedia.org/wiki/Patrick_Haemers'],
    'qui-brussels-sound-revolution': ['https://www.youtube.com/watch?v=bMhn8woIgHI'],
}
L = {
 'fr': dict(prefix='', back='← Toutes les œuvres', where='Où le trouver', orig='Source originale',
            arch='Copie d\'archive', all='Toutes les copies d\'archive', none='Pas de lien en ligne connu pour cette œuvre.',
            note='Si la page d\'origine disparaît, la copie d\'archive de l\'Internet Archive reste consultable. La famille conserve aussi une copie privée de chaque source.',
            prev='Œuvre précédente', next='Œuvre suivante', home='Accueil', works='Œuvres', site='Patrick Haemers',
            foot='Site de la famille de Patrick Haemers · Dernière mise à jour : décembre 2026', fiche='Fiche complète',
            locale='fr_BE'),
 'nl': dict(prefix='/nl', back='← Alle werken', where='Waar te vinden', orig='Originele bron',
            arch='Archiefkopie', all='Alle archiefkopieën', none='Geen gekende online link voor dit werk.',
            note='Als de oorspronkelijke pagina verdwijnt, blijft de archiefkopie van het Internet Archive raadpleegbaar. De familie bewaart ook een private kopie van elke bron.',
            prev='Vorig werk', next='Volgend werk', home='Home', works='Werken', site='Patrick Haemers',
            foot='Website van de familie van Patrick Haemers · Laatst bijgewerkt: december 2026', fiche='Volledige fiche',
            locale='nl_BE'),
 'uk': dict(prefix='/uk', back='← Усі твори', where='Де знайти', orig='Оригінальне джерело',
            arch='Архівна копія', all='Усі архівні копії', none='Відомого посилання в інтернеті немає.',
            note='Якщо оригінальна сторінка зникне, архівна копія в Internet Archive залишиться доступною. Родина також зберігає приватну копію кожного джерела.',
            prev='Попередній твір', next='Наступний твір', home='Головна', works='Твори', site='Патрік Гамерс',
            foot='Сайт родини Патріка Гамерса · Останнє оновлення: грудень 2026', fiche='Повна картка',
            locale='uk_UA'),
}

VC = {'fr': ('visites depuis le 7 décembre 2026', 'fr-BE'),
      'nl': ('bezoeken sinds 7 december 2026', 'nl-BE'),
      'uk': ('відвідувань з 7 грудня 2026 р.', 'uk-UA')}

def counter(page, lang):
    label, loc = VC[lang]
    block = ('<p class="visits"><span id="vc">…</span> ' + label + '</p>'
             '<script>(function(){var e=document.getElementById("vc"),k="ph_visit",h=0;'
             'try{h=!sessionStorage.getItem(k);}catch(x){}'
             'fetch("/compteur.php"+(h?"?hit=1&l=' + lang + '":""),{method:h?"POST":"GET",cache:"no-store"})'
             '.then(function(r){return r.json();}).then(function(d){'
             'try{sessionStorage.setItem(k,"1");}catch(x){}'
             'e.textContent=Number(d.total).toLocaleString("' + loc + '");})'
             '.catch(function(){e.parentNode.style.display="none";});})();</script>')
    css = '.visits{margin:8px 0 0;font-size:13px;color:var(--mute)}\n'
    assert page.count('</div></footer>') == 1
    page = page.replace('</div></footer>', block + '</div></footer>')
    page = page.replace('</style>', css + NEWS_CSS + SHARE_CSS + '</style>', 1)
    assert page.count('<footer>') == 1
    return page.replace('<footer>', share_block(lang) + '\n' + newsletter_block(lang) + '\n<footer>', 1)

def wayback():
    p = os.path.join(os.path.dirname(__file__), 'wayback.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

def card_spans(s):
    """Renvoie [(start, end)] des fiches de la médiathèque, dans l'ordre."""
    a = s.index('id="mediatheque"'); b = s.index('id="sources"')
    spans = []
    for m in re.finditer(r'<h3>', s[a:b]):
        h = a + m.start()
        st = s.rfind('<div class="card"', a, h)
        depth, i = 0, st
        for t in re.finditer(r'<(/?)div\b', s[st:]):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                end = st + t.end() + s[st + t.end():].index('>') + 1
                break
        spans.append((st, end))
    return spans

def strip(x):
    return html.unescape(re.sub(r'<[^>]+>', ' ', x)).split()

def build_lang(lang, wb):
    c = L[lang]
    idx = os.path.join(REPO, lang if lang != 'fr' else '', 'index.html')
    s = open(idx, encoding='utf-8').read()
    style = re.search(r'<style>.*?</style>', s, re.S).group(0)
    style = style.replace('</style>', '.work{max-width:780px;padding:36px 0 60px}.work .card{padding:26px}.work h1{font-family:Oswald,sans-serif;font-weight:500;font-size:34px;line-height:1.2;margin:4px 0 8px}.work .thumb{max-height:none}.work .links{margin-top:28px}.work .links h2{font-family:Oswald,sans-serif;font-weight:500;font-size:22px;margin:0 0 10px}.work .links li{margin:6px 0;word-break:break-word}.work .links .note{color:var(--mute);font-size:14px}.pn{display:flex;justify-content:space-between;gap:16px;margin-top:30px;font-size:14px}.crumb{font-size:14px;color:var(--mute);margin-bottom:14px}.crumb a{color:var(--soft)}h3 a.fl{text-decoration:none}h3 a.fl:hover{color:var(--redl)}a.fiche{font-size:14px}.story{margin-top:30px}.story h2{font-family:Oswald,sans-serif;font-weight:500;font-size:26px;margin:0 0 12px}.story p{font-family:"Libre Baskerville",serif;font-size:16px;line-height:1.8;color:#ddd8cd;margin:0 0 16px}.story h3{font-family:Oswald,sans-serif;font-weight:500;font-size:16px;color:var(--soft);margin:22px 0 6px}.story ul{font-size:14px;color:var(--soft);padding-left:18px}\n</style>')
    spans = card_spans(s)
    assert len(spans) == len(SLUGS), (lang, len(spans))
    cards = [s[a:b] for a, b in spans]
    titles = [html.unescape(re.search(r'<h3>(.*?)</h3>', k).group(1)) for k in cards]
    # 1. pages
    for i, (slug, card) in enumerate(zip(SLUGS, cards)):
        title = titles[i]
        body = card.replace('<h3>', '<h1>', 1).replace('</h3>', '</h1>', 1)
        body = body.replace('src="../img/', 'src="/img/').replace('src="img/', 'src="/img/')
        body = body.replace('loading="lazy"', '', 1) if 'thumb' in body[:200] else body
        body = body.replace('<details class="resume">', '<details class="resume" open>')
        body = re.sub(r'<a class="go"[^>]*>.*?</a>', '', body)
        urls = re.findall(r'<a class="go" href="([^"]+)"', card) + EXTRA_LINKS.get(slug, [])
        items = []
        for u in urls:
            if u.startswith('https://web.archive.org/'):
                items.append('<li><a href="%s" target="_blank" rel="noopener">%s</a> — %s</li>' % (html.escape(u), c['arch'], html.escape(urllib.parse.urlsplit(u.split('/', 5)[5]).netloc)))
                continue
            snap = wb.get(u)
            items.append('<li><a href="%s" target="_blank" rel="noopener">%s</a> — %s<br>' % (html.escape(u), c['orig'], html.escape(urllib.parse.urlsplit(u).netloc)))
            if snap:
                items[-1] += '<a href="%s" target="_blank" rel="noopener">%s</a> · ' % (html.escape(snap), c['arch'])
            items[-1] += '<a href="https://web.archive.org/web/*/%s" target="_blank" rel="noopener">%s</a></li>' % (html.escape(u), c['all'])
        links = ('<ul>' + ''.join(items) + '</ul><p class="note">' + c['note'] + '</p>') if items else '<p class="note">' + c['none'] + '</p>'
        meta = re.search(r'<div class="meta">(.*?)</div>', card)
        ptxt = re.search(r'<p>(.*?)</p>', card)
        desc = ' '.join(strip((meta.group(1) if meta else '') + ' — ' + (ptxt.group(1) if ptxt else '')))[:300]
        url = '%s%s/oeuvres/%s/' % (SITE, c['prefix'], slug)
        alts = ''.join('<link rel="alternate" hreflang="%s" href="%s%s/oeuvres/%s/">\n' % (k, SITE, L[k]['prefix'], slug) for k in L)
        alts += '<link rel="alternate" hreflang="x-default" href="%s/oeuvres/%s/">\n' % (SITE, slug)
        ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": title, "url": url,
              "description": desc, "inLanguage": lang,
              "about": {"@type": "Person", "name": "Patrick Haemers", "url": SITE + '/'}}
        if urls: ld["sameAs"] = urls
        prev_l = '<a href="%s/oeuvres/%s/">← %s</a>' % (c['prefix'], SLUGS[i-1], html.escape(titles[i-1])) if i > 0 else '<span></span>'
        next_l = '<a href="%s/oeuvres/%s/">%s →</a>' % (c['prefix'], SLUGS[i+1], html.escape(titles[i+1])) if i < len(SLUGS)-1 else '<span></span>'
        langs = ''.join('<a href="%s/oeuvres/%s/"%s>%s</a>' % (L[k]['prefix'], slug, ' aria-current="true"' if k == lang else '', {'fr': 'FR', 'nl': 'NL', 'uk': 'УКР'}[k]) for k in L)
        page = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — {c['site']}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(title)} — {c['site']}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:locale" content="{c['locale']}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500&family=Libre+Baskerville:ital@0;1&family=Inter:wght@400;500&display=swap" rel="stylesheet">
{style}
</head>
<body>
<nav><div class="wrap"><a class="logo" href="{c['prefix']}/">{c['site'].upper()}</a><a class="l" href="{c['prefix']}/#mediatheque">{c['back']}</a><span class="langs">{langs}</span></div></nav>
<main class="wrap work">
<div class="crumb"><a href="{c['prefix']}/">{c['home']}</a> › <a href="{c['prefix']}/#mediatheque">{c['works']}</a></div>
{body}
{STORIES.get(slug, {}).get(lang, '')}
<section class="links"><h2>{c['where']}</h2>{links}</section>
<div class="pn">{prev_l}{next_l}</div>
</main>
<footer><div class="wrap"><p>{c['foot']}</p></div></footer>
</body>
</html>
'''
        d = os.path.join(REPO, c['prefix'].strip('/'), 'oeuvres', slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(counter(page, lang))
    # 2. liens depuis les fiches de l'accueil (de la fin vers le début pour garder les positions)
    for i in range(len(spans) - 1, -1, -1):
        a, b = spans[i]
        k = cards[i]
        href = '%s/oeuvres/%s/' % (c['prefix'], SLUGS[i])
        k = re.sub(r'<h3>(.*?)</h3>', lambda m: '<h3><a class="fl" href="%s">%s</a></h3>' % (href, m.group(1)), k, count=1)
        # lien « fiche complète » juste avant la fermeture de la fiche
        k = k[:k.rfind('</div>')] + '<a class="fiche" href="%s">%s →</a></div>' % (href, c['fiche'])
        s = s[:a] + k + s[b:]
    s = s.replace('</style>', 'h3 a.fl{text-decoration:none}h3 a.fl:hover{color:var(--redl)}a.fiche{font-size:14px;color:var(--soft)}\n</style>', 1)
    open(idx, 'w', encoding='utf-8').write(counter(s, lang))
    return titles

def sitemap():
    rows = []
    def entry(path):
        loc = SITE + L['fr']['prefix'] + path
        out = []
        for k in L:
            alts = ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s%s%s"/>' % (j, SITE, L[j]['prefix'], path) for j in L)
            out.append('<url><loc>%s%s%s</loc><lastmod>2026-12-06</lastmod>%s</url>' % (SITE, L[k]['prefix'], path, alts))
        return out
    rows += entry('/')
    for slug in SLUGS:
        rows += entry('/oeuvres/%s/' % slug)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n'
    open(os.path.join(REPO, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)

if __name__ == '__main__':
    wb = wayback()
    for lang in L:
        t = build_lang(lang, wb)
        print(lang, len(t), 'pages')
    sitemap()
    print('sitemap ok, wayback snapshots:', len(wb))
