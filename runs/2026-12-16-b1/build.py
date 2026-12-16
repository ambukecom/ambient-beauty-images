import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
CO, CU, CL, BB, GV = "Coach", "Cuba", "Clarins", "Bobbi Brown", "Givenchy"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")

# ---------------------------------------------------------------- 1 Coach Dreams Moonlight EDP 60ml (women)
FS("3386460151979", CO, "Coach Dreams Moonlight Eau de Parfum 60ml", "Women", "60", "41.49", 1,
   [("Top", "Bergamot, Pink Pepper"), ("Heart", "Rose, Jasmine"), ("Base", "Patchouli, Vetiver, Tonka Bean")],
   "Floral · Woody · Amber", "Evenings out and special occasions; autumn and winter nights",
   "A luminous night-time floral – sparkling bergamot and pink pepper around rose and jasmine, settling into warm tonka and patchouli.",
   "Coach Dreams Moonlight Eau de Parfum 60ml is a women's fragrance from the Coach Dreams collection, inspired by the magical light of the night sky. "
   "It opens bright and lively, with sparkling bergamot sharpened by a twist of pink pepper. "
   "A soft bouquet of rose and jasmine forms the heart, giving it a romantic, glowing quality. "
   "As it dries down, earthy patchouli and vetiver meet creamy tonka bean for a warm, slightly woody finish – the moonlit softness the name promises, rather than a heavy evening scent.",
   [("Made for the evening", "a glowing floral with a warm, woody finish that feels just right after dark."),
    ("Romantic but modern", "rose and jasmine lifted by fresh citrus and spice, so it never feels old-fashioned."),
    ("Collectable bottle", "vintage apothecary-style glass in an ombre violet finish with a silver Tea Rose cap."),
    ("A gift with a story", "a lovely present for anyone who already loves the Coach Dreams family.")],
   [("What does Coach Dreams Moonlight smell like?", "Fresh and sparkling at first – bergamot with a peppery twist – then softly floral with rose and jasmine, finishing warm and creamy with tonka bean, patchouli and vetiver."),
    ("Is it different from the original Coach Dreams?", "Yes. Moonlight is its own composition within the Dreams collection, built around a night-sky theme with a warmer tonka and patchouli base."),
    ("When is the best time to wear it?", "It shines on evenings out, date nights and celebrations, and its warm base makes it a natural choice for autumn and winter.")],
   "", "Coach Dreams Moonlight Eau de Parfum 60ml – Women's Floral Fragrance",
   "Shop Coach Dreams Moonlight 60ml Eau de Parfum for women. A luminous floral with bergamot, pink pepper, rose, jasmine, patchouli and tonka bean.",
   ["Floral", "Woody"], ["Floral", "Rose", "Jasmine", "Citrus"], "Dreams Moonlight", volume="60ml / 2 fl oz", **EDP)
P[-1]["note"] = ("Notes by tier, only those the sources agree on: Coach official (Dreams Moonlight EDP; top bergamot, pink peppercorn / heart rose, jasmine / base patchouli, vetiver, tonka bean) "
                 "+ Notino UK (same tiers plus petalia, almonds, green notes – extras not used) + Bouchards (bergamot, floral bouquet, tonka; floral amber; 40/60/90ml) + Ellos (60ml). "
                 "Bottle description: Coach. Launch 2024/perfumer from Notino only – not used. EAN 3386460151979 not seen online (Notino 90ml image shows 3386460151962). Women = supplier + Notino." + AW)

# ---------------------------------------------------------------- 2 Coach for Men EDT 100ml (men)
FS("3386460086325", CO, "Coach for Men Eau de Toilette 100ml", "Men", "100", "48.99", 5,
   [("Top", "Nashi Pear"), ("Heart", "Cardamom"), ("Base", "Vetiver")],
   "Woody · Aromatic · Fresh", "Everyday wear, the office and weekends; spring and summer",
   "A clean, modern men's scent – juicy Nashi pear and warm cardamom over a dry, earthy vetiver base.",
   "Coach for Men Eau de Toilette 100ml is a men's fragrance inspired by mavericks, rebels and all-American dreamers, with the easy energy of New York City. "
   "It opens fresh and bright with crisp, juicy Nashi pear. "
   "Spicy cardamom follows in the heart, adding warmth and a little edge without weighing it down. "
   "The dry-down rests on earthy vetiver, leaving an aromatic, woody trail that feels masculine yet refined.",
   [("Effortless everyday scent", "fresh enough for the office, smart enough for evenings out."),
    ("Fruit with a twist", "Nashi pear and cardamom give it a lively, modern character that stands apart from classic citrus colognes."),
    ("Clean, woody finish", "vetiver leaves a smooth, earthy trail that suits almost any occasion."),
    ("Smart gift", "a full 100ml bottle from Coach – an easy choice for a partner, dad or brother.")],
   [("What does Coach for Men smell like?", "Fresh and fruity to start with crisp Nashi pear, then gently spicy with cardamom, settling into a dry, earthy vetiver – aromatic and woody rather than sweet."),
    ("Is it a good everyday fragrance?", "Yes. It is fresh and balanced, so it works for the office, weekends and casual evenings without being overpowering."),
    ("What season suits Coach for Men best?", "Its bright, fruity-aromatic character makes it especially easy to wear in spring and summer, but the vetiver base keeps it versatile all year round.")],
   "", "Coach for Men Eau de Toilette 100ml – Men's Woody Aromatic Fragrance",
   "Shop Coach for Men 100ml Eau de Toilette. A fresh woody aromatic fragrance for men with juicy Nashi pear, cardamom and vetiver for everyday wear.",
   ["Woody", "Aromatic", "Fresh"], ["Fruity", "Spicy", "Woody"], "Coach for Men", volume="100ml / 3.4 fl oz", **EDT)
P[-1]["note"] = ("Notes by tier, only those the sources agree on: Coach UK official (B2016; top citrus, pear / heart cardamom, coriander / base vetiver, suede, ambergris) "
                 "+ Sephora (key notes Nashi pear, cardamom, vetiver; 'Earthy & Woody', 'aromatic, woody'). Coach-only notes (citrus, coriander, suede, ambergris) not used. "
                 "EAN 3386460086325 confirmed on Kruidvat NL (100ml). Men = supplier + sources." + AW)

# ---------------------------------------------------------------- 3 Coach Love gift set (women)
FS("3386460146968", CO, "Coach Love Eau de Parfum 50ml Gift Set with 7.5ml Travel Spray", "Women", "50", "47.99", 5,
   [("Top", "Wild Strawberry"), ("Heart", "Red Velvet Rose"), ("Base", "Cedarwood")],
   "Floral · Fruity · Woody", "Christmas, Valentine's Day and birthdays; spring and everyday wear",
   "A joyful fruity floral – wild strawberry and red velvet rose over smooth cedarwood, boxed with a handy travel spray.",
   "The Coach Love Gift Set pairs a 50ml Coach Love Eau de Parfum for women with a 7.5ml Coach Love Eau de Parfum travel spray. "
   "Inspired by the vibrant, universal feeling of love, the fragrance opens with sweet, juicy wild strawberry. "
   "Its heart is a rich red velvet rose – soft, romantic and a little lush. "
   "Smooth cedarwood in the base keeps the sweetness grounded, so it dries down to a warm, polished floral that feels as easy to wear as it is to give.",
   [("Ready to give", "two sprays in one red, leather-textured box with the Coach Horse and Carriage logo."),
    ("Home and away", "a 50ml bottle for the dressing table and a 7.5ml mini for your handbag."),
    ("Romantic, not heavy", "fruit and rose with a light woody finish – lovely for daytime and dates alike."),
    ("Charming bottle", "a turnlock top, gold hardware and a sweetheart charm in classic Coach style.")],
   [("What is in the Coach Love Gift Set?", "A 50ml Coach Love Eau de Parfum spray and a 7.5ml Coach Love Eau de Parfum travel spray, presented in a gift box."),
    ("What does Coach Love smell like?", "Sweet and juicy at first with wild strawberry, then romantic and velvety with red rose, finishing on soft, smooth cedarwood – a fruity floral that feels warm and happy."),
    ("Is it a good gift for Valentine's Day?", "Yes – a scent built around the feeling of love, in a boxed set with a travel spray, makes a ready-wrapped present for Valentine's Day, anniversaries or birthdays.")],
   "", "Coach Love Eau de Parfum 50ml Gift Set – Women's Fruity Floral",
   "Shop the Coach Love Gift Set for women: 50ml Eau de Parfum plus a 7.5ml travel spray. A fruity floral with wild strawberry, red rose and cedarwood.",
   ["Floral", "Fruity"], ["Fruity", "Rose", "Woody"], "Coach Love Gift Set", volume="50ml EDP + 7.5ml EDP travel spray",
   extra_blocks=[("What's Inside", ul(["Coach Love Eau de Parfum 50ml", "Coach Love Eau de Parfum 7.5ml travel spray"]))], **EDP)
P[-1]["form"] = "Eau de Parfum Gift Set"
P[-1]["note"] = ("Contents 50ml EDP + 7.5ml EDP and notes (top wild strawberry / heart red velvet rose / base cedarwood; floral fruity): The Perfume Shop + John Lewis + Fragrance Direct + Next all agree. "
                 "No pouch or extras listed. Box/bottle description: retailers. Set EAN 3386460146968 not seen online. Title written as the gift set (supplier 'Coach Love Gift Set 50ml EDP + 7.5ml EDP'). Women = supplier + John Lewis." + AW)

# ---------------------------------------------------------------- 4 Cuba Authentic Flame Man EDT 100ml (men)
FS("5425039222042", CU, "Cuba Authentic Flame Man Eau de Toilette 100ml", "Men", "100", "17.99", 1,
   [("Top", "Bergamot, Pineapple, Coconut"), ("Heart", "Marine Notes"), ("Base", "Cedar, Sandalwood, Tonka Bean")],
   "Woody · Aromatic · Fruity", "Office to evening; warm summer days and holidays",
   "A sunny woody-aromatic scent for men – bergamot, pineapple and coconut over a sea breeze, warmed by sandalwood and tonka.",
   "Cuba Authentic Flame Man Eau de Toilette 100ml is a men's fragrance from Cuba Paris with a warm, magnetic woody-aromatic character. "
   "It opens with a bright, tropical burst of bergamot, pineapple and coconut. "
   "Marine notes in the heart bring an airy, sea-breeze freshness. "
   "Cedar, sandalwood and tonka bean then settle into a smooth, warm base with a soft hint of sweetness – the gentle 'flame' that gives it its name.",
   [("Holiday in a bottle", "tropical fruit and a salty sea breeze for an instantly sunny mood."),
    ("Warm finish", "sandalwood and tonka give the freshness a cosy, magnetic depth."),
    ("Wear it anywhere", "light enough for the office, warm enough for an evening out."),
    ("Great value", "a full 100ml bottle at a pocket-friendly price – easy to gift or to keep for every day.")],
   [("What does Cuba Authentic Flame smell like?", "Bright and tropical to start, with bergamot, pineapple and coconut, then fresh and airy with marine notes, finishing warm and smooth with cedar, sandalwood and tonka bean."),
    ("Is it a fresh or a warm fragrance?", "Both. The top and heart are fresh and fruity-marine, while the woody tonka base adds warmth, so it moves easily from daytime to evening."),
    ("Is it a good budget gift?", "Yes – it is a full 100ml Eau de Toilette in a smart bottle at an affordable price, which makes it an easy present or stocking filler.")],
   "", "Cuba Authentic Flame Man Eau de Toilette 100ml – Men's Woody Aromatic",
   "Shop Cuba Authentic Flame Man 100ml Eau de Toilette. A woody aromatic fragrance for men with bergamot, pineapple, coconut, sandalwood and tonka.",
   ["Woody", "Aromatic", "Fruity"], ["Fruity", "Citrus", "Aquatic", "Sandalwood"], "Authentic Flame Man", volume="100ml / 3.4 fl oz", **EDT)
P[-1]["note"] = ("Notes by tier (all sources agree): FragranceNet (Cuba Paris; top bergamot, pineapple, coconut / heart sea notes / base cedar, sandalwood, tonka; 2022) "
                 "+ Ferwer (same tiers; woody aromatic) + Makeupstore (same tiers) + Cosmetify (woody-aromatic, warm). "
                 "EAN 5425039222042 confirmed on Qogita (100ml EDT for men). Men = supplier + sources. New brand collection 'Cuba' created." + AW)

# ---------------------------------------------------------------- 5 Clarins Soothing Toning Lotion 200ml
item("Skincare", "3380810378801", "Clarins Soothing Toning Lotion 200ml", CL, "Women", "21.99", 5,
     "Toning Lotion", "200", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [CL, "Women", "Skincare", "Toner", "Toning Lotion", "Dry Skin", "Sensitive Skin", "Soothing", "Alcohol-Free"],
     ("Clarins Soothing Toning Lotion 200ml – Very Dry or Sensitive Skin",
      "Shop Clarins Soothing Toning Lotion 200ml for very dry or sensitive skin. An alcohol-free toner with camomile to soothe, soften and comfort."),
     "A gentle, alcohol-free toner for very dry or sensitive skin – camomile and purple coneflower soothe tightness and leave skin soft.",
     "Clarins Soothing Toning Lotion 200ml is a face toner for women with very dry or sensitive skin, used after cleansing to complete the routine. "
     "Its alcohol-free formula sweeps away the last traces of cleanser while calming the skin, so it never feels tight or stripped. "
     "Organic camomile and purple coneflower help soothe tightness and reduce the look of redness, and Clarins' microbiota complex with saffron flower helps keep the skin's natural balance. "
     "Skin is left soothed, softened and comfortable, with a delicate fruity-floral scent.",
     [keys(("Camomile", "helps soothe tight, uncomfortable skin and calm the look of redness."),
           ("Purple coneflower", "a soothing plant extract that helps comfort sensitive skin."),
           ("Saffron flower and marine extracts", "part of Clarins' microbiota complex, helping to keep the skin's natural balance.")),
      how("Use morning and evening, after cleansing.",
          "Moisten two cotton pads and sweep them gently over the face and neck, or tap the lotion into the skin with your fingertips.",
          "Avoid the eye area, then follow with your serum and moisturiser.")],
     [("Brand", CL), ("Product Name", "Soothing Toning Lotion"), ("Product Type", "Face toner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "Very dry or sensitive skin"),
      ("Best For", "Daily morning and evening routine; especially in cold, drying weather")],
     [("Calms as it cleanses", "removes cleanser residue while soothing tight, reactive skin."),
      ("Alcohol-free comfort", "no drying alcohol, so skin feels soft rather than stripped."),
      ("Less visible redness", "camomile and purple coneflower help skin look calmer."),
      ("Preps for moisture", "leaves skin balanced and ready for your serum and cream.")],
     [("Is it suitable for sensitive skin?", "Yes – it is made for very dry or sensitive skin and is alcohol-free. It does contain fragrance, so patch test first if your skin is very reactive."),
      ("How is it different from Clarins Purifying Toning Lotion?", "Soothing Toning Lotion is for very dry or sensitive skin and focuses on calming and comfort, while the Purifying version is for combination to oily skin and helps reduce shine."),
      ("Can I use it with my fingertips instead of cotton pads?", "Yes. Clarins suggests either sweeping it on with cotton pads or gently tapping it into the skin with your fingertips after cleansing.")],
     "done",
     "Clarins UK official (Soothing Toning Lotion, very dry or sensitive skin; after cleansing apply with cotton pad or tap in with fingertips, avoid eyes) "
     "+ John Lewis (camomile + purple coneflower soothe tightness and redness, microbiota complex with saffron flower; fruity floral scent; two cotton pads over face and neck) "
     "+ Argos (EAN 3380810378801 match; alcohol-free; organic camomile + organic purple coneflower) + Sephora UK (INCI incl. parfum). Consumer-test % not used. "
     "Supplier name 'Soothing Toning Face Lotion' – titled with the official name. Women = supplier.")

# ---------------------------------------------------------------- 6 Clarins Soothing Toning Lotion 400ml (needs review: refill format)
item("Skincare", "3380810378863", "Clarins Soothing Toning Lotion 400ml", CL, "Women", "30.49", 5,
     "Toning Lotion", "400", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [CL, "Women", "Skincare", "Toner", "Toning Lotion", "Dry Skin", "Sensitive Skin", "Large Size"],
     ("Clarins Soothing Toning Lotion 400ml – Very Dry or Sensitive Skin",
      "Shop Clarins Soothing Toning Lotion in the large 400ml size. A gentle, alcohol-free toner for very dry or sensitive skin with camomile and saffron flower."),
     "The big-bottle size of Clarins' gentlest toner – alcohol-free, with camomile and saffron flower for very dry or sensitive skin.",
     "Clarins Soothing Toning Lotion 400ml is the large size of Clarins' toner for women with very dry or reactive skin, ideal if it is already a daily staple. "
     "After cleansing, it removes the last traces of cleanser and impurities while it hydrates, soothes and rebalances, without the tightness a harsher toner can leave. "
     "Chamomile and saffron flower extracts help calm and comfort, while sea water and marine algae are part of a formula designed to keep dry, sensitive skin in balance. "
     "The result is skin that feels soft, supple and comfortable, ready for the rest of your routine.",
     [keys(("Chamomile", "a classic soothing botanical for dry, reactive skin."),
           ("Saffron flower", "part of Clarins' microbiota complex that helps keep skin balanced."),
           ("Sea water and marine algae", "Laminaria and chlorella extracts in a gentle, hydrating base.")),
      how("After cleansing, morning and evening, moisten two cotton pads with the lotion.",
          "Sweep them gently across the face and neck, avoiding the eyes.",
          "Follow with your serum and moisturiser.")],
     [("Brand", CL), ("Product Name", "Soothing Toning Lotion"), ("Product Type", "Face toner – large size"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Women"), ("Skin Type", "Very dry or sensitive skin"),
      ("Best For", "Everyday use; stocking up on a favourite")],
     [("Better value size", "twice the 200ml bottle, so your favourite toner lasts for months."),
      ("Gentle on reactive skin", "an alcohol-free formula made for dry and sensitive complexions."),
      ("Soft, comfortable finish", "skin feels hydrated and supple, never tight."),
      ("Completes the cleanse", "lifts away cleanser residue and preps skin for moisturiser.")],
     [("Is this the same lotion as the 200ml size?", "Yes – it is the same Soothing Toning Lotion for very dry or sensitive skin, in a larger 400ml size."),
      ("How long does a 400ml bottle last?", "Used twice a day on cotton pads, a large bottle typically lasts several months, depending on how much you use each time."),
      ("Does it contain alcohol?", "It is described as alcohol-free, which is why it suits dry and sensitive skin. It does contain fragrance, so patch test first if your skin is very reactive.")],
     "needs-review",
     "NEEDS REVIEW: format – Clarins UK, Boots, John Lewis and Lookfantastic all sell the 400ml as 'Soothing Toning Lotion 400ml Refill'; the supplier name does not say refill. "
     "Titled without 'Refill' and described as the large size; please check the box (refill bottle = no cap/pump?) and add 'Refill' to the title if so. "
     "Facts: Superdrug (EAN 3380810378863 match; 400ml; gentle alcohol-free toner to hydrate, soothe and balance dry and reactive skin; chamomile + saffron flower) "
     "+ Boots (400ml, sensitive skin; INCI sea water, Laminaria digitata, chamomile, Chlorella, saffron flower, parfum; two cotton pads over face and neck after cleanser) + Clarins UK. "
     "Argos lists the EAN with Hydrating Toning Lotion text – not used. Women = supplier.")

# ---------------------------------------------------------------- 7 Bobbi Brown Crushed Oil-Infused Gloss 6ml – Force of Nature
item("Makeup", "0716170235462", "Bobbi Brown Crushed Oil-Infused Gloss 6ml – Force of Nature", BB, "Unisex", "25.99", 2,
     "Lip Gloss", "6", "ml", "lip-gloss", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lip Gloss", "Crushed Oil-Infused Gloss", "Force of Nature", "Pink Brown", "Hydrating"],
     ("Bobbi Brown Crushed Oil-Infused Gloss 6ml – Force of Nature",
      "Shop Bobbi Brown Crushed Oil-Infused Gloss 6ml in Force of Nature, a medium pink-brown. A sheer, high-shine gloss with coffee seed oil and hyaluronic acid."),
     "A cushiony, high-shine gloss in Force of Nature – a medium pink-brown that flatters every day.",
     "Bobbi Brown Crushed Oil-Infused Gloss 6ml in Force of Nature is a sheer, high-shine lip gloss that cares for lips while it adds colour. "
     "Force of Nature is a medium pink-brown – a soft, natural-looking shade that works as a glossy nude on its own or warms up any lipstick underneath. "
     "The smooth, non-sticky formula is infused with a blend of botanical oils, including coffee seed, avocado, kukui and jojoba, plus hyaluronic acid, so lips look fuller and feel comfortable and moisturised.",
     [keys(("Botanical oil blend", "olive, apricot kernel, kukui, avocado, jojoba, coffee seed and castor seed oils help keep lips soft."),
           ("Hyaluronic acid", "helps lips feel hydrated and look smoother."),
           ("Vitamins C and E", "antioxidant care in a comfortable, cushiony gloss.")),
      how("Swipe across bare lips for a sheer, glossy wash of colour.",
          "Layer over lipstick for a multidimensional look.",
          "For a glow, dab a touch onto the tops of the cheekbones.")],
     [("Brand", BB), ("Product Name", "Crushed Oil-Infused Gloss"), ("Shade", "Force of Nature – medium pink-brown"),
      ("Volume", "6ml / 0.2 fl oz"), ("Gender", "Unisex"), ("Finish / Coverage", "High shine / sheer"),
      ("Best For", "Everyday natural looks; all year")],
     [("Your everyday gloss", "a pink-brown nude that suits work, weekends and evenings."),
      ("Shine without stickiness", "a smooth, cushiony formula that feels comfortable all day."),
      ("Lip care built in", "nourishing oils and hyaluronic acid help keep lips soft."),
      ("Multi-use", "wear it alone, over lipstick or as a dewy highlight on the cheekbones.")],
     [("What colour is Force of Nature?", "A medium pink-brown. On its own it gives a sheer, glossy, natural-looking tint that suits most skin tones."),
      ("Is it sticky?", "No. Bobbi Brown designed it to give the shine of a gloss without stickiness, with a smooth, moisturising feel."),
      ("Can I wear it over lipstick?", "Yes – swipe it over any lipstick for extra shine and a more dimensional finish, or wear it alone for a sheer wash of colour.")],
     "done",
     "Bobbi Brown UK official (Crushed Oil-Infused Lip Gloss 6ml; Force of Nature 'A medium pink brown'; high shine, sheer, non-sticky; olive, apricot kernel, kukui, avocado, jojoba, coffee seed, castor seed oils, sodium hyaluronate, vitamin E, vitamin C; swipe on or layer over lipstick; cheekbone glow) "
     "+ Ulta (Force of Nature 'a medium pink brown'; key ingredients hyaluronic acid, coffee seed oil) + John Lewis (Force of Nature, 6ml, not sticky, sheer). "
     "EAN 0716170235462 seen only on eBay (6ml). Taxonomy Lip Gloss (no target-gender metafield).")

# ---------------------------------------------------------------- 8 Bobbi Brown Crushed Oil-Infused Gloss 6ml – Love Letter
item("Makeup", "0716170228952", "Bobbi Brown Crushed Oil-Infused Gloss 6ml – Love Letter", BB, "Unisex", "25.99", 2,
     "Lip Gloss", "6", "ml", "lip-gloss", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lip Gloss", "Crushed Oil-Infused Gloss", "Love Letter", "Bright Rose", "Hydrating"],
     ("Bobbi Brown Crushed Oil-Infused Gloss 6ml – Love Letter",
      "Shop Bobbi Brown Crushed Oil-Infused Gloss 6ml in Love Letter, a sheer bright rose. A glassy, non-sticky lip gloss with nourishing botanical oils."),
     "A glass-like gloss in Love Letter – a sheer, bright rose with a juicy, non-sticky shine.",
     "Bobbi Brown Crushed Oil-Infused Gloss 6ml in Love Letter is a sheer lip gloss with a glass-like sheen and a pop of fresh colour. "
     "Love Letter is a sheer bright rose: a cheerful, romantic pink that brightens the whole face in one swipe. "
     "The cushiony formula is infused with botanical oils such as coffee seed, avocado and jojoba, plus hyaluronic acid, leaving lips glossy, soft and hydrated without any sticky feel.",
     [keys(("Botanical oil blend", "olive, apricot kernel, kukui, avocado, jojoba, coffee seed and castor seed oils nourish and soften."),
           ("Hyaluronic acid", "helps lips feel hydrated and look plumper."),
           ("Vitamin E", "helps keep lips comfortable and smooth.")),
      how("Swipe across bare lips for a sheer, bright rose shine.",
          "Layer over Crushed Lipstick or your favourite lip colour for extra gloss.",
          "Reapply through the day whenever you want a fresh pop of shine.")],
     [("Brand", BB), ("Product Name", "Crushed Oil-Infused Gloss"), ("Shade", "Love Letter – sheer bright rose"),
      ("Volume", "6ml / 0.2 fl oz"), ("Gender", "Unisex"), ("Finish / Coverage", "Glass-like shine / sheer"),
      ("Best For", "Fresh daytime looks, dates and Valentine's Day; spring and summer")],
     [("Instant brightness", "a fresh rose pink that wakes up the whole face."),
      ("Glassy, juicy shine", "a high-impact sheen without the sticky feel."),
      ("Hydration in a gloss", "oils and hyaluronic acid keep lips soft and comfortable."),
      ("Sweet little gift", "a pretty Bobbi Brown treat for anyone who loves a pink lip.")],
     [("What colour is Love Letter?", "A sheer bright rose – a fresh, romantic pink that gives lips a glossy flush of colour rather than full coverage."),
      ("Is it vegetarian and paraben-free?", "Harrods lists the formula as vegetarian, paraben-free and sulphate-free."),
      ("Does it suit everyday wear?", "Yes. Because it is sheer, the bright rose is easy to wear in the daytime, and you can add more layers or wear it over lipstick for evenings.")],
     "done",
     "Bobbi Brown UK official (Crushed Oil-Infused Lip Gloss 6ml; Love Letter 'A sheer bright rose'; oils as Force of Nature; swipe on or layer) "
     "+ Harrods (Love Letter 6ml; sheer finish, glass-like sheen, not sticky; vegetarian, paraben-free, sulphate-free; layer over Crushed Lipstick) "
     "+ Glossybox (Love Letter 6ml; high-impact shine, non-sticky). EAN 0716170228952 seen only on eBay (0.2 oz). Taxonomy Lip Gloss.")

# ---------------------------------------------------------------- 9 Givenchy Gentleman Society Deodorant Stick 75ml (men)
item("Bath & Body", "3274872450646", "Givenchy Gentleman Society Deodorant Stick 75ml", GV, "Men", "31.49", 5,
     "Deodorant Stick", "75", "ml", "deodorant", GPC["personal-care"], {},
     [GV, "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Gentleman Society", "Woody Floral"],
     ("Givenchy Gentleman Society Deodorant Stick 75ml – Men's Deodorant",
      "Shop Givenchy Gentleman Society Deodorant Stick 75ml for men. A soothing, moisturising deodorant scented with sage, narcissus, vetiver and vanilla."),
     "A soothing deodorant stick with the Gentleman Society signature – sage and cardamom, narcissus and vetiver, sandalwood and vanilla.",
     "Givenchy Gentleman Society Deodorant Stick 75ml is a men's soothing deodorant that carries the scent of Gentleman Society Eau de Parfum. "
     "Its richly moisturising formula helps hydrate and comfort the skin while giving a gentle deodorant action and long-lasting freshness. "
     "The scent is woody, floral and aromatic: fresh sage and cardamom, an unexpected heart of narcissus with earthy vetiver, and a smooth base of cedarwood, sandalwood and vanilla. "
     "Wear it alone for a discreet trail, or before the Eau de Parfum to build the same signature through the day.",
     [notes(("Top", "Sage, Cardamom"), ("Heart", "Narcissus, Vetiver"), ("Base", "Cedarwood, Sandalwood, Vanilla")),
      how("Twist up the base of the stick.",
          "Glide over clean, dry underarms.",
          "Avoid broken or irritated skin.")],
     [("Brand", GV), ("Product Name", "Gentleman Society Deodorant Stick"), ("Product Type", "Soothing deodorant stick"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Floral · Aromatic"),
      ("Best For", "Everyday freshness; layering with Gentleman Society Eau de Parfum")],
     [("Kind to skin", "a richly moisturising, soothing formula instead of a harsh spray."),
      ("Signature scent", "the modern woody-floral Gentleman Society trail from the first step of your routine."),
      ("Layering made easy", "pairs with the Eau de Parfum for a fuller, more lasting scent."),
      ("Refined gift", "a designer grooming touch for any Gentleman Society fan.")],
     [("Is it an antiperspirant?", "No. Givenchy describes it as a soothing deodorant with a gentle deodorant action; its listed ingredients contain no aluminium salts, so it is not designed to stop sweating."),
      ("Is it good for sensitive skin?", "It is made to hydrate and soothe, and its ingredient list contains no ethanol. It does contain fragrance, so patch test first if your skin is very sensitive."),
      ("Does it smell like Gentleman Society Eau de Parfum?", "Yes – it shares the same notes of sage, cardamom, narcissus, vetiver, cedarwood, sandalwood and vanilla, so it layers neatly with the fragrance.")],
     "done",
     "Givenchy UK official (Gentleman Society Stick Deodorant – Soothing Deodorant Stick 75ml; hydrate and soothe, gentle deodorant action, long-lasting freshness, richly moisturising; woody floral aromatic; top sage, cardamom / heart narcissus, vetiver / base cedarwood, sandalwood, vanilla) "
     "+ Escentual (75ml stick; same notes; twist and apply to underarm; layer with EDP – 'sweat-resistant' claim not used) "
     "+ Harrods (INCI: no aluminium salts, no alcohol entry). EAN 3274872450646 confirmed on Superdrug (75ml) and Givenchy UK image file names. Men = supplier + sources.")

# ---------------------------------------------------------------- 10 Givenchy Gentleman Society Shower Gel 200ml (men)
item("Bath & Body", "3274872481640", "Givenchy Gentleman Society Shower Gel 200ml", GV, "Men", "32.99", 5,
     "Shower Gel", "200", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     [GV, "Men", "Bath & Body", "Shower Gel", "Body Wash", "Gentleman Society", "Woody Floral"],
     ("Givenchy Gentleman Society Shower Gel 200ml – Men's Body Wash",
      "Shop Givenchy Gentleman Society Shower Gel 200ml for men. A hydrating, foaming body wash scented with sage, cardamom, narcissus, vetiver and vanilla."),
     "A rich, hydrating shower gel scented with Gentleman Society – aromatic sage and cardamom, narcissus and vetiver, creamy sandalwood and vanilla.",
     "Givenchy Gentleman Society Shower Gel 200ml is a men's hydrating shower gel that brings the Gentleman Society signature into the daily shower. "
     "Its rich, foaming texture cleanses and purifies the skin while leaving it feeling soft and comfortable. "
     "As it lathers, the woody, floral and aromatic scent unfolds: fresh sage and cardamom, a heart of narcissus and vetiver, and a warm finish of cedarwood, sandalwood and vanilla. "
     "It is the first step in layering the fragrance, and the bottle uses 50% recycled plastic.",
     [notes(("Top", "Sage, Cardamom"), ("Heart", "Narcissus, Vetiver"), ("Base", "Cedarwood, Sandalwood, Vanilla")),
      how("Lather onto wet skin.",
          "Rinse thoroughly with water.",
          "Follow with Gentleman Society deodorant or Eau de Parfum to layer the scent; avoid contact with the eyes.")],
     [("Brand", GV), ("Product Name", "Gentleman Society Shower Gel"), ("Product Type", "Hydrating shower gel"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Floral · Aromatic"),
      ("Best For", "Daily shower; layering with Gentleman Society Eau de Parfum")],
     [("A designer shower", "the Gentleman Society scent fills the bathroom from the first lather."),
      ("Rich, hydrating foam", "cleanses without leaving skin feeling dry."),
      ("Start your scent layer", "use it before the fragrance for a fuller, smoother trail."),
      ("Thoughtful packaging", "a sleek black bottle made with 50% recycled plastic.")],
     [("What does Gentleman Society shower gel smell like?", "Fresh and aromatic with sage and cardamom, then softly floral and earthy with narcissus and vetiver, finishing warm with cedarwood, sandalwood and vanilla – the same notes as the Eau de Parfum."),
      ("Does it dry out the skin?", "Givenchy describes it as a hydrating shower gel with a rich, foaming texture that leaves skin cleansed and purified rather than stripped."),
      ("Is it a good gift?", "Yes – it is an easy add-on for anyone who wears Gentleman Society, or a stylish everyday treat on its own.")],
     "done",
     "Givenchy UK official (Gentleman Society Shower Gel 200ml; hydrating, rich foaming texture, cleansed and purified; 50% recycled plastic; woody floral aromatic; top sage, cardamom / heart narcissus, vetiver / base cedarwood, sandalwood, vanilla) "
     "+ Superdrug (EAN 3274872481640 match, 200ml; woody-aromatic, lathering softly; cardamom, sage, narcissus, vetiver, vanilla, cedar) "
     "+ Escentual (200ml; lather on skin with water then rinse; layer with EDP – longevity/'four hours' claims and ingredient origins not used). Men = supplier + sources.")

write_outputs()
