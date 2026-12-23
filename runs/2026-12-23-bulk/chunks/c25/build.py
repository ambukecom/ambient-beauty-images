import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c25"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MC, IS, LO = "Medicube", "Isntree", "L'Oréal"
SC = GPC["skin-care"]

# ---------------------------------------------------------------- 1 Isntree Ultra-Low Molecular HA Toner 300ml
item("Skincare", "8809800940637", "Isntree Ultra-Low Molecular Hyaluronic Acid Toner 300ml", IS, "Unisex", "22.49", 5,
     "Face Toner", "300", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Toner", "Hyaluronic Acid", "Hydrating", "Korean Skincare", "Vegan", "Sensitive Skin"],
     ("Isntree Ultra-Low Molecular Hyaluronic Acid Toner 300ml – Hydrating",
      "Shop Isntree Ultra-Low Molecular Hyaluronic Acid Toner 300ml, a vegan watery toner with 14 hyaluronic acids for thirsty skin. Free UK delivery over £40."),
     "A watery, fast-absorbing toner that floods thirsty skin with 14 kinds of hyaluronic acid and mineral-rich deep sea water.",
     "Isntree Ultra-Low Molecular Hyaluronic Acid Toner 300ml is a unisex hydrating toner from the Korean skincare brand Isntree, suitable for all skin types including sensitive skin. "
     "Its ultra-light, watery texture sinks in quickly without stickiness, so it can be layered as many times as dry skin needs. "
     "The name comes from its hyaluronic acid complex: 14 types of hyaluronic acid in different molecular sizes, including an ultra-low molecular form of just 329 Da, so moisture is delivered at several levels rather than sitting on the surface. "
     "Deep sea water from Ulleung Island, Korea, glyceryl glucoside and beta-glucan complete a vegan formula that leaves skin soft, plump and dewy.",
     [keys(("14 types of hyaluronic acid", "low, medium and high molecular weights, including a 329 Da ultra-low molecular form, for layered hydration."),
           ("Ulleung Island deep sea water", "a mineral-rich water that helps hydrate and soothe."),
           ("Glyceryl glucoside", "helps draw water into the skin."),
           ("Beta-glucan", "supports a comfortable, well-moisturised skin barrier.")),
      how("Use morning and evening straight after cleansing.",
          "Pour a little into your palms or onto a cotton pad and pat gently over the face.",
          "For very dry skin, layer it two or three times (the '7-skin' method).",
          "Follow with your serum and moisturiser.")],
     [("Brand", IS), ("Product Name", "Ultra-Low Molecular Hyaluronic Acid Toner"), ("Product Type", "Hydrating face toner"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including dry and sensitive"),
      ("Key Ingredients", "14 types of hyaluronic acid, deep sea water, glyceryl glucoside, beta-glucan"), ("Best For", "Daily hydration and layering, morning and night")],
     [("Hydration at every layer", "a mix of hyaluronic acid sizes means moisture is delivered beneath the surface as well as on it."),
      ("Weightless feel", "a watery texture that absorbs in seconds and never feels tacky under make-up."),
      ("Big 300ml bottle", "a generous size that makes generous layering and cotton-pad use easy."),
      ("Vegan and gentle", "a vegan formula made with sensitive skin in mind.")],
     [("What does 'ultra-low molecular' mean?", "It refers to the size of the hyaluronic acid. Alongside larger forms, this toner includes hyaluronic acid of just 329 Da, a very small molecule designed to hydrate more deeply than standard hyaluronic acid alone."),
      ("Can I layer it?", "Yes. The texture is light enough to pat in two or three times in a row, which many people do on dry or dehydrated days."),
      ("How is it different from the Isntree Hyaluronic Acid Toner?", "Both are hydrating toners, but this version is built around a complex of 14 hyaluronic acid types, including an ultra-low molecular form, and comes in a larger 300ml bottle.")],
     "done",
     "EAN 8809800940637 = Dodoskin SKU for this toner 300ml. 300ml = Style Korean + Lyko + Dodoskin + Target/Vitacost titles. 14 HA types = Style Korean ('14 layers', 21,000 ppm) + Dodoskin ('14 kinds'); 329 Da = Style Korean + Lyko. "
     "Watery, lightweight, fast-absorbing = Style Korean + Lyko. Vegan = Style Korean + Dodoskin; hypoallergenic only Style Korean (left out). Ulleung Island deep sea water, glyceryl glucoside, beta-glucan = Dodoskin (sea water also Style Korean INCI). "
     "All/sensitive skin = Lyko + Style Korean + Dodoskin. How to use (hands or cotton pad, layering) = Style Korean + Lyko. Not a duplicate of draft 'Isntree Hyaluronic Acid Toner 200ml' (different product, barcode 8809540517533). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 L'Oréal Bright Reveal Exfoliant Peel 25ml
item("Skincare", "3600524122881", "L'Oréal Paris Bright Reveal Dark Spot Exfoliant Peel 25ml", LO, "Women", "16.99", 5,
     "Face Scrub", "25", "ml", "face-mask", SC, {"product-form": ["Liquid"]},
     [LO, "L'Oréal Paris", "Women", "Skincare", "Exfoliant", "Peel", "Bright Reveal", "Dark Spots", "AHA BHA PHA", "Niacinamide"],
     ("L'Oréal Paris Bright Reveal Dark Spot Exfoliant Peel 25ml – Acid Peel",
      "Shop L'Oréal Paris Bright Reveal Dark Spot Exfoliant Peel 25ml with 25% AHA, BHA, PHA and niacinamide to fade dark spots. Free UK delivery over £40."),
     "A professional-inspired 15-minute peel with 25% AHA, BHA and PHA plus niacinamide, made to fade dark spots and post-acne marks.",
     "L'Oréal Paris Bright Reveal Dark Spot Exfoliant Peel 25ml is a women's at-home exfoliating peel from the Bright Reveal dark spot range, dermatologist-validated and inspired by professional peels. "
     "It combines 25% multi-sized exfoliating acids – AHA (including glycolic, lactic and mandelic acid), BHA (salicylic acid) and PHA (gluconolactone) – to resurface the skin and lift dullness, with niacinamide to help even out tone. "
     "Applied to clean, dry skin and rinsed off after 15 minutes, it is used every other night rather than daily. "
     "L'Oréal says skin looks brighter after one use, post-acne marks look faded in about two weeks and dark spots in about three weeks.",
     [keys(("25% AHA + BHA + PHA", "a blend of glycolic, lactic, mandelic and salicylic acids with gluconolactone that exfoliates at different depths."),
           ("Niacinamide", "a brightening ingredient that helps the look of uneven tone and dark spots.")),
      how("Use at night, about four times a week (every other night) – not for daily use.",
          "Shake well and apply to a clean, dry face, avoiding the eyes, nostrils and lips.",
          "Leave on for 15 minutes, then rinse off thoroughly.",
          "Apply a minimum SPF 30 sunscreen every morning."),
      ("Good to Know", ul(["Do not use on broken or irritated skin.", "If it gets into the eyes, rinse thoroughly with water.", "Contains fragrance."]))],
     [("Brand", "L'Oréal Paris"), ("Product Name", "Bright Reveal Dark Spot Exfoliant Peel"), ("Product Type", "Wash-off exfoliating face peel"),
      ("Volume", "25ml / 0.8 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, including sensitive; tested on all skin tones"),
      ("Key Ingredients", "25% AHA + BHA + PHA, niacinamide"), ("Best For", "Dark spots, post-acne marks and dull skin – evening routine")],
     [("Salon-style results at home", "a 15-minute peel inspired by professional treatments, without a clinic appointment."),
      ("Three acid families", "AHA, BHA and PHA work together for a smoother, brighter-looking surface."),
      ("Targets marks", "designed for dark spots and post-acne marks, with visible brightening after one use."),
      ("Part of a routine", "pairs naturally with the Bright Reveal serum and SPF 50+ UV fluid.")],
     [("How often should I use the peel?", "Around four times a week, at night, every other night. It is not meant for daily use."),
      ("Do I leave it on overnight?", "No. Apply to clean, dry skin, leave it for 15 minutes and then rinse it off."),
      ("Do I need sunscreen while using it?", "Yes. Exfoliating acids can make skin more sensitive to the sun, so apply at least SPF 30 every morning.")],
     "done",
     "EAN 3600524122881 = Superdrug (Bright Reveal Dark Spot Exfoliant Peel 25ml, code 840742). 25ml = Superdrug + Lookfantastic + Boots IE + ASOS titles. 25% AHA+BHA+PHA + niacinamide = L'Oréal UK + Lookfantastic title + Boots IE title. "
     "Acids lactic/glycolic/mandelic/salicylic + gluconolactone = Superdrug INCI + L'Oréal UK. Dermatologist-validated, professional-peel inspired = L'Oréal UK + Superdrug. 4x/week at night, avoid eyes/nostrils/lips, not on broken skin, SPF 30 = L'Oréal UK + Superdrug; 15-min wash off = L'Oréal UK. "
     "Result timeline (1 use / 2 weeks / 3 weeks) = L'Oréal UK + Superdrug. All skin types incl. sensitive = L'Oréal UK only (kept as brand claim). L'Oréal UK calls it the 'Snake' Peel. Taxonomy Skin Care Masks & Peels. Supplier form 'Face Scrub' and gender Women kept.")

# ---------------------------------------------------------------- 3 Medicube Age-R Glutathione Glow Capsule Cream 50ml
item("Skincare", "8800240573188", "Medicube Age-R Glutathione Glow Capsule Cream 50ml", MC, "Unisex", "26.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SC, {"product-form": ["Cream"]},
     [MC, "Unisex", "Skincare", "Moisturiser", "Age-R", "Glutathione", "Niacinamide", "Brightening", "Korean Skincare"],
     ("Medicube Age-R Glutathione Glow Capsule Cream 50ml – Brightening",
      "Shop Medicube Age-R Glutathione Glow Capsule Cream 50ml, a brightening cream with glutathione capsules, niacinamide, peptides. Free UK delivery over £40."),
     "A radiance-boosting capsule cream that pairs encapsulated glutathione with niacinamide and peptides for an instant, healthy-looking glow.",
     "Medicube Age-R Glutathione Glow Capsule Cream 50ml is a unisex brightening moisturiser from Medicube's Age-R range, suitable for all skin types. "
     "Glutathione is held in phospholipid capsules that melt into the skin as you massage, giving dull skin an immediate radiant look and helping with uneven tone over time. "
     "Niacinamide supports the skin barrier and a smoother texture, while a trio of peptides, soluble collagen, ceramide NP and adenosine help skin feel firmer and look smoother. "
     "It can be used on its own or with Medicube's Age-R home devices.",
     [keys(("Encapsulated glutathione", "an antioxidant held in phospholipid capsules, targeting dullness and uneven-looking tone."),
           ("Niacinamide", "helps refine skin texture and strengthen the barrier."),
           ("Peptides", "acetyl dipeptide-1 cetyl ester, palmitoyl tripeptide-5 and acetyl hexapeptide-1 for a firmer look."),
           ("Ceramide NP and adenosine", "help keep skin moisturised and smooth-looking.")),
      how("Use after cleansing and your serum, morning or evening.",
          "Take a moderate amount and smooth it over the face.",
          "Pat or massage gently until the capsules are absorbed.",
          "Apply make-up once it has sunk in.")],
     [("Brand", MC), ("Product Name", "Age-R Glutathione Glow Capsule Cream"), ("Product Type", "Brightening capsule moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull or uneven-looking skin"),
      ("Key Ingredients", "Glutathione, niacinamide, peptides, ceramide NP, adenosine"), ("Best For", "Daily brightening and a glowing base for make-up")],
     [("Glow you can see straight away", "the capsules dissolve as you massage, leaving skin looking instantly brighter."),
      ("Brightening plus firming", "glutathione and niacinamide target tone while peptides work on a firmer look."),
      ("Barrier-friendly", "ceramide NP and niacinamide help skin stay comfortable and hydrated."),
      ("Device-ready", "made to work alongside Medicube Age-R devices, or simply by hand.")],
     [("What are the capsules for?", "They hold the glutathione. When you massage the cream in, the capsules break down so the glutathione is released onto the skin."),
      ("Can I wear it under make-up?", "Yes. Let it absorb fully after massaging, then apply make-up as usual."),
      ("Is it fragrance-free?", "No. The formula contains fragrance, so patch test first if your skin is very sensitive.")],
     "done",
     "EAN 8800240573188 = Dodoskin SKU for Age-R Glutathione Glow Capsule Cream 50ml. Retail name includes 'Capsule' (Dodoskin, Skinsort, INCIDecoder, Hwahae) – supplier name 'Glow Cream'. "
     "Glutathione ~0.1% in phospholipid capsules = Dodoskin (1,009.9 ppm) + Skinsort (0.101%). Niacinamide, 3 peptides, ceramide NP = Dodoskin + Skinsort; soluble collagen, adenosine = Dodoskin. Contains fragrance (aroma, limonene) = Skinsort. "
     "All skin types = Dodoskin. How to use = Dodoskin. Device use = Dodoskin. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Medicube Age-R Glutathione Glow Toner 140ml
item("Skincare", "8800256114382", "Medicube Age-R Glutathione Glow Toner 140ml", MC, "Unisex", "23.99", 5,
     "Face Toner", "140", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Toner", "Age-R", "Glutathione", "Niacinamide", "Peptides", "Brightening"],
     ("Medicube Age-R Glutathione Glow Toner 140ml – Milky Brightening Toner",
      "Shop Medicube Age-R Glutathione Glow Toner 140ml, a milky two-layer toner with glutathione, niacinamide and peptides. Free UK delivery over £40."),
     "A milky, two-layer glow toner – shake it up to blend glutathione, niacinamide and peptides into a fast-absorbing first step.",
     "Medicube Age-R Glutathione Glow Toner 140ml is a unisex brightening toner from Medicube's Age-R range, suitable for all skin types. "
     "It comes in two layers that you shake together into a light, milky lotion, which absorbs quickly and leaves skin smooth, refreshed and hydrated. "
     "Glutathione is the star, chosen to brighten dull skin and help even out the look of skin tone, backed by niacinamide and a peptide complex for smoother, firmer-looking skin. "
     "It is designed as the first step after cleansing in a daily routine.",
     [keys(("Glutathione", "an antioxidant that helps brighten dull skin and even the look of tone."),
           ("Niacinamide", "helps refine texture and support the skin barrier."),
           ("Peptide complex", "helps skin look smoother and firmer.")),
      how("Shake well to mix the two layers.",
          "After cleansing, pour onto your palms or a cotton pad.",
          "Smooth over the face and pat gently to help it absorb.",
          "Follow with serum and moisturiser.")],
     [("Brand", MC), ("Product Name", "Age-R Glutathione Glow Toner"), ("Product Type", "Two-layer milky brightening toner"),
      ("Volume", "140ml / 4.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull skin"),
      ("Key Ingredients", "Glutathione, niacinamide, peptide complex"), ("Best For", "Daily brightening, morning and evening")],
     [("Toner with a milky twist", "the two-layer formula turns into a soft milk when shaken, hydrating more than a plain water toner."),
      ("Fast absorbing", "a light, quick-sinking finish that sits well under the rest of your routine."),
      ("Glow from step one", "starts the brightening work of the Age-R glutathione range straight after cleansing."),
      ("Pairs with the range", "layers naturally with the Age-R Glutathione Glow Serum and Capsule Cream.")],
     [("Why does it need shaking?", "It is a dual-layer toner. Shaking mixes the two layers into a milky lotion so you get all of the ingredients in every use."),
      ("Can I use it with a cotton pad?", "Yes. Apply it with your hands or on a cotton pad, then pat it in gently."),
      ("Is it suitable for sensitive skin?", "It is designed for all skin types, but it contains fragrance and plant extracts, so patch test first and stop if irritation occurs.")],
     "done",
     "EAN 8800256114382 = Carrefour UAE product code for Age-R Glutathione Glow Toner 140ml. 140ml = Carrefour + Kiokii + Vitacost title + Tesco listing. Glutathione, niacinamide, peptide complex = Carrefour + Kiokii (Kiokii: six peptides, alpha-arbutin). "
     "Lightweight, fast-absorbing = Carrefour + Kiokii. Dual-layer milky + shake + how to use + all skin types + contains fragrance = Kiokii only (kept, consistent with brand range). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Medicube Collagen Glow Bubble Serum 100ml
item("Skincare", "8800240576783", "Medicube Collagen Glow Bubble Serum 100ml", MC, "Unisex", "25.49", 5,
     "Face Serum", "100", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Serum", "Collagen", "Bubble Serum", "Firming", "Hydrating", "Korean Skincare"],
     ("Medicube Collagen Glow Bubble Serum 100ml – Firming Collagen Serum",
      "Shop Medicube Collagen Glow Bubble Serum 100ml, a collagen serum that bubbles on the skin for firm, plump, glowing skin. Free UK delivery over £40."),
     "A playful collagen serum that turns into fine bubbles as you massage it in, for skin that looks plumper, firmer and glowing.",
     "Medicube Collagen Glow Bubble Serum 100ml is a unisex face serum suitable for all skin types. "
     "Massaged onto the skin, the formula begins to bubble into fine particles, which helps the active ingredients work their way in and makes the routine feel like a treatment. "
     "It is built around several forms of collagen – soluble collagen, atelocollagen, hydrolysed collagen and collagen extract – together with hyaluronic acid for hydration, niacinamide and glutathione for radiance, and adenosine and peptides for a firmer, smoother look. "
     "The result is skin that feels deeply hydrated and looks bouncy and luminous.",
     [keys(("Multiple collagens", "soluble collagen, atelocollagen, hydrolysed collagen and collagen extract help skin look plumper and more elastic."),
           ("Hyaluronic acid", "several forms for deep, lasting hydration."),
           ("Niacinamide and glutathione", "help brighten and even out a dull-looking complexion."),
           ("Adenosine and peptides", "acetyl hexapeptide-1 and palmitoyl tripeptide-5 support a firmer, smoother look.")),
      how("Shake well before use.",
          "After cleansing and toning, dispense a coin-sized amount.",
          "Massage over the face until it starts to bubble, then pat until absorbed.",
          "Follow with moisturiser; use morning and evening.")],
     [("Brand", MC), ("Product Name", "Collagen Glow Bubble Serum"), ("Product Type", "Bubbling collagen face serum"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Collagen complex, hyaluronic acid, niacinamide, glutathione, adenosine, peptides"), ("Best For", "Firming and glow, morning and evening")],
     [("A serum that bubbles", "the formula foams into fine bubbles as you massage, a fun texture that helps it absorb."),
      ("Collagen-rich", "several types of collagen in one formula for a plumper, bouncier look."),
      ("Hydrate and glow", "hyaluronic acid hydrates while niacinamide and glutathione boost radiance."),
      ("Generous 100ml", "a large serum bottle that lasts through daily morning and evening use.")],
     [("Why does the serum bubble?", "The formula is designed to turn into fine bubble particles when massaged onto the skin, which helps the ingredients absorb and gives a refreshing, treatment-like feel."),
      ("Where does it go in my routine?", "Use it after cleansing and toning, then follow with your moisturiser. It can be used morning and evening."),
      ("Does it contain fragrance?", "Yes, the ingredient list includes fragrance, so patch test first if you have very sensitive skin.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 8800240576783 not found online; Dodoskin lists this serum 100ml under 8809883886624 (possibly older packaging) – please check the barcode on the pack. Some AU retailers sell a 110ml size. "
     "100ml = Dodoskin + Well.ca + Nykaa/Kindlife/Pharmazone titles. Bubble effect = Dodoskin + Well.ca. Collagen types, hyaluronic acid, niacinamide, glutathione, adenosine, acetyl hexapeptide-1, palmitoyl tripeptide-5 = Dodoskin + Well.ca INCI. "
     "All skin types = Dodoskin + Well.ca. Shake well = Dodoskin; massage until bubbles, follow with moisturiser, AM/PM = Well.ca. Fragrance = Dodoskin INCI. Jelly brush (Dodoskin only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Medicube Collagen Milk Toning Wrapping Mask 75ml
item("Skincare", "8800289478161", "Medicube Collagen Milk Toning Wrapping Mask 75ml", MC, "Unisex", "26.49", 5,
     "Face Mask", "75", "ml", "face-mask", SC, {"product-form": ["Cream"]},
     [MC, "Unisex", "Skincare", "Face Mask", "Wrapping Mask", "Collagen", "Niacinamide", "Glutathione", "Brightening"],
     ("Medicube Collagen Milk Toning Wrapping Mask 75ml – 20-Minute Glow Mask",
      "Shop Medicube Collagen Milk Toning Wrapping Mask 75ml, a creamy 20-minute mask with collagen, milk protein and niacinamide. Free UK delivery over £40."),
     "A creamy, milky 20-minute wrapping mask with low-molecular collagen and milk protein for an instantly brighter, bouncier complexion.",
     "Medicube Collagen Milk Toning Wrapping Mask 75ml is a unisex face mask and the daytime partner to Medicube's Collagen Night Wrapping Mask, suited to normal, dry and combination skin. "
     "Unlike the overnight version, it works in just 20 minutes: smooth on an even layer, let it set, then peel it off or rinse it away. "
     "Low-molecular 130Da collagen helps skin look firmer and smoother, milk protein softens and hydrates, niacinamide helps refine tone and glutathione adds radiance – the 'toning' in the name refers to that brighter, more even-looking skin tone. "
     "Use it before make-up or a special event for a fresh, glowing finish.",
     [keys(("130Da low-molecular collagen", "helps skin look firmer, smoother and more elastic."),
           ("Milk protein", "softens and hydrates for a cushiony feel."),
           ("Niacinamide", "helps refine the look of skin tone and support the barrier."),
           ("Glutathione", "an antioxidant for added radiance.")),
      how("After cleansing and toning, spread an even layer over the face, avoiding the eyes and lips.",
          "Leave for 20 minutes while it sets.",
          "Peel off gently, or rinse with lukewarm water.",
          "Follow with moisturiser, or apply make-up for an event-ready glow.")],
     [("Brand", MC), ("Product Name", "Collagen Milk Toning Wrapping Mask"), ("Product Type", "20-minute wrapping (peel-off or rinse-off) mask"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry and combination; ideal for dull, tired skin"),
      ("Key Ingredients", "130Da collagen, milk protein, niacinamide, glutathione"), ("Best For", "Pre-event radiance or a weekly glow treatment")],
     [("Glow in 20 minutes", "a quick treatment that leaves skin looking hydrated and luminous before you head out."),
      ("Peel or rinse", "choose to peel it off or simply rinse it away – it leaves no residue."),
      ("Creamy and comfortable", "a rich, milky texture that spreads smoothly without stickiness."),
      ("The daytime twin", "a 20-minute partner to the overnight Collagen Night Wrapping Mask.")],
     [("How is it different from the Collagen Night Wrapping Mask?", "The Night Wrapping Mask is worn overnight, while this milk version is a 20-minute mask for a quick glow, ideal before make-up or an event."),
      ("Do I have to peel it off?", "No. Once the 20 minutes are up you can either peel it off gently or rinse it away with lukewarm water."),
      ("How often can I use it?", "Use it as a weekly radiance treatment or whenever you want a pick-me-up before a special occasion.")],
     "done",
     "EAN 8800289478161 = Carrefour UAE product code for Collagen Milk Toning Wrapping Mask 75ml. 75ml = Justmylook + Style Korean + Vitacost + Chemist Warehouse NZ titles. 130Da collagen, niacinamide, milk protein, glutathione = Justmylook + Style Korean. "
     "20 minutes, peel off or rinse = Justmylook + Style Korean. Skin types normal/dry (JML) + dry/normal/combination (SK). Daytime partner of Night Wrapping Mask = Justmylook. Weekly / pre-event = Justmylook. Cruelty-free (JML only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Medicube Collagen Night Wrapping Mask 75ml
item("Skincare", "8800256107421", "Medicube Collagen Night Wrapping Mask 75ml", MC, "Unisex", "24.49", 5,
     "Face Mask", "75", "ml", "face-mask", SC, {"product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Face Mask", "Overnight Mask", "Peel-Off Mask", "Collagen", "Firming", "Hydrating"],
     ("Medicube Collagen Night Wrapping Mask 75ml – Overnight Peel-Off Mask",
      "Shop Medicube Collagen Night Wrapping Mask 75ml, an overnight peel-off mask with collagen, niacinamide and ceramide. Free UK delivery over £40."),
     "The viral overnight peel-off mask – wrap skin in collagen while you sleep and peel away to a firmer, glowing morning complexion.",
     "Medicube Collagen Night Wrapping Mask 75ml is a unisex overnight peel-off mask for combination, oily and dry skin, made to improve the look of firmness, hydration and glow while you sleep. "
     "Applied as the last step of your evening routine, it dries in about 15 minutes into a flexible film that 'wraps' the skin, sealing in the products underneath through the night. "
     "Collagen extract helps skin look plumper and more elastic, niacinamide brightens, and ceramide NP with hyaluronic acid keeps moisture locked in. "
     "In the morning it peels away from the edges, revealing smoother, bouncier skin; it is dermatologist-tested and made without artificial colour or fragrance.",
     [keys(("Collagen extract", "helps skin look firmer, plumper and more elastic."),
           ("Niacinamide", "helps brighten and smooth the look of skin."),
           ("Ceramide NP", "supports the skin barrier to keep moisture in."),
           ("Hyaluronic acid", "draws in hydration for a dewy morning finish.")),
      how("In the evening, cleanse, then apply toner and cream as usual.",
          "Spread an even layer of mask over the face, avoiding the eyebrows, hairline, eyes and lips.",
          "Let it dry for about 15 minutes, then go to sleep.",
          "In the morning, peel off from the edges or rinse with lukewarm water.")],
     [("Brand", MC), ("Product Name", "Collagen Night Wrapping Mask"), ("Product Type", "Overnight peel-off wrapping mask"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Combination, oily and dry skin"),
      ("Key Ingredients", "Collagen extract, niacinamide, ceramide NP, hyaluronic acid"), ("Best For", "Overnight firming and hydration, 3–4 nights a week")],
     [("Works while you sleep", "seals in your evening routine overnight for a plumper, glowier morning face."),
      ("Satisfying peel", "dries to a film that peels away in the morning – or simply rinse it off."),
      ("Firmness and moisture", "collagen, ceramide and hyaluronic acid target elasticity and hydration together."),
      ("Gentle formula", "dermatologist-tested, with no artificial colour or fragrance.")],
     [("Do I wear it all night?", "Yes. Apply it as your last evening step, let it dry for about 15 minutes, sleep in it and peel it off in the morning."),
      ("How often should I use it?", "Medicube suggests about three to four times a week, and more often during dry winter months."),
      ("Can I put it near my eyebrows or hairline?", "No. Keep it away from the eyebrows, hairline, eyes and lips, as the peel-off film can tug on hair when removed.")],
     "done",
     "EAN 8800256107421 not found on any retailer page (search returned nothing); stockfile also lists 8800256113217 and 8800256118984 (both no Shopify match). 75ml = Rowlands Pharmacy + Medicube US + Lookfantastic + Cult Beauty + Sephora UK titles. "
     "Overnight peel-off, collagen extract, niacinamide, ceramide NP, hyaluronic acid (sodium hyaluronate), adenosine = Rowlands + Medicube US. How to use (last evening step, ~15 min, avoid eyes/lips/eyebrows/hairline, peel or rinse in morning) = Rowlands + Medicube US. "
     "Dermatologically tested = Rowlands + Medicube US. Combination/oily/dry + 3–4x a week + no artificial colour/fragrance = Medicube US only (brand site). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Medicube Deep Vita C Capsule Serum 30ml
item("Skincare", "8800289479977", "Medicube Deep Vita C Capsule Serum 30ml", MC, "Unisex", "24.99", 5,
     "Face Serum", "30", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Serum", "Vitamin C", "Deep Vita C", "Brightening", "Antioxidant", "Korean Skincare"],
     ("Medicube Deep Vita C Capsule Serum 30ml – Vitamin C Brightening Serum",
      "Shop Medicube Deep Vita C Capsule Serum 30ml, an encapsulated vitamin C serum with niacinamide and glutathione for glow. Free UK delivery over £40."),
     "A lightweight vitamin C serum with capsules that melt as you pat them in, waking up tired, dull skin with a fresh glow.",
     "Medicube Deep Vita C Capsule Serum 30ml is a unisex brightening serum for normal, dry, combination and oily skin. "
     "Its vitamin C is held in capsules that dissolve as you pat the serum into the skin, releasing pure ascorbic acid alongside several vitamin C derivatives to brighten dull, uneven-looking skin. "
     "Niacinamide and glutathione add to the radiance, hyaluronic acid hydrates, and vitamin E brings extra antioxidant support. "
     "The texture is light, non-greasy and quick to absorb, leaving a smooth, dewy finish.",
     [keys(("Encapsulated vitamin C", "ascorbic acid in capsules, plus vitamin C derivatives, to brighten and even out the look of skin tone."),
           ("Niacinamide", "helps refine the look of pores and uneven tone."),
           ("Glutathione", "an antioxidant that supports a clearer, more radiant look."),
           ("Hyaluronic acid and vitamin E", "hydrate and add antioxidant care.")),
      how("After cleansing and toning, apply one to two pumps to the face, avoiding the eye area.",
          "Pat and press gently until the capsules have fully dissolved and absorbed.",
          "Follow with moisturiser.",
          "Use morning or evening, and always wear sunscreen during the day.")],
     [("Brand", MC), ("Product Name", "Deep Vita C Capsule Serum"), ("Product Type", "Encapsulated vitamin C face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry, combination and oily skin"),
      ("Key Ingredients", "Vitamin C (ascorbic acid and derivatives), niacinamide, glutathione, hyaluronic acid, vitamin E"), ("Best For", "Dull, tired-looking skin and uneven tone")],
     [("Capsules that melt in", "the vitamin C capsules dissolve as you pat, so the serum feels fresh with every use."),
      ("A brightening team", "vitamin C, niacinamide and glutathione work together on dullness and uneven tone."),
      ("Light and non-sticky", "absorbs quickly and layers easily under moisturiser and SPF."),
      ("Pairs with the cream", "partners the Deep Vita C Capsule Cream for a full vitamin C routine.")],
     [("Can I use it in the morning?", "Yes. It can be used morning or evening – in the morning, finish your routine with a broad-spectrum sunscreen."),
      ("What happens to the capsules?", "They break down as you pat the serum into your skin. Keep pressing gently until they have fully dissolved."),
      ("Can I use it with niacinamide products?", "The serum already contains niacinamide alongside vitamin C, so it is designed to work with it. Introduce other actives gradually.")],
     "done",
     "EAN 8800289479977 not found on retailer pages (search returned nothing). 30ml = Style Korean + Well.ca + Yami/Mirai/W Cosmetics titles. Encapsulated vitamin C (ascorbic acid) = Style Korean + Well.ca; vitamin C derivatives = Well.ca INCI. "
     "Niacinamide, hyaluronic acid, glutathione, vitamin E = Style Korean + Well.ca. Lightweight, non-greasy, fast-absorbing = Style Korean + Well.ca. Pat until capsules dissolve, follow with moisturiser, SPF by day = Style Korean + Well.ca. "
     "Skin types = Style Korean. 99% purity / sea buckthorn water 77% / 5% niacinamide = Style Korean only (left out). Not the Deep Vita C Ampoule 2.0. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Medicube Deep Vita C Capsule Cream 55g
item("Skincare", "8800256119011", "Medicube Deep Vita C Capsule Cream 55g", MC, "Unisex", "25.49", 5,
     "Face Cream", "55", "g", "face-moisturizer", SC, {"product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Moisturiser", "Gel Cream", "Vitamin C", "Deep Vita C", "Niacinamide", "Brightening"],
     ("Medicube Deep Vita C Capsule Cream 55g – Vitamin C Gel Cream",
      "Shop Medicube Deep Vita C Capsule Cream 55g, a vitamin C gel-cream with capsules, niacinamide and ferulic acid for dark spots. Free UK delivery over £40."),
     "A dual-texture vitamin C gel-cream with bright capsules you mix to suit your skin – for a radiant, more even-looking tone.",
     "Medicube Deep Vita C Capsule Cream 55g is a unisex brightening moisturiser for most skin types, made to help the look of uneven tone, pigmentation and dark spots. "
     "The jar holds vitamin-rich capsules in a hydrating gel base; scoop with the spatula and mix them in your palm, adjusting the ratio – more gel for a lighter feel, more capsules for richer hydration. "
     "Its gel is based on sea buckthorn ('vitamin tree') water and carries vitamin C derivatives with niacinamide, ferulic acid, vitamin E and alpha-arbutin. "
     "It absorbs into a lightweight, non-greasy finish as the last step of your routine, morning and evening.",
     [keys(("Vitamin C derivatives", "help brighten the skin and the look of dark spots."),
           ("Sea buckthorn (vitamin tree) water", "a vitamin-rich hydrating base."),
           ("Niacinamide", "helps even out the look of skin tone."),
           ("Ferulic acid and vitamin E", "antioxidants that support the skin's protection.")),
      how("Use morning and evening as the last step after cleansing and serum.",
          "Scoop with the spatula and mix the capsules and gel in your palm.",
          "Use more gel for a lighter feel, or more capsules for extra hydration.",
          "Smooth over the face and neck and massage until absorbed.")],
     [("Brand", MC), ("Product Name", "Deep Vita C Capsule Cream"), ("Product Type", "Dual-texture vitamin C gel-cream"),
      ("Volume", "55g / 1.9 oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types, including sensitive"),
      ("Key Ingredients", "Vitamin C derivatives, sea buckthorn water, niacinamide, ferulic acid, vitamin E"), ("Best For", "Uneven tone, dark spots and dullness")],
     [("Mix your own texture", "adjust the balance of gel and capsules every time to suit how your skin feels."),
      ("Brightening and even tone", "vitamin C and niacinamide target pigmentation and dark spots."),
      ("Light but hydrating", "a gel-cream that sinks in without a greasy layer."),
      ("Complete the routine", "pairs with the Deep Vita C Capsule Serum for a vitamin C boost from serum to cream.")],
     [("How do I use the capsules?", "Scoop the cream with the spatula and mix the capsules into the gel in your palm before applying. More capsules give more hydration, more gel gives a lighter finish."),
      ("Is it suitable for sensitive skin?", "It is dermatologist-tested and described as suitable for most skin types, including sensitive skin. Patch test first if you are unsure."),
      ("Can I use it during the day?", "Yes. It can be used morning and evening; in the morning follow it with sunscreen, as you would with any brightening routine.")],
     "done",
     "EAN 8800256119011 = Space NK UK (Deep Vita C Capsule Cream, UK200066784). Stockfile also lists 8809982769866. Retail name 'Deep Vita C' (LF, Cult Beauty, M&S, Space NK) – supplier 'Deep Vitamin C'. 55g = LF + Cult Beauty + M&S + Well.ca. "
     "Capsules in gel, adjustable ratio = LF + Well.ca. Vitamin C derivatives = LF + M&S + Well.ca; vitamin tree/sea buckthorn water = LF (500,000 ppm) + M&S ('vitamin water 50%') + Well.ca; niacinamide = LF + M&S + Well.ca; ferulic acid = LF + Well.ca; vitamin E = Well.ca; alpha-arbutin = LF + Well.ca INCI. "
     "Morning and evening, face and neck = LF + Well.ca. Dermatologist-tested = Well.ca + LF Q&A; sensitive skin = Well.ca + LF Q&A. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Medicube Age-R Glutathione Glow Serum 30g
item("Skincare", "8800256115174", "Medicube Age-R Glutathione Glow Serum 30g", MC, "Unisex", "22.99", 5,
     "Face Serum", "30", "g", "face-serum", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Serum", "Age-R", "Glutathione", "Niacinamide", "Dark Spots", "Brightening"],
     ("Medicube Age-R Glutathione Glow Serum 30g – 5% Glutathione Serum",
      "Shop Medicube Age-R Glutathione Glow Serum 30g with 50,000ppm glutathione, niacinamide and adenosine to fade spots. Free UK delivery over £40."),
     "A concentrated glutathione serum – 50,000ppm of it – with niacinamide and collagen, made to fade the look of spots and bring back glow.",
     "Medicube Age-R Glutathione Glow Serum 30g is a unisex brightening serum from Medicube's Age-R range, in its renewed 30g formula, for normal, dry, combination and oily skin. "
     "Its hero is glutathione at 50,000ppm (5%), aimed at the look of blemishes, spots and pigmentation and at a more radiant complexion. "
     "Niacinamide supports the barrier and hydration, adenosine targets the look of crow's feet, smile lines and forehead wrinkles, and bifida ferment lysate with Medicube's patented skin-like collagen help skin feel resilient and plump. "
     "Lightweight and fast-absorbing, it leaves a dewy finish and is gentle enough for daily use.",
     [keys(("Glutathione (50,000ppm)", "a high concentration of this antioxidant to help fade spots and boost radiance."),
           ("Niacinamide", "supports the skin barrier and an even-looking tone."),
           ("Adenosine", "helps smooth the look of fine lines and wrinkles."),
           ("Bifida ferment lysate and skin-like collagen", "help skin look resilient, plump and smooth.")),
      how("Use morning and evening after cleansing and toner.",
          "Apply a moderate amount to the face and pat gently until absorbed.",
          "Follow with moisturiser, and sunscreen in the morning.",
          "It can also be used with Medicube Age-R devices.")],
     [("Brand", MC), ("Product Name", "Age-R Glutathione Glow Serum"), ("Product Type", "Glutathione brightening face serum"),
      ("Volume", "30g / 1.05 oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry, combination and oily skin"),
      ("Key Ingredients", "Glutathione 50,000ppm, niacinamide, adenosine, bifida ferment lysate, collagen"), ("Best For", "Spots, pigmentation and dull skin – daily use")],
     [("Serious glutathione", "50,000ppm of glutathione for a targeted approach to spots and pigmentation."),
      ("Brightens and smooths", "radiance from glutathione and niacinamide, with adenosine for the look of fine lines."),
      ("Dewy, not greasy", "a light texture that absorbs quickly under moisturiser and make-up."),
      ("Low-irritation tested", "passed a primary patch test, so it is designed for everyday use.")],
     [("How much glutathione does it contain?", "The renewed 30g formula contains 50,000ppm glutathione, which is 5%."),
      ("Can I use it with an Age-R device?", "Yes. It can be used on its own, or applied before using a Medicube Age-R device."),
      ("Is it suitable for oily skin?", "Yes. It is lightweight and non-greasy and suits normal, dry, combination and oily skin.")],
     "done",
     "EAN 8800256115174 = Superdrug marketplace (Medicube Glutathione Glow Serum 30g, mp-00156145). 30g renewed formula = Superdrug + Style Korean + Mirai + Vitacost title. Glutathione 50,000ppm = Superdrug + Style Korean. "
     "Niacinamide, adenosine, patented skin-like collagen, bifida ferment lysate = Superdrug + Style Korean (+ older 50ml Superdrug page). Spots/pigmentation, crow's feet/smile lines/forehead wrinkles, primary patch test = Superdrug + Style Korean. "
     "Lightweight, fast-absorbing, dewy = Style Korean + Mirai. AM/PM, pat in = Style Korean + Mirai; device use = Style Korean + Mirai. Skin types = Style Korean. 5% niacinamide (Superdrug only) left out. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
