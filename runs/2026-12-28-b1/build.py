import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
LC = "Louis Cardin"; MB = "Mercedes-Benz"; MG = "Missguided"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))

MIST_HOW = how("Spray onto clean, dry skin from about 15–20cm, focusing on the neck, wrists and décolletage.",
               "Top up during the day whenever you want a refresh.",
               "Avoid the eyes, face and irritated skin. Flammable until dry.")
CANDLE_HOW = how("On the first burn, let the wax melt right across the surface before blowing it out.",
                 "Trim the wick before each use and place the candle on a heat-resistant surface.",
                 "Never leave a burning candle unattended, and keep it away from children, pets, draughts and anything flammable.")

def mist(bc, title, vendor, price, qty, size, pname, ftags, of, fr, seo, hook, opening, nblocks, family, best, love, faqs, status, note):
    floz = {"250": "8.5 fl oz", "220": "7.4 fl oz"}[size]
    mf = {"product-form": ["Spray"], "dispenser-type": ["Spray"]}
    if of: mf["olfactory-family"] = of
    if fr: mf["fragrance"] = fr
    item("Bath & Body", bc, title, vendor, "Women", price, qty, "Body Mist", size, "ml", "body-mist", GPC["fragrance"], mf,
         [vendor, "Women", "Bath & Body", "Body Mist", pname] + ftags, seo, hook, opening, nblocks + [MIST_HOW],
         [("Brand", vendor), ("Product Name", pname + " Body Mist"), ("Product Type", "Body fragrance mist"),
          ("Volume", f"{size}ml / {floz}"), ("Gender", "Women"), ("Fragrance Family", family), ("Best For", best)],
         love, faqs, status, note)

# ---------------------------------------------------------------- 1 Louis Cardin Pink Sapphire Body Mist 250ml (needs-review)
mist("6299800204808", "Louis Cardin Pink Sapphire Body Mist 250ml", LC, "15.99", 1, "250", "Pink Sapphire", ["Floral", "Fresh"],
     ["Floral", "Fresh"], ["Floral", "Fresh"],
     ("Louis Cardin Pink Sapphire Body Mist 250ml | Women's Floral",
      "Shop Louis Cardin Pink Sapphire Body Mist 250ml for women, a light, sparkling floral-fresh mist for day and evening. Free UK delivery over £40."),
     "A light, sparkling body mist with a fresh, floral character – an easy spritz of brightness for any time of day.",
     "Louis Cardin Pink Sapphire Body Mist 250ml is a women's body mist that wraps the skin in a luminous, sparkling veil of fragrance. "
     "It opens bright and fresh, then settles into a soft floral glow that feels clean and pretty rather than heavy. "
     "Lighter than a perfume, it is made to be sprayed generously – after a shower, before heading out or as a quick refresh during the day – "
     "and the 250ml bottle gives you plenty to enjoy.",
     [], "Floral · Fresh", "Day and evening wear, all year round",
     [("Sparkling and light", "a fresh floral veil that lifts your mood without overpowering."),
      ("Day-to-evening", "soft enough for the office, pretty enough for a night out."),
      ("Generous 250ml", "a big bottle you can spray freely from head to toe."),
      ("Easy gift", "an affordable treat for anyone who loves fresh, feminine scents.")],
     [("What does Pink Sapphire Body Mist smell like?", "Bright, fresh and floral – a light, sparkling scent that feels clean and feminine."),
      ("Is a body mist different from a perfume?", "Yes. A body mist is lighter, so it is ideal for spraying generously and topping up through the day; for a longer-lasting scent, choose an eau de parfum."),
      ("Can I wear it in the evening?", "Yes. It is light enough for daytime and pretty enough for evenings out – simply re-spritz before you go.")],
     "needs-review",
     "NEEDS REVIEW: notes from one source only, so no notes listed. EAN 6299800204808 + 250ml body mist + women + 'luminous, sparkling veil', day and evening = Superdrug (top notes pink grapefruit, pear, raspberry, black currant; heart/base cut off – single source, not used). "
     "EAN + 250ml = Qogita. 'Floral and fresh', women = Cosmetify. EDP sources (ScentVerdict, TJ Hughes) give different notes – not used. Supplier gender Women kept.")

# ---------------------------------------------------------------- 2 Louis Cardin Rose Vanilla Body Mist 250ml
mist("6299800205225", "Louis Cardin Rose Vanilla Body Mist 250ml", LC, "15.99", 1, "250", "Rose Vanilla", ["Floral", "Sweet", "Rose", "Vanilla"],
     ["Floral", "Musky"], ["Rose", "Vanilla"],
     ("Louis Cardin Rose Vanilla Body Mist 250ml | Women's Rose",
      "Shop Louis Cardin Rose Vanilla Body Mist 250ml for women, a soft, powdery body mist of velvety rose, creamy vanilla and musk. Free UK delivery over £40."),
     "A soft, sweet and powdery mist – velvety rose wrapped in creamy vanilla and a gentle touch of musk.",
     "Louis Cardin Rose Vanilla Body Mist 250ml is a women's body mist that does exactly what its name promises: it pairs a velvety rose accord with creamy, whipped vanilla. "
     "The vanilla opens soft and sweet, then the rose comes through, gentle and romantic, before a light musk leaves a powdery, comforting trail on the skin. "
     "It is light and easy to wear, never heavy or sticky, and the 250ml bottle means you can mist it on as often as you like.",
     [notes(("Key notes", "Rose, Vanilla, Musk"))], "Floral · Sweet · Musky", "Everyday wear and cosy evenings, all year round",
     [("Rose meets vanilla", "a romantic floral softened by a creamy, comforting sweetness."),
      ("Light, non-sticky feel", "sprays on fine and dries without residue."),
      ("Big 250ml bottle", "plenty to spritz from head to toe and top up through the day."),
      ("Lovely little gift", "a sweet, feminine scent at a friendly price.")],
     [("What does Rose Vanilla smell like?", "Soft and powdery: creamy vanilla and velvety rose, finished with a light musk."),
      ("Is it too sweet for everyday wear?", "No – it is a light mist, so the sweetness stays soft and comforting rather than heavy, making it easy to wear every day."),
      ("Can I layer it with a perfume?", "Yes. Its rose-vanilla character sits nicely under floral or vanilla perfumes; spray the mist first, then your fragrance.")],
     "done",
     "EAN 6299800205225 + 250ml body mist + women + sweet, light, powdery, creamy vanilla and velvety rose; notes coconut, musk, rose, vanilla = Anabis (page title Body Mist 250ml; URL says EdP). "
     "EAN + 250ml = Qogita. Soft rose with warm vanilla, not heavy or sticky, families floral/sweet/musk, women = Cosmetify. Agreed notes shown: rose, vanilla, musk (coconut Anabis only – left out). "
     "Anabis 175ml Rose Vanilla has another EAN (6299800202446) – not this item. Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Louis Cardin Timeless Dreams Body Mist 250ml (needs-review, general)
mist("6299800205218", "Louis Cardin Timeless Dreams Body Mist 250ml", LC, "15.99", 1, "250", "Timeless Dreams", [],
     [], [],
     ("Louis Cardin Timeless Dreams Body Mist 250ml | Women's Mist",
      "Shop Louis Cardin Timeless Dreams Body Mist 250ml for women, a lightweight everyday body mist to refresh and scent your skin. Free UK delivery over £40."),
     "A lightweight everyday body mist – a soft, easy spritz of fragrance to lift your routine.",
     "Louis Cardin Timeless Dreams Body Mist 250ml is a women's body mist designed to bring a little everyday luxury to your routine. "
     "Light and airy on the skin, it is made for spraying generously after a shower, before you head out or whenever you want a quick refresh. "
     "The convenient spray bottle holds a generous 250ml, so it is easy to keep on your dressing table and enjoy every day.",
     [], "Soft · Everyday", "Everyday wear, all year round",
     [("Lightweight feel", "a fine mist that feels fresh and airy, never heavy."),
      ("Everyday treat", "an easy way to scent your skin from morning to evening."),
      ("Generous 250ml", "plenty to spray freely and top up through the day.")],
     [("How is a body mist different from a perfume?", "A body mist is lighter, so you can spray it more generously and reapply during the day; it gives a soft scent rather than the depth of an eau de parfum."),
      ("When should I use it?", "After a shower or bath on clean, dry skin, and whenever you want a refresh – it is light enough for any time of day."),
      ("Is it a good gift?", "Yes – a pretty, affordable body mist makes an easy present or stocking filler.")],
     "needs-review",
     "NEEDS REVIEW: no notes from 2 sources – description kept general. EAN 6299800205218 + 250ml body mist = Qogita (no gender). "
     "Cosmetify: 250ml body mist, women, lightweight, 'elevate your everyday routine', families floral, woody, sweet, musk (single source – not used); no EDP of this name found. Supplier gender Women kept.")

# ---------------------------------------------------------------- 4/5 Mercedes-Benz candles (needs-review: brand page only)
def candle(bc, pname, title, ftags, seo, hook, opening, family, love, faqs, note):
    item("Bath & Body", bc, title, MB, "Unisex", "26.99", 5, "Candle", "180", "g", "candle", GPC["candle"], {},
         [MB, "Unisex", "Bath & Body", "Scented Candle", pname] + ftags, seo, hook, opening, [CANDLE_HOW],
         [("Brand", MB), ("Product Name", pname + " Scented Candle"), ("Product Type", "Scented candle"),
          ("Weight", "180g / 6.3 oz"), ("Gender", "Unisex"), ("Scent Family", family), ("Best For", "Relaxing evenings at home and gifting, all year round")],
         love, faqs, "needs-review", note)

candle("3595471024640", "Lilac Vanilla", "Mercedes-Benz Lilac Vanilla Scented Candle 180g", ["Floral", "Sweet"],
       ("Mercedes-Benz Lilac Vanilla Scented Candle 180g | Floral",
        "Shop the Mercedes-Benz Lilac Vanilla Scented Candle 180g, a soft floral home fragrance where lilac meets warm vanilla. Free UK delivery over £40."),
       "A soft, floral home fragrance where delicate lilac meets warm, comforting vanilla.",
       "The Mercedes-Benz Lilac Vanilla Scented Candle 180g brings the elegance of the Mercedes-Benz fragrance house into your home. "
       "As it burns, the gentle, powdery floral character of lilac fills the room, softened by a warm, creamy vanilla that makes the scent feel cosy and inviting. "
       "It is a calm, refined candle for unwinding in the evening and a stylish gift for anyone who loves the brand.",
       "Floral · Sweet",
       [("Soft and inviting", "floral lilac and warm vanilla create a calm, cosy atmosphere."),
        ("Designer home fragrance", "the style of Mercedes-Benz, made for your living space."),
        ("Thoughtful gift", "a refined present for car lovers and candle lovers alike.")],
       [("What does the Lilac Vanilla candle smell like?", "Gently floral and powdery from the lilac, rounded off with a soft, warm vanilla."),
        ("Which room is it best for?", "Its soft floral scent suits living rooms and bedrooms, especially for relaxing evenings."),
        ("Is it a good gift for a Mercedes-Benz fan?", "Yes – a scented candle from the Mercedes-Benz fragrance range is an elegant, unexpected present for fans of the brand.")],
       "NEEDS REVIEW: only one source found – Mercedes-Benz Parfums (parfums.mercedes-benz.com/en/products/bougie-lilac-vanilla; no EAN shown; e-shop closing, out of stock): 180g; heliotrope, violet and lilac with vanilla, amber, musk, cedar "
       "(olfactory notes violet leaves, cedar wood, vanilla); 100% dye-free vegetable wax, cotton wicks; burn time up to 35 hours; allergy + aquatic-life warnings. "
       "No second source and no EAN match, so only lilac + vanilla (the name) are used and wax / burn time are left out – check the box. Supplier gender Unisex kept. Brand written Mercedes-Benz (supplier 'Mercedes Benz').")

candle("3595471024626", "Sandalwood", "Mercedes-Benz Sandalwood Scented Candle 180g", ["Woody"],
       ("Mercedes-Benz Sandalwood Scented Candle 180g | Woody Candle",
        "Shop the Mercedes-Benz Sandalwood Scented Candle 180g, a warm, woody home fragrance built around creamy sandalwood. Free UK delivery over £40."),
       "A warm, woody home fragrance built around smooth, creamy sandalwood.",
       "The Mercedes-Benz Sandalwood Scented Candle 180g brings the refined style of the Mercedes-Benz fragrance house into your home. "
       "Once lit, it fills the room with the soft, creamy warmth of sandalwood – a calm, enveloping woody scent that feels grounding and sophisticated. "
       "It is ideal for slowing down after a long day, setting a relaxed mood for guests, or giving as a stylish present.",
       "Woody · Warm",
       [("Warm and grounding", "creamy sandalwood creates a calm, comforting atmosphere."),
        ("Understated luxury", "a woody scent that suits modern and classic interiors alike."),
        ("Ready-made gift", "an elegant present for fans of Mercedes-Benz and of woody scents.")],
       [("What does the Sandalwood candle smell like?", "Warm, smooth and woody, with the soft creaminess sandalwood is known for."),
        ("Is it a masculine scent?", "Sandalwood is a classic woody note that both men and women enjoy, so the candle suits any home."),
        ("When is it best to light it?", "Its warm, woody character is especially cosy on autumn and winter evenings, but it works well all year round.")],
       "NEEDS REVIEW: only one source found – Mercedes-Benz Parfums (parfums.mercedes-benz.com/en/products/bougie-sandalwood; no EAN shown): 180g; 'gourmand and amber scented', Sri Lankan sandalwood and pepper with musk, tonka, cedar "
       "(olfactory notes pink pepper, rose, sandalwood); dye-free vegetable wax, cotton wicks; up to 35 hours. No second source / EAN match, so only sandalwood (the name) is used; wax and burn time left out – check the box. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Missguided Babe Heat Body Mist 220ml (needs-review)
mist("5056528405365", "Missguided Babe Heat Body Mist 220ml", MG, "19.49", 5, "220", "Babe Heat", ["Fruity", "Floral"],
     ["Fruity", "Floral"], ["Fruity", "Floral"],
     ("Missguided Babe Heat Body Mist 220ml | Women's Fruity Floral",
      "Shop Missguided Babe Heat Body Mist 220ml for women, a light, fruity-floral body mist with a playful, sunny character. Free UK delivery over £40."),
     "A playful, sunny body mist with a juicy fruity-floral character – light enough to spray all day.",
     "Missguided Babe Heat Body Mist 220ml is a women's body mist that captures the fun, fruity-floral mood of the Babe Heat scent in a lighter, easy-to-wear spray. "
     "It feels bright and sunny on the skin, with a soft floral warmth that keeps it pretty rather than sharp. "
     "Lightweight and non-sticky, it is made for generous spritzing after a shower, before a night out or as a quick top-up whenever you need it.",
     [], "Fruity · Floral", "Summer days, holidays and nights out",
     [("Fun and fruity", "a sunny, playful scent that suits a holiday mood."),
      ("Lightweight wear", "a non-sticky mist you can spray from head to toe."),
      ("Pairs with Babe Heat", "the mist version of the Missguided Babe Heat scent."),
      ("Big 220ml bottle", "plenty to share, travel with and top up through the day.")],
     [("What does Babe Heat Body Mist smell like?", "Bright, juicy and fruity-floral, with a warm, feel-good character."),
      ("Is it the same scent as Babe Heat Eau de Parfum?", "It carries the Babe Heat scent in a lighter mist form – a softer, more casual way to wear it, ideal for topping up."),
      ("Is it good for summer?", "Yes. Its fruity, sunny feel makes it a great choice for warm days, holidays and festivals.")],
     "needs-review",
     "NEEDS REVIEW: only one source for the mist – McGrocer (Superdrug reseller): 220ml body mist, fruity-floral, Tequila Sunrise top notes with coconut and pear accords, lightweight, non-sticky. EAN 5056528405365 not found online. "
     "Babe Heat EDP (Superdrug, The Perfume Shop) also Tequila Sunrise, coconut, pear – EDP only, so no notes listed. Vegan claim is EDP only – not used. Supplier stockfile lists 2 EANs (5056528405365, 5056528425110). Supplier gender Women kept.")

# ---------------------------------------------------------------- 7 Missguided Babe Night Body Mist 220ml
mist("5056528425073", "Missguided Babe Night Body Mist 220ml", MG, "17.49", 5, "220", "Babe Night", ["Floral", "Fruity", "Vanilla"],
     ["Floral", "Fruity", "Musky"], ["Floral", "Fruity", "Vanilla", "Jasmine"],
     ("Missguided Babe Night Body Mist 220ml | Women's Warm Floral",
      "Shop Missguided Babe Night Body Mist 220ml for women, a warm floral mist with orange, green apple, jasmine and vanilla. Free UK delivery over £40."),
     "A warm, sweet floral mist – zesty orange and green apple, a jasmine heart and a soft, musky vanilla finish.",
     "Missguided Babe Night Body Mist 220ml is a women's body mist with a warm floral character that takes you easily from day into evening. "
     "It opens fresh and fruity with orange, crisp green apple and lemon, then a heart of orange blossom and jasmine is lifted by a little pink pepper. "
     "As it settles, vanilla, patchouli, cedar and musk give the mist a sweet, cosy warmth that lingers softly on the skin – just right for getting ready to go out.",
     [notes(("Top", "Orange, Green Apple, Lemon"), ("Heart", "Orange Blossom, Pink Pepper, Jasmine"), ("Base", "Vanilla, Patchouli, Cedar, Musk"))],
     "Floral · Fruity · Musky", "Evenings, nights out and cooler months",
     [("Day to night", "fresh fruit at the start, warm musky vanilla by the evening."),
      ("Getting-ready essential", "spritz on before a night out for a sweet, confident trail."),
      ("Light and easy", "a body mist you can reapply whenever you like."),
      ("Generous 220ml", "a big bottle at a friendly price.")],
     [("What does Babe Night smell like?", "Sweet and warm: juicy orange and green apple, a floral heart of orange blossom and jasmine, and a cosy base of vanilla and musk."),
      ("Is Babe Night good for the evening?", "Yes – its warm vanilla-musk base was made for nights out, while the fruity opening keeps it fresh enough for daytime too."),
      ("How do I make the scent last longer?", "Spray onto moisturised skin and over the pulse points, then top up during the evening – body mists are lighter than perfume, so reapplying is part of the fun.")],
     "done",
     "EAN 5056528425073 + 220ml body mist + women + 'warm floral' + notes orange, green apple, lemon / orange blossom, pink pepper, jasmine / vanilla, patchouli, cedar, musk = Superdrug (marketplace seller Lazeco, no longer available). "
     "Cosmetify: same notes, women, sweet fruity-to-musky, day into evening. Supplier gender Women kept.")

# ---------------------------------------------------------------- 8 Missguided Babe Spirit Body Mist 220ml
mist("5056528417115", "Missguided Babe Spirit Body Mist 220ml", MG, "17.49", 5, "220", "Babe Spirit", ["Fruity", "Floral", "Sweet"],
     ["Fruity", "Floral", "Musky"], ["Fruity", "Floral", "Fresh"],
     ("Missguided Babe Spirit Body Mist 220ml | Women's Fruity Mist",
      "Shop Missguided Babe Spirit Body Mist 220ml for women, a fresh fruity-floral mist of freesia, watermelon, candy floss and musk. Free UK delivery over £40."),
     "A fresh, playful fruity-floral mist – freesia, juicy watermelon and candy floss over soft white musk.",
     "Missguided Babe Spirit Body Mist 220ml is a light, all-over women's body mist that leaves a fresh, fruity-floral trail. "
     "It opens with freesia, juicy watermelon and a sugary hint of candy floss, then moves into a green floral heart that keeps it bright and breezy. "
     "The dry-down is soft and sweet, with white musk, gentle woods and spun sugar – easy to wear every day and simple to layer.",
     [notes(("Top", "Freesia, Watermelon, Candy Floss"), ("Heart", "Green Floral Accord"), ("Base", "White Musk, Woods, Spun Sugar"))],
     "Fruity · Floral · Sweet", "Everyday wear, warm weather and holidays",
     [("Fresh and juicy", "watermelon and freesia make it bright and uplifting."),
      ("Sweet, soft finish", "candy floss and spun sugar over white musk feel cosy and fun."),
      ("Easy to layer", "light enough to wear alone or under your favourite perfume."),
      ("Holiday-ready", "a breezy scent for sunny days, beach bags and festivals.")],
     [("What does Babe Spirit smell like?", "Fresh and sweet: juicy watermelon and freesia with a touch of candy floss, settling into soft white musk and spun sugar."),
      ("Is it a good warm-weather scent?", "Yes – its fresh, fruity character is ideal for spring and summer, holidays and everyday wear."),
      ("How should I use a body mist?", "Spritz it all over the body whenever you want a burst of fragrance, and top up through the day.")],
     "done",
     "EAN 5056528417115 + 220ml body mist + women + light all-over mist, fresh fruity-floral trail + notes freesia, watermelon, candy floss / green floral accord / white musk, woods, spun sugar = Superdrug (Lazeco marketplace, no longer available). "
     "Cosmetify: same notes, women, everyday + warm-weather wear, easy to layer, 'spritz over the body'. Supplier stockfile lists 2 EANs (5056528417115, 5056528417153). Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 Molton Brown Delicious Rhubarb & Rose Bath & Shower Gel 300ml
item("Bath & Body", "5030805002881", "Molton Brown Delicious Rhubarb & Rose Bath & Shower Gel 300ml", "Molton Brown", "Women", "28.99", 5,
     "Shower Gel", "300", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     ["Molton Brown", "Women", "Bath & Body", "Shower Gel", "Bath & Shower Gel", "Delicious Rhubarb & Rose", "Fruity", "Floral"],
     ("Molton Brown Delicious Rhubarb & Rose Shower Gel 300ml",
      "Shop Molton Brown Delicious Rhubarb & Rose Bath & Shower Gel 300ml, a fruity floral gel of rhubarb leaf, rose, grapefruit and vanilla. Free UK delivery."),
     "A tart, fizzy and floral bath and shower gel – rhubarb leaf and rose lifted by grapefruit and softened with creamy vanilla.",
     "Molton Brown Delicious Rhubarb & Rose Bath & Shower Gel 300ml is a paraben-free, fragranced body wash that turns your shower or bath into a little treat. "
     "It opens with a zesty sparkle of grapefruit, yuzu and lemongrass, before tart rhubarb leaf and rose bloom with a cool touch of spearmint. "
     "As you rinse, a soft, sweet base of vanilla, musk and spun sugar lingers on the skin, giving this fruity floral its delicious, gourmand edge. "
     "Use it in the shower for a rich lather, or pour it under running water for a fragrant bath.",
     [notes(("Top", "Grapefruit, Yuzu, Lemongrass"), ("Heart", "Rhubarb Leaf, Rose, Spearmint"), ("Base", "Vanilla, Musk, Spun Sugar")),
      how("In the shower, massage onto wet skin and work into a rich foam, then rinse.",
          "For a bath, pour under warm running water.",
          "For external use only. Avoid contact with the eyes; if this happens, rinse well with water.")],
     [("Brand", "Molton Brown"), ("Product Name", "Delicious Rhubarb & Rose Bath & Shower Gel"), ("Product Type", "Bath and shower gel"),
      ("Volume", "300ml / 10 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Gourmand"), ("Best For", "Daily showers and relaxing baths, spring and summer especially")],
     [("Two ways to use", "a rich shower lather or a fragrant bubble bath from one bottle."),
      ("Tart, sweet and floral", "rhubarb and rose with a fizzy citrus lift and a creamy vanilla finish."),
      ("Paraben-free formula", "a fragranced wash you can enjoy every day."),
      ("Gift-worthy", "a Molton Brown classic that makes a lovely present.")],
     [("What does Delicious Rhubarb & Rose smell like?", "Tart and juicy rhubarb leaf with rose and a fizzy burst of grapefruit, softened by creamy vanilla and musk."),
      ("Can I use it as a bubble bath?", "Yes – it is a bath and shower gel, so you can lather it in the shower or pour it under running water for a fragrant bath."),
      ("Does it match other products in the range?", "Yes. Delicious Rhubarb & Rose is also available as an eau de toilette, body lotion and hand wash, so you can layer the scent.")],
     "done",
     "300ml bath & shower gel; notes grapefruit, yuzu, lemongrass / rhubarb leaf, rose, spearmint / vanilla, musk, spun sugar; paraben-free; lather or pour into bath = John Lewis + Selfridges (both agree). "
     "Gourmand, fruity floral = John Lewis. Vegan / cruelty-free / gluten-free = Selfridges only – not used. EAN 5030805002881 not found online. Niche Beauty lists different notes (data error) – not used. "
     "Neither source gives a gender; supplier gender Women kept. Range items (EDT, body lotion, hand lotion, hand wash) already on the website.")

# ---------------------------------------------------------------- 10 Mont Blanc Explorer Extreme Deodorant Stick 75g
item("Bath & Body", "3386460153775", "Mont Blanc Explorer Extreme Deodorant Stick 75g", "Mont Blanc", "Men", "22.49", 5,
     "Deodorant Stick", "75", "g", "deodorant", GPC["personal-care"], {},
     ["Mont Blanc", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Explorer Extreme", "Woody", "Leather"],
     ("Mont Blanc Explorer Extreme Deodorant Stick 75g | Men's",
      "Shop Mont Blanc Explorer Extreme Deodorant Stick 75g for men, a long-lasting deodorant with bergamot, vetiver, patchouli, amber and leather."),
     "An intense, woody-leather deodorant for men – fresh bergamot over vetiver, patchouli, amber and leather.",
     "Mont Blanc Explorer Extreme Deodorant Stick 75g is a men's deodorant that carries the bold, intensely masculine scent of Explorer Extreme into your daily routine. "
     "It starts with a fresh lift of bergamot, then deepens into earthy vetiver and patchouli. "
     "The finish is warm and rugged, with amber and a smooth leather note that gives the Extreme edition its depth. "
     "The solid stick glides on easily for long-lasting freshness through the day.",
     [notes(("Key notes", "Bergamot, Vetiver, Patchouli, Amber, Leather")),
      how("Apply a few strokes to clean, dry underarms.", "Allow a moment to dry before dressing.",
          "Do not use on irritated or broken skin. For external use only.")],
     [("Brand", "Mont Blanc"), ("Product Name", "Explorer Extreme Deodorant Stick"), ("Product Type", "Deodorant stick"),
      ("Weight", "75g / 2.6 oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Leather · Amber"), ("Best For", "Daily wear, work and travel, all year round")],
     [("Bold and masculine", "the intense woody-leather signature of Explorer Extreme."),
      ("Long-lasting freshness", "keeps you feeling fresh through the day."),
      ("Layers with the fragrance", "wear it with Explorer Extreme Parfum for a seamless scent."),
      ("Neat stick format", "no spray, no mess – easy to pack for the gym or travel.")],
     [("What does Explorer Extreme smell like?", "Fresh bergamot first, then earthy vetiver and patchouli, finishing warm and rugged with amber and leather."),
      ("Is it an antiperspirant?", "It is sold as a deodorant for long-lasting freshness; it is not described as an antiperspirant."),
      ("Can I wear it with Explorer Extreme Parfum?", "Yes – it shares the Explorer Extreme scent, so it layers naturally with the parfum for a fuller, longer-lasting trail.")],
     "done",
     "EAN 3386460153775 + 75g deodorant stick + notes bergamot, patchouli, amber, leather = Glam4u (also INCI, apply to clean dry underarms, do not use on irritated skin). EAN in GTIN = Galaxus (men, long-lasting, Made in France; title says 136g, text 75g). "
     "Lyko + Notino (75g, men): bergamot, vetiver, patchouli, amber, leather (+ clary sage Lyko only). Shown: notes 2+ sources agree on. Alcohol-free NOT claimed (sources conflict). Supplier gender Men kept.")

write_outputs()
