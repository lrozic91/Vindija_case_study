# Vindija – analiza tvrtke

Statična stranica o grupi Vindija (vlasništvo, grupa, djelatnosti, financije, zaključci), po uzoru na Galileo/Monile analizu.

- Sadržaj i podaci: `build.py` (svaki broj ima izvor u popisu `SRC`)
- Stil: `src/style.css`
- Generiranje: `python3 build.py` → `public/index.html`
- Objava: Cloudflare Workers (statičke datoteke iz `public/`, vidi `wrangler.jsonc`), automatski na svaki push na `main`.
