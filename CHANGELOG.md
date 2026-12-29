# Changelog

## 2026-12-29

- **Research:** deep research on anime/manga community and online purchasing — market, buyer segments, platforms, discovery, trust/counterfeits, Italy/EU opportunity, community-first plan. See `research/report.md`.
- **Graphical comparison:** animefans.it vs GitHub Pages version — .it wins attention/trust, GitHub wins cyan identity/cosplay photos.
- **Combined site:** new improved site merging both sources — Italian copy, hero CTAs "Scopri i manga" / "Figurine e toys" (buy + join on site, no Discord/TikTok/newsletter), sticky header, search/cart, compact cards, trust bar, Brescia shops, clean AnimeFans footer (no placeholders, no dollar prices).
- **Square AF logo:** AF mark made a true square, 44x44, sharp corners.
- **100 manga:** every manga from both catalogues — 85 from animefans.it at EUR 10 catalogue price + 15 GitHub-only as "Prezzo su richiesta"; "Mostra altri manga" pagination.
- **Brescia shop photos:** photos for all 8 listed shops (4 verified real, 4 generic honestly labelled); flagged GB Emporium / Fumetteria In Corso possible closures to confirm.
- **30 figurines / 16 cosplay:** expanded from 8/4, series filter chips, hover zoom, click lightbox, pagination, lazy loading.
- **Community poll integrated:** accounts (local on device until backend), visible member wall, anonymous weekly vote (Mon-Sun) for best manga from the 100-title catalogue, public ranking with counts/percentages and Manga of the Week winner highlighted, countdown to Sunday. GitHub connected: anonymous votes can be published as prefilled issues on github.com/singhdavide01/animefans (manga + week only, no username) and all votes/results are viewable there; footer links the repo.
- **GitHub votes counted automatically:** public ranking now fetches GitHub issues (no auth) for singhdavide01/animefans, counts current-week "Voto Manga della Settimana:" issues per manga, merges them with local anonymous votes, labels sources (voti su questo dispositivo + voti GitHub pubblici), winner by highest total; API failure falls back gracefully to local ranking. No voter names shown.
- **Lightbox for manga and Brescia shops:** manga cards and the 8 Brescia shop cards now open the same clear big-image popup as figurines/cosplay (click/tap/Enter, Esc/backdrop/Chiudi). Manga popup: big cover, title, price or "Prezzo su richiesta", add-to-cart or price-request email, plus "Vota questo manga" jumping to the community poll with that manga preselected (GitHub vote link updated too). Shop popup: big photo, name, address, Google Maps directions link. Card Add/mail buttons keep working without opening the popup.
