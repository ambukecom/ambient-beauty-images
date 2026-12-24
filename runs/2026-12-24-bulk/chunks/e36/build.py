import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MC, IB, LC = "Medicube", "Iceberg", "Lancôme"
SC = GPC["skin-care"]

# ---------------------------------------------------------------- 1 Iceberg Twice Pour Homme Aftershave Balm 150ml
item("Skincare", "8057714451002", "Iceberg Twice Pour Homme Aftershave Balm 150ml", IB, "Men", "19.49", 5,
     "Aftershave Balm", "150", "ml", "aftershave", SC, {"product-form": ["Cream"]},
     [IB, "Men", "Skincare", "Aftershave Balm", "Twice Pour Homme", "Shaving", "Aromatic Fougère"],
     ("Iceberg Twice Pour Homme Aftershave Balm 150ml – Men's Fougère",
      "Shop Iceberg Twice Pour Homme Aftershave Balm 150ml for men. A perfumed post-shave balm in the aromatic fougère scent of Twice. Free UK delivery over £40."),
     "A comforting perfumed balm for after shaving, scented with the fresh, aromatic fougère character of Iceberg Twice Pour Homme.",
     "Iceberg Twice Pour Homme Aftershave Balm 150ml is a men's perfumed post-shave balm from the Italian house Iceberg, made to match the Twice Pour Homme eau de toilette. "
     "Smoothed on after shaving, it leaves the skin feeling comfortable while wrapping it in the same scent: a cool, minty-citrus lift of mint, lemon and yuzu, an aromatic heart of lavender, geranium and warm spice, "
     "and a soft base of vanilla, amber, vetiver, patchouli and musk. "
     "As a balm it is a gentler, lighter way to wear the fragrance than the eau de toilette, and it layers neatly with it.",
     [("Scent", kd([("Top", "Mint, Lemon, Yuzu"), ("Heart", "Lavender, Geranium, Cinnamon, Cumin"), ("Base", "Vanilla, Amber, Vetiver, Patchouli, Musk")])),
      how("Shave as usual, then rinse and pat the face dry.",
          "Warm a small amount of balm between your palms.",
          "Smooth it over the shaved areas of the face and neck.",
          "Avoid the eye area; stop using it if irritation occurs.")],
     [("Brand", IB), ("Product Name", "Twice Pour Homme Aftershave Balm"), ("Product Type", "Perfumed aftershave balm"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Scent Family", "Aromatic fougère"),
      ("Best For", "After shaving, every day – and layering with Twice Pour Homme eau de toilette")],
     [("Your scent after every shave", "the Twice Pour Homme fougère in a balm, so your post-shave step and your fragrance match."),
      ("A softer way to wear it", "a balm gives a closer, more subtle trail than the eau de toilette – good for the office."),
      ("Generous 150ml", "a large size that lasts through many shaves."),
      ("Easy grooming gift", "a practical present for anyone who already wears Twice Pour Homme.")],
     [("Is it the same scent as Iceberg Twice Pour Homme eau de toilette?", "Yes. It is the perfumed balm version of Twice Pour Homme, with the same fresh, aromatic fougère character, so it pairs naturally with the eau de toilette."),
      ("Is this the Twice Nero balm?", "No. Twice Nero is a separate, later fragrance with its own aftershave balm. This is the original Twice Pour Homme."),
      ("Can I use it on days I don't shave?", "Yes. You can apply a little to the face and neck as a lightly scented finishing step; just avoid broken or irritated skin.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 8057714451002 not found online (Galaxus IT lists 'Iceberg Twice aftershave balm 150ml' with EAN 8057714450661; Twice Nero balm is 8057714450678 on eBay DE) – please check the pack is Twice Pour Homme (not Twice Nero) and the barcode. "
     "Twice Homme/For Him After Shave Balm 150ml for men = makeup.uk (788081) + Parfum-Centrum + Galaxus IT. Aromatic fougère = makeup.uk + Parfum-Centrum. "
     "Notes = only those makeup.uk and Parfum-Centrum agree on (mint, lemon, yuzu / lavender, geranium, cinnamon, cumin / vanilla, amber, vetiver, patchouli, musk); Parfum-Centrum also lists tarragon, carnation, lime, sandalwood, makeup.uk clove, jasmine, laurel, nutmeg – left out. "
     "Skin-benefit claims (soothes redness, slows stubble regrowth, antiseptic – makeup.uk only) left out; how to use is general. Men = supplier + sources.")

# ---------------------------------------------------------------- 2 Lancôme Tonique Douceur 400ml
item("Skincare", "3147758030235", "Lancôme Tonique Douceur Hydrating Toner 400ml", LC, "Women", "38.49", 5,
     "Toning Lotion", "400", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [LC, "Women", "Skincare", "Toner", "Tonique Douceur", "Alcohol-Free", "Hydrating", "Rose Water"],
     ("Lancôme Tonique Douceur Hydrating Toner 400ml – Alcohol-Free",
      "Shop Lancôme Tonique Douceur Hydrating Toner 400ml, an alcohol-free softening toner with rose and elderflower waters. Free UK delivery over £40."),
     "A soft, alcohol-free toner with rose and elderflower waters that sweeps away the last traces of impurities and leaves skin fresh and supple.",
     "Lancôme Tonique Douceur Hydrating Toner 400ml is an alcohol-free softening face toner for women, made to be the finishing step after make-up removal and cleansing. "
     "Swept over the face with a cotton pad, it lifts any remaining impurities without stripping the skin's natural oils, so the complexion feels clean, soft and refreshed rather than tight. "
     "Glycerin helps hydrate, while distilled rose and elderflower flower waters give it a gentle, soothing feel. "
     "It also preps the skin so serums and moisturisers follow on smoothly. This is the large 400ml bottle, made in France.",
     [keys(("Glycerin", "a humectant that helps draw moisture into the skin."),
           ("Rose flower water (Rosa centifolia)", "a softening, gently fragrant flower water."),
           ("Elderflower water (Sambucus nigra)", "a soothing plant water."),
           ("Alcohol-free formula", "tones without the tight, dry feel of alcohol-based toners.")),
      how("Use morning and evening after removing make-up and cleansing.",
          "Pour a little onto a cotton pad.",
          "Sweep gently over the face, avoiding the eye area.",
          "Follow with your serum and moisturiser.")],
     [("Brand", LC), ("Product Name", "Tonique Douceur"), ("Product Type", "Alcohol-free softening, hydrating toner"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; ideal for dehydrated skin"),
      ("Key Ingredients", "Glycerin, rose flower water, elderflower water"), ("Best For", "The finishing step of a morning and evening cleanse")],
     [("Clean without tightness", "removes leftover impurities while respecting the skin's natural oils."),
      ("Alcohol-free comfort", "a soft, non-drying toner that feels refreshing rather than stinging."),
      ("Big 400ml bottle", "a generous size for twice-daily use – great value for a Lancôme classic."),
      ("Better base for skincare", "leaves skin soft and ready for serums and moisturiser.")],
     [("Does Tonique Douceur contain alcohol?", "No. It is an alcohol-free toner, which is why it feels soft and comfortable on the skin."),
      ("Which skin types is it for?", "It is suitable for all skin types and is especially helpful for skin that feels dehydrated after cleansing."),
      ("How is it different from Tonique Confort?", "Tonique Douceur is Lancôme's lighter, softening toner with rose and elderflower waters, while Tonique Confort is the richer, comforting toner aimed at dry skin.")],
     "done",
     "EAN 3147758030235 = Galaxus DE (Tonique Douceur face toner 400ml); stockfile/supplier name matches. 400ml = Galaxus + John Lewis + Sephora UK + Boots + Escentual. "
     "Alcohol-free = JL + Sephora UK + Galaxus + Boots + Escentual. Removes remaining impurities without stripping natural oils = Galaxus + Sephora UK + Boots + Escentual. "
     "Glycerin, rose (Rosa centifolia) and elderflower (Sambucus nigra) waters = JL INCI + Sephora UK INCI + Boots. All skin types = JL + Galaxus + Boots + Escentual; dehydrated skin = JL + Boots + Escentual. "
     "How to use (cotton pad, morning and evening, after cleansing) = Boots + Escentual. Made in France = JL + Escentual. Contains parfum and parabens (Sephora/Escentual INCI). "
     "Tonique Confort comparison = general Lancôme range knowledge (Confort already on the store as a separate draft). Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Medicube Collagen Jelly Cream 110ml
item("Skincare", "8800256118991", "Medicube Collagen Jelly Cream 110ml", MC, "Unisex", "27.49", 5,
     "Face Cream", "110", "ml", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Moisturiser", "Collagen", "Jelly Cream", "Niacinamide", "Korean Skincare"],
     ("Medicube Collagen Jelly Cream 110ml – Firming Jelly Moisturiser",
      "Shop Medicube Collagen Jelly Cream 110ml, a bouncy jelly moisturiser with collagen, niacinamide and squalane for a dewy glow. Free UK delivery over £40."),
     "A bouncy, see-through jelly moisturiser with collagen, niacinamide and squalane for plump, firm-looking skin with a glassy glow.",
     "Medicube Collagen Jelly Cream 110ml is a unisex Korean moisturiser with a transparent, jelly-like texture, designed for all skin types. "
     "It sinks in as a light layer that hydrates deeply and helps hold moisture in, so skin looks plumper, firmer and more radiant. "
     "Hydrolysed collagen supports the look of firmness and elasticity, niacinamide helps brighten and refine uneven texture, and squalane nourishes the skin barrier. "
     "This is the large 110ml size.",
     [keys(("Collagen (hydrolysed and soluble)", "helps skin look firmer and more elastic."),
           ("Niacinamide", "helps brighten the complexion and refine the look of texture."),
           ("Squalane", "a lightweight emollient that nourishes the skin barrier."),
           ("Adenosine", "a skin-conditioning ingredient used in firming care.")),
      how("Use morning and evening as the last step of your routine, after cleansing and serum.",
          "Scoop out a small amount and massage it gently over the face.",
          "Pat lightly to help it absorb.")],
     [("Brand", MC), ("Product Name", "Collagen Jelly Cream"), ("Product Type", "Jelly-texture face moisturiser"),
      ("Volume", "110ml / 3.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Collagen, niacinamide, squalane, adenosine"), ("Best For", "Daily hydration, firmness and a dewy glow")],
     [("Glass-skin glow", "the transparent jelly gives a fresh, dewy finish without a heavy feel."),
      ("Firm and bouncy", "collagen and adenosine target the look of firmness and elasticity."),
      ("Brightens as it hydrates", "niacinamide helps even out dullness and rough texture."),
      ("Big 110ml size", "more than double the classic 50ml, ideal for twice-daily use.")],
     [("Is the jelly texture heavy or sticky?", "No. It has a light, bouncy jelly texture that absorbs when patted in and leaves a dewy rather than greasy finish."),
      ("Can I use it morning and night?", "Yes. Use it as the last step of your routine morning and evening; in the morning follow with sunscreen."),
      ("Is it suitable for oily skin?", "It is designed for all skin types, and its light jelly texture makes it a comfortable choice for oilier and combination skin as well as dehydrated skin.")],
     "done",
     "110ml = Lookfantastic + Superdrug (+ Cult Beauty, M&S, Ocado titles). Supplier EAN 8800256118991 (stockfile also 8809982769903) not found online; Superdrug shows EAN 8800289468001 for the 110ml – possibly a different market code, check pack. "
     "Transparent jelly texture = Superdrug + LF. Collagen + niacinamide + squalane = LF key ingredients + Superdrug INCI; adenosine = Superdrug INCI. All skin types = LF. "
     "How to use (last step, pat to absorb) = Superdrug + LF (morning and evening = LF). Firmness/elasticity, glow, hydration, texture claims = LF + Superdrug. Store has the 50ml separately (not a duplicate). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Medicube Collagen Lifting Mask 27g
item("Skincare", "8800289461231", "Medicube Collagen Lifting Mask 27g", MC, "Unisex", "12.99", 5,
     "Face Mask", "27", "g", "face-mask", SC, {},
     [MC, "Unisex", "Skincare", "Sheet Mask", "Collagen", "Firming", "Hydrating", "Korean Skincare"],
     ("Medicube Collagen Lifting Mask 27g – Firming Sheet Mask",
      "Shop Medicube Collagen Lifting Mask 27g, a hydrating sheet mask with triple collagen, hyaluronic acid and allantoin for firmer-looking skin."),
     "A single collagen sheet mask that floods thirsty skin with hydration for a firmer, bouncier look in one sitting.",
     "Medicube Collagen Lifting Mask 27g is a unisex Korean sheet mask soaked in a collagen-rich essence, suitable for all skin types including sensitive skin. "
     "It is made for dehydrated skin that has lost its bounce: the essence deeply moisturises and supports elasticity, leaving the face looking smoother, plumper and lifted. "
     "Three forms of collagen – hydrolysed, soluble and atelocollagen – are paired with several types of hyaluronic acid, plus allantoin, panthenol and adenosine for comfort and firmness. "
     "Each pouch holds one sheet with 27g of essence.",
     [keys(("Triple collagen (hydrolysed, soluble, atelocollagen)", "helps restore a firmer, more elastic look."),
           ("Hyaluronic acid", "several forms for multi-level hydration."),
           ("Allantoin and panthenol", "soothing, comforting ingredients."),
           ("Adenosine", "a skin-conditioning ingredient used in firming care.")),
      how("Cleanse and tone your skin.",
          "Unfold the sheet and place it over the face, lining it up with the eyes, nose and mouth.",
          "Leave on for 15–20 minutes, then remove.",
          "Pat the remaining essence into the skin. Use 1–2 times a week.")],
     [("Brand", MC), ("Product Name", "Collagen Lifting Mask"), ("Product Type", "Collagen sheet mask (single)"),
      ("Size", "1 sheet, 27g"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Key Ingredients", "Hydrolysed, soluble and atelo collagen, hyaluronic acid, allantoin, panthenol"), ("Best For", "A weekly firming and hydration boost")],
     [("Instant bounce", "a quick hit of collagen and hydration for skin that looks tired or deflated."),
      ("Gentle enough for sensitive skin", "allantoin and panthenol keep it comfortable."),
      ("Event-ready", "a great pre-party or pre-make-up treatment for smoother, plumper skin."),
      ("Try before you commit", "a single sheet is an easy way to try Medicube's collagen line.")],
     [("How many masks are in the pack?", "This is a single sheet mask containing 27g of essence."),
      ("How long should I leave it on?", "Leave it on for about 15–20 minutes, then remove it and pat the leftover essence into your skin."),
      ("Can I use it if I have sensitive skin?", "Yes. It is suitable for all skin types, including sensitive skin. As with any new product, patch test first if you react easily.")],
     "done",
     "Stockfile second barcode 8809517411741 = Dodoskin SKU for 'Collagen Lifting Mask 27g x 1ea'; supplier EAN 8800289461231 not found online. Single sheet 27g = Dodoskin + well.ca + Vitacost + bPerfect titles. "
     "Sheet mask = well.ca + Dodoskin. Triple collagen (hydrolysed, soluble, atelo), hyaluronic acid forms, allantoin, panthenol, adenosine = Dodoskin + well.ca. All skin types = both; sensitive skin = Dodoskin. "
     "How to use: 15–20 min + 1–2x a week = well.ca; Dodoskin says at least 10 min. Contains fragrance (Dodoskin). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Medicube Deep Vita C Patch 6 pcs
item("Skincare", "8809852977001", "Medicube Deep Vita C Patch 6 Patches", MC, "Unisex", "24.99", 5,
     "Patches", "", "", "face-mask", SC, {},
     [MC, "Unisex", "Skincare", "Spot Patch", "Microneedle Patch", "Vitamin C", "Niacinamide", "Dark Spots", "Korean Skincare"],
     ("Medicube Deep Vita C Patch 6 Patches – Microneedle Dark Spot Patch",
      "Shop Medicube Deep Vita C Patch, 6 dissolving microneedle patches with vitamin C and niacinamide to target dark spots and post-blemish marks."),
     "Targeted microneedle patches with vitamin C and niacinamide that work on stubborn dark spots and marks while you rest or sleep.",
     "Medicube Deep Vita C Patch is a pack of 6 unisex targeted spot patches for dark spots, pigmentation and post-blemish marks. "
     "Each patch has tiny dissolvable microneedles at its centre, which help deliver the brightening actives into the surface layers of the skin more effectively than a cream alone. "
     "Pure vitamin C (ascorbic acid) and niacinamide lead the formula to brighten the look of marks and uneven tone where the patch is applied. "
     "Simply press one on and leave it on for a few hours or overnight.",
     [keys(("Vitamin C (ascorbic acid)", "helps brighten the look of dark spots and dullness."),
           ("Niacinamide", "helps even out the look of skin tone."),
           ("Dissolvable microneedles", "deliver the actives where the patch is placed.")),
      how("Cleanse and dry the area; don't apply over thick creams.",
          "Peel the patch off its film without touching the microneedles in the centre.",
          "Press firmly onto the spot for 3–5 seconds.",
          "Leave on for at least 2–4 hours or overnight, until the needles have dissolved. Patch test first if your skin is sensitive.")],
     [("Brand", MC), ("Product Name", "Deep Vita C Patch"), ("Product Type", "Dissolving microneedle spot patch"),
      ("Contents", "6 patches"), ("Gender", "Unisex"), ("Skin Concern", "Dark spots, pigmentation, post-blemish marks, uneven tone"),
      ("Key Ingredients", "Vitamin C (ascorbic acid), niacinamide"), ("Best For", "Overnight, targeted treatment of individual marks")],
     [("Targeted where you need it", "focuses vitamin C on a single mark instead of the whole face."),
      ("Works while you sleep", "pop one on before bed and let the microneedles dissolve overnight."),
      ("Microneedle delivery", "dissolving needles help the actives get into the skin's surface layers."),
      ("Easy to use", "no mess and no measuring – just press on and leave it.")],
     [("Does the microneedle patch hurt?", "The microneedles are tiny and dissolve into the skin; most people only feel a light prickle when they first press the patch on."),
      ("Can I use it on an active spot?", "It is designed for dark spots and post-blemish marks rather than active, inflamed breakouts. Avoid using it on broken or irritated skin."),
      ("How long should I leave it on?", "At least 2–4 hours, or overnight, until the microneedles have fully dissolved.")],
     "done",
     "EAN 8809852977001 = Carrefour UAE product code/URL (Medicube Deep Vita C Patch 6's). 6 patches = Carrefour + Kiokii (6ea) + Lila Beauty title. Microneedle patch for dark spots/hyperpigmentation = Carrefour + Kiokii. "
     "Ascorbic acid + niacinamide = Carrefour + Kiokii; glutathione/adenosine (Kiokii only) left out of the copy. How to use = Kiokii only (brand-style instructions) – kept as standard; Carrefour gives none. "
     "'Doesn't hurt / light prickle' and 'not for active breakouts' are general microneedle-patch guidance. Taxonomy: Skin Care Masks & Peels (no spot-patch category outside acne). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Medicube PDRN Pink Caffeine Collagen Eye Patch 60
item("Skincare", "8800289466441", "Medicube PDRN Pink Caffeine Collagen Eye Patch 60 Patches", MC, "Unisex", "31.49", 5,
     "Patches", "", "", "eye-cream", SC, {"product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Eye Patches", "Hydrogel", "PDRN", "Caffeine", "Collagen", "Korean Skincare"],
     ("Medicube PDRN Pink Caffeine Collagen Eye Patch – 60 Hydrogel Patches",
      "Shop Medicube PDRN Pink Caffeine Collagen Eye Patch, 60 cooling hydrogel patches with PDRN, caffeine and collagen for puffy, tired-looking eyes."),
     "Cooling pink hydrogel patches with PDRN, caffeine and collagen that de-puff, hydrate and smooth the under-eye area in minutes.",
     "Medicube PDRN Pink Caffeine Collagen Eye Patch is a pack of 60 unisex hydrogel patches for tired, puffy under-eyes. "
     "Placed under the eyes, they give an instant cooling feel while delivering hydration, helping the area look less puffy, smoother and firmer, and visibly brighter over time. "
     "PDRN (sodium DNA) is paired with caffeine, a collagen complex, peptides, niacinamide, retinol and several forms of hyaluronic acid. "
     "They can also be used on smile lines, the forehead and the neck, and a spatula is included to lift them out hygienically.",
     [keys(("PDRN (sodium DNA)", "Medicube's hero ingredient for healthy-looking, revitalised skin."),
           ("Caffeine", "helps reduce the look of puffiness."),
           ("Collagen complex and peptides", "support the look of firm, smooth skin."),
           ("Niacinamide, retinol and hyaluronic acid", "brighten, smooth and hydrate the delicate eye area.")),
      how("Cleanse and tone your skin.",
          "Use the spatula to lift out two patches and place them under the eyes (or on smile lines or the forehead).",
          "Leave on for 10–20 minutes, then remove.",
          "Pat any remaining essence into the skin. Patch test first; stop using if irritation occurs.")],
     [("Brand", MC), ("Product Name", "PDRN Pink Caffeine Collagen Eye Patch"), ("Product Type", "Hydrogel eye patches"),
      ("Contents", "60 patches (30 pairs)"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Key Ingredients", "PDRN, caffeine, collagen, peptides, niacinamide, retinol, hyaluronic acid"), ("Best For", "De-puffing mornings or a night-time eye treatment")],
     [("Wake-up call for tired eyes", "caffeine and the cooling hydrogel help the under-eyes look fresher in about 10 minutes."),
      ("Not just for eyes", "use them on smile lines, forehead or neck too."),
      ("A month of pairs", "60 patches in one pack – enough for 30 treatments."),
      ("Pairs with the PDRN range", "a natural partner to Medicube's PDRN Pink Peptide Eye Cream.")],
     [("How long do I leave the patches on?", "About 10–20 minutes. Remove them and pat the leftover essence into your skin."),
      ("Do they contain retinol?", "Yes, retinol is included alongside PDRN, caffeine and collagen. If you are new to retinol or have sensitive skin, patch test first and use them in the evening."),
      ("Can I use them in the morning?", "Yes. They are especially handy on puffy mornings before make-up, though the brand also suggests them as a night-time step.")],
     "done",
     "60 hydrogel patches = Ulta (60 ct) + StyleKorean (60ea) + Kmart AU/Dodoskin titles (85g). Supplier EAN 8800289466441 not found online. "
     "PDRN (sodium DNA), caffeine, collagen, peptides, niacinamide, retinol, hyaluronic acid = Ulta + StyleKorean. Under eyes + smile lines, forehead, neck; ~10 min results; cooling = Ulta + StyleKorean. "
     "How to use (10–20 min, pat in) = StyleKorean; night use + patch test = Ulta. Spatula = StyleKorean. All skin types incl. sensitive = StyleKorean only. Ulta % clinical figures left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Medicube PDRN Pink Collagen Capsule Cream 55g
item("Skincare", "8800289461071", "Medicube PDRN Pink Collagen Capsule Cream 55g", MC, "Unisex", "26.99", 5,
     "Face Cream", "55", "g", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Cream"]},
     [MC, "Unisex", "Skincare", "Moisturiser", "PDRN", "Collagen", "Niacinamide", "Capsule Cream", "Korean Skincare"],
     ("Medicube PDRN Pink Collagen Capsule Cream 55g – Firming Moisturiser",
      "Shop Medicube PDRN Pink Collagen Capsule Cream 55g, a firming moisturiser with PDRN, collagen capsules and niacinamide for a rosy, dewy glow."),
     "A pink capsule cream with PDRN, collagen and niacinamide – the capsules melt into the skin for a firm, rosy, dewy glow.",
     "Medicube PDRN Pink Collagen Capsule Cream 55g is a unisex Korean face cream from the brand's PDRN Pink range. "
     "It is studded with collagen capsules that melt as you massage them in, delivering deep moisture and helping skin look firmer, smoother and more radiant, with a soft, rosy glow. "
     "PDRN – the marine active derived from salmon DNA – leads the formula alongside collagen and niacinamide, supported by peptides, ceramides and hyaluronic acid. "
     "It works as the final step of a morning and evening routine.",
     [keys(("PDRN (salmon DNA)", "the hero of the PDRN Pink range, for revitalised, healthy-looking skin."),
           ("Collagen capsules", "melt into the skin to help it look firmer and more elastic."),
           ("Niacinamide", "helps brighten and even the look of skin tone."),
           ("Peptides, ceramides and hyaluronic acid", "support hydration and a smooth, supple feel.")),
      how("Use morning and evening as the last step of your routine.",
          "Take a pea- to almond-sized amount.",
          "Massage gently over the face and neck until the capsules melt and absorb.",
          "Avoid the eyes; do not use on damaged or irritated skin.")],
     [("Brand", MC), ("Product Name", "PDRN Pink Collagen Capsule Cream"), ("Product Type", "Firming capsule face cream"),
      ("Size", "55g"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; dull or dehydrated skin"),
      ("Key Ingredients", "PDRN, collagen, niacinamide, peptides, ceramides, hyaluronic acid"), ("Best For", "Daily firming hydration and a dewy, rosy glow")],
     [("Melting capsules", "pink collagen capsules dissolve as you apply them – a satisfying, sensorial texture."),
      ("Firm and fresh-looking", "PDRN, collagen and peptides target the look of firmness and fine lines."),
      ("Rosy, dewy finish", "leaves a healthy-looking glow rather than a flat, matte feel."),
      ("Complete the PDRN Pink routine", "the cream step for anyone already using Medicube's PDRN serums or pads.")],
     [("What is PDRN?", "PDRN (polydeoxyribonucleotide) is an ingredient derived from salmon DNA. Medicube uses it across its PDRN Pink range for revitalised, healthy-looking skin."),
      ("Is it suitable for oily skin?", "It can be used on oily skin, but it is a nourishing cream rather than an oil-free gel, so use a small amount if your skin is very oily."),
      ("How much should I use?", "A pea- to almond-sized amount is enough for the face and neck, morning and evening.")],
     "done",
     "EAN 8800289461071 = Apotea SE (PDRN Pink Collagen Capsule Cream 55g). 55g = Apotea + Lookfantastic (+ Cult Beauty, Ulta, well.ca titles). Capsules that melt into skin = LF + Apotea. "
     "PDRN + collagen + niacinamide = LF + Apotea (Apotea says 5% niacinamide – % left out); peptides/ceramides/hyaluronic acid = LF + Apotea INCI (ceramide NP, copper tripeptide-1). Salmon DNA = LF + Ounass title. "
     "Firming, fine lines, rosy/dewy glow claims = LF + Apotea. How to use = LF (massage until capsules melt) + Apotea (last step, AM/PM, pea- to almond-size, face and neck). "
     "Skin type not stated by brand; LF staff say suits oily skin but not oil-free. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Medicube PDRN Pink Lifting Mask 4 x 34g
item("Skincare", "8800289477379", "Medicube PDRN Pink Lifting Mask 4 x 34g", MC, "Unisex", "21.99", 5,
     "Face Mask", "34", "g", "face-mask", SC, {},
     [MC, "Unisex", "Skincare", "Sheet Mask", "Lifting Mask", "PDRN", "Collagen", "Firming", "Korean Skincare"],
     ("Medicube PDRN Pink Lifting Mask 4 x 34g – Ear-Loop Firming Mask",
      "Shop Medicube PDRN Pink Lifting Mask, a pack of 4 x 34g ear-loop sheet masks with PDRN, collagen and niacinamide for firmer-looking contours."),
     "A contouring ear-loop sheet mask with PDRN, collagen and niacinamide that hugs the face and jawline for a firmer, more defined look.",
     "Medicube PDRN Pink Lifting Mask is a pack of four 34g unisex lifting sheet masks from the PDRN Pink range, suitable for all skin types. "
     "Each mask is cut to wrap snugly around the face, with loops that hook over the ears so the lower panels can be pulled up along the jawline and cheeks. "
     "As it sits, the PDRN essence – with collagen extract, niacinamide, adenosine and hyaluronic acid – hydrates and helps skin look firmer and the contours more refined. "
     "Leave it on for 10–20 minutes for an at-home lifting treatment.",
     [keys(("PDRN (sodium DNA)", "the hero of the PDRN Pink range, for revitalised, healthy-looking skin."),
           ("Collagen extract", "supports the look of firm, elastic skin."),
           ("Niacinamide", "helps brighten and even the look of skin tone."),
           ("Adenosine and hyaluronic acid", "smooth and hydrate.")),
      how("Cleanse and tone your skin.",
          "Open the pouch and centre the mask on the face around the eyes.",
          "Hook the loops over your ears and pull the lower panels up along the jawline and cheeks.",
          "Leave on for 10–20 minutes, then remove and pat in the remaining essence.")],
     [("Brand", MC), ("Product Name", "PDRN Pink Lifting Mask"), ("Product Type", "Ear-loop lifting sheet mask"),
      ("Contents", "4 masks x 34g"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "PDRN, collagen extract, niacinamide, adenosine, hyaluronic acid"), ("Best For", "A pre-event contouring and firming boost")],
     [("Hugs your contours", "ear loops hold the mask in place along the jawline and cheeks while you relax."),
      ("PDRN Pink care", "PDRN, collagen and niacinamide hydrate and help skin look firmer."),
      ("Four treatments", "a pack of four masks for regular lifting sessions."),
      ("Hands-free pampering", "stays put, so you can get on with your evening while it works.")],
     [("How is this different from a normal sheet mask?", "It has ear loops and a contoured shape that wraps around the lower face, so the essence works on the cheeks and jawline as well as the rest of the face."),
      ("How long do I wear it?", "About 10–20 minutes. Then remove it and pat any leftover essence into the skin."),
      ("Is it suitable for all skin types?", "Yes, it is suitable for all skin types. Patch test first if your skin is very sensitive.")],
     "needs-review",
     "NEEDS REVIEW: supplier name 'PDRN Pink Collagen Lift Mask 34g x 4 sheets' – closest match is Dodoskin 'Medicube PDRN Pink Lifting Mask 34g (4 sheet)' with ear loops; Medicube's own site sells a similar ear-hook 'PDRN Pink Tension Up Mask' (34g x 4, Glamglobal UK), possibly the same product under a newer name – EAN 8800289477379 not found online, please check the pack name and whether a V-line band is included. "
     "Not the PDRN Pink Collagen Gel Mask 4EA (different product). Ear loops + contour/firming purpose + 10–20 min = Dodoskin + Medicube site + Glamglobal. "
     "PDRN, collagen extract, niacinamide, adenosine, hyaluronate = Dodoskin INCI + Medicube site; resveratrol (Dodoskin) and NAD+/caffeine (Medicube site) left out. All skin types = Dodoskin + Glamglobal. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Medicube PDRN Pink Peptide Serum Mask 23ml
item("Skincare", "8800289462306", "Medicube PDRN Pink Peptide Serum Mask 23ml", MC, "Unisex", "13.49", 5,
     "Face Mask", "23", "ml", "face-mask", SC, {},
     [MC, "Unisex", "Skincare", "Sheet Mask", "PDRN", "Peptides", "Niacinamide", "Glow", "Korean Skincare"],
     ("Medicube PDRN Pink Peptide Serum Mask 23ml – Glow Sheet Mask",
      "Shop Medicube PDRN Pink Peptide Serum Mask 23ml, a thin serum sheet mask with PDRN, peptides and niacinamide that revives dull, tired-looking skin."),
     "A thin, serum-soaked sheet mask with PDRN, peptides and niacinamide that revives dull, tired skin with plump, glowing hydration.",
     "Medicube PDRN Pink Peptide Serum Mask 23ml is a unisex Korean sheet mask from the PDRN Pink range, made for dull, tired-looking skin. "
     "The thin sheet is soaked in 23ml of a lightweight serum that absorbs without greasiness, so skin looks plumper, more radiant and more elastic afterwards. "
     "PDRN and a pink peptide complex lead the formula, with niacinamide and hyaluronic acid for brightness and hydration. "
     "Because it leaves no heavy residue, it also works as a quick glow-boosting step before make-up.",
     [keys(("PDRN (sodium DNA)", "the hero of the PDRN Pink range, for revitalised, healthy-looking skin."),
           ("Peptide complex", "supports the look of firm, elastic skin."),
           ("Niacinamide", "helps brighten a dull complexion."),
           ("Hyaluronic acid", "draws in hydration for a plump, dewy finish.")),
      how("Cleanse and tone your skin.",
          "Open the pouch, remove the protective film and smooth the sheet evenly over the face.",
          "Leave on for 10–20 minutes, then remove.",
          "Gently pat the remaining serum into the skin.")],
     [("Brand", MC), ("Product Name", "PDRN Pink Peptide Serum Mask"), ("Product Type", "Serum sheet mask (single)"),
      ("Size", "1 sheet, 23ml serum"), ("Gender", "Unisex"), ("Skin Concern", "Dullness, tired-looking skin, loss of elasticity"),
      ("Key Ingredients", "PDRN, peptides, niacinamide, hyaluronic acid"), ("Best For", "A quick glow before events or make-up")],
     [("Serum-level dose", "a full 23ml of serum in a single sheet."),
      ("Glow before make-up", "absorbs without greasiness, so make-up goes on smoothly afterwards."),
      ("Wakes up dull skin", "PDRN, peptides and niacinamide target a tired, flat complexion."),
      ("Fine, close-fitting sheet", "the thin sheet sits close to the skin for even coverage.")],
     [("How many masks do I get?", "This is one sheet mask with 23ml of serum."),
      ("Can I apply make-up afterwards?", "Yes. The serum absorbs without a greasy finish, so you can pat in the remainder and go straight on with make-up."),
      ("How often can I use it?", "Use it whenever your skin looks dull or tired – a few times a week is a good routine for an extra glow.")],
     "done",
     "23ml PDRN Pink Peptide Serum Mask = Lila Beauty AU (sold as single 23ml sheet or box of 10) + Justmylook UK (10 x 23ml) + Stylevana/StyleKorean titles. Supplier EAN 8800289462306 not found online. "
     "Single sheet assumed from supplier name/size (23ml) and supplier price £2.00 – check the pack is one sheet, not a box of 10. Dull, tired skin = Justmylook + Lila. "
     "PDRN + peptides + niacinamide + hyaluronic acid = Justmylook + Lila INCI. Absorbs without greasiness / pre-make-up = Justmylook only. How to use (after toner, 10–15/10–20 min, pat in) = Justmylook + Lila. "
     "Frequency answer is general. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e36")
