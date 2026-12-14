# Outils de construction de patrickhaemers.be (branche « outils », non déployée)

Le site publié est sur la branche `main` (déployée par OVH dans `www`). Cette branche garde les sources et scripts qui génèrent `main`.

- `src/index.fr.html` : **la source française à éditer** (jamais `index.html` de `main` directement : il est régénéré).
- `tr_nl.py`, `tr_uk.py` (+ `tr_common.py`) : traductions par paires « chaîne FR exacte → traduction ». Toute modification d'un texte FR doit être reportée ici, sinon le script s'arrête sur `MISSING`. Attention : certaines paires sont écrites avec `repr()` (apostrophes échappées `\'`).
- `build_oeuvres.py` : génère les 18 pages `/oeuvres/<slug>/` ×3 langues à partir des fiches de la médiathèque, ajoute les liens « Fiche complète », le compteur de visites, le formulaire témoignage et l'inscription aux nouveautés en bas de chaque page, et refait `sitemap.xml`.
- `stories.py` : textes longs propres à certaines pages (ex. « Le retour de Soldout ») + blocs formulaire nouveautés / témoignage (FR/NL/UK).
- `wayback.json` : copies Internet Archive datées utilisées dans les pages.
- `build_all.sh` : enchaîne tout. Chemins attendus : `/home/claude/src`, `/home/claude/ph-repo` (clone de `main`). Adapter si besoin.

Flux : modifier `src/index.fr.html` (+ paires NL/UK) → `sh build_all.sh` → commit/push `main` → OVH : Mes sites › ⋮ Website-www › Déployer Git › Valider.
