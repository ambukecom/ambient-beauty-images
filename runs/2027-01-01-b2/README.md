# 2027-01-01 batch 2 (06:10)
M1: Clean Variant tabs unchanged since b1 (402 items); tracker unchanged at start; no new tracker rows. M1b: no 'eBay to disable' row marked Yes.
Step 1: nothing plannable (every item is a merge, hold or decision) -> no new drafts.
M4: the pictures job filled 331 Product Images folders 01:04–01:53Z (201 eBay holds, 119 merges Waiting for photos, 10 Needs decision, 1 earlier draft).
Only the 119 merges + the draft were processed (holds/decisions left alone). Robot job 2027-01-01-b2-merges, contact sheets cs0–cs9 + zoom reviewed.
- 20 main photos rejected -> tracker 'Photos need fixing' (reasons in N/R, Daily Plan M): cropped base (Z&V Vibes of Freedom 50ml, Roberto Cavalli 50ml,
  Z&V Zadig Dream 50ml, 212 VIP Black 200ml, Z&V Undressed 30ml, Paco Fame 30ml, Tommy Impact 50ml), cap only (212 Men 30ml, Lalique Soleil 50ml,
  Jenny Glow Peony 30ml, Fidji 50ml, Givenchy Nude Velvet 50ml, CK Euphoria Men 50ml, Kylie Cosmic 50ml), broken/washed (Clinique Happy 30ml, Daisy EDT 30ml,
  Ted Baker W 75ml, Kenzo Flower EDT 30ml, Kenzo Flower EDP 30ml, 212 Sexy 60ml).
- Box photos not used (broken): Daisy Eau So Fresh 75ml, Lady Million Royal 30ml, Nina 50ml, L'Air du Paradis 50ml, True Love 3.7ml.
- Revlon Nutri Color Filters 740 Light Copper -> Needs decision (listing copy is written for 1011 Intense Silver only).
- 72 merges with GOOD photos are queued (tracker unchanged, still 'Waiting for photos'): verdicts and image URLs are in merges.json
  (reject/decision empty, no 'prow'), merged copy in copy_final.json. Next run: reuse them (no need to re-run the robot or re-review) –
  run phaseA.py/phaseA2.py (compact inline mutation), phaseB.py and sheets.py for the next chunks (done_pids.json lists what is done).
M5: 26 variants added to 24 listings (options renamed/reordered, media blocks ordered, old variant photos set, merged title/description/SEO,
Google variant metafields normalised). Backups merge-backup-<pid>.json. Read-back (final.json): old variants kept ID/price/stock/barcode; new variants right.
M6: Pre-Claude Listings rows 2035–2079 (19 existing variants moved from Drafts Stock and Price Changes – E cleared + P note on rows
323, 527, 536, 550, 726, 1249, 1265, 1436, 1441, 1446, 1503, 1977, 2181, 2228, 2236, 2339, 2346, 2486, 2721 – and 26 new). Website Stock 4583–4608,
Products 2772–2797, Daily Plan J/L/M, tracker K/N/O/P/S. YSL Y Le Parfum 200ml and Mugler Run Free 100ml existing variants have no barcode/supplier
row and were never in either sync tab (left as they were; their new variants are tracked).
Step 6: Sol de Janeiro Rosa Charmosa draft – main photo attached (B&B, one photo) -> moved to Picture Fixes Verified (row 1970). 6a: no ticks.
6c/6b: photo_checks updated; Picture Fixes rebuilt (60 rows, rows 44–60 rewritten, row 61 blanked, formats).
Tracker after run: 52 Completed / 420; 90 Waiting for photos (72 checked OK and queued, 18 folders not ready), 28 Photos need fixing, 23 Needs decision, 227 On hold - eBay.
