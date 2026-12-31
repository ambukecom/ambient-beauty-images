# 2026-12-31 owner request (15:00–15:45 UTC): prepare every remaining merge and eBay hold
Owner: "all merged listings done now, make all the empty folders, then the eBay ones after disabling those listings".
- Drive: 373 empty folders `<barcode> - <Clean Variant name>` in Product Images (143 merges + 230 eBay holds), one per barcode (folders.json).
- M3 live checks on all 143 merges (Shopify status, sync-hold, eBay, gender/concentration, barcode not on Shopify):
  133 OK -> tracker Waiting for photos + Daily Plan rows 2682–2814 (B `extra`, J `merge – waiting for photos`).
  9 Needs decision: sync-hold (David Beckham Instinct, Giorgio Yellow, Lalique L'Amour), gender (D&G Light Blue Capri In Love, Guess Seductive Blue,
  Roger & Gallet Bois d'Orange), concentration (Hugo Boss Alive Absolu, Z&V This Is Really Her!/Him! vs Intense). 1 now on eBay (Police Hyperverse 75ml).
- eBay holds: 177 listings to disable listed in sheet 1F1n_rgphj99pnfJDg8cAkR9nAV6L_ZxCgcboKy-kpe8 (owner writes Yes; runbook M1b);
  47 missing product IDs filled in tracker F; 4 rows whose listing exists neither on Shopify nor on eBay -> Needs decision.
- No variants added: no photos yet (M4 rule). Nothing changed in Shopify or eBay.
Tracker after: 26 Completed / 420; 137 Waiting for photos, 8 Photos need fixing, 22 Needs decision, 227 On hold - eBay.
