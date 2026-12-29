# SahelVoice

Site et démo de SahelVoice : des enquêtes WhatsApp pour les ONG et les entreprises du Tchad,
avec des réponses écrites ou vocales transcrites par l'IA.

- Site (français) : https://sahelvoice.app/
- Site (English) : https://sahelvoice.app/en/
- Démo (dans le navigateur, sans inscription) : https://sahelvoice.app/demo/

SahelVoice est un service de Quantum Qube Technologies, N'Djaména, Tchad.

Structure : `index.html` (FR), `en/index.html` (EN), `assets/site.css` et `assets/site.js` partagés,
`demo/` (démo en français).

## Rebuilding the site

Text for the home, about and API pages (FR and EN) and the shared header/footer live in `tools/build.py`.
Edit it, then run `pip install segno && python3 tools/build.py` from the repository root. The other pages are edited directly.
