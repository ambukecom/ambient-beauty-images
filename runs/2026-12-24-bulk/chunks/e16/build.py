import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e16"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
PJ, PS = "Pepe Jeans", "Paul Smith"
BROCH = "Pepe Jeans perfume brochure (view.ceros.com/avalon/pepe-jeans-perfumes-en)"

# ---------------------------------------------------------------- 1 Paul Smith Women EDP 100ml
frag(bc="3386469115507", vendor=PS, title="Paul Smith Women Eau de Parfum 100ml", gender="Women", size="100", price="33.99", qty=5,
     pyr=[("Top", "Bergamot, Clementine, Mandarin, Blackcurrant, Pear Leaf, Pink Pepper"),
          ("Heart", "Freesia, Lily of the Valley, Geranium, Green Tea, Rose"),
          ("Base", "Cedar, Patchouli, Vetiver, Tonka Bean")],
     family="Floral · Fruity · Woody", best_for="Everyday wear, the office and daytime plans – spring and summer especially",
     hook="A fresh, modern floral with a fruity sparkle – blackcurrant and pink pepper, a heart of freesia and green tea, and a soft cedar finish.",
     opening="Paul Smith Women Eau de Parfum 100ml is the designer's signature floral fragrance for women, first launched in 2000. "
             "It opens bright and juicy with bergamot, clementine and mandarin, given a crisp, green edge by blackcurrant, pear leaf and a pinch of pink pepper. "
             "The heart is airy and clean: freesia and lily of the valley meet geranium, rose and a cool thread of green tea. "
             "It dries down to a quietly warm base of cedar, patchouli, vetiver and tonka bean that keeps the flowers polished rather than sweet. "
             "As an eau de parfum it has a little more depth and staying power than a light cologne, while still feeling easy to wear.",
     love=[("Understated British style", "a clean, grown-up floral that suits Paul Smith's modern, effortless look."),
           ("Fresh but not fleeting", "the woody base gives the bright citrus and flowers a softly lingering finish."),
           ("An everyday signature", "light enough for the office, polished enough for lunches and weekends away."),
           ("A generous 100ml", "a large bottle for anyone who reaches for it every day.")],
     faqs=[("What does Paul Smith Women smell like?", "Fresh and gently fruity at first, then a clean, airy bouquet of freesia, lily of the valley and rose with a hint of green tea, settling into soft woods."),
           ("Is it a sweet fragrance?", "Not especially. Blackcurrant and pear add juiciness, but the green tea, pink pepper and cedar keep it crisp and balanced rather than sugary."),
           ("Is it suitable for the office?", "Yes. Its clean, airy florals and soft woody base are polished and understated, so it sits comfortably in close quarters and works from morning to evening.")],
     note="EAN 3386469115507 = Argos (Paul Smith Women EDP 100ml) + Superdrug marketplace (Paul Smith Women EDP Spray 100ml). EDP 100ml = Argos + Superdrug + Lookfantastic + Tesco. "
          "Notes = Argos + McGrocer (identical pyramid) with Cosmetify agreeing on bergamot, blackcurrant, pear, freesia, lily of the valley, rose, patchouli, vetiver, cedar. "
          "Superdrug gives a shorter, different pyramid (pink pepper, green tea / rose, jasmine / cedar, musk) – majority used; Parfumo lists a different (2004?) pyramid – ignored. "
          "Floral = Argos + McGrocer; fruity/woody = Cosmetify note groups. 2000 = Argos + McGrocer. Title uses retail name 'Women' (supplier 'Woman'). Women = supplier + sources.",
     seo_t="Paul Smith Women Eau de Parfum 100ml – Women's Fresh Floral",
     seo_d="Shop Paul Smith Women 100ml Eau de Parfum for women. A fresh, modern floral with blackcurrant, freesia, green tea and cedar. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Fresh", "Rose"], pname="Paul Smith Women Eau de Parfum")

# ---------------------------------------------------------------- 2 Addictive For Her EDP 80ml
frag(bc="8436611101126", vendor=PJ, title="Pepe Jeans Addictive For Her Eau de Parfum 80ml", gender="Women", size="80", price="30.49", qty=5,
     pyr=[("Top", "Pear, Mango, Bergamot"), ("Heart", "Orange Blossom, Gardenia, Amber"), ("Base", "Sandalwood, Milk Musk, Cedarwood")],
     family="Fruity · Floral · Woody", best_for="Day-to-night wear, dates and evenings out – all year round",
     hook="A creamy, fruity floral – juicy pear and mango, a heart of orange blossom and gardenia, and a soft milky-musk finish.",
     opening="Pepe Jeans Addictive For Her Eau de Parfum 80ml is a modern women's fragrance from the cocktail-inspired Addictive duo. "
             "It opens with a bright, juicy mix of pear, mango and bergamot. "
             "The heart turns feminine and floral with orange blossom and gardenia, warmed by a touch of amber. "
             "It settles on a smooth, creamy base of sandalwood, milk musk and cedarwood – the soft, skin-like warmth that makes the scent so moreish and lives up to the 'Addictive' name. "
             "As an eau de parfum, it is made to stay with you from day into evening.",
     love=[("Fruity, creamy, easy to love", "the fresh fruit opening melts into a soft, comforting musk that people tend to reach for again and again."),
           ("Day to night", "light enough for daytime yet warm enough for evenings out."),
           ("Cocktail-inspired bottle", "a dusty-rose bottle that looks lovely on a dressing table."),
           ("A great-value gift", "a stylish 80ml eau de parfum for anyone who loves sweet, feminine scents.")],
     faqs=[("What does Addictive For Her smell like?", "Juicy and bright at first with pear and mango, then softly floral with orange blossom and gardenia, drying down to a creamy, milky musk with sandalwood."),
           ("Is it the same as Addictive Indulgence For Her?", "No. Addictive Indulgence For Her is a separate, more gourmand fragrance with chocolate, coffee and vanilla. This is the original Addictive For Her."),
           ("Is it a good match for Addictive For Him?", "Yes. The two were created as a pair, so they make a natural his-and-hers gift.")],
     note="EAN 8436611101126 not found on any retailer page (Addictive For Him 8436611101119 appears on Primor, consecutive code). Addictive For Her EDP 80ml = Druni + Cosmetify (50/80ml). "
          "Notes = Druni + Pepe Jeans brochure (pear, mango, bergamot / orange blossom, gardenia, amber / sandalwood, milk musk, cedarwood). "
          "Fruity/floral/woody = Cosmetify note groups; 'fruity, creamy' = Druni. Dusty-rose bottle + his/hers pair = brochure; powder-pink = Druni. Alcohol-free claim (brochure only) left out. "
          "Indulgence notes = brochure. Women = supplier + sources.",
     seo_t="Pepe Jeans Addictive For Her Eau de Parfum 80ml – Fruity Floral",
     seo_d="Shop Pepe Jeans Addictive For Her 80ml Eau de Parfum for women. A creamy fruity floral with pear, mango, gardenia and musk. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Sandalwood"], pname="Addictive For Her Eau de Parfum")

# ---------------------------------------------------------------- 3 Addictive For Him EDP 100ml
frag(bc="8436611101119", vendor=PJ, title="Pepe Jeans Addictive For Him Eau de Parfum 100ml", gender="Men", size="100", price="30.49", qty=5,
     pyr=[("Top", "Grapefruit, Sage, Cinnamon"), ("Heart", "Lavender, Geranium, Leather"), ("Base", "Ambergris, Oakmoss, Tonka Bean")],
     family="Woody · Oriental · Aromatic", best_for="Evenings, nights out and cooler days – autumn and winter especially",
     hook="A warm, aromatic woody scent – zesty grapefruit and cinnamon, lavender and leather, and a smooth tonka-oakmoss base.",
     opening="Pepe Jeans Addictive For Him Eau de Parfum 100ml is a woody oriental fragrance for men, presented in a deep blue bottle shaped like a cocktail shaker. "
             "It opens with a sharp twist of grapefruit, softened by aromatic sage and a warm spark of cinnamon. "
             "The heart brings together lavender and geranium with a supple leather accord, giving it a confident, masculine character. "
             "It dries down on ambergris, oakmoss and tonka bean – the sweet, warm tonka is what makes the trail so 'addictive'. "
             "The formula is alcohol-free and, as an eau de parfum, built for a lasting presence.",
     love=[("Warm with a fresh edge", "grapefruit and sage keep the spicy leather heart lively and modern."),
           ("Alcohol-free formula", "a different take on an eau de parfum, made without alcohol."),
           ("Cocktail-shaker bottle", "a polished, deep blue flacon with real shelf appeal."),
           ("Generous 100ml", "plenty of fragrance for a signature evening scent – and an easy gift.")],
     faqs=[("What does Addictive For Him smell like?", "Fresh and spicy at first with grapefruit and cinnamon, then aromatic lavender and soft leather, finishing warm and slightly sweet with tonka and ambergris."),
           ("What does alcohol-free mean for the fragrance?", "Pepe Jeans makes it without alcohol, so it is a softer-feeling formula on the skin; spray it as you would any eau de parfum."),
           ("Is it the same as Addictive Indulgence For Him?", "No. Addictive Indulgence For Him is a separate, gourmand fragrance with chestnut, vanilla and cocoa. This is the original Addictive For Him.")],
     note="EAN 8436611101119 = Primor product images (Addictive For Him EDP); Kruidvat NL lists Addictive For Him EDP 100ml. 100ml = Kruidvat + Cosmetify. "
          "Notes = Primor + ScentVerdict + Pepe Jeans brochure (identical; Primor also repeats leather in base). Woody oriental = Primor; woody/spicy/leather = Cosmetify. "
          "Alcohol-free + cocktail-shaker deep blue bottle = Primor + brochure. 2024 launch (ScentVerdict only) left out. Primor's 'suitable for sensitive skin' claim left out. Men = supplier + sources.",
     seo_t="Pepe Jeans Addictive For Him Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Pepe Jeans Addictive For Him 100ml Eau de Parfum for men. An alcohol-free woody oriental with grapefruit, leather, tonka. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Aromatic"], fr=["Woody", "Spicy", "Lavender", "Oriental"], pname="Addictive For Him Eau de Parfum")

# ---------------------------------------------------------------- 4 Bright EDP 80ml Refill
BRIGHT_PYR = [("Top", "Mandarin, Ginger, Pear"), ("Heart", "White Peony, Jasmine, Skin Accord"), ("Base", "Sandalwood, Patchouli, Musk")]
frag(bc="8436581947199", vendor=PJ, title="Pepe Jeans Bright Eau de Parfum 80ml Refill", gender="Women", size="80", price="27.99", qty=5,
     pyr=BRIGHT_PYR, family="Floral · Fruity · Woody", best_for="Everyday wear and daytime plans – spring and summer especially",
     hook="The refill for Pepe Jeans Bright – a radiant floral with mandarin and ginger-pear, white peony and jasmine, and creamy sandalwood.",
     opening="Pepe Jeans Bright Eau de Parfum 80ml Refill is the refill version of Bright, a radiant, feminine eau de parfum for women. "
             "The scent opens with sparkling mandarin and a fresh pairing of ginger and pear. "
             "Its heart is a soft bouquet of white peony and jasmine wrapped in a warm skin accord. "
             "It dries down to creamy sandalwood, patchouli and musk for a smooth, comforting finish. "
             "Choosing the refill lets you keep enjoying Bright while reusing your original bottle.",
     love=[("Keep your bottle", "top up your favourite fragrance instead of buying a new bottle each time."),
           ("Radiant and easy to wear", "a clean, glowing floral that suits everyday wear."),
           ("Same Bright scent", "the same eau de parfum as the full bottle, in refill form."),
           ("A thoughtful top-up", "a full 80ml of Bright for anyone who has already fallen for the scent.")],
     faqs=[("Is this the same fragrance as Bright Eau de Parfum?", "Yes. It is the Bright eau de parfum in refill format, with the same scent as the 80ml bottle."),
           ("What does Bright smell like?", "Fresh and luminous at first with mandarin, ginger and pear, then softly floral with peony and jasmine, settling into a creamy sandalwood-musk finish."),
           ("Do I need the original bottle?", "The refill is designed to top up the Bright eau de parfum bottle, so it is ideal if you already own it.")],
     note="NEEDS REVIEW: supplier EAN 8436581947199 not found online (Bright EDP 80ml bottle 8436581947182 = Superdrug, consecutive code). Bright EDP Refill 80ml exists = pepejeans.com NL (PLF100170AA). "
          "Refill format (spray or pour/top-up bottle) and refill method not stated anywhere – please check the pack; product form set to Liquid, no spray dispenser metafield. "
          "Notes = pepejeans.com (bottle + refill pages) + Superdrug (mandarin, ginger-pear / white flowers / sandalwood, patchouli, musk); peony, jasmine, skin accord = brand only (Superdrug 'white flowers'). "
          "Parfumo shows a different 2015 'Bright' pyramid – ignored. Family inferred from notes (floral/fruity/woody). Superdrug files it as unisex; supplier gender Women kept (brand: feminine).",
     seo_t="Pepe Jeans Bright Eau de Parfum 80ml Refill – Women's Floral",
     seo_d="Shop the Pepe Jeans Bright 80ml Eau de Parfum Refill for women. A radiant floral with mandarin, ginger, peony and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Jasmine", "Sandalwood", "Citrus"], pname="Bright Eau de Parfum Refill", status="needs-review",
     extra_specs=[("Format", "Refill")])
P[-1]["mf"] = {"age-group": ["Adults"], "product-form": ["Liquid"], "olfactory-family": ["Floral", "Fruity", "Woody"], "fragrance": ["Floral", "Jasmine", "Sandalwood", "Citrus"]}

# ---------------------------------------------------------------- 5 Bright EDP 80ml
frag(bc="8436581947182", vendor=PJ, title="Pepe Jeans Bright Eau de Parfum 80ml", gender="Women", size="80", price="27.49", qty=5,
     pyr=BRIGHT_PYR, family="Floral · Fruity · Woody", best_for="Daytime, the office and weekends – spring and summer especially",
     hook="A radiant, confident floral – zesty mandarin and ginger-pear, a soft peony-jasmine heart and a creamy sandalwood glow.",
     opening="Pepe Jeans Bright Eau de Parfum 80ml is a sophisticated, feminine fragrance for women with a luminous, feel-good character. "
             "It starts with a burst of mandarin lifted by a fresh, slightly spicy duo of ginger and pear. "
             "As it warms, white peony and jasmine bloom over a soft skin accord, giving it a close, intimate glow – the 'bright' radiance of the name. "
             "The base of creamy sandalwood, patchouli and musk keeps that light lingering softly on the skin. "
             "As an eau de parfum, it carries you comfortably through the day.",
     love=[("Feel-good radiance", "a sunny, upbeat floral that lifts the mood the moment you spray it."),
           ("Soft, skin-like finish", "the skin accord and musk make it feel intimate and modern rather than loud."),
           ("Refillable range", "an 80ml refill of Bright is also available, so you can top up rather than replace."),
           ("Easy to gift", "a versatile scent that suits almost anyone who loves fresh florals.")],
     faqs=[("What does Pepe Jeans Bright smell like?", "Bright and juicy at first with mandarin, ginger and pear, then a soft floral heart of peony and jasmine, drying down to creamy sandalwood and musk."),
           ("Is it suitable for work?", "Yes. It is fresh and polished rather than heavy, so it suits the office and daytime plans well."),
           ("Is there a refill for this bottle?", "Pepe Jeans also offers Bright Eau de Parfum as an 80ml refill, so you can keep enjoying the same fragrance.")],
     note="EAN 8436581947182 = Superdrug (Pepe Jeans Bright 80ml EDP, product 823529). EDP 80ml = Superdrug + pepejeans.com NL/BE (PLF100160AA). "
          "Notes = pepejeans.com + Superdrug (mandarin, ginger, pear / white flowers / sandalwood, patchouli, musk); white peony, jasmine, skin accord = brand page (Superdrug 'white flowers'). "
          "Refill 80ml = pepejeans.com (PLF100170AA). 'Sophisticated, feminine' = brand; 'radiant, confident' = Superdrug. Family inferred from notes. Parfumo's different 2015 pyramid ignored. "
          "Superdrug files it as unisex; supplier gender Women kept (brand: feminine).",
     seo_t="Pepe Jeans Bright Eau de Parfum 80ml – Women's Radiant Floral",
     seo_d="Shop Pepe Jeans Bright 80ml Eau de Parfum for women. A radiant floral with mandarin, ginger-pear, white peony and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Jasmine", "Sandalwood", "Citrus"], pname="Bright Eau de Parfum")

# ---------------------------------------------------------------- 6 Celebrate For Her EDP 80ml
CEL_PYR = [("Top", "Popcorn, Chestnut, White Pepper"), ("Heart", "Caviar, Water Notes, Immortelle"), ("Base", "Vanilla, Tonka Bean, Amber, Cashmere Wood")]
frag(bc="8436581940305", vendor=PJ, title="Pepe Jeans Celebrate For Her Eau de Parfum 80ml", gender="Women", size="80", price="28.99", qty=5,
     pyr=CEL_PYR, family="Oriental · Gourmand · Vanilla", best_for="Evenings, parties and celebrations – autumn and winter especially",
     hook="A playful sweet-and-salty gourmand – buttery popcorn and chestnut, a salty caviar accord and a creamy vanilla-tonka base.",
     opening="Pepe Jeans Celebrate For Her Eau de Parfum 80ml is a bold, modern women's fragrance launched in 2019, presented in an emerald-green cocktail-glass bottle. "
             "It opens with an unexpected mix of popcorn and chestnut, sharpened by white pepper. "
             "The heart adds a salty caviar accord, watery notes and immortelle – the sweet-and-salty contrast that makes it feel like a party in a glass. "
             "It dries down to a warm, creamy base of vanilla, tonka bean, amber and cashmere wood. "
             "As an eau de parfum, it stays with you through a long night of celebrating.",
     love=[("Sweet meets salty", "a fun, unusual gourmand that stands out from everyday florals."),
           ("Made for celebrations", "warm and festive – perfect for parties, the holidays and nights out."),
           ("Cocktail-glass bottle", "a jewel-green, prism-cut flacon with a gold cap."),
           ("Cosy vanilla finish", "the creamy base makes it comforting in colder months.")],
     faqs=[("What does Celebrate For Her smell like?", "Sweet, warm and a little salty: buttery popcorn and chestnut up top, a salty-aquatic twist in the heart, and a creamy vanilla-amber finish."),
           ("Is it very sweet?", "It is a gourmand, so it is sweet, but the pepper and salty caviar accord balance the vanilla and keep it from feeling sugary."),
           ("When is the best time to wear it?", "It shines in the evening and in cooler weather – parties, dinners and the festive season especially.")],
     note="EAN 8436581940305 not found online. Celebrate For Her EDP 80ml = TJ Hughes + Druni + The Beauty Store + PCC AU. "
          "Notes = TJ Hughes + FragranceNet (identical; FragranceNet also lists whiskey in heart – left out); Druni agrees on popcorn, black pepper, chestnut, woods, vanilla (pepper colour differs – white used per majority). "
          "Oriental vanilla = TJ Hughes; woody oriental = Druni; gourmand = TJ Hughes. 2019 = TJ Hughes + FragranceNet + Druni. Emerald-green cocktail-glass bottle, gold cap = Druni; teal green = TJ Hughes. Women = supplier + sources.",
     seo_t="Pepe Jeans Celebrate For Her Eau de Parfum 80ml – Gourmand",
     seo_d="Shop Pepe Jeans Celebrate For Her 80ml Eau de Parfum for women. A sweet-and-salty gourmand with popcorn, chestnut and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand"], fr=["Vanilla", "Oriental", "Spicy"], pname="Celebrate For Her Eau de Parfum")

# ---------------------------------------------------------------- 7 Celebrate For Her Gift Set
frag(bc="8436581949100", vendor=PJ, title="Pepe Jeans Celebrate For Her Eau de Parfum 80ml Gift Set with Body Lotion", gender="Women", size="80", price="42.49", qty=5,
     pyr=CEL_PYR, family="Oriental · Gourmand · Vanilla", best_for="Christmas and birthday gifting, evenings and parties – autumn and winter especially",
     hook="A celebration-ready gift set – the sweet-and-salty Celebrate For Her eau de parfum with a matching body lotion.",
     opening="The Pepe Jeans Celebrate For Her Gift Set for women pairs an 80ml Celebrate For Her Eau de Parfum with an 80ml body lotion. "
             "The fragrance opens with buttery popcorn, chestnut and white pepper, then reveals a salty caviar accord with water notes and immortelle. "
             "It finishes on a creamy base of vanilla, tonka bean, amber and cashmere wood. "
             "Smooth the body lotion on first to moisturise the skin and give the perfume a soft base to cling to.",
     extra_blocks=[("What's Inside", ul(["Pepe Jeans Celebrate For Her Eau de Parfum, 80ml", "Pepe Jeans Celebrate For Her body lotion, 80ml"]))],
     love=[("Ready to give", "a boxed two-piece set that makes an instant present."),
           ("Layer and linger", "moisturised skin helps the fragrance last longer."),
           ("A fun, festive scent", "the playful gourmand character suits the party season perfectly."),
           ("Full-size perfume", "a full 80ml eau de parfum, not a mini.")],
     faqs=[("What is in the Celebrate For Her Gift Set?", "An 80ml Celebrate For Her Eau de Parfum and an 80ml body lotion."),
           ("Why use the body lotion with the perfume?", "Fragrance holds better on moisturised skin, so applying the lotion first helps the scent feel smoother and stay longer."),
           ("Who would love this set?", "Anyone who enjoys sweet, warm, gourmand fragrances – a fun, festive present for a friend, partner or family member.")],
     note="EAN 8436581949100 not found online. Contents 80ml EDP + 80ml body lotion = Cosmetify (Celebrate For Her gift set) + Druni (Estuche Celebrate For Her); Druni notes box design may vary. "
          "Lotion said to moisturise/help fragrance last = Cosmetify. Notes as Celebrate For Her EDP = TJ Hughes + FragranceNet (+ Druni partial). Women = supplier + sources.",
     seo_t="Pepe Jeans Celebrate For Her Eau de Parfum 80ml Gift Set – Women's",
     seo_d="Shop the Pepe Jeans Celebrate For Her gift set: 80ml Eau de Parfum and 80ml body lotion. A sweet-and-salty vanilla gourmand. Free UK delivery over £40.",
     of=["Oriental", "Gourmand"], fr=["Vanilla", "Oriental", "Spicy"], pname="Celebrate For Her Eau de Parfum Gift Set",
     volume="80ml / 2.7 fl oz Eau de Parfum + 80ml Body Lotion")

# ---------------------------------------------------------------- 8 Celebrate For Him EDP 100ml
frag(bc="8436581940268", vendor=PJ, title="Pepe Jeans Celebrate For Him Eau de Parfum 100ml", gender="Men", size="100", price="31.99", qty=5,
     pyr=[("Top", "Blackcurrant, Lime"), ("Heart", "Cacao, Tonka Bean, Cinnamon, Clary Sage, Juniper"), ("Base", "Amberwood, Patchouli, Birch")],
     family="Aromatic · Spicy · Woody", best_for="Evenings, nights out and celebrations – autumn and winter especially",
     hook="A bold, cocktail-inspired men's scent – zesty blackcurrant and lime, spiced cacao and juniper, and a smoky birch-amberwood base.",
     opening="Pepe Jeans Celebrate For Him Eau de Parfum 100ml is an aromatic spicy fragrance for men, launched in 2019 in a navy, cocktail-shaker-style bottle with a gold cap. "
             "It opens fruity and fresh with blackcurrant and lime. "
             "The heart is warm and spiced – cacao, tonka bean and cinnamon meet clary sage and juniper, the gin-like juniper giving it its cocktail-hour personality. "
             "It settles on amberwood, patchouli and birch for a dark, slightly smoky finish. "
             "As an eau de parfum, it is made for an evening-long presence.",
     love=[("A fragrance for the party", "spice, cacao and juniper give it a festive, celebratory feel."),
           ("Fresh start, warm finish", "lime and blackcurrant keep the rich heart lively and modern."),
           ("Cocktail-shaker bottle", "a navy and gold flacon that looks great on the shelf."),
           ("Generous 100ml", "plenty for a go-to evening scent – and a great-value gift.")],
     faqs=[("What does Celebrate For Him smell like?", "Fruity and zesty at first, then warm and spicy with cacao, cinnamon and juniper, finishing woody and slightly smoky with birch and amberwood."),
           ("Is it suitable for daytime?", "It can be worn by day in cooler weather, but its warm, spicy character really comes alive in the evening."),
           ("Is there a matching women's fragrance?", "Yes. Celebrate For Her is the women's counterpart, a sweet-and-salty gourmand, so the two make a fun pairing.")],
     note="EAN 8436581940268 not found online. Celebrate For Him EDP 100ml = TJ Hughes + Ferwer + Galaxus CH + Parfum-Centrum. "
          "Notes = TJ Hughes + Ferwer + ScentAdvice (identical: blackcurrant, lime / cacao, tonka, cinnamon, clary sage, juniper / amberwood, patchouli, birch). "
          "Aromatic spicy = TJ Hughes + Ferwer. 2019 = TJ Hughes + ScentAdvice. Navy/dark blue cocktail-shaker bottle = TJ Hughes + Ferwer (gold cap = Ferwer). Men = supplier + sources.",
     seo_t="Pepe Jeans Celebrate For Him Eau de Parfum 100ml – Aromatic Spicy",
     seo_d="Shop Pepe Jeans Celebrate For Him 100ml Eau de Parfum for men. An aromatic spicy scent with lime, cacao, juniper and birch. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Woody"], fr=["Spicy", "Woody", "Fruity"], pname="Celebrate For Him Eau de Parfum")

# ---------------------------------------------------------------- 9 Cocktail Edition For Her EDT 80ml
frag(bc="8436581942538", vendor=PJ, title="Pepe Jeans Cocktail Edition For Her Eau de Toilette 80ml", gender="Women", size="80", price="31.99", qty=5,
     pyr=[("Top", "Pineapple, Blueberry"), ("Heart", "Tiare Flower, Lemon Blossom"), ("Base", "Spun Sugar, Amber, Sandalwood, Musk")],
     family="Fruity · Floral · Gourmand", best_for="Daytime, holidays and summer parties – spring and summer especially",
     hook="A juicy, holiday-mood fruity scent – pineapple and blueberry, tropical tiare flower and a sweet spun-sugar finish.",
     opening="Pepe Jeans Cocktail Edition For Her Eau de Toilette 80ml is a playful, fruity women's fragrance launched in 2019, served in an orange-to-yellow ombré cocktail-glass bottle. "
             "It opens with a juicy splash of pineapple and blueberry, like the first sip of a summer cocktail. "
             "The heart turns sunny and floral with tiare flower and lemon blossom. "
             "It finishes sweet and soft on spun sugar, amber, sandalwood and musk. "
             "As an eau de toilette, it is light and easy to spritz throughout the day.",
     love=[("Summer in a glass", "a carefree, fruity scent that brings holiday vibes to any day."),
           ("Light and fun", "a breezy eau de toilette you can reapply whenever you like."),
           ("Sunset-ombré bottle", "an orange and yellow cocktail-glass flacon full of personality."),
           ("Easy gift", "a cheerful choice for anyone who loves sweet, fruity fragrances.")],
     faqs=[("What does Cocktail Edition For Her smell like?", "Juicy and tropical: pineapple and blueberry first, then sunny tiare and lemon blossom, finishing sweet and soft with spun sugar and musk."),
           ("Is it a summer fragrance?", "Yes. Its fruity, light character is best in warm weather and for daytime, holidays and outdoor parties."),
           ("Is it the same as Pepe Jeans For Her?", "No. Pepe Jeans For Her is an eau de parfum with a creamier marshmallow-vanilla profile, while Cocktail Edition For Her is a lighter, fruitier eau de toilette.")],
     note="EAN 8436581942538 not found online. Cocktail Edition For Her EDT 80ml = TJ Hughes + FragranceNet (2.7oz) + Makeupstore + PCC AU. "
          "Notes = TJ Hughes + FragranceNet, agreed notes only (pineapple, blueberry / tiare, lemon blossom / spun sugar, amber, sandalwood, musk); watermelon, jasmine, whipped cream, silk (TJH only) and cassis, raspberry (FN only) left out. "
          "Fruity = TJ Hughes; gourmand style = TJ Hughes. 2019 = TJ Hughes + FragranceNet. Ombré cocktail-glass bottle = TJ Hughes only. "
          "Title uses retail name 'Cocktail Edition For Her' (supplier 'For Her Cocktail'). For Her comparison = TJ Hughes + OnBuy. Women = supplier + sources.",
     seo_t="Pepe Jeans Cocktail Edition For Her Eau de Toilette 80ml – Fruity",
     seo_d="Shop Pepe Jeans Cocktail Edition For Her 80ml Eau de Toilette for women. A juicy fruity scent with pineapple, tiare, spun sugar. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Sandalwood"], pname="Cocktail Edition For Her Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 For Her Gift Set
frag(bc="8411114057316", vendor=PJ, title="Pepe Jeans For Her Eau de Parfum 80ml Gift Set with Body Lotion", gender="Women", size="80", price="33.99", qty=5,
     pyr=[("Top", "Marshmallow, Almond, Tangerine"), ("Heart", "Vanilla, Vodka, Almond Milk"), ("Base", "Amber, Musk")],
     family="Oriental · Gourmand · Vanilla", best_for="Gifting, everyday wear and cosy evenings – all year round",
     hook="A sweet, creamy gourmand gift set – marshmallow and almond, a vanilla-vodka heart and soft amber-musk, with matching body lotion.",
     opening="The Pepe Jeans For Her Gift Set for women pairs an 80ml Pepe Jeans For Her Eau de Parfum with an 80ml body lotion. "
             "Inspired by a modern cocktail, the fragrance opens with fluffy marshmallow, almond and a twist of tangerine. "
             "The heart is smooth and creamy with vanilla, almond milk and a playful splash of vodka. "
             "It settles into a warm, sensual base of amber and musk. "
             "Apply the body lotion before the perfume to soften the skin and help the scent linger.",
     extra_blocks=[("What's Inside", ul(["Pepe Jeans For Her Eau de Parfum, 80ml", "Pepe Jeans For Her body lotion, 80ml"]))],
     love=[("Dessert-like and cosy", "marshmallow, almond and vanilla make it a comforting, moreish scent."),
           ("A pampering duo", "lotion and perfume together for soft skin and a longer-lasting scent."),
           ("Cocktail-inspired bottle", "the fun, cocktail-glass styling Pepe Jeans fragrances are known for."),
           ("Gift-ready", "a two-piece set that is easy to give for birthdays and Christmas.")],
     faqs=[("What is in the Pepe Jeans For Her Gift Set?", "An 80ml Pepe Jeans For Her Eau de Parfum and an 80ml body lotion."),
           ("What does Pepe Jeans For Her smell like?", "Sweet and creamy: marshmallow and almond with a little citrus, then vanilla and almond milk, drying down to warm amber and musk."),
           ("Is it suitable for everyday wear?", "Yes. It is sweet but soft, so it works for daytime as well as cosy evenings, all year round.")],
     note="NEEDS REVIEW: supplier EAN 8411114057316 (stockfile also 8436581949087) not found online; Pepe Jeans For Her EDP 80ml alone = 8411114057187 (OnBuy), same prefix. Please confirm the set contents on the pack. "
          "Set 80ml EDP + 80ml body lotion = supplier name + Cosma Parfumeries ('London For Her' set EDP 80ml + body lotion 80ml; but Cosma's notes gin/ginger/cucumber differ – possibly another edition). "
          "Notes = TJ Hughes + OnBuy (identical: marshmallow, almond, tangerine / vanilla, vodka, almond milk / amber, musk); Nahdi gives a generic citrus-floral list – ignored. "
          "Oriental vanilla/gourmand = TJ Hughes; 'inspired by a modern cocktail' = OnBuy; espresso-martini bottle = TJ Hughes (kept general). Year 2018 (TJH only) left out. Women = supplier + sources.",
     seo_t="Pepe Jeans For Her Eau de Parfum 80ml Gift Set – Women's Gourmand",
     seo_d="Shop the Pepe Jeans For Her gift set: 80ml Eau de Parfum and 80ml body lotion. A sweet gourmand with marshmallow and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand"], fr=["Vanilla", "Oriental", "Citrus"], pname="Pepe Jeans For Her Eau de Parfum Gift Set",
     volume="80ml / 2.7 fl oz Eau de Parfum + 80ml Body Lotion", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
