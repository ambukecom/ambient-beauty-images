import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MO["product-form"]["Foam"] = "186960413012"   # runtime addition (used on existing Medicube cleansing foams)

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MC = "Medicube"
SC = GPC["skin-care"]

# ---------------------------------------------------------------- 1 PDRN Pink Peptide Serum Ultra Light 110ml
item("Skincare", "8800289462726", "Medicube PDRN Pink Peptide Serum Ultra Light 110ml", MC, "Unisex", "24.99", 5,
     "Face Serum", "110", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Serum", "PDRN", "Peptides", "Lightweight", "Hydrating", "K-Beauty"],
     ("Medicube PDRN Pink Peptide Serum Ultra Light 110ml – Watery Serum",
      "Shop Medicube PDRN Pink Peptide Serum Ultra Light 110ml, a watery, fast-absorbing PDRN and peptide serum for bouncy skin. Free UK delivery over £40."),
     "A watery, ultra-light take on Medicube's pink serum – PDRN and a pink peptide complex for hydration and bounce without any heaviness.",
     "Medicube PDRN Pink Peptide Serum Ultra Light 110ml is a unisex daily serum in a large 110ml bottle, made for anyone who wants the PDRN and peptide care of the original pink serum in a lighter, fresher texture. "
     "The watery formula sinks in quickly and leaves no sticky or greasy film, which makes it comfortable even for combination and oily skin. "
     "PDRN is paired with a pink peptide complex to help skin feel hydrated, look more elastic and stay calm, so the complexion looks smoother and more radiant with regular use.",
     [keys(("PDRN (polydeoxyribonucleotide)", "the signature ingredient of the range, used to support hydration and a healthy-looking, resilient complexion."),
           ("Pink Peptide Complex", "a blend of peptides that helps skin look firmer and more elastic.")),
      how("Use morning and evening after cleansing and toning.",
          "Dispense 2–3 drops onto your fingertips.",
          "Pat gently over the face (and neck if you like) until fully absorbed.",
          "Follow with your moisturiser, and sunscreen in the morning.")],
     [("Brand", MC), ("Product Name", "PDRN Pink Peptide Serum Ultra Light"), ("Product Type", "Lightweight face serum"),
      ("Volume", "110ml / 3.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including oily and combination"),
      ("Key Ingredients", "PDRN, pink peptide complex"), ("Best For", "Daily hydration and bounce, morning and night")],
     [("Weightless feel", "a watery texture that absorbs fast, so it layers easily under moisturiser and make-up."),
      ("Big 110ml bottle", "a generous size for twice-daily use – far more than a standard 30ml serum."),
      ("Hydration with bounce", "PDRN and peptides work together for skin that feels plumper and looks more supple."),
      ("Comfortable for oilier skin", "light enough for combination and oily skin types that dislike rich serums.")],
     [("How is the Ultra Light version different from the original PDRN Pink Peptide Serum?", "It uses the same PDRN and pink peptide idea but in a much lighter, watery texture, and it comes in a larger 110ml bottle."),
      ("Is it suitable for oily skin?", "Yes. The ultra-light, non-greasy texture is designed to suit all skin types, including combination and oily skin."),
      ("Can I use it with retinol or vitamin C?", "It is a gentle hydrating serum, so it layers easily in most routines. Apply it after toner and before heavier treatments or moisturiser, and patch test when combining new actives.")],
     "done",
     "EAN 8800289462726 = DODOSKIN (SKU 8800289462726, PDRN Pink Peptide Serum Ultra Light 110ml). Supplier name 'Peptie' = typo for Peptide. 110ml = DODOSKIN + Mirai + StyleKorean + Stylevana. "
     "Ultra-light/watery fast-absorbing, non-greasy = DODOSKIN + Mirai + StyleKorean. PDRN + Pink Peptide Complex = Mirai + StyleKorean (+ DODOSKIN INCI peptides). Hydration/elasticity/soothing = Mirai + DODOSKIN. "
     "All skin types incl. oily/combination = DODOSKIN + StyleKorean. How to use (after toner, 2-3 drops, pat, AM+PM) = DODOSKIN + StyleKorean. Contains fragrance (DODOSKIN INCI). "
     "Niacinamide (DODOSKIN only) and clinical % claims (Mirai only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Red Acne Succinic Acid Peel 40g
item("Skincare", "8809517419709", "Medicube Red Acne Succinic Acid Peel 40g", MC, "Unisex", "26.49", 5,
     "Face Scrub", "40", "g", "face-cleanser", SC, {"product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Exfoliator", "Peel", "Succinic Acid", "AHA", "BHA", "Acne-Prone Skin", "K-Beauty"],
     ("Medicube Red Acne Succinic Acid Peel 40g – Wash-Off Exfoliator",
      "Shop Medicube Red Acne Succinic Acid Peel 40g, a 21% acid wash-off peel with succinic and salicylic acid for breakouts. Free UK delivery over £40."),
     "A quick wash-off peel for breakout-prone skin – succinic, salicylic and lactic acids in a 21% acid formula, finished with soothing centella.",
     "Medicube Red Acne Succinic Acid Peel 40g is a unisex wash-off peeling serum from the Red Acne line, made to clear congested pores and help prevent new breakouts. "
     "It is applied to dry skin after cleansing and left on for just a minute or two, so the acids can loosen dead skin, excess sebum, blackheads and whiteheads before you rinse it away. "
     "The 21% acid blend combines succinic acid with AHAs and BHA, while centella asiatica helps calm the skin after exfoliation.",
     [keys(("Succinic acid", "targets build-up and helps exfoliate clogged pores."),
           ("AHA and BHA blend (lactic, glycolic and salicylic acid)", "part of the 21% acid formula that lifts dead skin and excess oil from pores."),
           ("Centella asiatica", "a soothing botanical that helps keep skin comfortable after exfoliating.")),
      how("Cleanse your face and pat it completely dry.",
          "Apply an even layer to the face or to congested areas.",
          "Leave on for 1–2 minutes, then rinse thoroughly with lukewarm water.",
          "Patch test before first use, follow the directions on the pack and wear sunscreen during the day.")],
     [("Brand", MC), ("Product Name", "Red Acne Succinic Acid Peel"), ("Product Type", "Wash-off peeling serum / exfoliator"),
      ("Size", "40g"), ("Gender", "Unisex"), ("Skin Type", "Breakout-prone, oily and congested skin"),
      ("Key Ingredients", "Succinic acid, lactic acid, glycolic acid, salicylic acid, centella asiatica"), ("Best For", "Clearing blackheads, whiteheads and excess sebum")],
     [("Fast results routine", "a 1–2 minute rinse-off treatment that fits easily into a busy evening."),
      ("Targets congestion", "acids work on blackheads, whiteheads and oil build-up in the pores."),
      ("Calming finish", "centella helps soothe skin so exfoliating feels less harsh."),
      ("Compact 40g tube", "a travel-friendly size for a concentrated treatment you only need a thin layer of.")],
     [("Is this a leave-on peel?", "No. It is a wash-off treatment: apply it to dry skin after cleansing, leave it for 1–2 minutes and rinse with lukewarm water."),
      ("Can I use it on sensitive skin?", "It is a strong 21% acid formula, so always patch test first and stop using it if you feel discomfort. Avoid using it straight after other exfoliants."),
      ("Should I wear sunscreen after using it?", "Yes. As with any acid exfoliant, protect your skin with a broad-spectrum sunscreen during the day.")],
     "done",
     "EAN 8809517419709 = DODOSKIN (SKU 8809517419709, Red Acne Succinic Acid Peel 40g). 40g = DODOSKIN + Cosmetify + Sukoshi + StyleKorean (DODOSKIN spec also says 40ml). "
     "Wash-off peel/peeling serum = Cosmetify + Sukoshi + DODOSKIN + Ounass title. 21% acids = DODOSKIN + Cosmetify. Succinic + salicylic + lactic = Cosmetify + Sukoshi INCI; glycolic = DODOSKIN + Sukoshi INCI. "
     "Centella = DODOSKIN + Sukoshi. Blackheads/sebum/breakouts = DODOSKIN + Sukoshi + Cosmetify. Apply to dry skin, 1-2 min, rinse lukewarm = DODOSKIN + Sukoshi (Cosmetify says 1 min). "
     "Patch test = Sukoshi. Frequency not stated by any source – left out (SPF advice is general acid-exfoliant guidance). Contains alcohol + fragrance (INCI). Category: Facial Cleansers like the existing Medicube Peel Shot draft. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Red Cream 2.0 Plus 100ml
item("Skincare", "8809883882251", "Medicube Red Cream 2.0 Plus 100ml", MC, "Unisex", "28.99", 5,
     "Face Cream", "100", "ml", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Cream"]},
     [MC, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Red Line", "Ovalicin", "Sensitive Skin", "K-Beauty"],
     ("Medicube Red Cream 2.0 Plus 100ml – Soothing Moisturiser",
      "Shop Medicube Red Cream 2.0 Plus 100ml, a light, soothing moisturiser with ovalicin for sensitive, breakout-prone skin. Free UK delivery over £40."),
     "A light, soothing moisturiser for reactive and breakout-prone skin – patented ovalicin and a blend of botanical extracts to calm, hydrate and balance oil.",
     "Medicube Red Cream 2.0 Plus 100ml is a unisex face cream from the Red line, developed for sensitive, irritated and acne-prone skin that still needs proper moisture. "
     "Its lightweight, quick-absorbing texture hydrates without a greasy finish, while patented ovalicin helps keep excess oil in check. "
     "A blend of botanical extracts and oils helps soothe the look of redness and leaves skin feeling calm and comfortable. The formula has been clinically tested to be hypoallergenic, and the 100ml jar lasts well with daily use.",
     [keys(("Ovalicin", "Medicube's patented ingredient used to help control excess sebum."),
           ("Botanical extracts and oils", "a blend of around 20 plant extracts and oils that hydrate and soothe."),
           ("Niacinamide, adenosine and centella asiatica", "supporting ingredients found in the Red Cream 2.0 formula for a smoother, calmer-looking complexion.")),
      how("After cleansing, toning and your serum, take a moderate amount.",
          "Smooth over the face (and neck), focusing on areas of concern.",
          "Pat gently to help it absorb.",
          "Use morning and evening; add sunscreen during the day.")],
     [("Brand", MC), ("Product Name", "Red Cream 2.0 Plus"), ("Product Type", "Soothing moisturiser"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Sensitive, oily, combination and acne-prone skin"),
      ("Key Ingredients", "Ovalicin, botanical extracts and oils"), ("Best For", "Everyday soothing hydration, morning and night")],
     [("Moisture without grease", "a lightweight cream that absorbs quickly, ideal for oilier skin types."),
      ("Calms reactive skin", "botanical extracts help soothe the look of redness and irritation."),
      ("Oil-balancing", "patented ovalicin helps keep shine under control through the day."),
      ("Large 100ml jar", "twice the size of the standard 50ml Red Cream 2.0, for longer-lasting daily use.")],
     [("What is the difference between Red Cream 2.0 and Red Cream 2.0 Plus?", "The Plus version is the large 100ml jar of the soothing Red Cream formula, built around patented ovalicin and botanical extracts."),
      ("Is it suitable for acne-prone skin?", "Yes. It is designed for sensitive and acne-prone skin, giving lightweight hydration while helping to balance excess oil."),
      ("Can I wear it under make-up?", "Yes. Its quick-absorbing, non-greasy texture makes a comfortable base before sunscreen and make-up.")],
     "done",
     "EAN 8809883882251 not found on any retailer page (no contradiction found) – please check pack. 'Red Cream 2.0 Plus 100ml' = W Cosmetics; Mirai 'Red Cream Plus 2.0 100ml'. 100ml = W Cosmetics + Mirai. "
     "Ovalicin (patented) = W Cosmetics + Mirai (+ WhatsInMyJar quoting brand copy). Sensitive skin = W Cosmetics + Mirai; acne-prone/oily = Mirai. Hypoallergenic tested = W Cosmetics; '20 kinds of botanical extracts and oils' = W Cosmetics + WhatsInMyJar. "
     "Niacinamide/adenosine/centella = W Cosmetics + WhatsInMyJar (2.0 INCI). Lightweight non-greasy = Mirai. How to use = W Cosmetics + Mirai. 'Plus vs 2.0' FAQ answer kept general (size difference confirmed: 2.0 sold as 50ml at W Cosmetics/WhatsInMyJar). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Red Erasing Cream 2.0 100ml
item("Skincare", "8809921779109", "Medicube Red Erasing Cream 2.0 100ml", MC, "Unisex", "26.49", 5,
     "Face Cream", "100", "ml", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Cream"]},
     [MC, "Unisex", "Skincare", "Face Cream", "Barrier Cream", "Niacinamide", "Dark Spots", "Redness", "K-Beauty"],
     ("Medicube Red Erasing Cream 2.0 100ml – Redness & Dark Spot Cream",
      "Shop Medicube Red Erasing Cream 2.0 100ml, a niacinamide barrier cream to help fade redness, dark spots and post-blemish marks. Free UK delivery over £40."),
     "A barrier cream that targets the marks breakouts leave behind – niacinamide, centella and purslane to fade redness and even out skin tone.",
     "Medicube Red Erasing Cream 2.0 100ml is a unisex face cream made for sensitive skin with redness, uneven tone and post-blemish marks. "
     "It works as a moisture-barrier cream: it cushions and protects the skin while niacinamide helps fade the look of dark spots and pigmentation over time. "
     "Centella asiatica, purslane and tomato extracts support a calmer, brighter complexion, and squalane and jojoba seed oil keep skin soft. The upgraded 2.0 formula is designed to visibly erase redness and leave skin looking clearer and more even.",
     [keys(("Niacinamide", "helps fade the look of dark spots, pigmentation and post-blemish marks."),
           ("Centella asiatica", "a soothing extract that calms the look of redness."),
           ("Purslane and tomato extracts", "botanical extracts that support a brighter, calmer-looking complexion."),
           ("Squalane and jojoba seed oil", "lightweight emollients that help protect the moisture barrier.")),
      how("After cleansing (and serum), take a moderate amount.",
          "Spread evenly over the face and gently pat to help it absorb.",
          "Massage any remaining product into the neck.",
          "Use morning and evening; finish with sunscreen in the morning.")],
     [("Brand", MC), ("Product Name", "Red Erasing Cream 2.0"), ("Product Type", "Tone-correcting barrier cream"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Sensitive skin; also oily and acne-prone skin"),
      ("Key Ingredients", "Niacinamide, centella asiatica, purslane, tomato extract, squalane, jojoba oil"), ("Best For", "Fading redness, dark spots and post-blemish marks")],
     [("Targets post-breakout marks", "made to fade the red and dark marks that linger after blemishes."),
      ("Barrier support", "a protective cream that keeps sensitive skin moisturised while it works."),
      ("Brighter, more even tone", "niacinamide and botanical extracts help skin look clearer and more radiant."),
      ("Generous 100ml", "a large tube for the consistent, twice-daily use that tone correction needs.")],
     [("How long before I see results on dark marks?", "Fading pigmentation takes consistent use. Apply it morning and evening and protect your skin with sunscreen to help marks fade."),
      ("Is it suitable for sensitive skin?", "Yes. It is designed especially for sensitive skin prone to redness, and is also suitable for oily and acne-prone skin."),
      ("Can I use it as my moisturiser?", "Yes. It works as a moisture-barrier cream, so you can use it as the cream step of your routine after serum and before sunscreen.")],
     "done",
     "EAN 8809921779109 not found on any retailer page – please check pack. 100ml 2.0 = Adore Beauty + Mirai + StyleKorean + Moida + Feel22 + Myer title. Barrier cream for redness + pigmentation/post-blemish marks = Adore Beauty + Feel22 + Mirai. "
     "Sensitive skin = Moida + StyleKorean + Feel22; oily/acne-prone = Adore + Feel22. Niacinamide = StyleKorean + Moida INCI + Feel22; centella = StyleKorean + Moida; purslane + tomato + jojoba = Moida + Feel22; squalane = StyleKorean + Feel22. "
     "Salicylic acid in INCI (StyleKorean + Moida) – not featured. 70,000ppm niacinamide (Feel22 only) left out. How to use (pat, rest onto neck) = Moida + Feel22 + StyleKorean; AM+PM before sunscreen = Adore. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Red Foam Cleanser 230ml
item("Skincare", "8809517411352", "Medicube Red Foam Cleanser 230ml", MC, "Unisex", "24.99", 5,
     "Cleansing Mousse", "230", "ml", "face-cleanser", SC, {"product-form": ["Foam"]},
     [MC, "Unisex", "Skincare", "Cleanser", "Foam Cleanser", "Salicylic Acid", "Acne-Prone Skin", "Red Line", "K-Beauty"],
     ("Medicube Red Foam Cleanser 230ml – Salicylic Acid Face Wash",
      "Shop Medicube Red Foam Cleanser 230ml, a 0.45% salicylic acid foaming face wash that deep-cleans oily, breakout-prone skin. Free UK delivery over £40."),
     "A creamy, pore-clearing foam for oily and breakout-prone skin – 0.45% salicylic acid that cleans deep without leaving skin tight.",
     "Medicube Red Foam Cleanser 230ml is the supersized bottle of the Red line's unisex foaming face wash, made for oily, combination and breakout-prone skin. "
     "Worked into a cushiony, creamy lather, it lifts away excess oil, make-up and daily impurities while 0.45% salicylic acid helps keep pores clear. "
     "It is gentle enough to use morning and evening, leaving skin fresh and clean rather than stripped or over-dried.",
     [keys(("Salicylic acid (0.45%)", "a BHA that helps unclog pores and target blemishes."),
           ("Mild cleansing base", "creates a rich, cushiony foam that cleanses without stripping the skin.")),
      how("Dampen your face with lukewarm water.",
          "Work a small amount into a lather between your palms.",
          "Massage gently over the face, concentrating on oily or breakout-prone areas.",
          "Rinse thoroughly and pat dry. Use morning and evening.")],
     [("Brand", MC), ("Product Name", "Red Foam Cleanser"), ("Product Type", "Foaming face cleanser"),
      ("Volume", "230ml / 7.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and breakout-prone skin"),
      ("Key Ingredients", "0.45% salicylic acid"), ("Best For", "Twice-daily deep cleansing of congested pores")],
     [("Supersized bottle", "230ml is almost double the standard 120ml tube – ideal if it is already your daily wash."),
      ("Pore-clearing BHA", "salicylic acid in every wash helps keep blackheads and breakouts in check."),
      ("Clean, not tight", "a creamy lather that removes oil and grime while leaving skin comfortable."),
      ("Easy twice-daily step", "gentle enough to use both morning and evening.")],
     [("Is the 230ml the same formula as the 120ml Red Foam Cleanser?", "It is the larger bottle of Medicube's Red Foam Cleanser with 0.45% salicylic acid, so you get the same pore-clearing foam in a bigger size."),
      ("Can I use it if my skin is sensitive?", "It is designed to cleanse without over-drying and is suitable for breakout-prone and sensitive skin, but patch test first if your skin is very reactive."),
      ("Does it remove make-up?", "It lifts away light make-up and daily impurities; for heavy or waterproof make-up, use a cleansing oil or balm first.")],
     "done",
     "EAN 8809517411352 not found on any retailer page; existing 120ml draft uses 8809517411345 (another size, not duplicate). 230ml = Justmylook + Mirai + Watsons SG + StyleKorean. "
     "0.45% salicylic acid = Justmylook + Mirai. Cushiony/creamy foam = Justmylook + Mirai. Oily/combination/breakout-prone + sensitive = Justmylook + Mirai. How to use AM+PM = Justmylook + Mirai. "
     "'Without stripping/over-drying' = Justmylook + Mirai. Niacinamide/green tea/allantoin (Mirai only), sophora/vitamin E and free-from claims (Justmylook only) left out. Heavy make-up FAQ = general advice. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Red Toner 2.0 Plus 200ml
item("Skincare", "8809883882275", "Medicube Red Toner 2.0 Plus 200ml", MC, "Unisex", "25.49", 5,
     "Face Toner", "200", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Toner", "Red Line", "Niacinamide", "Oil Control", "Acne-Prone Skin", "K-Beauty"],
     ("Medicube Red Toner 2.0 Plus 200ml – Toner for Oily, Blemish Skin",
      "Shop Medicube Red Toner 2.0 Plus 200ml, a light niacinamide toner that balances oil and calms redness on blemish-prone skin. Free UK delivery over £40."),
     "A light, balancing toner for oily and blemish-prone skin – niacinamide and hydrators to control shine, refine pores and calm visible redness.",
     "Medicube Red Toner 2.0 Plus 200ml is a unisex toner from the Red line, reformulated for acne-prone, congested and oily or combination skin. "
     "Its lightweight liquid helps regulate the skin's oil and moisture balance, so shine is kept down while skin still feels hydrated rather than tight. "
     "Niacinamide, beta-glucan and glycerin support a smoother, clearer-looking complexion, helping refine the look of pores and minimise visible redness. It has been clinically tested to be hypoallergenic.",
     [keys(("Niacinamide", "helps refine the look of pores and even out skin tone."),
           ("Beta-glucan, glycerin and betaine", "hydrating ingredients that keep skin comfortable while oil is balanced.")),
      how("After cleansing, apply to a cotton pad or into your palms.",
          "Sweep or pat gently over the whole face until absorbed.",
          "Follow with serum and moisturiser.",
          "Use daily, and apply sunscreen in the morning.")],
     [("Brand", MC), ("Product Name", "Red Toner 2.0 Plus"), ("Product Type", "Balancing face toner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination, congested and acne-prone skin"),
      ("Key Ingredients", "Niacinamide, beta-glucan, glycerin, betaine"), ("Best For", "Daily oil control and calming after cleansing")],
     [("Shine under control", "helps balance excess oil without a heavy or sticky finish."),
      ("Calmer-looking skin", "designed to minimise the look of redness on blemish-prone skin."),
      ("Refined pores", "niacinamide helps pores look smaller and skin smoother."),
      ("Large 200ml bottle", "double the 100ml Red Toner 2.0, for generous cotton-pad use.")],
     [("Should I use it with a cotton pad or my hands?", "Either works. A cotton pad gives a light sweep for oily areas, while patting it in with your palms is gentler for sensitive spots."),
      ("Is it suitable for combination skin?", "Yes. It balances oil and moisture, so it suits oily and combination skin as well as acne-prone skin."),
      ("What should I use after it?", "Follow with a serum and moisturiser – the Medicube Red Cream pairs naturally with it – and finish with sunscreen in the morning.")],
     "done",
     "EAN 8809883882275 = DODOSKIN (SKU 8809883882275, Red Toner Plus 200ml). 'Red Toner 2.0 Plus 200ml' = Empress Korea + WhatsInMyJar + Cosmetify ('Red Toner 2.0 Plus'); Mirai 'Red Toner Plus 2.0'. 200ml = all. "
     "Lightweight toner for oily/acne-prone/blemish-prone = Mirai + Cosmetify + DODOSKIN. Oil balance/sebum control = Cosmetify + DODOSKIN; redness + pores = Cosmetify. Niacinamide = Mirai + DODOSKIN INCI; beta-glucan/glycerin/betaine = DODOSKIN (hydrators also in Red Cream copy at Mirai). "
     "Hypoallergenic tested = DODOSKIN. How to use (cotton pad or palms, pat) = Mirai + Cosmetify + DODOSKIN. PHA (Mirai) vs salicylic acid (DODOSKIN) conflict – no exfoliant named. Existing draft Red Toner 2.0 100ml (8809960356569) = another size. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Triple Collagen Serum 4.0 55ml
item("Skincare", "8800256114351", "Medicube Triple Collagen Serum 4.0 55ml", MC, "Unisex", "23.99", 5,
     "Face Serum", "55", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Serum", "Collagen", "Hydrating", "Firming", "Glass Skin", "K-Beauty"],
     ("Medicube Triple Collagen Serum 4.0 55ml – Firming Glow Serum",
      "Shop Medicube Triple Collagen Serum 4.0 55ml, a light serum with three types of collagen for hydrated, firmer-looking skin. Free UK delivery over £40."),
     "A silky glow serum for dull, tired skin – a triple collagen complex with niacinamide and hyaluronic acid for plump, glass-like radiance.",
     "Medicube Triple Collagen Serum 4.0 55ml is a unisex face serum from the Glass Glow collagen line, made for skin that looks dull and has lost some of its bounce. "
     "Its triple collagen complex – hydrolysed collagen, atelocollagen and soluble collagen – is joined by niacinamide, adenosine and several forms of hyaluronic acid to hydrate deeply and help skin look firmer and more elastic. "
     "The texture is lightweight, silky and fast-absorbing, leaving a smooth, dewy finish that layers well under moisturiser.",
     [keys(("Triple collagen complex", "hydrolysed collagen, atelocollagen and soluble collagen to hydrate and support elasticity."),
           ("Niacinamide", "helps brighten a dull-looking complexion."),
           ("Adenosine", "a skin-conditioning ingredient used to help smooth the look of fine lines."),
           ("Hyaluronic acid", "several forms that draw in and hold moisture.")),
      how("After cleansing and toning, apply an appropriate amount.",
          "Spread across the entire face.",
          "Tap gently to help it absorb, then follow with moisturiser.")],
     [("Brand", MC), ("Product Name", "Triple Collagen Serum 4.0"), ("Product Type", "Hydrating, firming face serum"),
      ("Volume", "55ml / 1.9 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, especially dull, dry or mature skin"),
      ("Key Ingredients", "Hydrolysed collagen, atelocollagen, soluble collagen, niacinamide, adenosine, hyaluronic acid"), ("Best For", "Daily hydration, bounce and glow")],
     [("Three collagens in one", "a complex of three collagen types for deep hydration and firmer-looking skin."),
      ("Glass-skin glow", "a smooth, dewy finish that brings radiance back to dull skin."),
      ("Light and silky", "fast-absorbing and non-sticky, so it layers easily morning and night."),
      ("Generous 55ml", "more than a typical 30ml serum for regular daily use.")],
     [("Who is Triple Collagen Serum 4.0 best for?", "It suits all skin types and is especially good for dull, dry or mature skin that wants more hydration and bounce. Very oily or acne-prone skin may prefer a lighter routine."),
      ("Can it be mixed with foundation?", "Yes. Medicube suggests mixing a little with your make-up for a glowy finish."),
      ("Does it work with the Triple Collagen Toner?", "Yes. Use the Triple Collagen Toner first, then this serum, to layer the collagen line's hydration.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 8800256114351 not found online; Superdrug lists Triple Collagen Serum 4.0 55ml with EAN 8800289470462 (possibly older/newer pack code) – please check barcode on pack. "
     "55ml 4.0 = Superdrug + Lookfantastic + Cult Beauty + Beauty Bay + Ocado. Triple collagen complex (hydrolysed, atelo, soluble) = Beauty Bay + Ocado (+ Superdrug INCI). Niacinamide, adenosine, hyaluronic acid = Beauty Bay + Ocado + Superdrug INCI. "
     "Lightweight/fast-absorbing = Beauty Bay + Ocado. Dull skin = Superdrug + Ocado; all skin types esp. mature, may not suit oily/acne-prone = Ocado. Elasticity/hydration/glow = all. How to use = Superdrug + Beauty Bay + Ocado; mixing with make-up = Ocado. "
     "20,000ppm collagen (Beauty Bay only) left out. Contains alcohol denat. + fragrance (Beauty Bay INCI). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Triple Collagen Toner 4.0 140ml
item("Skincare", "8800256114320", "Medicube Triple Collagen Toner 4.0 140ml", MC, "Unisex", "23.49", 5,
     "Face Toner", "140", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Toner", "Collagen", "Hydrating", "Dry Skin", "Glass Skin", "K-Beauty"],
     ("Medicube Triple Collagen Toner 4.0 140ml – Hydrating Toner",
      "Shop Medicube Triple Collagen Toner 4.0 140ml, a hydrating toner with three collagens and hyaluronic acid for supple skin. Free UK delivery over £40."),
     "A collagen-rich hydrating toner that preps skin for a plump, glass-skin glow – three types of collagen with hyaluronic acid and niacinamide.",
     "Medicube Triple Collagen Toner 4.0 140ml is a unisex hydrating toner and the first step of Medicube's collagen line, suited to all skin types and especially dry and dehydrated skin. "
     "Hydrolysed collagen, atelocollagen and soluble collagen are combined with sodium hyaluronate, hyaluronic acid, niacinamide and adenosine to give long-lasting moisture and help skin feel more supple and elastic. "
     "The light, fast-absorbing liquid reinforces the moisture barrier and leaves a smooth, dewy surface ready for serum and cream.",
     [keys(("Triple collagen complex", "hydrolysed collagen, atelocollagen and soluble collagen for deep, lasting hydration."),
           ("Hyaluronic acid and sodium hyaluronate", "humectants that help skin hold on to moisture."),
           ("Niacinamide and adenosine", "conditioning ingredients for a smoother, more radiant look.")),
      how("After cleansing, apply an appropriate amount to the palms.",
          "Press across the entire face and tap gently to help it absorb.",
          "Follow with Triple Collagen Serum 4.0 and your moisturiser.",
          "Tip: mix a drop with your foundation to help prevent a cakey finish.")],
     [("Brand", MC), ("Product Name", "Triple Collagen Toner 4.0"), ("Product Type", "Hydrating face toner"),
      ("Volume", "140ml / 4.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, especially dry and dehydrated skin"),
      ("Key Ingredients", "Hydrolysed collagen, atelocollagen, soluble collagen, hyaluronic acid, niacinamide"), ("Best For", "Morning and evening hydration prep")],
     [("Hydration from step one", "a toner that adds real moisture rather than just refreshing."),
      ("Supple, bouncy feel", "collagen and hyaluronic acid help skin look plumper and more elastic."),
      ("Make-up friendly", "leaves a smooth, dewy base and can be mixed with foundation."),
      ("Pairs with the serum", "designed to layer with Triple Collagen Serum 4.0 for the full routine.")],
     [("Is it suitable for oily skin?", "It suits all skin types but is especially helpful for dry and dehydrated skin. If your skin is very oily or acne-prone, a lighter, balancing toner may suit you better."),
      ("How much should I use?", "Use enough to cover the whole face – a small pool in your palms – and pat it in. You can layer a second application on dry areas."),
      ("Is it an exfoliating toner?", "No. It is a hydrating toner with collagen and hyaluronic acid, so it is gentle enough to use every morning and evening.")],
     "done",
     "No retailer shows EAN 8800256114320 or the second stockfile code 8800256118960 (probably pack versions). Supplier name lacks '4.0'; all current 140ml retailers sell 'Triple Collagen Toner 4.0 140ml' (Lookfantastic, Cult Beauty, M&S, Beauty Bay, Ocado) and serum barcode 8800256114351 in same range is 4.0 – title uses 4.0. "
     "Triple collagen (hydrolysed, atelo, soluble) = Beauty Bay + Ocado. Hyaluronic acid/sodium hyaluronate, niacinamide, adenosine = Ocado + Beauty Bay INCI. All skin types esp. dry = M&S + Ocado; may not suit oily/acne-prone = Ocado. "
     "Hydration/elasticity/moisture barrier = Ocado + M&S + Beauty Bay. How to use = Beauty Bay + Ocado; foundation tip = Ocado. 10,000ppm collagen + elastin (Beauty Bay only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Zero Pore Clearing Capsule Cleansing Foam 120g
item("Skincare", "8800289461842", "Medicube Zero Pore Clearing Capsule Cleansing Foam 120g", MC, "Unisex", "23.99", 3,
     "Cleansing Mousse", "120", "g", "face-cleanser", SC, {"product-form": ["Foam"]},
     [MC, "Unisex", "Skincare", "Cleanser", "Cleansing Foam", "Zero Pore", "BHA", "Blackheads", "K-Beauty"],
     ("Medicube Zero Pore Clearing Capsule Cleansing Foam 120g – Pore Care",
      "Shop Medicube Zero Pore Clearing Capsule Cleansing Foam 120g, a blue capsule face wash with BHA for blackheads and pores. Free UK delivery over £40."),
     "A pore-purifying foam with melting blue capsules – natural BHA and cica exosome to soften sebum and lift away blackheads.",
     "Medicube Zero Pore Clearing Capsule Cleansing Foam 120g is a unisex face wash from the Zero Pore line, made for oily, combination and blemish-prone skin with visible pores and blackheads. "
     "Tiny blue capsules infused with cica exosome and natural BHA dissolve as you massage, helping to soften excess sebum and clear congested pores. "
     "A triple acid complex of AHA, BHA and PHA gently exfoliates dead skin cells for smoother-looking texture, while centella asiatica helps keep skin calm, and the creamy lather rinses away leaving skin refreshed.",
     [keys(("Blue exosome capsules with natural BHA", "melt during cleansing to soften sebum and lift away blackheads."),
           ("AHA, BHA and PHA complex", "gently exfoliates dead skin cells and refines the look of pores."),
           ("Centella asiatica", "helps soothe and calm the skin.")),
      how("Take an appropriate amount onto wet hands and lather well.",
          "Gently massage over the face so the capsules melt in.",
          "Rinse thoroughly with lukewarm water.",
          "Gentle enough for morning and evening use.")],
     [("Brand", MC), ("Product Name", "Zero Pore Clearing Capsule Cleansing Foam"), ("Product Type", "Exfoliating foam cleanser with capsules"),
      ("Size", "120g"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and blemish-prone skin"),
      ("Key Ingredients", "Natural BHA, cica exosome capsules, AHA/BHA/PHA, centella asiatica"), ("Best For", "Daily pore and blackhead care")],
     [("Capsules that work as you wash", "the blue capsules dissolve on the skin for a targeted pore-clearing cleanse."),
      ("Smoother texture", "three types of acid gently exfoliate for a refined, even surface."),
      ("Less shine", "helps remove excess oil and pore-clogging impurities."),
      ("Fresh, comfortable finish", "centella helps skin feel calm rather than stripped.")],
     [("Do the capsules scratch the skin?", "No. They are designed to melt as you massage the foam over your face, so the cleanse stays gentle."),
      ("Can I use it every day?", "Yes. It is gentle enough for daily morning and evening use on oily, combination and blemish-prone skin."),
      ("Does it work on blackheads on the nose?", "Yes. It is formulated to soften excess sebum and help lift away blackheads – spend a little longer massaging it over the nose and T-zone.")],
     "done",
     "EAN 8800289461842 = Space NK UK (Zero Pore SA Clearing Capsule Cleansing Foam, shown beside SKU UK200066802). 120g = Very + PromoFarma + Oz Hair & Beauty + StyleKorean + Superdrug (Zero Clearing Capsule Cleansing Foam 120g). "
     "Blue capsules, cica exosome + natural BHA, softens sebum/blackheads = Space NK + Very. AHA/BHA/PHA = Very + PromoFarma (Space NK INCI salicylic, mandelic, gluconolactone). Centella = Very + Space NK INCI. "
     "Oily/combination/blemish-prone = Very + PromoFarma. Daily AM/PM = Very + PromoFarma. How to use = Space NK. Title uses retailer name 'Clearing' (supplier name 'Zero Pore Capsule Cleansing Foam'). Cruelty-free/dermatologically tested (Very only) left out. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c28")
