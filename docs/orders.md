# AnimeFans orders — schema v1 and growth path

Orders are saved in Firestore collection **`orders/{autoId}`** when a
signed-in customer checks out from the cart ("Ordina / Vai alla cassa").
Payment is **not online yet**: an order is a *request*. AnimeFans
confirms availability and the final total (catalogue prices are not yet
confirmed live prices) and agrees payment with the customer before
anything is paid or shipped.

## Where the owner sees orders

Firebase Console → project `animefans-519312` → **Firestore Database →
Dati → `orders`** — every order document, newest work first by
`createdAt`. The customer sees only their own orders on the site
(Account → "I miei ordini"); Firestore rules let a customer read only
orders whose `uid` is theirs, create only their own, and never
update/delete. Status changes and corrections are made by the owner in
the Firebase console (which bypasses client rules).

**After changing `firestore.rules`, republish them**: Firebase Console
→ Firestore Database → **Regole** → paste the whole file → **Pubblica**.
Until then checkout shows a clear Italian error and the cart is kept.

## Document schema (v1)

```jsonc
{
  "schemaVersion": 1,              // bump only on breaking shape changes
  "source": "web",                 // future: "app", "marketplace", ...
  "status": "richiesto",           // lifecycle below
  "currency": "EUR",
  "uid": "<Firebase Auth uid>",    // owner of the order (rules key)
  "username": "prabhjot",          // AnimeFans username at order time
  "email": "cliente@esempio.it",   // contact email (private, see below)
  "customer": {
    "name": "Mario Rossi",
    "phone": "333 1234567",
    "email": "cliente@esempio.it"
  },
  "shippingAddress": {
    "address": "Via Bari 12",
    "city": "Brescia",
    "cap": "25125"
  },
  "notes": "Ritiro a Brescia se possibile",
  "items": [
    {
      "sku": "berserk",            // stable slug id of the product
      "title": "Berserk",
      "type": "manga",             // manga | cosplay | figurina | prodotto
      "unitPrice": 10.00,
      "qty": 2,
      "lineTotal": 20.00
    }
  ],
  "subtotal": 20.00,
  "shipping": 0,                   // da confermare prima del pagamento
  "shippingNote": "da confermare",
  "total": 20.00,                  // subtotal + shipping
  "payment": {
    "method": "da_confermare",     // future: "carta", "paypal", "contanti", ...
    "status": "non_pagato"         // future: "pagato", "rimborsato", ...
  },
  "createdAt": "<server timestamp>",
  "updatedAt": "<server timestamp>"
}
```

Design choices, for orderly growth:

- **`schemaVersion`** on every document: old orders stay readable when
  the shape evolves; migrate lazily, never rewrite history blindly.
- **Money is structured**: `unitPrice`/`lineTotal` per item,
  `subtotal`/`shipping`/`total` on the order, `currency` explicit.
  Shipping starts at `0` with `shippingNote: "da confermare"` — it is
  agreed at confirmation, never silently invented.
- **`sku`** is a stable slug derived from the title today; when a real
  product catalogue exists, SKUs become catalogue ids and titles/prices
  can be snapshotted exactly as here (an order must keep the price the
  customer saw, even if the catalogue changes later).
- **Customer vs shipping address are separate objects**: billing,
  pickup points, or a second address can be added without reshaping.
- **`payment` is its own object**: adding Stripe/PayPal later means
  filling `method`/`status` (plus e.g. `provider`, `transactionId`),
  not redesigning the order.
- **Privacy**: the order document contains contact email/phone/address
  because the owner needs them to fulfil the order. It is private by
  Firestore rules (owner-read only, owner sees all in console). The
  public `members/{uid}` profile still never contains an email.
- **Rules validate the core without `hasOnly`**: required fields,
  types, sizes and the initial status/payment are checked, but future
  fields (tracking, invoice number, discounts) do not break old
  clients. Bump `schemaVersion` and tighten rules when a field becomes
  load-bearing.

## Status lifecycle

```
richiesto ──► confermato ──► pagato ──► spedito ──► consegnato
    │             │             │
    └─────────────┴─────────────┴──► annullato
```

- `richiesto` — customer submitted; waiting for owner confirmation of
  availability + final total (this is the only status the website
  creates, enforced by rules).
- `confermato` — owner confirmed items/total/shipping with the customer.
- `pagato` — payment received (set `payment.method`/`payment.status`).
- `spedito` — handed to courier / ready for pickup (future: `tracking`).
- `consegnato` — delivered/picked up. Terminal.
- `annullato` — cancelled from any earlier state. Terminal.

The website only displays the status (Account → I miei ordini);
transitions are owner actions in the Firebase console for now.

## Future growth path (in order)

1. **Owner order handling**: confirm orders from the console, set
   status/shipping, contact the customer by phone/email. Add an
   `orders` view sorted by `createdAt` (console) — no code needed.
2. **Admin panel**: a private page (owner login, custom claim
   `admin: true`) listing orders with status buttons, replacing console
   edits; rules gain an admin branch for read/update.
3. **Real catalogue + stock**: products collection with SKU, price,
   stock/preorder state; checkout checks stock, decrements on
   `confermato`; "Prezzo su richiesta" items become orderable only when
   priced.
4. **Online payments**: Stripe/PayPal checkout, webhook (Cloud
   Functions) flips `payment.status` to `pagato` and order status to
   `pagato`; never trust the browser to mark an order paid.
5. **Shipping**: carrier rates/zones fill `shipping` at checkout,
   `tracking` + carrier fields on `spedito`, delivery notifications.
6. **Invoices/tax**: partita IVA, invoice number/PDF link stored on the
   order (`invoice: {number, url, issuedAt}`), export for the
   commercialista. Regular selling in Italy needs this — see README
   roadmap.
7. **Notifications**: email/WhatsApp on status change (Cloud Functions
   trigger on `orders/{id}` update), order confirmation email with the
   short order id shown to the customer.

Each step adds fields/objects to schema v1 documents; none requires
throwing away existing orders.
