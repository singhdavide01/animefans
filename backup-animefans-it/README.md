# Backup vecchio sito animefans.it

Snapshot salvato il 30/12/2026, prima del collegamento del dominio animefans.it al nuovo sito GitHub Pages. DNS/dominio NON modificati in questo passaggio.

## Fonte
- https://www.animefans.it/ (homepage)
- https://www.animefans.it/about.html
- Pagine collegate scaricate: login.html, mangaCatalog.html, mangaCollection.html, payment.html
- CSS: style.css, login.css
- Asset locali scaricati: 93+ immagini (copertine manga, foto Unsplash, logo AF) — elenco in assets-manifest.txt

## Contenuto di questa cartella
- index.html / about.html / altre pagine: copia pubblicabile con le immagini locali incorporate (ridotte) nella pagina, così resta visibile anche dopo il cambio dominio. Pubblicata anche su GitHub Pages in /vecchio-animefans-it/
- originali/: HTML/CSS originali così come scaricati, con riferimenti ai file immagine locali
- assets-manifest.txt: elenco dei file del sito originale

## Limiti
- I file immagine originali a piena risoluzione (circa 36 MB) sono salvati in locale in ~/workspace/animefans-it-backup/site-originale/ — il connettore GitHub accetta solo file di testo, quindi i binari non sono in questo branch.
- Toys: i prodotti Toys (Funko One Piece/Naruto ecc.) sono caricati via JavaScript con immagini esterne (funko.com, AliExpress): il codice è nella homepage salvata e le immagini restano hotlinkate alle fonti esterne; la sezione non è vuota sul sito vero.
- Alcune funzioni dipendono da servizi esterni (EmailJS, API manga, CDN jQuery/OwlCarousel/Font Awesome/Google Fonts) e da pagine non scaricate (es. success.html, styleNew.css risultavano 404 già sul sito originale).
- Prezzi/contenuti sono quelli del vecchio sito al 30/12/2026 (manga €10, cosplay €20/€25).
