# 2026-12-25 batch 1 (00:10)
No plan existed for 25/12, so all 4 batches were planned (Daily Plan rows 2466–2505, 40 new Drive folders "<barcode> - <name>").
Fragrance Clean Variant has only 4 rows, all skipped earlier or without barcode; Makeup is empty. Fragrance cannot fill the gap, so each batch is
3 Skincare / 3 Haircare / 4 Bath & Body (b2–b4 rows already planned).
Duplicates found (title search) → Website Stock qty 0, not planned: Skin Proud Detox Tonic Daily Exfoliating Tonic 145ml (draft exists, other EAN 5056183607425),
Hugo Boss Boss the Scent Deodorant Stick 75ml (unlisted product exists). Not planned again: Medicube Zero Pore foam, Aveda V/B toner, Brut anti-perspirant
(identity unclear earlier); Puma Jam shower gel, SDJ Bum Bum 75ml, Louis Cardin La Viola, Orchid Immortals (no barcode).

Drafts (Products 2572–2581, Drafts Stock A2572:Q2581, Website Stock A4367:B4376, Daily Plan J:L 2466–2475). Listing standard 02/12. All DRAFT.
- done (9): Shiseido Benefiance Brightening Gel Cream 50ml; Benefiance Wrinkle Smoothing Cream 30ml; Essential Energy Hydrating Cream 30ml;
  Hair Proud Hair Revival Leave-In 150ml; Hair Proud Locks Of Love Scalp & Hair Rescue Oil 100ml; Baldessarini Classic Shower Gel 150ml;
  Body Proud Bright Boost Body Cleanser 60ml; Bright Boost Body Moisturiser 360ml; Exfoliating Body and Scalp Brush.
- needs-review (1): Hair Proud Hydrate & Nourish Hair Mask 200ml – no ingredient list found anywhere; description kept general.
- New: taxonomy bath-brush (hb-3-2-1-3, no target-gender) in lib.py; brand collections Hair Proud (742277185876) + Body Proud (742277218644) created and published.

Photos: 6a no ticks. 6: 485 folders renamed to barcode overnight; 449 of them belong to drafts with no photos → jobs photos1/photos2 (auto cut-out;
a first AI-cut-out run was cancelled because 449 items would exceed the 2-hour limit), then 194 damaged cut-outs redone with white-keep-base (job retry).
Every image reviewed on contact sheets (cs/, cs2/; verdicts in cs/verdicts.json, cs2/verdict_r*.json).
- Attached to 403 drafts (269 main+box, 102 main only, 32 box only); file names verified against the plan, all media READY.
- Nothing attached to 46 (rejected.json): mostly cut-outs still broken after two tries (white/clear bottles, Mixsoon tubs, Olphactory diffusers, Orchid EDPs),
  plus wrong product: Prime Collection Amber Absolute (photos say EDT), Replay #Tank 50ml (bottle is 100ml), Charlie Red Eau Fraiche (regular Charlie Red),
  Medicube Peel Pad / Mixsoon hydrogel mask (single sachet shown), Revlon Nutri Color 3in1 Pale Platinum (photo is the 1002 mask).
  NEXT RUN: these 46 have already been tried with auto + white-keep-base – if they are still unchanged, retry with "cutout": "ai" (≈30 s/item) or leave in Picture Fixes.
6c: 1106 draft/unlisted; CK Eternity aftershave had 4 marketing graphics added outside the workflow (verdict kept, media ids updated). 0 unchecked.
6b: Picture Fixes rebuilt – 187 rows (one-photo 86, missing 62, cut-out 25, wrong product 9, can't confirm 2, file name 1, not product 1, cropped 1);
100 moved to Picture Fixes Verified (rows 1427–1526, all main+box); 217 Products notes updated.
Clean Variant tabs now 136 rows (30 planned for b2–b4 today): Fragrance 4 (all unusable), Skincare 21, Haircare 15, Makeup 0, Bath and Body 96.
