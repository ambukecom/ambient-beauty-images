# Ambient Beauty – scheduled draft run (runbook)

Read this whole file before doing anything. It is the standing procedure for the four daily
scheduled runs (00:10, 06:10, 12:10, 18:10 UK time). Each run creates **10 Shopify DRAFTS**.
Nobody is watching: never ask questions, decide sensibly, flag doubts in the worksheet notes,
and report at the end.

## Files and IDs
| What | ID / location |
|---|---|
| Supplier Vs Website (Google Sheet) | `1h19ssZfD2nZxabmu0TPXBkCpjUQlbmzlk5WdmunAW6w` |
| Ambient_Beauty_Listing_Worksheet (Google Sheet) | `1SUnFbCIZl87AH6sLiUYFKKZHkmANSBwes5TD6SJFNA8` |
| Drive "Product Images" folder | `18basmN8GWnhplngT_Sb5gIvNp4v3lfCJ` |
| Shopify store | `f1d55c-f7.myshopify.com` (Admin GraphQL 2026-10) |
| Image robot repo | GitHub `ambukecom/ambient-beauty-images` (needs push access) |
| Listing helpers | `workflow/lib.py` in that repo |
| Merged Listings Tracker (Google Sheet) | `1YATCunI42iChEBwmyhndKxSlnKB1q9LInUTqmefr9Vs` (step M; helper `workflow/merge_listings.py`) |

Supplier Vs Website tabs: `Fragrance / Skincare / Haircare / Makeup / Bath and Body Clean Variant`
(B Brand, C Product name, D Form, E Size, F Unit, G Gender, H Barcode, I Price £, J Compare-at £, K Stock Qty),
`Stockfile Import` (J Name = supplier title, I Barcode), `Website Stock` (A Product Title, B Website Qty),
`Drafts Stock and Price Changes` (sync tracking list, cols A–Q).

Worksheet tabs: `Products` (A–Y; row 2 is the header; column B is a formula, never write it),
`Daily Plan` (A–N), `Picture Fixes Verified` (sheetId 2301; A Verified on, B Barcode, C Title, D Issue that was
fixed, E What was wrong, F Photos, G Shopify status, H Drive folder, I Shopify), `Picture Fixes` (sheetId 2300; row 1 note, row 2 header, data from row 3:
A Fixed ✓ checkbox, B Issue, C What's wrong, D What to do, E Barcode, F Title, G Drive folder, H Shopify,
I Status, J Photos now, K Last run result). Built by `workflow/picture_fixes.py`.

## Step 0 – set up
1. Work out today's date and which run this is from the **UK time** now:
   00:00–05:59 → batch 1, 06:00–11:59 → batch 2, 12:00–17:59 → batch 3, 18:00–23:59 → batch 4.
2. Make sure the repo is available at a local path with push access. If it is not in the session,
   attach `ambukecom/ambient-beauty-images` with push access and clone it. `git pull` first.
   Work in `runs/<yyyy-mm-dd>-b<batch>/` inside the repo (commit it at the end).
3. Read the `Daily Plan` tab.

## Step M – merged listings: add a size / shade to a listing that already exists (owner, 30 Dec 2026)
The owner favourites extra sizes and shades of products that are already on the website. Such an item is **never drafted as a
new product**. It becomes an extra variant of the existing listing, and that listing's title and description are updated
to cover every size or shade.

**Tracker:** Google Sheet `Merged Listings Tracker`, id `1YATCunI42iChEBwmyhndKxSlnKB1q9LInUTqmefr9Vs`, tab `Tracker` (row 1 = headers, columns A–S):
A Beauty Fort code, B Barcode, C Joins this listing, D New size or shade, E Type (Size / Shade / Option), F Shopify product ID,
G Shopify link, H Supplier product name, I Supplier stock, J Supplier price £, K Stage, L Plan date, M Drive folder, N Photos,
O Completed on, P Variant ID, Q Found by, R Note, S Last updated.
Only these stages exist: `Waiting for stock file`, `Waiting for photos`, `Photos need fixing`, `Completed`, `On hold - eBay`,
`Needs decision`, `Skipped`. Change only cells of the row you are working on; never delete, sort or reorder rows. The owner may
change K by hand: a held row changed to `Waiting for stock file` means "go ahead".

### M1 – recognise merges (every run, BEFORE step 1 chooses or step 2 validates anything)
1. Read `Tracker!A1:S`. Fill B, H, I, J of rows with an empty barcode by looking A up in `Stockfile Import` column A (Stock Code)
   -> I Barcode (first one, as text), J Name, G Stock Level, H Price.
2. For every item in the five Clean Variant tabs: find its barcode in the tracker (ignore leading zeros). Not there? Run
   `merge_listings.detect(...)`: website = `Pre-Claude Listings` (D supplier name, F product ID) + `Drafts Stock and Price Changes`
   (B, E; skip rows with status ARCHIVED or no product ID); ebay = column A of `eBay Listings` in the sheet `Ebay Listings Automation`
   (`1JYFyKPzAOEzKfRIg2RRrjRlJQhERz2gPf8IMo9lD6Ig`) where C = Listed. Anything but `new` / `duplicate` gets a tracker row
   (Q = `Draft run <date> b<n>`): merge -> `Waiting for stock file`, hold -> `On hold - eBay`, decide -> `Needs decision` with the reason in R.
3. The tracker wins over step 1 and step 2: an item whose tracker stage is `On hold - eBay`, `Needs decision` or `Skipped` is
   **not planned, not drafted and not added to Website Stock**. Never draft it as a separate listing.
   A tracker item is also not a "duplicate" in the sense of step 1 because a sibling size exists.

### M1b – eBay holds the owner has disabled (owner, 31 Dec 2026)
The owner asked for every eBay-held size to be merged too, once its eBay listing is switched off in Marketplace Connect
(this session cannot reach Marketplace Connect). Google Sheet `eBay listings to disable before merging sizes (31 Dec 2026)`,
id `1F1n_rgphj99pnfJDg8cAkR9nAV6L_ZxCgcboKy-kpe8`, tab `eBay to disable`: A owner writes `Yes`, B Shopify product, F product ID, H tracker rows.
Every run: for each row with A = `Yes`, set every tracker row in H that is still `On hold - eBay` to `Waiting for photos`
(L date, R `<date>: owner disabled the eBay listing in Marketplace Connect`, S now; the Drive folder in M already exists) and append its
Daily Plan row (B `extra`, J `merge – waiting for photos`, K product ID) unless the barcode is already planned. From then on it is an ordinary merge
(M3–M6); in M3 the "now Listed on eBay" check is skipped for these rows because the owner moved them out of hold.
Drive folders for all 373 remaining merge and eBay-hold items were created on 31/12/2026 (tracker column M).

### M2 – put merges in the day's plan
Items at `Waiting for stock file` that are now in a Clean Variant tab are planned like any other item (same 10 per batch, same
category rule) with the same empty Drive folder `<barcode> - <Clean Variant product name>`, so the pictures job and the owner
handle photos as usual. Daily Plan row: J `planned`, K the existing product ID, N `MERGE: add <option> to <listing title>`.
Tracker: K `Waiting for photos`, L date, M folder link. In the item's own batch do steps M3 only; **skip steps 3, 4 and 5**
(no research, no new description, no draft) and set Daily Plan J to `merge – waiting for photos`.

### M3 – live checks (when planning, and again right before pushing)
Read the target: `product(id){id title handle status tags productType descriptionHtml seo{title description} options{id name optionValues{id name}}
variants(first:100){nodes{id title price barcodes(first:3){nodes{value}} inventoryItem{id} media(first:1){nodes{id}}}} media(first:100){nodes{id alt}}}`.
Do not push, and set the stage with the reason in R, when:
- the product is gone or ARCHIVED, or has the tag `sync-hold` -> `Needs decision`;
- it is now Listed on eBay -> `On hold - eBay`, unless the owner moved the row out of hold himself (note in R);
- brand, name, concentration, gender or edition differ from the new item (check the barcode's own product name too) -> `Needs decision`;
- the size / shade or the barcode is already on the listing -> `Skipped`.

### M4 – photos
Ready folders are found and processed exactly as in step 6 (robot, contact sheet, same quality standard), with
slug `<handle>-<option>` (e.g. `...-50ml`). The size on the photo must be the new size. **Nothing is added to the listing until at least the
main photo is good**, so customers never see a size without its own picture. Bad photos: tracker K `Photos need fixing`, N the
reason, R what to do; Daily Plan M the reason; try again on a later run when the folder's files have changed.

### M5 – add it to the listing
Do not run this step between hh:00 and hh:12 at 00, 09 and 17 UK time (stock sync). One listing at a time, new options of the same listing together:
1. Save the product as read in M3 to `runs/<run>/merge-backup-<product id>.json` (commit it).
2. Copy: `merge_listings.merged_copy(product, all options, kind, fragrance)`. It changes only size / shade details. Fix every entry in `check` by
   hand (e.g. "the 250ml bottle lasts" -> "the bottle lasts") without adding new claims. Never rewrite the scent, notes, ingredients or tone.
   Shade and option names: spell and capitalise them as in the supplier stockfile Name (tracker column D is only a guide).
   Wording: sizes in full ("50ml") for fragrances; "shades" for makeup and hair colour; "options" for everything else.
3. If the listing has only `Title / Default Title`: `productOptionUpdate(productId, option:{id, name:"Size"}, optionValuesToUpdate:[{id, name:"<current size>"}],
   variantStrategy: LEAVE_AS_IS)`. This keeps the existing variant, its ID, price and stock. An existing `Size` / `Shade` / `Scent` option is reused.
4. `productVariantsBulkCreate(productId, strategy: PRESERVE_STANDALONE_VARIANT, variants:[{optionValues:[{optionName, name}], price, barcodes:[{value}],
   inventoryItem:{tracked:true}, inventoryQuantities:[{locationId: LOC, availableQuantity: qty}]}])` – price and quantity from the Clean Variant tab,
   no compare-at price. Then `productUpdate(product:{id}, media:[main, with-box])` (alt = merged title + option [+ " with box"]), wait until READY.
5. `productVariantsBulkUpdate`: set `mediaId` on the new variant (its main photo; gift sets: box photo) and on the old variant if it had none.
6. `productOptionsReorder` smallest to largest (`merge_listings.order`), and `productReorderMedia` so each option's photos sit together in the same order.
7. `productUpdate(product:{id, title, descriptionHtml, seo:{title, description}})` (send seo title and description together). Never send handle, status,
   vendor, productType or tags: the web address and live / draft state stay as they are. Add the variant's Google fields as `lib.metafields` does.
8. Read the product back. Check: old variants kept their ID, barcode, price and stock; the new variant has the right barcode, price, stock and
   photo; title and description are as sent. If anything is wrong, fix it, or restore from the backup and set `Needs decision`.

### M6 – connect it to the stock and price sync (required for every merged variant)
Merged listings are tracked per variant in `Pre-Claude Listings`, never in `Drafts Stock and Price Changes`: that sync reads only a product's
first variant and would put one size's stock and price on another.
1. Add one `Pre-Claude Listings` row per new variant after the last filled row, explicit range A:T: A `Yes`, B barcode (text), C supplier code,
   D supplier stockfile Name, E `<merged title> – <option>`, F product ID, G variant ID, H inventory item ID (F–H as text), I blank, J `Exact`,
   K supplier stock, L qty, M supplier price, N price, O–P blank, Q product status, R `Yes`, S blank, T `<dd/MM/yyyy>: size merged into one listing`.
2. If the listing's existing variant is tracked in `Drafts Stock and Price Changes`: give it its own `Pre-Claude Listings` row first (same
   format, its own IDs, current price and stock), read that back, then clear **only E (product ID)** of its Drafts row and write P
   `<dd/MM/yyyy>: moved to Pre-Claude Listings (merged)`. The sync skips rows without a product ID. Do not clear anything else.
3. Every variant ID of the listing must now appear exactly once across the two tabs. Check this by reading both back.
4. Append the supplier Name + qty to `Website Stock`, and a `Products` row as in step 5 (title `<merged title> – <option>`, status `done`,
   X = the listing's link, Y `Merged into existing listing <id>.`). No `Drafts Stock and Price Changes` row.
5. Daily Plan: J `merged`, L worksheet row, M `attached`. Tracker: K `Completed`, N `Attached`, O date, P variant ID, S now.
6. Record the photos in `photo_checks.json` under the new barcode.
Merged listings stay inactive on eBay: never create or change anything in Marketplace Connect.

### M7 – report
In the step 7 message add one line: merges completed (listing + size), waiting for photos, photos to fix, new holds or decisions, and the
tracker's total completed out of total.

## Step 1 – the day's plan (batch 1 creates it for all 40)
If the Daily Plan has **no rows for today**, create the plan now for this batch **and every later batch
of the day** (batch 1 → 4 batches = 40 items; batch 3 → batches 3 and 4 = 20 items, and so on).

Choosing items (per batch of 10): **2 from each category** – Fragrance, Skincare, Haircare, Makeup,
Bath and Body – taken from the top of each Clean Variant tab; **Fragrance fills any shortfall**.
Skip anything already planned (any date), already in the worksheet Products tab (same barcode), or
with Stock Qty 0. Before planning an item, **check Shopify for duplicates**:
`productVariants(query:"barcode:<bc>")` and separate `products(query:"title:*<key words>*")` searches
(individual queries, never OR-joined titles). A duplicate is not planned; instead append it to
Website Stock (supplier stockfile Name, qty `0`) so it drops out of the Clean Variant tabs, and
pick the next item. Skip items whose identity is unclear (e.g. supplier name contradicts itself) and
mention them in the report.

For every planned item:
- Create a Drive folder inside Product Images named **`<barcode> - <Clean Variant product name>`**.
  If a folder for that barcode already exists, reuse it.
- Append a Daily Plan row: A date (dd/MM/yyyy), B batch, C run time (00:10 / 06:10 / 12:10 / 18:10),
  D category, E brand, F product name, G barcode (text), H folder name, I folder link,
  J `planned`, K–N blank.

If there are fewer items left than needed, plan what exists and say so in the report.
If today's plan already exists, do not re-plan: just use this batch's rows.

## Step 2 – check this batch's items are still valid
For each `planned` row of this batch: re-check the Clean Variant tab (still listed, stock > 0) and
Shopify (no duplicate created since). If not valid, set J to `skipped – <reason>`, and if it is
a duplicate add it to Website Stock with qty 0. Do **not** pull replacements from later batches.

## Step 3 – research (2 sources each)
For every item, confirm the facts with **two independent sources** (brand site, reputable retailers;
an EAN match is a strong source). Fragrance: scent pyramid (only notes both sources agree on; if top/
heart/base disagree, show only the agreed tiers and say so in the note), concentration, size.
Other categories: what it is, key ingredients/claims, who it suits, how to use, size.
- **Gender: always keep the supplier's gender.** If retailers market it differently, say so in the note.
- Never invent facts. If something can't be confirmed, leave it out and mark the row `needs-review`.

## Step 4 – build the drafts (listing standard)
Write `runs/<date>-b<n>/build.py` using `workflow/lib.py` (`from lib import *`), one call per product,
then `write_outputs()`. Look at an earlier `runs/*/build.py` for tone and structure.

**Fragrances** (`F(...)`): title `"<Brand> <Name> <Concentration> <size>ml"`; exactly **3 tags**:
Brand, Gender, Concentration (e.g. `Eau De Parfum`); product type Men's Fragrance / Women's Fragrance /
Unisex Fragrances; taxonomy perfume `hb-3-2-8` (hair mists `hair=True` → `hb-3-2-8-6`); description:
italic hook, intro paragraph, Scent pyramid, Key details, Why you'll love it (4 bullets), FAQ
("What does X smell like?" built automatically + gender question). Olfactory family / fragrance
labels must come from `MO` in lib.py.

**Other categories** (`add(...)`): more than 4 tags (brand, gender, category, product type, range,
key benefits); product type = category name; correct taxonomy (`TAXON`); description: hook, intro,
sections such as Key ingredients / Suits / Scent / How to use / Good to know, then Key details,
Why you'll love it, FAQ; `mf` with the relevant category metafields (age-group, product-form,
hair type, conditioner effect, fragrance…) and `gpc` from `GPC`.

**Home Fragrance** (owner decision 27/12/2026): scented candles, reed diffusers, diffusers, air fresheners and
room / home sprays are **not** Bath & Body on the website, even though the supplier lists them in the Bath and Body
Clean Variant tab. Build them with `add(...)` and the right `TAXON` (`candle`, `reed-diffuser`, `air-freshener`);
`lib.py` then sets product type `Home Fragrance`, removes the `Bath & Body` tag, adds the `Home Fragrance` tag and
keeps them out of the Bath & Body collection. The Home Fragrance collection is automatic (product type = Home
Fragrance): never join it by hand. Also tag the kind, exactly `Scented Candle`, `Reed Diffuser`, `Room Spray` or
`Air Freshener`, and the scent family (Woody, Citrus, Floral, Fruity, Fresh, Spicy...): the website menu uses these tags.
Keep `cat_name="Bath & Body"` and write Bath & Body as the category in the Products, Daily Plan and tracking tabs:
planning, photo rules and the stock and price sync stay exactly as they are. Perfume or gift sets that only include a
candle or air freshener stay perfume / gift sets.

All products: SEO title ≤ 60 chars, SEO description ≤ 160 chars ending with " Free UK delivery over £40.";
price and quantity **exactly as the Clean Variant tab**; **no compare-at price** (owner decision 02/12/2026:
leave compare-at empty on every listing – ignore the Clean Variant Compare-at column); barcode as text with leading zeros;
status **DRAFT** (never ACTIVE). If a metaobject label you need is not in `MO`, look it up
(`metaobjects(type:"shopify--<key>")`) and add it to `MO` in lib.py (commit it).

Create in Shopify, with large payloads passed as variables (the GraphQL document limit is 16384 chars):
1. `productSet` for all products (mutation printed by `write_outputs()`, variables from vars.json).
   Record product, variant and inventory-item IDs.
2. `metafields('P.json', [(pid, vid), …])` → run the printed `metafieldsSet` mutation with mf.json.
3. `collections_and_publish('P.json', [pid, …])` → run the printed mutation. If it reports a missing
   brand collection, find it by title or create it (`collectionCreate(collection:{…})`, published to
   the 7 channels without the UK market) and add it to `BRAND_COL`.
4. Check every userErrors list is empty. Fix and retry anything that failed.
Deprecated fields are rejected: use `barcodes(first:N){nodes{value}}` not `barcode`, `productUpdate
collectionsToJoin` not `collectionAddProducts`, `collectionCreate(collection:)` not `input:`.

## Step 5 – record everything
- **Products tab** (worksheet): append one row per draft: A `done` or `needs-review`, B leave empty,
  C category, D brand, E title, G form, H size, I unit, J gender, K barcode, N `£price`, O blank (no compare-at),
  Q qty, T folder link, W date written as MM/dd/yyyy (the sheet shows it as dd/MM/yyyy), X `https://admin.shopify.com/store/f1d55c-f7/products/<id>`,
  Y note (sources used, any doubts, "Awaiting photos." unless photos were attached).
  needs-review is flagged **only** here, never as a Shopify tag.
- **Website Stock**: append each draft's **supplier stockfile Name** (Stockfile Import col J, matched by barcode)
  with its quantity.
- **Drafts Stock and Price Changes**: append A barcode (text), B supplier stockfile Name, C Shopify title,
  D category, E product ID (number only), F variant ID, G inventory item ID, H supplier stock level,
  I qty, J supplier price, K price, L blank (no compare-at), M `DRAFT`, N photos Yes/No, O blank,
  P `Created <dd/MM/yyyy> run <n>`, Q worksheet row.
  Write this tab with an explicit range (A<row>:Q<row>, row = worksheet row), never `append_values`: the tab has gaps, and append
  inserts rows after the first block (row ~450), shifting every later row (happened 09/12 b1, repaired).
- **Daily Plan**: J `drafted`, K product ID, L worksheet row.

## Step 6a – picture fixes the owner ticked (every run, BEFORE step 6)
The owner ticks **Fixed ✓** in the `Picture Fixes` tab after replacing photos in a product's Drive folder.
A tick means "please process my new photos". **They are still checked like any other photo**: good ones
are uploaded, bad ones stay in Picture Fixes with the new reason.
1. Read `'Picture Fixes'!A1:K` and save it as existing_6a.json. Take every row with A = TRUE.
   **Count the ticks first** (before anything is unticked):
   `python3 workflow/picture_fixes.py ticks existing_6a.json workflow/picture_fix_ticks.json <yyyy-mm-dd>-b<n>`.
   It adds 1 to each ticked fix (same barcode + same issue; a new issue restarts the count, and a run id is
   only counted once). A fix ticked **3 times is accepted** ("accepted": true): step 6b moves it to
   `Picture Fixes Verified` even if the photos are still not perfect, because the owner has done all they can
   (e.g. only one photo exists on the web). Still process its new photos below as normal.
   Commit `workflow/picture_fix_ticks.json` with the run.
2. For each, find the Drive folder (G link / barcode E). If the folder is not named with the barcode only,
   rename it to the barcode (Drive `update_file`) so the image robot can find it.
3. Add them to a robot job `jobs/<yyyy-mm-dd>-b<n>-fixes.json` (same format as step 6) with
   **slug = `<handle>-fix<yyyymmdd>`** (a new file name, so Shopify never gets a cached old image).
   Push, wait for `results/<job_id>.json`.
4. Make a contact sheet of the processed images (title + barcode above each pair) and **look at it** with the
   same standard as step 6c: right product (name, edition, size, set contents), whole product visible,
   clean cut-out (bottle not lost or washed out, no ragged edges, no fragments), no watermark, not an advert.
5. For each item, per photo (main / box):
   - Good → it replaces the product's current photo of the same kind: detach the old one with
     `fileUpdate(files:[{id:<media id>, referencesToRemove:["<product gid>"]}])` (the file stays in Shopify's
     Files library; nothing is deleted), then attach the new one (main first, then with-box; **gift sets:
     with-box first, then main, and finish with step 6d**) with the `productUpdate … media:` call from step 6.
   - Bad or missing → do not attach it; keep whatever is there now.
6. Record every product you looked at in `workflow/photo_checks.json` (see step 6c for the format) using the
   product's media ids **after** your changes, and write the row's K, e.g.
   "Rechecked dd/MM: main + box uploaded" or "Rechecked dd/MM: box still washed out – not uploaded".
   **Untick every row you processed** (write FALSE in A) before step 6b re-reads the tab.
   Never change a product's status here (drafts stay drafts).

## Step 6 – photos (every run, for all of today's and earlier drafts)
A folder is **ready** when the user has renamed it to the **barcode only** and put the photos in it
(`main.*` = product, `box.*` = with box).
1. Find every ready folder whose product has no photos in Shopify yet (`mediaCount` 0): this batch's
   new drafts plus any earlier drafts (check Daily Plan rows with Photos blank, and worksheet notes
   that say "Awaiting photos").
2. Write `jobs/<yyyy-mm-dd>-b<n>-photos.json`:
   `{"job_id": "...", "drive_root": "18basmN8GWnhplngT_Sb5gIvNp4v3lfCJ", "items": [{"barcode": "...", "slug": "<handle>"}]}`
   commit and push (commit message ends with the attribution lines in the session's instructions).
3. Wait for the GitHub Action to write `results/<job_id>.json` (poll `git pull` every 60 s, up to 15 min).
4. Download the processed images (`images/<bc>/<slug>.jpg`, `-with-box.jpg`) and make a contact sheet;
   **look at it**. Attach only good images: the right product (name/edition matches), not cropped,
   cut-out clean. Reject anything doubtful and say why in the note.
5. Attach with `productUpdate(product:{id}, media:$v)` (`CreateMediaInput`: originalSource = raw GitHub URL
   `https://raw.githubusercontent.com/ambukecom/ambient-beauty-images/main/images/<bc>/<file>`,
   alt text = product title [+ " with box"], mediaContentType IMAGE).
   Order: main, then with-box. **Gift sets: with-box, then main** (step 6d).
6. Update worksheet Y note (replace "Awaiting photos." with "Photos attached dd/MM." or the reason
   for rejection), Daily Plan M (`attached` / `rejected – reason`). Write rejection reasons short and
   specific (which photo, what is wrong): they become the "What's wrong" text in Picture Fixes.
7. Record each product you looked at in `workflow/photo_checks.json` (format in step 6c) with its media ids
   after attaching, so step 6c does not check it twice.
A folder not yet renamed is simply not ready: leave it for a later run.
Skip products handled in step 6a in this run.

## Step 6d – gift sets: box photo first (owner's rule, 28 Dec 2026; every run, straight after steps 6a and 6)
On every gift set the photo showing the box is the FIRST picture and the main photo is the second. If a gift set
has no box photo, the main photo stays first. All other products keep main first, then with-box.
- Gift set = product type `Gift Set`, or the title says "Gift Set" / "Set" for several items sold together.
- Box photo = file name contains `-with-box`, or the alt text ends "with box".
1. For each gift set whose photos were attached or replaced in this run, wait until its new media are READY, then read
   `media(first:20){nodes{id alt status preview{image{url}}}}` and `variants(first:20){nodes{id title media(first:1){nodes{id}}}}`.
2. Listing with ONE variant: if a box photo exists and is not first, move it:
   `productReorderMedia(id:<product gid>, moves:[{id:<box media gid>, newPosition:"0"}]){mediaUserErrors{message}}`
   (positions start at 0).
3. Listing with SEVERAL variants (merged gift sets): each variant has its own block of photos. Never move a box photo to
   position 0 of the whole listing unless it belongs to the first variant. Put it at the start of ITS variant's block
   (box, then main), and set it as that variant's photo with
   `productVariantsBulkUpdate(productId, variants:[{id, mediaId}])`. A replaced photo goes back into the same block.
4. Read the order back and fix anything wrong. Moving photos does not change the media ids, so
   `photo_checks.json` and Picture Fixes are not affected. Never delete a photo in this step.

## Step 6c – check the photos already on non-live drafts (every run, after step 6)
Every DRAFT or UNLISTED product the workflow created must have its attached photos checked once, and again
whenever they change. `workflow/photo_checks.json` remembers each check:
`{"<barcode>": {"media": ["<media id numbers>"], "verdict": "ok" | "one" | "fail", "issue": "<issue name>",
"reason": "<what is wrong, short and specific>", "date": "dd/mm/yyyy", "title": "<title>"}}`.
1. Query every workflow product: `products(query:"(status:draft OR status:unlisted) AND created_at:>=2026-10-25")`
   with `id status variants(first:1){nodes{barcodes(first:1){nodes{value}}}} media(first:6){nodes{id ... on MediaImage{image{url}}}}`
   (page through all, 100 per page). Save as state.json: `{"gid://shopify/Product/<id>": [status, mediaCount, [media ids]]}`.
2. Products whose media ids differ from photo_checks.json (or have no entry) need checking. The attached file is
   the robot's image: the file name in the media URL (after `/files/`, before `?`) is
   `images/<barcode>/<that name>` in this repo. Make contact sheets (8 products each, labelled MAIN / BOX)
   and **look at every image**.
3. Verdicts: `ok` = two good photos (main + with box); `one` = only one photo attached and it is good
   (for Bath & Body, Haircare, Skincare, Makeup and their gift sets, and for body/hair mists and body sprays,
   `one` is accepted: one good photo is enough, so the product leaves Picture Fixes. Fragrances still need
   main + box – `picture_fixes.needs_box()` decides from Products columns C and G);
   `fail` = any attached photo is wrong product, cut-out broken, cropped / cap only, watermark, advert or
   graphic, or both photos are the same shot. Use the issue names from `workflow/picture_fixes.py` ISSUES.
   A failed photo stays on the draft (drafts are not live) until a good replacement is uploaded in step 6a.
4. Save photo_checks.json (commit it with the run).

## Step 6b – rebuild Picture Fixes, Picture Fixes Verified and the notes (every run, last of the photo steps)
1. Save to files: `Products!A3:Y` (get_values), `'Daily Plan'!A1:N`, state.json from step 6c,
   `'Picture Fixes Verified'!A1:I`, and **re-read `'Picture Fixes'!A1:K` now** (the owner may have ticked
   boxes during the run).
2. Run `python3 workflow/picture_fixes.py build prod.json plan.json state.json existing.json workflow/photo_checks.json verified.json workflow/picture_fix_ticks.json > pf.json`.
   It lists every non-live draft with no photos or a failed / incomplete check (most common issue first),
   keeps ticks and run results, and returns:
   - `sheet_rows` + `format` for Picture Fixes (rows whose photos now pass are dropped, so the list shrinks);
   - `verified`: products that were on the list and now pass the check, non-fragrance products with one good
     photo, and fixes ticked 3 times – append them to
     `'Picture Fixes Verified'` (A–I; write the barcode as plain text, links as HYPERLINK formulas);
   - `notes`: {worksheet row: "[Photo check dd/MM: …]"} for Products column Y;
   - `unchecked`: must be empty – if not, go back to step 6c.
3. Write Picture Fixes: `sheet_rows` from A1 with `update_formulas`; blank any old rows below with
   `update_values` of "" (empty `updateCells` does not clear); then the `format` requests. Do not touch the
   checkbox validation, conditional formats, column widths or filter.
4. Products notes: for each entry, one `findReplace` request limited to that Y cell, `searchByRegex: true`,
   first removing an older check (`find: "\\s*\\[Photo check [^\\]]*\\]"`, replacement ""), then appending
   (`find: "(?s)^(.*?)\\s*$"`, replacement `"$1 " + sentence`, with `$` in the sentence doubled).
   Never rewrite a whole note by hand.
5. Read back a few rows of each tab to check (barcodes keep leading zeros).

## Step 7 – finish
1. Commit `runs/…` and any lib.py changes, push.
2. Send the owner one short message (SendUserMessage): batch n of 4 for <date>; drafts created (titles);
   ticked picture fixes uploaded / still wrong (and why); products moved to Picture Fixes Verified
   (say how many were one-photo accepts and how many were accepted after 3 ticks);
   Picture Fixes rows left by issue;
   skipped items and why; needs-review items and why; photos attached / rejected; items left in the
   Clean Variant tabs. If anything failed, say exactly what and what was left undone.

## Picture Fixes accuracy rules (owner, 17 Dec 2026)
- One good photo is enough for Bath & Body, Haircare, Skincare, Makeup and gift sets in those categories
  (many have only one photo on the web and no box). They are not listed as "Only one photo attached"; if they
  were listed, they move to `Picture Fixes Verified`.
- Fragrances always come in a box: main + box are both required (body/hair mists and body sprays filed under
  Fragrances are the exception). Their one-photo rows stay listed.
- Every other issue (wrong product, cut-out broken, cropped, watermark, missing photo...) stays listed until fixed.
- A fix ticked 3 times is accepted and moves to `Picture Fixes Verified` (counted in `workflow/picture_fix_ticks.json`).

## Safety rules
- Every photo is reviewed before it is attached, including photos the owner ticked in Picture Fixes.
- Create **drafts only**. Never set a product ACTIVE, never delete products, never edit products that
  this workflow did not create. **One exception, step M (owner, 30 Dec 2026):** an item in the Merged Listings Tracker may be added to the
  existing listing named there, live or not, following M3–M6 exactly. Nothing else on a live listing may be changed.
- Never overwrite existing sheet rows; append, or update only the specific cells named above.
- If Shopify or Sheets errors persist after a retry, stop that item, record it, and continue with the rest.
