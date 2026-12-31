# 2026-12-31 batch 2 (06:10)
M1: Clean Variant tabs unchanged since b1 (429 items; every item with a barcode is in the tracker or was handled before) – no new tracker rows.
M2/M3: batch 2 plan rows (Daily Plan 2652–2661) are all merges – live checks OK (no target archived / sync-hold / on eBay, no barcode already on Shopify) –
J set to `merge – waiting for photos`. No new drafts (no non-merge items left to plan).

M4: all 40 merge folders got photos overnight; 36 were renamed to the barcode (not ready: Bobbi Brown Concealer Kit Cool Sand + Warm Ivory,
Sol de Janeiro Cheirosa '48 90ml, Cacharel Ella Ella 50ml). Robot job `2026-12-31-b2-merges` (36 items), contact sheets cs0–cs3 + zoom reviewed.
Rejected main photos (tracker `Photos need fixing`, nothing added): Aveda Shampure 1000ml (cap fragment only), Color Wow Color Security 75ml (tube cropped),
Boucheron Quatre 50ml + Serpent Bohème 4.5ml (cap only), Color Wow Dream Coat 500ml + Bobbi Brown Foundation 38 Neutral Sand (base cut off),
Burberry Goddess 100ml (glass base washed out), Bvlgari Rain Essence 60ml (stray glass fragment). Box photos not used: Elemis 100ml, Burberry HLD 30ml (broken cut-outs).

M5: 26 variants added to 21 listings (productOptionUpdate LEAVE_AS_IS + productVariantsBulkCreate with media/mediaSrc + Google variant metafields,
old variant mediaId, options + media reordered smallest first, merged title/description/SEO from merge_listings.merged_copy + hand fixes in patch.py).
Backups merge-backup-<pid>.json. Read-back (final.json): old variants kept IDs/prices/stock/barcodes; new variants right barcode, price, stock, photo, no compare-at.
Clarins Skin Illusion Velvet 107C + 116.5W NOT added: the Shade option is linked to the shopify color-pattern metafield (needs colour metaobjects) -> tracker Needs decision.

M6: Pre-Claude Listings rows 1994–2034 (15 existing variants moved from Drafts Stock and Price Changes – rows 214, 273, 287, 691, 1095, 1145, 1219, 1220,
1363, 1774, 1789, 1832, 1834, 2620, 2663 E cleared + P note – and 26 new variants). Every variant of the 21 listings appears once across both tabs.
Website Stock 4557–4582, Products 2746–2771, Daily Plan J/L/M, tracker K/N/O/P/R/S. photo_checks.json updated.
Photos 6a: no ticks. 6: no other ready folders. 6c: only the three merged drafts changed (entries updated). 6b: Picture Fixes unchanged – no writes.
Tracker after run: 26 Completed / 420; 4 Waiting for photos, 8 Photos need fixing, 9 Needs decision, 143 Waiting for stock file, 230 On hold - eBay.
