# AnimeFans

Community-first anime/manga project by Davinder (Brescia, Italy): discover manga, figurines, toys and cosplay on the website, buy and join in the same place. No Discord/TikTok/newsletter funnel — discovery stays on site.

## Sites — do not confuse them

- **animefans.it** — the live domain/site. Euro catalogue, Brescia manga shops, contacts.
- **singhdavide01.github.io/animefans** — the older GitHub Pages version (repo `singhdavide01/animefans`). Cyan identity, figurines/cosplay first, dollar placeholder pricing.
- **This repo** — the new combined, improved version built 2026-12-29 from both sources. Not yet published/deployed/pushed to either live site.

## Structure

- `site/index.html` — combined site, single self-contained HTML file (inline CSS/JS, images via public URLs)
- `research/report.md` — deep research on anime/manga community online purchasing (2026-12-29)
- `CHANGELOG.md` — what was improved, in order
- `firestore.rules` — Firestore security rules (paste in Firebase Console > Firestore > Regole)
- `docs/orders.md` — order schema v1, status lifecycle, owner workflow, growth path (admin/stock/payments/invoices)

## How to run

Open `site/index.html` in any browser, or serve it:

```bash
cd site && python3 -m http.server 8000
# http://localhost:8000
```

## Current state

100 manga, 30 figurines, 16 cosplay, Brescia shop photos, search/cart, series filters, lightbox, true-square AF logo. Prices/stock are catalogue values, not confirmed live stock; figurines/new cosplay are "Prezzo su richiesta" (no invented prices).

## Roadmap (zero-money first)

1. Publish combined site (GitHub Pages + point animefans.it to it)
2. Fix manga covers so they load everywhere (move into repo)
3. Real prices/stock/shipping/returns, trust proof
4. Community loop: accounts, visible members, weekly poll deciding Manga of the Week
5. Italian SEO ("manga a Brescia"), first 10 members by hand
6. Commerce only after community: requests/preorders, no inventory upfront; partita IVA before regular selling
