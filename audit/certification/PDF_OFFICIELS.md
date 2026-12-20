# PDF officiels — étape 9

Date : 20 décembre 2026. **Collection NON CERTIFIÉE jusqu'à la décision de l'étape 10 ; aucune fusion vers main.**

- 20 PDF de matchs régénérés avec `--official` (mention « Édition officielle ») : lecteur (5 à 6 pages, 96 questions, aucun corrigé) et arbitrage (21 à 32 pages, 96 corrigés avec variantes, décisions et preuves), pour M01 à M10.
- Contrôle automatique du texte extrait de chacun des 20 PDF : mention officielle présente, 96 questions côté lecteur, aucun corrigé côté lecteur, 96 corrigés côté arbitrage.
- Inspection visuelle : planche de contact des pages d'ouverture et de fin, plus une page lecteur à 60 ppp; aucun texte tronqué ni chevauchant observé (inspection à basse résolution).
- 21e document : `output/pdf/niveau-1-sommaire.pdf` (1 page), sommaire du niveau 1 avec pages, noms propres et empreintes SHA-256 abrégées. Son contenu n'est pas défini dans le suivi d'origine (« 21 PDF officiels ») : j'ai retenu un sommaire de collection, généré par `scripts/editions_collection_pdf.py`; empreinte dans `pdf-collection.json`.
- Les empreintes complètes sont dans `pdf-match-01.json` à `pdf-match-10.json` (régénérés, vérifiés par `check --strict`).
- Tests du 20 décembre 2026 : intégrité 193/193; strict 274/274.
