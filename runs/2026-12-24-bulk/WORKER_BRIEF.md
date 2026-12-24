# Worker brief – Ambient Beauty bulk draft run (24/12/2026)

You are one of several parallel workers. You create Shopify **DRAFT** listings for the items in YOUR chunk file
`/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/eNN/items.json` and record them in Google Sheets.
Work ONLY inside your chunk folder `chunks/eNN/` (all temp files there). Never edit `workflow/lib.py`, never git commit/push.
Nobody is watching: don't ask questions, decide sensibly, flag doubts in the notes.

## Read first
- `/home/claude/ambient-beauty-images/workflow/RUNBOOK.md` steps 3–5 (research, build, record). Where it differs from the
  LISTING STANDARD below, the standard wins.
- `/home/claude/ambient-beauty-images/workflow/lib.py` (helpers: `FS()` for fragrances, `add()` + `std_body()` for others,
  `write_outputs()`, `metafields()`, `collections_and_publish()`, `check_seo()`).
- Worked example of a whole batch: `/home/claude/ambient-beauty-images/runs/2026-12-23-b3/build.py` (fragrance incl. gift set
  via `extra_blocks`/`volume`, skincare and haircare via the `item()` helper). Copy its structure (the `item()`/`frag()`
  helpers, " Awaiting photos." appended to every note).

## Tools (load with ToolSearch)
- Shopify: `select:mcp__Shopify__graphql_query,mcp__Shopify__graphql_mutation,mcp__Shopify__graphql_schema,mcp__Shopify__use_skill`
  (call use_skill name "admin-graphql" once before your first mutation). Deprecated fields are rejected: use
  `barcodes(first:N){nodes{value}}` not `barcode`.
- Sheets: `select:mcp__Google_Sheets__update_values,mcp__Google_Sheets__get_values`
- Web research: WebSearch (mode "standard") and the Agent tool with subagent_type "web-fetch" to read pages
  (or WebFetch if you have it). You may research several products in parallel.

## Per item fields (items.json)
category, brand, vendor (canonical Shopify vendor – use this), name (supplier/Clean Variant name), form, size, unit, gender
(**keep the supplier gender**), barcode (text, keep leading zeros), price (use exactly), qty (use exactly), stockfile_name,
supplier_stock, supplier_price, stockfile_barcodes, folder_link, prod_row, ws_row, dp_row.

## Steps
1. **Duplicate check** (each item): `productVariants(query:"barcode:<bc>")` (also any other barcode in stockfile_barcodes)
   and separate title searches `products(query:"title:*<key words>*")` (one per item, never OR-joined titles). Another size
   of the same product is NOT a duplicate. A true duplicate → skip (see step 6).
   Also skip items whose identity is unclear (supplier name contradicts itself / product can't be identified at all).
2. **Research** – two independent reputable sources per product (brand site, major UK retailers; an EAN match is strong).
   Fragrance: notes pyramid (only notes ≥2 sources agree on), concentration, size, family. Others: what it is, key
   ingredients/claims, who/what type it suits, how to use, size, shade where relevant. Never invent facts. If notes / key
   facts can't be confirmed from 2 sources, keep it general and set status `needs-review` with the reason in the note.
3. **Build** `chunks/eNN/build.py` (`import sys; sys.path.insert(0,"/home/claude/ambient-beauty-images/workflow"); from lib import *`),
   one call per product, then `write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/eNN")`.
   It asserts SEO title ≤ 70 and meta 140–155 chars. Fragrances: exactly 3 tags (vendor, gender, concentration);
   others: >4 tags. If you need a taxonomy id, MO metaobject label or brand collection that lib.py lacks, set it in your
   build.py at runtime (e.g. `TAXON["toner"]="hb-…"`, `MO["product-form"]["Foam"]="…"`) after looking it up
   (`metaobjects(type:"shopify--<key>")`, taxonomy via schema/docs), and list every such addition in result.json.
   Ministry of Oud items: vendor = actual maker (Paris Corner or Fragrance World per sources), brand collection
   "Ministry Of Oud" 676467409236 (set `BRAND_COL[vendor]` accordingly or join it manually).
4. **Create in Shopify** exactly like the runbook: `productSet` (variables from vars.json; split into calls of ≤5 products),
   then `metafields()` → metafieldsSet, then `collections_and_publish()` → run printed mutation (you may pass the 8
   publication inputs as one `$pub:[PublicationInput!]!` variable to shorten it). All `status: DRAFT`. No compare-at price.
   Check every userErrors list; fix and retry failures (e.g. drop a metafield the category doesn't support).
   Read back title/status/price/barcode/inventory for every product.
5. **Record in Sheets** (write only the exact cells named; rows are pre-assigned per item):
   - Worksheet `1SUnFbCIZl87AH6sLiUYFKKZHkmANSBwes5TD6SJFNA8`, tab `Products`, row = prod_row:
     `A` = done / needs-review; `C:Y` = [category name used in Shopify ("Fragrances"/"Skincare"/"Haircare"), vendor, title, "",
     form, size, unit, gender, barcode, "", "", "£<price>", "", "", qty, "", "", folder_link, "", "", "12/24/2026",
     "https://admin.shopify.com/store/f1d55c-f7/products/<id>", note]. Never write column B.
     Note = sources used per fact, any doubts, ending with "Awaiting photos.".
   - Supplier sheet `1h19ssZfD2nZxabmu0TPXBkCpjUQlbmzlk5WdmunAW6w`:
     `'Drafts Stock and Price Changes'!A<prod_row>:Q<prod_row>` = [barcode, stockfile_name, title, category ("Fragrance"/
     "Skincare"/"Haircare"), product id (number), variant id, inventory item id, supplier_stock, qty, supplier_price, price,
     "", "DRAFT", "No", "", "Created 24/12/2026 bulk run", "<prod_row>"].
     `'Website Stock'!A<ws_row>:B<ws_row>` = [stockfile_name, qty].
   - Worksheet tab `Daily Plan`, `J<dp_row>:L<dp_row>` = ["drafted", product id, "<prod_row>"].
   Use update_values with explicit ranges (one call per tab covering your rows is fine if contiguous; never append_values).
6. **Skipped items**: leave their Products and Drafts Stock rows EMPTY; Daily Plan `J<dp_row>` = "skipped – <reason>";
   for a duplicate also write `'Website Stock'!A<ws_row>:B<ws_row>` = [stockfile_name, "0"].
7. Write `chunks/eNN/result.json`: {"created":[{"barcode","title","product_id","variant_id","inventory_item_id","status",
   "handle","prod_row"}], "skipped":[{"barcode","name","reason"}], "needs_review":[{"barcode","title","reason"}],
   "additions":{"TAXON":{},"MO":{},"BRAND_COL":{}}, "errors":[...]}. Final message: short summary of the same.

## LISTING STANDARD (owner, 2 Dec 2026 – wins over everything else). Model: Louis Cardin Illusion Oud.
Write every listing for its own product; never copy wording between products (also not between sizes/shades of one range).
- Product title: brand in normal capitals (not ALL CAPS), then name, concentration, size, e.g.
  "Louis Cardin Illusion Oud Eau de Parfum 100ml". No "Spray". Non-fragrance: Brand + product name + size (+ shade).
- Description HTML in this order: 1) hook `<p>`: one sentence, character + 2–3 signature notes/ingredients.
  2) opening `<p>`: brand, name, concentration, size and gender in the first sentence; then how it opens, develops and dries
  down; if the name promises something (Oud, Vanilla, Leather, Intense…) explain how the scent delivers it.
  3) `<h2>Fragrance Notes</h2>` Top/Heart/Base – the ONLY place notes are listed. 4) `<h2>Product Specifications</h2>`:
  Brand, Product Name, Concentration (e.g. Eau de Parfum (EDP)), Volume (100ml / 3.4 fl oz), Gender, Fragrance Family
  (e.g. Woody · Oriental · Spicy), Best For (occasion + season). 5) `<h2>Why You'll Love It</h2>` 3–4 bullets, each
  `<strong>bold lead-in:</strong>` + explanation (experience, wear, occasion, gifting, bottle) – never repeat the notes list.
  6) `<h2>Frequently Asked Questions</h2>` three `<h3>` + `<p>`, generated for THIS product (thoughtful buyer questions;
  never generic filler, never the same three on every product). `std_body()` / `FS()` produce this structure.
- Facts only: never invent notes, ingredient origins ("damask", "Bulgarian") or hours of wear; describe longevity in general
  terms for the concentration. If notes can't be confirmed from 2 sources → general wording + needs-review.
- Gender must match product type, Google gender (lowercase male/female/unisex, condition "new") and category target gender
  (lib handles this from the gender field).
- Skincare, haircare, makeup, bath & body, gift sets: same skeleton adapted – Key Ingredients / What's Inside instead of
  notes, How to Use, skin/hair type, FAQs about use and suitability. Hair colour: shade, level/tone, developer/mixing
  ratio and processing as stated by the brand; safety: allergy alert/skin test advice as the brand states it.
- SEO title: Brand + Name + Concentration + Size – Gender + family/type; ≤ 70 chars, trim from the end, never brand/name.
- Meta description: 140–155 chars, e.g. "Shop Louis Cardin Illusion Oud 100ml Eau de Parfum for men. A long-lasting woody oriental
  fragrance with saffron, rose, labdanum and sandalwood." Add "Free UK delivery over £40" where it fits.
- UK English, ml first.

## Hard rules
DRAFT only; never ACTIVE; never delete anything; never edit existing products or other rows; never overwrite non-empty
cells (if a pre-assigned row is not empty, stop writing that row and report it). Stay within your chunk.
If Shopify/Sheets errors persist after a retry, record the item in errors and continue.

## Extra tips (learned in the first bulk run)
- lib.py now has TAXON sunscreen (rejects target-gender), makeup-remover, hair-oil, hair-kit, hair-serum, reed-diffuser; MO product-form Foam and Lotion.
- Hair-colour hb-3-10-2 rejects suitable-for-hair-type; face-toner rejects age-group; Makeup Removers rejects target-gender; Reed Diffusers reject target-gender/fragrance (use GPC 592 home fragrance).
- A store automation adds a 'new-arrival' tag and smart collection 739301753172 – ignore.
- Use exactly the vendor in items.json (e.g. 'DSquared²', 'Cuba').
- If a retailer or official notice reports an EU Safety Gate alert / UK recall (e.g. banned BMHCA/lilial) for the product, mark it needs-review and say so in the note.
- The Products rows column B has no formula in these rows; write A and C:Y separately anyway.
