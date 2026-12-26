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
SK, RX, JP, LQ = "Sunkissed", "Revox", "Joop!", "Lalique"

# ---------------------------------------------------------------- 1 Sunkissed Purifying Cleansing Foamer 150ml
item("Skincare", "5055193544331", "Sunkissed Purifying Cleansing Foamer 150ml", SK, "Unisex", "13.99", 5,
     "Cleansing Foam", "150", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Foam"]},
     [SK, "Unisex", "Skincare", "Face Cleanser", "Cleansing Foam", "Witch Hazel", "Vegan", "Daily Cleanse"],
     ("Sunkissed Purifying Cleansing Foamer 150ml – Vegan Foaming Face Wash",
      "Shop Sunkissed Purifying Cleansing Foamer 150ml, a vegan foaming face wash with witch hazel that lifts away daily impurities and excess oil."),
     "A soft, airy foaming cleanser with witch hazel water that lifts away the day's impurities and excess oil.",
     "Sunkissed Purifying Cleansing Foamer 150ml is a unisex face wash from the British beauty brand, made for an easy, refreshing daily cleanse. "
     "A couple of pumps turn into a soft foam that you massage over damp skin, where it works through dirt, daily grime and excess oil before rinsing away cleanly. "
     "Skin is left feeling fresh, clean and comfortable rather than tight, thanks to a gentle blend of mild cleansers with glycerin and witch hazel water. "
     "The formula is over 95% naturally derived and suitable for vegans, so it slips easily into a morning or evening routine.",
     [keys(("Witch hazel (Hamamelis virginiana) water", "a classic botanical toning water in the cleansing base."),
           ("Glycerin", "a humectant that helps skin feel comfortable after rinsing."),
           ("Mild cleansing agents", "cocamidopropyl betaine and potassium cocoyl glycinate create the soft foam."),
           ("Lactic acid", "also part of the formula.")),
      how("If you wear make-up, remove it first.",
          "Pump two to three times into your hands and massage the foam over damp skin.",
          "Rinse thoroughly and pat dry. Use morning or evening; avoid contact with the eyes.")],
     [("Brand", SK), ("Product Name", "Purifying Cleansing Foamer"), ("Product Type", "Foaming face cleanser"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Formula", "Over 95% naturally derived; suitable for vegans"), ("Best For", "Everyday cleansing, morning or evening")],
     [("Clean, comfortable skin", "removes impurities and excess oil without that tight, stripped feeling."),
      ("Light, airy foam", "a pump dispenses ready-made foam, so cleansing takes seconds."),
      ("Naturally derived", "over 95% naturally derived ingredients with witch hazel water."),
      ("Vegan-friendly", "made without animal-derived ingredients.")],
     [("Does it remove make-up?", "It is a daily cleanser for dirt and excess oil. Remove make-up, especially eye make-up, first and then cleanse with the foam."),
      ("Can I use it twice a day?", "Yes. It is designed for use morning or evening as part of your regular routine."),
      ("Is it good for oily skin?", "Yes. It is made to wash away excess oil and daily impurities while leaving skin comfortable, and it suits all skin types.")],
     "done",
     "EAN 5055193544331 + 150ml + INCI (witch hazel water, glycerin, cocamidopropyl betaine, potassium cocoyl glycinate, lactic acid) + how to use + 95% natural + vegan = Superdrug ('Sunkissed Skin Purifying Cleansing Foam'). "
     "Same INCI, all skin types, 2–3 pumps, remove make-up first, vegan/cruelty-free = Haarspullen. Vegan, cruelty-free, without alcohol/parabens/sulphates = Cosmetify. Superdrug: no longer available online.")

# ---------------------------------------------------------------- 2 Sunkissed Revitalising Glow Toner 250ml
item("Skincare", "5055193544355", "Sunkissed Revitalising Glow Toner 250ml", SK, "Unisex", "13.99", 5,
     "Toner", "250", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SK, "Unisex", "Skincare", "Toner", "Glycolic Acid", "Exfoliating Toner", "Glow", "Aloe Vera"],
     ("Sunkissed Revitalising Glow Toner 250ml – Glycolic Acid Face Toner",
      "Shop Sunkissed Revitalising Glow Toner 250ml, a glycolic and lactic acid face toner with witch hazel and aloe that refreshes and smooths skin."),
     "A refreshing glow toner with glycolic and lactic acids that smooths skin and brightens a dull-looking complexion.",
     "Sunkissed Revitalising Glow Toner 250ml is a unisex exfoliating toner, also sold as the Revitalising Glycolic Toner, made to follow your cleanser. "
     "Swept over the face, the lightweight liquid refreshes skin and leaves it feeling smooth and balanced, while glycolic acid and lactic acid gently work on the surface to refine texture and help bring back a fresher, brighter glow. "
     "Witch hazel water, glycerin and aloe vera round out the formula, and it layers easily under your serum and moisturiser.",
     [keys(("Glycolic acid", "an alpha hydroxy acid (AHA) that helps smooth and refine skin texture."),
           ("Lactic acid", "a second, gentle AHA in the formula."),
           ("Witch hazel (Hamamelis virginiana) water", "a classic refreshing toning water."),
           ("Aloe vera leaf extract and glycerin", "help skin feel comfortable and hydrated.")),
      how("After cleansing, apply with a cotton pad or your hands, avoiding the eye area.",
          "Follow with serum or moisturiser.",
          "As it contains AHAs, use a broad-spectrum SPF during the day.")],
     [("Brand", SK), ("Product Name", "Revitalising Glow Toner"), ("Product Type", "Exfoliating face toner"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, combination and dull-looking skin"),
      ("Key Actives", "Glycolic acid and lactic acid"), ("Best For", "Daily toning after cleansing, all year round")],
     [("Smoother-feeling skin", "glycolic and lactic acids work on rough, uneven texture."),
      ("A fresher glow", "helps brighten skin that is looking dull and tired."),
      ("Layers with ease", "a light liquid that sits well under serums and moisturisers."),
      ("Big 250ml bottle", "plenty for regular use morning or evening.")],
     [("Is it an exfoliating toner?", "Yes. It contains glycolic acid and lactic acid, two alpha hydroxy acids that gently exfoliate the skin's surface."),
      ("Is it suitable for sensitive skin?", "AHAs can tingle on sensitive skin, so patch test first, start a few times a week and avoid the eye area."),
      ("Do I need sunscreen when using it?", "Yes. Acid toners can make skin more sensitive to the sun, so wear SPF during the day.")],
     "done",
     "EAN 5055193544355 + 250ml + INCI (glycerin, witch hazel water, glycolic acid, lactic acid, aloe) + refreshes/smooth/balanced + how to use = Superdrug (now named 'Revitalising Glycolic Toner'). "
     "Same INCI, glycolic + lactic acid to refine texture and brighten = SkinSort. Refresh and brighten = Cosmetify. Vegan: Superdrug + Cosmetify yes, SkinSort 'not vegan' – no vegan claim made. "
     "Skin type and SPF advice are general AHA guidance. Superdrug: no longer available online.")

# ---------------------------------------------------------------- 3 Sunkissed Collagen + Vitamin C Face Serum 30ml
item("Skincare", "5055193542177", "Sunkissed Collagen + Vitamin C Anti-Ageing Face Serum 30ml", SK, "Unisex", "13.99", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SK, "Unisex", "Skincare", "Face Serum", "Vitamin C", "Anti-Ageing", "Peptides", "Fine Lines"],
     ("Sunkissed Collagen + Vitamin C Face Serum 30ml – Anti-Ageing Serum",
      "Shop Sunkissed Collagen + Vitamin C Anti-Ageing Face Serum 30ml, made with vitamin C and a peptide to soften the look of fine lines and texture."),
     "A firming, brightening serum with vitamin C and a skin-supporting peptide that helps soften the look of fine lines.",
     "Sunkissed Collagen + Vitamin C Anti-Ageing Face Serum 30ml is a unisex face serum made for skin showing lines or uneven texture. "
     "A few drops pressed into the face morning and night sink in quickly, and with regular use it helps reduce the appearance of fine lines, wrinkles and rough texture while evening out the look of skin tone. "
     "The collagen in the name comes from the formula's focus on firmness: vitamin C (ascorbic acid) supports the skin's own collagen production, and it is paired with the peptide sh-polypeptide-69 in a simple, lightly fragranced base.",
     [keys(("Vitamin C (ascorbic acid)", "brightens the look of dull skin and supports natural collagen production."),
           ("sh-Polypeptide-69", "a skin-conditioning peptide."),
           ("Glycerin", "helps keep skin hydrated."),
           ("Fragrance", "the serum is lightly scented (contains linalool and citronellol).")),
      how("Cleanse and tone, then apply a few drops to the face and neck.",
          "Press gently into the skin and follow with moisturiser.",
          "Use morning and night, with SPF during the day.")],
     [("Brand", SK), ("Product Name", "Collagen + Vitamin C Anti-Ageing Face Serum"), ("Product Type", "Anti-ageing face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Skin with fine lines, wrinkles or uneven texture"),
      ("Key Actives", "Vitamin C and a peptide"), ("Best For", "Morning and evening routines, all year round")],
     [("Smoother-looking skin", "helps reduce the look of fine lines, wrinkles and texture."),
      ("Brighter tone", "vitamin C helps a dull complexion look more even."),
      ("Quick to use", "a few drops are all you need, morning and night."),
      ("Affordable anti-ageing", "a simple way to add vitamin C to your routine.")],
     [("Does it actually contain collagen?", "The formula is built around vitamin C, which supports the skin's own collagen production, plus a peptide; collagen is not listed as an ingredient."),
      ("Is it fragranced?", "Yes. It contains fragrance, so if your skin is sensitive to scent, patch test before use."),
      ("Can I use it in the morning?", "Yes. Use it morning and night under moisturiser, and finish with SPF in the daytime.")],
     "done",
     "EAN 5055193542177 + 30ml + INCI (ascorbic acid, sh-polypeptide-69, glycerin, parfum, linalool, citronellol) + fine lines/texture/tone, vitamin C aids collagen production = Superdrug. "
     "Same INCI, anti-ageing serum built on ascorbic acid = SkinSort. Fine lines, firmness, few drops morning and night = Cosmetify. "
     "Collagen not in INCI – explained, not claimed. Vegan conflict (Cosmetify yes / SkinSort no) – no vegan claim. Title uses UK 'Anti-Ageing'. Superdrug: no longer available online.")

# ---------------------------------------------------------------- 4 Revox B77 Plex Step 4 Bond Care Shampoo 260ml (needs-review)
item("Haircare", "5060565104921", "Revox B77 Plex Step 4 Bond Care Shampoo 260ml", RX, "Unisex", "18.49", 5,
     "Shampoo", "260", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Gel"], "suitable-for-hair-type": ["Damaged", "Colored"]},
     [RX, "Unisex", "Haircare", "Shampoo", "B77 Plex", "Bond Repair", "Damaged Hair", "Colour Treated Hair"],
     ("Revox B77 Plex Step 4 Bond Care Shampoo 260ml – Bond Repair Shampoo",
      "Shop Revox B77 Plex Step 4 Bond Care Shampoo 260ml, a hydrating bond-care shampoo for frizzy, damaged and colour-treated hair. Free UK delivery over £40."),
     "A hydrating bond-care shampoo that cleanses while helping frizzy, damaged and colour-treated hair feel stronger and smoother.",
     "Revox B77 Plex Step 4 Bond Care Shampoo 260ml is a unisex shampoo and the fourth step of the B77 Plex hair rebuilding system. "
     "It cleanses hair and scalp of oil and build-up while working to repair damage and keep hair at a healthy moisture balance, so it suits frizzy, broken or colour-treated lengths that need gentle care. "
     "With regular washing it helps tame frizz and flyaways, smooths the hair for easier detangling and helps keep the hair's structure strong over time. "
     "Use it after the Step 3 Hair Perfecting Treatment, or simply as your everyday shampoo.",
     [("What It Does", kd([("Cleanses", "removes oil and dirt build-up from hair and scalp."),
                           ("Repairs and hydrates", "helps repair damage and maintain the hair's moisture balance."),
                           ("Smooths", "helps control frizz and flyaways and makes detangling easier.")])),
      how("Apply to wet hair and scalp and massage into a lather.",
          "Rinse thoroughly with lukewarm water.",
          "Follow with Revox B77 Plex Step 5 Bond Care Conditioner. Use every wash, or straight after the Step 3 treatment. Avoid contact with eyes.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Step 4 Bond Care Shampoo"), ("Product Type", "Bond-care shampoo"),
      ("Volume", "260ml / 8.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially frizzy, damaged and colour-treated hair"),
      ("Part Of", "B77 Plex Hair Rebuilding System, step 4"), ("Best For", "Everyday washing and post-colour care")],
     [("Care for damaged hair", "cleanses while helping repair and strengthen stressed strands."),
      ("Less frizz", "helps smooth flyaways and makes hair easier to detangle."),
      ("Colour-friendly", "suitable for colour-treated hair as part of a post-colour routine."),
      ("Works as a system", "pairs with the other B77 Plex steps, especially Step 5 conditioner.")],
     [("Do I need the other B77 Plex steps?", "No. It works as a regular shampoo on its own, but for the full effect pair it with Step 5 Bond Care Conditioner and the Step 3 treatment."),
      ("Can I use it on colour-treated hair?", "Yes. It is made for all hair types, including colour-treated hair."),
      ("How often should I use it?", "You can use it every time you wash your hair.")],
     "needs-review",
     "EAN 5060565104921 (meta GTIN) + 260ml + cleanses oil/build-up, repairs damage, hydration balance, frizz/flyaways, detangling, all hair types incl. colour-treated, how to use = Care to Beauty. "
     "Step 4 of Hair Rebuilding System, hydrate and repair frizzy/damaged/colour-treated hair, how to use, follow with Bond Care Conditioner = Lyko. "
     "NEEDS REVIEW: no ingredient list on any page (Cosmetify mentions keratin, alcohol/silicone-free – single source, left out); 'Key Ingredients' replaced by 'What It Does'.")

# ---------------------------------------------------------------- 5 Revox B77 Plex Step 4B Blonde Boost Shampoo 260ml
item("Haircare", "5060565105676", "Revox B77 Plex Step 4B Blonde Boost Shampoo 260ml", RX, "Unisex", "18.49", 5,
     "Shampoo", "260", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Gel"], "suitable-for-hair-type": ["Colored"]},
     [RX, "Unisex", "Haircare", "Shampoo", "Purple Shampoo", "Blonde Hair", "B77 Plex", "Sulphate Free"],
     ("Revox B77 Plex Step 4B Blonde Boost Shampoo 260ml – Toning Shampoo",
      "Shop Revox B77 Plex Step 4B Blonde Boost Shampoo 260ml, a sulphate-free toning shampoo that neutralises brassy, yellow tones in blonde hair."),
     "A sulphate-free violet toning shampoo that knocks out yellow, brassy tones and leaves blonde hair bright, shiny and soft.",
     "Revox B77 Plex Step 4B Blonde Boost Shampoo 260ml is a unisex toning shampoo, the blonde edition of step four in the B77 Plex hair rebuilding system. "
     "Its violet formula neutralises unwanted yellow and brassy tones to bring out bright, clean blonde shades, without turning hair purple or grey. "
     "At the same time it gently cleanses, strengthens and rehydrates thirsty, colour-treated strands, with hydrolysed keratin, panthenol and collagen amino acids helping to keep a healthy balance of moisture and protein. "
     "Used once a week, it leaves lightened hair shiny, polished and easy to manage.",
     [keys(("Acid Violet 43", "the violet pigment that neutralises yellow and brassy tones."),
           ("Hydrolysed keratin", "a protein that helps strengthen colour-treated hair."),
           ("Panthenol (provitamin B5)", "helps hair feel soft and hydrated."),
           ("Collagen amino acids and glycerin", "support the moisture–protein balance of lightened hair.")),
      how("Use once a week, ideally after rinsing out the Step 3 Hair Perfecting Treatment.",
          "Wearing gloves, apply to wet hair and scalp and leave for 1–3 minutes.",
          "Rinse well with lukewarm water and follow with Revox B77 Plex Step 5 Bond Care Conditioner.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Step 4B Blonde Boost Shampoo"), ("Product Type", "Violet toning shampoo"),
      ("Volume", "260ml / 8.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Blonde, lightened and highlighted hair; colour-safe for all hair types"),
      ("Free From", "Sulphates"), ("Best For", "A weekly anti-brass boost between salon visits")],
     [("Cooler, brighter blonde", "neutralises yellow and brassy tones without leaving a purple cast."),
      ("Gentle on lightened hair", "a sulphate-free formula that cleanses, strengthens and rehydrates."),
      ("Shine and manageability", "leaves blonde hair polished, glossy and easy to style."),
      ("Quick weekly ritual", "just 1–3 minutes once a week keeps brassiness in check.")],
     [("Will it turn my hair purple?", "It is designed to neutralise yellow tones without turning hair purple or grey. Stick to 1–3 minutes, especially on very light or porous hair."),
      ("How often should I use it?", "Once a week is recommended. Use the Step 4 Bond Care Shampoo on other wash days."),
      ("Why do I need gloves?", "The violet pigment can tint skin and nails, so wearing gloves keeps your hands clean.")],
     "done",
     "260ml + blonde edition of step 4, neutralises yellow/brassy tones without purple/grey, cleanses/fortifies/rehydrates, shiny/manageable, sulphate-free, colour-safe all hair types, once a week, gloves, 1–3 min = Lyko + Famaideal. "
     "Full INCI (Acid Violet 43, hydrolysed keratin, panthenol, collagen amino acids, glycerin) = Famaideal; Cosmetify highlights agree (keratin, collagen, panthenol, glycerin). "
     "Cosmetify hair-growth claims left out. EAN 5060565105676 not shown on any page – check pack.")

# ---------------------------------------------------------------- 6 Joop! Homme Deodorant Spray 75ml
JOOP_SCENT = kd([("Character", "Oriental · Spicy · Woody"),
                 ("Opening", "Bergamot and orange blossom"), ("Heart", "Cinnamon"),
                 ("Base", "Sandalwood, patchouli and tonka bean")])
item("Bath & Body", "3414206000714", "Joop! Homme Deodorant Spray 75ml", JP, "Men", "18.49", 5,
     "Deodorant Spray", "75", "ml", "deodorant", GPC["personal-care"], {},
     [JP, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Joop! Homme", "Oriental"],
     ("Joop! Homme Deodorant Spray 75ml – Men's Oriental Deodorant",
      "Shop Joop! Homme Deodorant Spray 75ml for men. The bold, sensual oriental scent of Joop! Homme with orange blossom, cinnamon and tonka bean."),
     "The bold, sensual oriental signature of Joop! Homme – orange blossom, cinnamon and creamy tonka – in an easy everyday deodorant spray.",
     "Joop! Homme Deodorant Spray 75ml is a men's deodorant that carries the unmistakable scent of the cult Joop! Homme fragrance. "
     "A few sprays freshen the skin and help keep odour away, while the scent opens bright with bergamot and orange blossom before warming into a spiced cinnamon heart. "
     "It settles into a rich, ambery base of sandalwood, patchouli and sweet tonka bean, giving the bold, sensual oriental trail Joop! Homme has been known for since the late 1980s. "
     "It is an easy way to wear the scent every day or to layer it with the Eau de Toilette.",
     [("Scent", JOOP_SCENT),
      how("Spray onto clean, dry skin or underarms from a short distance.",
          "Allow to dry before dressing.",
          "Avoid the eyes and broken or irritated skin.")],
     [("Brand", JP), ("Product Name", "Homme Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Oriental · Spicy · Woody"),
      ("Best For", "Daily freshness and layering; especially evenings and cooler months")],
     [("The Joop! Homme signature", "the famous warm, spicy-sweet scent in deodorant form."),
      ("Bold and sensual", "an ambery, oriental trail that suits evenings and colder weather."),
      ("Layer it up", "pairs with Joop! Homme Eau de Toilette for a richer, longer-lasting scent."),
      ("Easy gift", "a simple, affordable present for any Joop! Homme fan.")],
     [("Does it smell like Joop! Homme Eau de Toilette?", "Yes. It carries the same oriental scent, with orange blossom, cinnamon, sandalwood and tonka bean, in a lighter deodorant form."),
      ("Is it a strong scent?", "Joop! Homme is a bold, ambery-spicy fragrance, so even the deodorant has a noticeable, warm character."),
      ("When is it best to wear?", "It shines in the evening and in cooler weather, but makes a confident everyday choice for fans of warm scents.")],
     "done",
     "EAN 3414206000714 + 75ml + oriental fragrance in deo form, notes (orange blossom, mandarin, bergamot, lemon / jasmine, heliotrope, cardamom, cinnamon / sandalwood, tonka, patchouli, vanilla) = Argos. "
     "Ambery-spicy, evening/cooler weather, gift = Rowlands ('Mild Deodorant Natural Spray 75ml'); Justmylook 75ml spray, citrus-spice-woody progression. Notino (shower gel) lists other notes – only notes all agree on shown (bergamot, orange blossom, cinnamon, sandalwood, patchouli, tonka). "
     "No antiperspirant/alcohol/aluminium claims found – none made. 'Since the late 1980s' = Joop! Homme launch year 1989 (general knowledge).")

# ---------------------------------------------------------------- 7 Joop! Homme Shower Gel 150ml
item("Bath & Body", "3414202772219", "Joop! Homme Shower Gel 150ml", JP, "Men", "16.99", 5,
     "Shower Gel", "150", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     [JP, "Men", "Bath & Body", "Shower Gel", "Body Wash", "Joop! Homme", "Oriental"],
     ("Joop! Homme Shower Gel 150ml – Men's Oriental Shower Gel",
      "Shop Joop! Homme Shower Gel 150ml for men. A gently lathering shower gel scented with the warm oriental Joop! Homme fragrance. Free UK delivery over £40."),
     "A gently foaming shower gel that turns your daily wash into a warm, spicy Joop! Homme scent ritual.",
     "Joop! Homme Shower Gel 150ml is a men's shower gel scented with the classic Joop! Homme fragrance. "
     "Worked into a light lather, it cleanses the skin thoroughly yet mildly and leaves a feeling of freshness that lasts long after you step out. "
     "The shower fills with the scent's oriental character: bergamot and orange blossom at the start, a warm cinnamon heart, then sandalwood, patchouli and sweet tonka bean. "
     "Use it on its own for a subtle hint of Joop! Homme, or as the first step before the deodorant or Eau de Toilette.",
     [("Scent", JOOP_SCENT),
      how("Apply to wet skin and work into a lather.",
          "Rinse thoroughly with water.",
          "Follow with Joop! Homme Eau de Toilette or deodorant for a longer-lasting scent.")],
     [("Brand", JP), ("Product Name", "Homme Shower Gel"), ("Product Type", "Shower gel"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Skin Type", "Normal skin"),
      ("Fragrance Family", "Oriental · Spicy · Woody"), ("Best For", "Daily showers; a warming scent for evenings and winter")],
     [("Joop! Homme in the shower", "the famous warm, spicy scent from the very first step of your routine."),
      ("Clean and fresh", "a mild lather that cleanses thoroughly and leaves skin feeling fresh."),
      ("Builds your scent", "layers perfectly with the Joop! Homme deodorant and Eau de Toilette."),
      ("Gift-ready", "an easy stocking filler for anyone who loves Joop! Homme.")],
     [("Does it smell like the Joop! Homme fragrance?", "Yes. It is scented with Joop! Homme, so you get its orange blossom, cinnamon and tonka character in the shower."),
      ("Is it suitable for everyday use?", "Yes. It lathers lightly and cleanses mildly, so it suits daily use on normal skin."),
      ("Can I use it as a shampoo?", "It is made as a shower gel for the body; use a dedicated shampoo for your hair.")],
     "done",
     "150ml + Joop! Homme shower gel, oriental/floral notes (orange blossom, bergamot, lemon, mandarin / jasmine, cinnamon, cardamom / tonka, sandalwood, patchouli, vanilla) = Rossmann (EAN 3414202772219 in URL). "
     "Cleanses thoroughly, mild lather, freshness lasts all day, normal skin, INCI (SLES/SLS, cocamidopropyl betaine, parfum) = Notino (notes differ – only notes all sources share shown). Supplier form says 'Body Lotion' – name and sources say shower gel; listed as shower gel.")

# ---------------------------------------------------------------- Lalique candles (supplier gender Women kept)
def candle(bc, place, title, price, seo, hook, opening, scent, family, best, love, faqs, status, note):
    item("Bath & Body", bc, title, LQ, "Women", price, 5, "Candle", "190", "g", "candle", GPC["candle"], {},
         [LQ, "Women", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Voyage de Parfumeur"],
         seo, hook, opening, [("Scent", kd(scent))],
         [("Brand", LQ), ("Product Name", place + " Scented Candle"), ("Product Type", "Scented candle"),
          ("Weight", "190g / 6.7 oz"), ("Gender", "Women"), ("Scent Family", family),
          ("Collection", "Voyage de Parfumeur"), ("Best For", best)],
         love, faqs, status, note)

# 8 Chili, La Paz (needs-review)
candle("7640171190105", "Chili, La Paz", "Lalique Chili La Paz Scented Candle 190g", "39.99",
       ("Lalique Chili La Paz Scented Candle 190g – Warm Spicy Candle",
        "Shop Lalique Chili La Paz Scented Candle 190g, a warm, spicy candle inspired by chili pepper and Bolivia, from the Voyage de Parfumeur collection."),
       "A warm, exotic candle with a lively spice inspired by the chili pepper of La Paz, Bolivia.",
       "Lalique Chili La Paz Scented Candle 190g is a home fragrance from the house's Voyage de Parfumeur collection, in which each scent is inspired by a place. "
       "This one takes its cue from Bolivia and the chili pepper, a spice woven into Inca legend, and translates it into a warm, spicy scent that fills the room with an exotic glow. "
       "It is a characterful choice for cosy evenings and the colder months, and its Lalique-branded vessel and presentation box make it a ready-made gift.",
       [("Character", "Warm · Spicy · Exotic"), ("Inspiration", "Chili pepper and La Paz, Bolivia")],
       "Spicy · Warm", "Cosy evenings in autumn and winter; gifting",
       [("A scent with a story", "inspired by Bolivia and the chili pepper of Inca legend."),
        ("Warm and enveloping", "a spicy glow that suits autumn and winter evenings."),
        ("Lalique style", "a branded vessel and box that look beautiful on display."),
        ("Thoughtful gift", "a luxury present for anyone who loves bold home scents.")],
       [("What does Chili La Paz smell like?", "It is a warm, spicy scent with an exotic character, inspired by the chili pepper and La Paz in Bolivia."),
        ("Is it a good winter candle?", "Yes. Its warm, spicy character is especially cosy in autumn and winter."),
        ("Is it a good gift?", "Yes. It comes in Lalique presentation packaging and makes a stylish present.")],
       "needs-review",
       "EAN 7640171190105 + 190g + notes (red pepper, citrus / clove, cinnamon / amber, woods) + 'warmth and exotic spice', autumn/winter, frosted glass jar = Glow Empire only. "
       "190g, Voyage de Parfumeur, Bolivia/chili/Inca inspiration, box, Cire Trudon wax, 40–50h = Jashanmal (no notes). NEEDS REVIEW: notes single-source – described generally; Lalique's own page did not load. Supplier gender Women kept (candle is not gendered).")

# 9 Figuier, Amalfi
candle("7640111497431", "Figuier, Amalfi", "Lalique Figuier Amalfi Scented Candle 190g", "42.49",
       ("Lalique Figuier Amalfi Scented Candle 190g – Fig Scented Candle",
        "Shop Lalique Figuier Amalfi Scented Candle 190g. A sweet, green fig candle with citrus blossom, cistus and bay laurel, inspired by the Amalfi Coast."),
       "A sweet, green fig candle that captures fig trees on the Amalfi cliffs, lifted by citrus and bay laurel.",
       "Lalique Figuier Amalfi Scented Candle 190g is a home fragrance from the house's Voyage de Parfumeur collection, inspired by the dry cliffs, blue sea and fig trees of Italy's Amalfi Coast. "
       "Lit, it opens with a fresh touch of citrus blossom before the heart reveals juicy fresh fig with the resinous warmth of cistus (labdanum). "
       "It settles into softer notes of dried fig and aromatic bay laurel, recreating the sweet fruit and green leaves of the fig tree. "
       "It is a calming, sunny scent for any room and a beautiful gift for fig lovers.",
       [("Top", "Citrus blossom"), ("Heart", "Fresh fig and cistus (labdanum)"), ("Base", "Dried fig and bay laurel")],
       "Fruity · Green · Aromatic", "Living rooms and kitchens all year round; gifting",
       [("Mediterranean escape", "brings the sunny Amalfi Coast into your home."),
        ("Sweet and green", "fig fruit and leaves balanced by citrus and bay laurel."),
        ("Year-round favourite", "fresh enough for summer, cosy enough for winter."),
        ("Elegant gift", "a Lalique candle that looks as good as it smells.")],
       [("What does Figuier Amalfi smell like?", "Sweet and green: fresh and dried fig with citrus blossom, resinous cistus and aromatic bay laurel."),
        ("Is it a summery scent?", "It has a sunny, Mediterranean feel, but its soft fig warmth makes it lovely all year round."),
        ("Is it a good gift?", "Yes. It is part of Lalique's travel-inspired Voyage de Parfumeur collection and makes an elegant present.")],
       "done",
       "190g + Amalfi Coast inspiration + fresh fig, labdanum, bay laurel, light citrus = L'Etoile Qatar (190g, ref LLQB40181). 190g + citrus blossom top, fresh fig + cistus heart, dried fig + bay laurel = Tendance Parfums. "
       "EAN 7640111497431 not shown on any readable page; Lalique's own page did not load – check pack. Supplier gender Women kept.")

# 10 Néroli, Casablanca
candle("7640111497424", "Néroli, Casablanca", "Lalique Néroli Casablanca Scented Candle 190g", "42.49",
       ("Lalique Néroli Casablanca Scented Candle 190g – Orange Blossom Candle",
        "Shop Lalique Néroli Casablanca Scented Candle 190g. A bright citrus floral candle of neroli, bitter orange and orange blossom inspired by Morocco."),
       "A bright, sunlit citrus floral of neroli, bitter orange and orange blossom, inspired by the groves of Morocco.",
       "Lalique Néroli Casablanca Scented Candle 190g is a home fragrance from the house's Voyage de Parfumeur collection, inspired by the citrus groves around Casablanca. "
       "Once lit, it opens with the zesty sparkle of bitter orange and neroli, then blooms into a soft, floral heart of orange blossom. "
       "The scent settles onto a warm, comforting base that keeps the freshness rounded, creating a chic, contemporary atmosphere. "
       "Presented in a glossy black lacquered glass pot bearing the Lalique name, it looks as elegant as it smells.",
       [("Top", "Bitter orange and neroli"), ("Heart", "Orange blossom"), ("Base", "Warm, comforting base")],
       "Citrus · Floral", "Living rooms and bedrooms all year round; gifting",
       [("Sunny citrus floral", "neroli and orange blossom bring a bright, uplifting feel to any room."),
        ("Chic black vessel", "a glossy black lacquered glass pot with the Lalique name."),
        ("Fresh all year", "uplifting in spring and summer, warming on darker evenings."),
        ("Luxury gift", "an elegant present for anyone who loves orange blossom.")],
       [("What does Néroli Casablanca smell like?", "Bright and floral: bitter orange and neroli at first, then a soft orange blossom heart on a warm base."),
        ("How should I burn it?", "Trim the wick to about 0.5cm, place it on a heat-safe, level surface away from draughts, and burn for 1–3 hours at a time."),
        ("Is it a good gift?", "Yes. Its black lacquered glass and Lalique branding make it a stylish present.")],
       "done",
       "EAN 7640111497424 + 190g + top neroli/bitter orange, heart orange blossom, warm base, North African citrus groves, gloss black presentation, burn tips = Superdrug. "
       "190g + black lacquered glass pot with Lalique name + notes (bitter orange, mandarin, ylang / jasmine, neroli, orange blossom / amber, patchouli, vanilla), chic contemporary = Maison Lipari. "
       "Only agreed notes shown (bitter orange, neroli, orange blossom); base left general. Supplier gender Women kept.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-26-b1")
