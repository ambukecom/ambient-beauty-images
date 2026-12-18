import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
F1, GV, BB, YL = "F1 Parfums", "Givenchy", "Bobbi Brown", "Yardley"
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
F1BOTTLE = "the chassis-shaped bottle designed by Ross Lovegrove, which sits on a stand inspired by an F1 tyre"

# ---------------------------------------------------------------- 1 F1 Parfums Carbon Reign EDT 75ml
frag(bc="5050456998616", vendor=F1, title="F1 Parfums Carbon Reign Eau de Toilette 75ml", gender="Unisex",
     size="75", price="24.49", qty=5,
     pyr=[("Top", "Pink Pepper, Timut Pepper, Petitgrain"), ("Heart", "Lavender, Geranium, Violet Leaves"),
          ("Base", "Patchouli, Vetiver, Amber Crystals")],
     family="Aromatic · Woody · Spicy", best_for="Celebrations, nights out and race weekends, autumn and winter",
     hook="A sparkling, peppery aromatic woody scent – pink and timut pepper, lavender and earthy vetiver.",
     opening="F1 Parfums Carbon Reign Eau de Toilette 75ml is a unisex aromatic woody fragrance from the official Formula 1 Race Collection, launched in 2021. "
             "It bursts open with a crackle of pink pepper and timut pepper brightened by green petitgrain, like a shower of sparks. "
             "Lavender, geranium and violet leaves then bring a clean, aromatic heart before the scent settles onto a deeper base of patchouli, vetiver and amber crystals. "
             "Carbon Reign is the collection's scent of the podium: the euphoria of winning, shared with the whole team, captured in a bright start and a confident, smoky-woody finish.",
     love=[("Victory in a bottle", "inspired by podium celebrations, it feels bright, upbeat and self-assured."),
           ("Collector's design", f"{F1BOTTLE}."),
           ("Made for everyone", "an aromatic woody scent that suits men and women alike."),
           ("A gift for race fans", "an official Formula 1 fragrance that makes an easy present for any motorsport lover.")],
     faqs=[("What does Carbon Reign smell like?", "Fizzy and peppery at first, then clean and herbal with lavender, drying down to an earthy, warm wood-and-amber trail."),
           ("Is Carbon Reign an official Formula 1 fragrance?", "Yes. It is part of the F1 Fragrances Race Collection, created under licence from Formula 1, with each scent inspired by a moment in a race."),
           ("Can both men and women wear it?", "Yes. The Race Collection is designed to be unisex, and Carbon Reign's peppery, aromatic woody character works well on anyone.")],
     note="EAN 5050456998616 = Superdrug UK (Race Collection EDT 75ml) + Kaufland.de. Pyramid = makeup.uk + Druni (all tiers agree; thescentbase matches). Aromatic woody = Perfumer & Flavorist + FragranceNet + Fandomentals. "
          "Podium concept, 2021 launch, Lovegrove bottle + tyre stand = Fandomentals + Beauty Packaging. Perfumer not confirmed – left out. Supplier gender Unisex kept (collection marketed unisex; Superdrug/makeup.uk file it under men).",
     seo_t="F1 Parfums Carbon Reign Eau de Toilette 75ml – Unisex Aromatic Woody",
     seo_d="Shop F1 Parfums Carbon Reign 75ml Eau de Toilette, unisex. An aromatic woody scent of pink pepper, lavender, vetiver and amber. Free UK delivery over £40",
     of=["Aromatic", "Woody"], fr=["Woody", "Spicy", "Lavender"], pname="Carbon Reign", **EDT)

# ---------------------------------------------------------------- 2 F1 Parfums Neeeum White EDT 75ml
frag(bc="5050456998579", vendor=F1, title="F1 Parfums Neeeum White Eau de Toilette 75ml", gender="Unisex",
     size="75", price="30.49", qty=5,
     pyr=[("Top", "Juniper Berries, Clary Sage, Black Pepper"), ("Heart", "Lavender, Iris, Narcissus"), ("Base", "Leather, Vetiver")],
     family="Floral · Fougère · Leather", best_for="Office days and smart evenings, spring and autumn",
     hook="A crisp, daring white-leather fougère – juniper, iris and smooth leather.",
     opening="F1 Parfums Neeeum White Eau de Toilette 75ml is a unisex floral fougère from the official Formula 1 Race Collection, composed by perfumer Aliénor Massenet and launched in 2021. "
             "It opens cool and bracing with juniper berries, clary sage and a twist of black pepper. "
             "The heart turns softer and more refined with lavender, powdery iris and narcissus, and the dry-down rests on supple leather and dry vetiver. "
             "Named after the sound of a car flying down the home straight, Neeeum White captures the fearlessness of the final push for victory – clean, fast and confident rather than heavy.",
     love=[("Clean but daring", "a crisp fougère with a modern white-leather edge."),
           ("Signed by a renowned perfumer", "created by Aliénor Massenet for the Formula 1 Race Collection."),
           ("Sleek white bottle", f"a white version of {F1BOTTLE}."),
           ("Easy to share", "a unisex scent that works for him, for her, or for both.")],
     faqs=[("What does Neeeum White smell like?", "Fresh and herbal at first, like juniper and sage, then soft and powdery with iris, finishing on smooth, clean leather."),
           ("Where does the name Neeeum come from?", "It echoes the sound of an F1 car racing down the final straight – the scent is inspired by the drivers' fearless push for the finish line."),
           ("Is it a good everyday fragrance?", "Yes. As a light, clean Eau de Toilette it is easy to wear to work or out in the evening, and suits men and women.")],
     note="EAN 5050456998579 = Superdrug UK (unisex perfume). Pyramid = Superdrug + Ferwer (Superdrug's extra milk/tonka = single source, left out). Floral fougère = Ferwer + Fandomentals + Perfumer & Flavorist. "
          "Aliénor Massenet + 2021 = Superdrug + Ferwer. Home-straight concept, white bottle = Ferwer + Fandomentals. Unisex = all sources = supplier.",
     seo_t="F1 Parfums Neeeum White Eau de Toilette 75ml – Unisex Floral Fougère",
     seo_d="Shop F1 Parfums Neeeum White 75ml Eau de Toilette, unisex. A crisp floral fougère with juniper, clary sage, iris, leather and vetiver. Free UK delivery",
     of=["Fougere", "Floral", "Leather"], fr=["Floral", "Lavender"], pname="Neeeum White", **EDT)

# ---------------------------------------------------------------- 3 F1 Parfums Overtake 320 EDT 75ml
frag(bc="5050456998593", vendor=F1, title="F1 Parfums Overtake 320 Eau de Toilette 75ml", gender="Unisex",
     size="75", price="23.49", qty=5,
     pyr=[("Top", "Cinnamon Leaf, Pink Pepper, Metallic Accord"), ("Heart", "Geranium, Tonka Bean, Vanilla"), ("Base", "Guaiac Wood, Vetiver, Patchouli")],
     family="Amber · Spicy · Woody", best_for="Evenings out and cooler days, autumn and winter",
     hook="A hot, spicy amber with the energy of a high-speed pass – cinnamon, tonka and smoky guaiac wood.",
     opening="F1 Parfums Overtake 320 Eau de Toilette 75ml is a unisex amber spicy fragrance from the official Formula 1 Race Collection, created by perfumer Emilie Coppermann and launched in 2021. "
             "It starts fiery, with cinnamon leaf and pink pepper sharpened by a cool metallic accord. "
             "In the heart, geranium meets the warm sweetness of tonka bean and vanilla, before smoky guaiac wood, vetiver and patchouli give it a deep, lingering trail. "
             "The name is the overtake itself – the split-second move past a rival at speed – and the scent mirrors it with heat, focus and the smouldering warmth of tyres and engines.",
     love=[("Warm and magnetic", "spice and sweet tonka make it a cosy, attention-grabbing scent for cooler months."),
           ("Volcanic red bottle", f"a red version of {F1BOTTLE}."),
           ("Expertly composed", "created by perfumer Emilie Coppermann for the Formula 1 Race Collection."),
           ("A gift with speed", "an official F1 fragrance that is ideal for racing fans, men or women.")],
     faqs=[("What does Overtake 320 smell like?", "Spicy and slightly metallic at first, with cinnamon and pepper, then sweet and warm with tonka and vanilla, ending on smoky woods."),
           ("Is it a winter fragrance?", "Its warm amber spice really shines in autumn and winter and on evenings out, though a light spray works all year."),
           ("Is Overtake 320 for men or women?", "Both. It is part of Formula 1's unisex Race Collection, so it can be worn by anyone who likes warm, spicy scents.")],
     note="EAN 5050456998593 = Superdrug UK (Formula 1 Overtake 320 Race Collection EDT 75ml). Pyramid = Superdrug + Ferwer (all tiers agree). Amber spicy = Superdrug + Ferwer + Fandomentals + P&F. "
          "Emilie Coppermann + 2021 = Superdrug + Ferwer. Overtake concept, volcanic red bottle = Ferwer + Fandomentals. Supplier gender Unisex kept (Superdrug files it under men's aftershave but its text says men and women).",
     seo_t="F1 Parfums Overtake 320 Eau de Toilette 75ml – Unisex Amber Spicy",
     seo_d="Shop F1 Parfums Overtake 320 75ml Eau de Toilette, unisex. A warm amber spicy scent with cinnamon, pink pepper, tonka and guaiac wood. Free UK delivery",
     of=["Spicy", "Oriental", "Woody"], fr=["Spicy", "Vanilla", "Woody"], pname="Overtake 320", **EDT)

# ---------------------------------------------------------------- 4 F1 Parfums Turn 1 EDT 75ml
frag(bc="5050456998630", vendor=F1, title="F1 Parfums Turn 1 Eau de Toilette 75ml", gender="Unisex",
     size="75", price="26.99", qty=5,
     pyr=[("Top", "Mandarin, Angelica, Aromatic Spicy Notes"), ("Heart", "Violet Leaves, Oakmoss"), ("Base", "Patchouli, Woody Notes")],
     family="Woody · Aromatic · Fresh", best_for="Daytime wear, the office and weekends, spring and autumn",
     hook="A fresh, mineral woody aromatic – mandarin, angelica and mossy violet leaves.",
     opening="F1 Parfums Turn 1 Eau de Toilette 75ml is a unisex woody aromatic from the official Formula 1 Race Collection, created by perfumer Fabrice Pellegrin and launched in 2021. "
             "It opens with juicy mandarin and the fresh, almost ozonic bite of angelica, lifted by aromatic spice. "
             "Green violet leaves and oakmoss form a cool, damp heart that recalls wet asphalt, and patchouli and vibrant woods ground the dry-down. "
             "Turn 1 is the first corner of the race, where grip and nerve decide everything – the scent translates that tension into a crisp, mineral freshness with a solid woody backbone.",
     love=[("Fresh with depth", "a crisp citrus-and-herb opening that settles into earthy woods."),
           ("Track-black bottle", f"a solid black version of {F1BOTTLE}, evoking the asphalt."),
           ("Easy everyday wear", "light enough for daytime and the office, interesting enough for the weekend."),
           ("Perfect for F1 fans", "an official Formula 1 fragrance to give – or to keep.")],
     faqs=[("What does Turn 1 smell like?", "Bright mandarin and fresh angelica first, then a cool, mossy green heart, finishing on warm patchouli and woods – clean, mineral and slightly earthy."),
           ("What inspired Turn 1?", "The first corner of a Formula 1 race: the grip of the tyres and the tension on the tarmac as the field fights for position."),
           ("Is Turn 1 suitable for women?", "Yes. It belongs to the unisex Race Collection; its fresh woody aromatic style suits anyone who likes clean, modern scents.")],
     note="EAN 5050456998630 = Superdrug UK. Pyramid = Superdrug + Ferwer + Druni (all tiers agree). Woody aromatic = Superdrug + Ferwer. Fabrice Pellegrin + 2021 = Superdrug + Ferwer. "
          "First-corner/wet asphalt concept = Ferwer + Druni + Fandomentals; black bottle = Ferwer + Fandomentals. Supplier gender Unisex kept (Superdrug/Druni file it under men).",
     seo_t="F1 Parfums Turn 1 Eau de Toilette 75ml – Unisex Woody Aromatic",
     seo_d="Shop F1 Parfums Turn 1 75ml Eau de Toilette, unisex. A fresh woody aromatic with mandarin, angelica, violet leaves, oakmoss and patchouli. Free UK delivery",
     of=["Woody", "Aromatic", "Fresh"], fr=["Woody", "Citrus", "Fresh"], pname="Turn 1", **EDT)

# ---------------------------------------------------------------- 5 Givenchy Irresistible Nude Velvet EDP 80ml
frag(bc="3274872479753", vendor=GV, title="Givenchy Irresistible Nude Velvet Eau de Parfum 80ml", gender="Women",
     size="80", price="55.99", qty=5,
     pyr=[("Top", "Almond, Neroli, Ambrette"), ("Heart", "Rose Water, Rose Essence, Iris"), ("Base", "Cedarwood, Musks, Rice Powder Accord")],
     family="Floral · Woody · Musky", best_for="Everyday elegance, date nights and gifting, autumn and winter",
     hook="A soft, second-skin floral – velvety rose and iris wrapped in creamy almond and powdery musk.",
     opening="Givenchy Irresistible Nude Velvet Eau de Parfum 80ml is a floral woody musk for women, a newer addition to the Irresistible family launched at the end of 2024. "
             "It opens with a smooth, slightly milky almond note, brightened by neroli and the musky softness of ambrette. "
             "At its heart, rose water and rose essence are blended with velvety iris, giving the brand's signature rose a softer, more intimate texture. "
             "Cedarwood, musks and a rice powder accord close the scent with a powdery, skin-like warmth – exactly the 'nude velvet' feel the name promises: subtle, sensual and close to the skin.",
     love=[("Like a second skin", "a soft, powdery musk that feels personal and effortlessly elegant."),
           ("Rose with a velvet touch", "the Irresistible rose made creamier and more sensual with iris and almond."),
           ("A beautiful gift", "the nude-pink bottle with its lacquered 4G cap looks lovely on any dressing table."),
           ("Versatile signature", "polished enough for evenings, gentle enough to wear every day.")],
     faqs=[("What does Irresistible Nude Velvet smell like?", "Like soft cashmere and rose petals – creamy almond and fresh neroli first, then a velvety rose and iris, settling into a warm, powdery musk."),
           ("How is it different from the original Irresistible?", "It keeps the collection's rose-and-wood signature but adds almond, iris and a rice powder accord for a softer, more musky and skin-like result."),
           ("Is it a good present?", "Yes. Givenchy's elegant nude-pink bottle and the easy-to-love powdery floral scent make it a reliable gift for women who like soft, refined perfumes.")],
     note="EAN 3274872479753 = Superdrug UK (80ml EDP). Pyramid = Givenchy UK + Superdrug (Notino matches). Floral woody musky = Givenchy + Notino + Superdrug. Late-2024 launch = NST Perfume + PerfumeStars. "
          "Second-skin concept = Givenchy + Notino; bottle wording = Notino only. Perfumer not found – left out. Women = supplier.",
     seo_t="Givenchy Irresistible Nude Velvet Eau de Parfum 80ml – Women's Floral",
     seo_d="Shop Givenchy Irresistible Nude Velvet 80ml Eau de Parfum for women. A soft floral woody musk with almond, rose, iris and cedarwood. Free UK delivery",
     of=["Floral", "Woody", "Musky", "Powdery"], fr=["Floral", "Rose"], pname="Irresistible Nude Velvet", **EDP)

# ---------------------------------------------------------------- 6 Givenchy Irresistible Very Floral EDP 80ml
frag(bc="3274872469013", vendor=GV, title="Givenchy Irresistible Very Floral Eau de Parfum 80ml", gender="Women",
     size="80", price="56.49", qty=5,
     pyr=[("Top", "Bergamot, Coconut Water, Blackcurrant Bud"), ("Heart", "Rose Essence, Centifolia Rose Absolute, Iris, Ylang-Ylang, Sambac Jasmine"),
          ("Base", "Cedarwood, Solar Accord, Musks")],
     family="Floral · Woody · Solar", best_for="Daytime, celebrations and summer evenings, spring and summer",
     hook="The boldest, most floral Irresistible – a double rose bathed in white flowers with a sunny coconut-water glow.",
     opening="Givenchy Irresistible Very Floral Eau de Parfum 80ml is a radiant floral for women, introduced in 2023 as the most daring and most floral version of Irresistible. "
             "It opens fresh and luminous with bergamot, a splash of coconut water and green blackcurrant bud. "
             "The heart is a lavish bouquet: a duo of rose essence and centifolia rose absolute, wrapped in ylang-ylang, sambac jasmine and soft iris. "
             "Cedarwood, a warm solar accord and musks give a glowing, sun-kissed dry-down – 'very floral' in every sense, but bright and modern rather than old-fashioned.",
     love=[("Flowers turned up", "a rich rose and white-flower bouquet for women who love a truly floral perfume."),
           ("Sunny and radiant", "a solar coconut-water twist that makes it feel fresh and joyful."),
           ("Couture bottle", "the elongated, light-catching Irresistible bottle with its signature pink ribbon and 4G logo."),
           ("Made for celebrations", "a confident scent for weddings, parties and summer evenings.")],
     faqs=[("What does Irresistible Very Floral smell like?", "Like an armful of fresh roses in the sun – juicy and bright at first, then lush rose and jasmine, drying down warm, glowing and softly musky."),
           ("Is Very Floral stronger than the original Irresistible?", "It is the most floral take on Irresistible: the rose is richer and surrounded by white flowers, with a sunny solar accord, so it feels fuller and more radiant."),
           ("When is the best time to wear it?", "It is lovely in spring and summer and for daytime events and celebrations, when its bright, sunny florals feel most at home.")],
     note="EAN 3274872469013 = Givenchy's own 80ml packshot file name (no retailer EAN page found; 35ml EAN 3274872468993 at The Perfume Shop is in the same series). "
          "Pyramid = Givenchy + Sephora UK (The Perfume Shop matches in short form). Floral (woody, solar) = Givenchy + Sephora + TPS. 2023 = TPS + NST. Bottle = Sephora UK + TPS. Perfumer not found – left out. Women = supplier.",
     seo_t="Givenchy Irresistible Very Floral Eau de Parfum 80ml – Women's Floral",
     seo_d="Shop Givenchy Irresistible Very Floral 80ml Eau de Parfum for women. A radiant floral with rose, jasmine, ylang-ylang and coconut water. Free UK delivery",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Jasmine"], pname="Irresistible Very Floral", **EDP)

# ---------------------------------------------------------------- 7 Bobbi Brown Skin Corrector Stick 3g Very Deep Peach
item("Makeup", "0716170259017", "Bobbi Brown Skin Corrector Stick 3g – Very Deep Peach", BB, "Unisex", "22.99", 3,
     "Concealer", "3", "g", "concealer", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Concealer", "Colour Corrector", "Skin Corrector Stick", "Very Deep Peach", "Dark Circles", "Waterproof"],
     ("Bobbi Brown Skin Corrector Stick 3g – Very Deep Peach Colour Corrector",
      "Shop Bobbi Brown Skin Corrector Stick 3g in Very Deep Peach. A creamy colour corrector that neutralises dark circles and discolouration on deep skin tones."),
     "A creamy colour-correcting stick that cancels out dark circles and discolouration on deep skin – before concealer even goes on.",
     "Bobbi Brown Skin Corrector Stick 3g in Very Deep Peach is a creamy, buildable colour corrector made for deep skin tones. "
     "The shade is a bright red-peach that neutralises brown and deep green discolouration under the eyes, so dark circles and dark spots look brighter before you apply concealer or foundation. "
     "It glides on in a swivel-up stick, blends easily with a fingertip and gives skin-true coverage that is designed not to crease, settle or cake. "
     "The formula is waterproof and resistant to sweat and humidity, with coffee seed oil and Salicornia herbacea extract to help keep the under-eye area comfortable.",
     [keys(("Coffea arabica (coffee) seed oil", "a moisturising oil that keeps the formula creamy and comfortable."),
           ("Salicornia herbacea extract", "included in the formula for moisture.")),
      how("Prep the face and under-eye area with your usual moisturiser or primer.",
          "Swipe the stick over dark circles or areas of discolouration.",
          "Pat gently with your fingertip to blend.",
          "Follow with concealer and foundation in your usual shade.")],
     [("Brand", BB), ("Product Name", "Skin Corrector Stick"), ("Shade", "Very Deep Peach – bright red peach"), ("Size", "3g / 0.11 oz"),
      ("Gender", "Unisex"), ("Best For", "Deep skin tones; brown or deep green under-eye circles and dark spots"),
      ("Finish", "Creamy, buildable, skin-true coverage"), ("Wear", "Waterproof, sweat- and humidity-resistant")],
     [("Brighter eyes, fast", "cancels out the dull, shadowy tones of dark circles on deep skin."),
      ("Stays where you put it", "Bobbi Brown designs it not to crease, settle or cake, even through humidity and sweat."),
      ("Less concealer needed", "correcting first means your concealer can be lighter and look more natural."),
      ("Handbag-friendly stick", "a slim swivel-up stick for quick touch-ups anywhere.")],
     [("Who is Very Deep Peach for?", "It is designed for deep skin tones. Its bright red-peach shade counteracts brown and deep green discolouration, especially under the eyes."),
      ("Do I use a corrector instead of a concealer?", "No – use it first. The corrector neutralises the darkness, then a concealer matched to your skin tone covers and brightens on top."),
      ("Does it crease under the eyes?", "It is made to be non-creasing and non-settling. Tap it in lightly with a fingertip and build up only where you need it for the smoothest result.")],
     "done",
     "EAN 0716170259017 = nalda.com + kyrakozmetik (Very Deep Peach; Amazon UK title adds 'No.14'). Shade description 'bright red peach; corrects brown/deep green discolouration under eyes' = bobbibrown.co.uk + Lookfantastic (US site wording differs). "
     "Claims (colour correcting, creamy buildable, non-creasing, waterproof, sweat/humidity resistant) and how-to = brand UK + Sephora UK + Lookfantastic. Coffee seed oil / Salicornia = brand ingredient list. Size 3g (US 3.2g). Brand '12-hour' claim not used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Bobbi Brown Skin Foundation Stick 9g Honey
item("Makeup", "0716170124339", "Bobbi Brown Skin Foundation Stick 9g – Honey", BB, "Unisex", "24.49", 3,
     "Foundation", "9", "g", "foundation", GPC["makeup"], {"product-form": ["Cream"]},
     [BB, "Unisex", "Makeup", "Foundation", "Stick Foundation", "Cream Foundation", "Honey", "Medium Coverage"],
     ("Bobbi Brown Skin Foundation Stick 9g – Honey Cream Foundation",
      "Shop Bobbi Brown Skin Foundation Stick 9g in Honey. A creamy stick foundation with medium to full coverage and a natural, skin-like finish for every day."),
     "A creamy swivel-up foundation that evens skin with medium to full coverage and a natural, skin-like finish – in warm, tanned-beige Honey.",
     "Bobbi Brown Skin Foundation Stick 9g in Honey is a cream foundation in a portable swivel-up stick, here in a warm shade with peachy-yellow undertones for medium to dark skin. "
     "Its transparent base is packed with skin-tone-true pigments, so it covers redness and uneven tone with medium, buildable to full coverage while still looking like skin. "
     "The formula feels moisturising yet helps keep shine in check, and it is long-wearing and resistant to water, sweat and humidity. "
     "Olive extract and shea butter keep the texture smooth and blendable, and it is free from parabens, phthalates and sulfates.",
     [keys(("Olive extract", "an emollient that helps keep skin feeling soft."),
           ("Shea butter", "nourishes and gives the stick its smooth, creamy glide."),
           ("Light-diffusing and oil-controlling powders", "soften the look of imperfections and help control shine.")),
      how("Start with moisturised skin.",
          "Glide the stick lightly over the forehead, cheeks, nose and chin.",
          "Blend with your fingertips, a damp sponge or a foundation brush.",
          "Build up a second layer only where you want extra coverage.")],
     [("Brand", BB), ("Product Name", "Skin Foundation Stick"), ("Shade", "Honey – warm, peachy-yellow undertone (tanned beige)"),
      ("Size", "9g / 0.31 oz"), ("Gender", "Unisex"), ("Coverage", "Medium to full, buildable"), ("Finish", "Natural, skin-like"),
      ("Skin Type", "All skin types"), ("Best For", "Everyday base and on-the-go touch-ups, all year round")],
     [("Coverage you control", "sheer it out with fingers or build it up for fuller coverage."),
      ("Looks like real skin", "a natural finish that evens tone without a heavy, masky look."),
      ("Made to last", "long-wearing and resistant to water, sweat and humidity."),
      ("Fits in any bag", "a compact stick that makes touch-ups quick and mess-free.")],
     [("What skin tone is Honey?", "Honey is a warm, tanned beige with peachy-yellow undertones, designed for medium to dark skin tones."),
      ("Is the Skin Foundation Stick good for dry skin?", "Its creamy formula with olive extract and shea butter feels moisturising, and Bobbi Brown says it suits all skin types – it also helps control oil, so it works on combination skin too."),
      ("Can I use it as a concealer?", "Yes. Many people dot the stick only where needed – around the nose, on redness or blemishes – and blend it in for spot coverage.")],
     "done",
     "EAN 0716170124339 = ozcosmetics HK + ID ('Skin Foundation Stick #W-064 Honey 9g'), also Amazon DE/FR ('5.0 Honey'). Honey = W-064 (formerly 5), warm peachy-yellow, tanned beige, medium to dark = Bobbi Brown US + CA. "
     "Claims (medium-full coverage, natural finish, water/sweat/humidity resistant, moisturising + oil control, all skin types, paraben/phthalate/sulfate-free) + how-to = brand + Heathrow WDF + Sephora. "
     "EAN dates from ~2014 – box may say '5 Honey' rather than W-064 (check pack). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Yardley Scentz 4 Me Full Of Zest Body Mist 100ml
item("Bath & Body", "5056179305212", "Yardley Scentz 4 Me Full Of Zest Fragranced Body Mist 100ml", YL, "Unisex", "13.99", 5,
     "Body Mist", "100", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Citrus", "Fresh"], "fragrance": ["Citrus", "Fresh"]},
     [YL, "Unisex", "Bath & Body", "Body Mist", "Scentz 4 Me", "Full Of Zest", "Citrus"],
     ("Yardley Scentz 4 Me Full Of Zest Body Mist 100ml – Citrus Body Mist",
      "Shop Yardley Scentz 4 Me Full Of Zest Fragranced Body Mist 100ml. A light, zesty citrus body mist to wear alone or layer. Free UK delivery over £40."),
     "A burst of fresh, zesty citrus in a light, feel-good body mist.",
     "Yardley Scentz 4 Me Full Of Zest Fragranced Body Mist 100ml is a light body mist from Yardley's playful Scentz 4 Me range, in a bright orange bottle. "
     "As the name says, it is all about zest: a fresh, sparkling citrus scent that feels uplifting the moment you spray it. "
     "The lightweight mist is non-greasy and non-sticky, so it is easy to refresh through the day without feeling heavy on the skin. "
     "Wear it on its own for a quick pick-me-up, or layer it with other Scentz 4 Me mists to create your own combination.",
     [("Scent", kd([("Character", "Fresh, zesty citrus"), ("Feel", "Light, bright and uplifting")])),
      how("Hold about 15–20cm from the skin and spray lightly onto pulse points – wrists, neck and behind the ears.",
          "Reapply whenever you want a refresh, or layer with another Scentz 4 Me mist.",
          "Flammable – for external use only. Avoid the eyes.")],
     [("Brand", YL), ("Product Name", "Scentz 4 Me Fragranced Body Mist – Full Of Zest"), ("Product Type", "Fragranced body mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Citrus · Fresh"),
      ("Best For", "Daytime refreshes, the gym bag and holidays, spring and summer")],
     [("Instant refresh", "a quick spritz of citrus that lifts your mood."),
      ("Light, never sticky", "a non-greasy mist that you can reapply as often as you like."),
      ("Mix and match", "designed to be worn alone or layered with the other Scentz 4 Me mists."),
      ("Travel-friendly", "a 100ml bottle that is easy to keep in your bag.")],
     [("What does Full Of Zest smell like?", "Bright, juicy and fresh – a zesty citrus scent that feels clean and energising rather than sweet."),
      ("Can I layer it with other scents?", "Yes. The Scentz 4 Me mists are made to be worn alone or layered together, so you can pair Full Of Zest with a sweeter mist from the range."),
      ("How is a body mist different from a perfume?", "A body mist is lighter and more subtle than a perfume, so it is ideal for spritzing generously and topping up through the day.")],
     "needs-review",
     "needs-review: scent notes not confirmed – retailers disagree (Afro Hair Boutique: grapefruit/mandarin/pear/pink pepper/violet/rose; Tesco marketplace: lemon/bergamot/orange blossom/neroli/musk/cedar), so only 'zesty citrus' used (Cosmetify range: citrus, fresh, sweet). "
     "EAN 5056179305212 = Welzo (Full Of Zest variant). 100ml, orange bottle = Tesco + McGrocer. Light, non-sticky, wear alone or layer, spray 15–20cm on pulse points, flammable = Afro Hair Boutique + Tesco. "
     "Vegan/97% natural only on McGrocer – not used. Retailers market the range for women (Notino, Afro Hair Boutique); supplier gender Unisex kept. Range may be winding down (Notino unavailable, McGrocer 'DNR'). Body-mist taxonomy like earlier Yardley sprays.")

# ---------------------------------------------------------------- 10 Yardley Scentz 4 Me Mellow Marshmallow Body Mist 100ml
item("Bath & Body", "5056179305250", "Yardley Scentz 4 Me Mellow Marshmallow Fragranced Body Mist 100ml", YL, "Unisex", "13.99", 5,
     "Body Mist", "100", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Gourmand"], "fragrance": ["Vanilla"]},
     [YL, "Unisex", "Bath & Body", "Body Mist", "Scentz 4 Me", "Mellow Marshmallow", "Gourmand"],
     ("Yardley Scentz 4 Me Mellow Marshmallow Body Mist 100ml – Gourmand",
      "Shop Yardley Scentz 4 Me Mellow Marshmallow Fragranced Body Mist 100ml. A sweet gourmand body mist of soft marshmallow and vanilla. Free UK delivery."),
     "A soft, sweet gourmand mist – fluffy marshmallow with a cosy touch of vanilla.",
     "Yardley Scentz 4 Me Mellow Marshmallow Fragranced Body Mist 100ml is a light, sweet body mist from Yardley's Scentz 4 Me range, in a purple bottle. "
     "It wraps the skin in the gentle, sugary scent of marshmallow, softened with creamy vanilla for a comforting, gourmand feel. "
     "True to its name, it is mellow rather than overpowering – a subtle sweetness that is pleasant to wear all day. "
     "The lightweight formula is non-sticky, so you can spritz it on whenever you like, wear it alone or layer it with another mist from the range.",
     [("Scent", kd([("Character", "Sweet, soft gourmand"), ("Signature", "Marshmallow, Vanilla")])),
      how("Spray onto pulse points or lightly over clothing.",
          "Reapply as often as you like, or layer with another Scentz 4 Me mist.",
          "Flammable – for external use only. Avoid the eyes.")],
     [("Brand", YL), ("Product Name", "Scentz 4 Me Fragranced Body Mist – Mellow Marshmallow"), ("Product Type", "Fragranced body mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Gourmand · Sweet"),
      ("Best For", "Cosy everyday wear and sleepovers, autumn and winter")],
     [("Sweet comfort", "a soft marshmallow-and-vanilla scent that feels warm and cosy."),
      ("Subtle, not sugary-strong", "a mellow sweetness that is easy to wear all day."),
      ("Layer it up", "pair it with a fruity Scentz 4 Me mist for your own sweet mix."),
      ("Pocket-money treat", "a fun, affordable little gift or stocking filler.")],
     [("What does Mellow Marshmallow smell like?", "Like a bag of soft marshmallows with a creamy vanilla twist – sweet and comforting, but light rather than heavy."),
      ("Is it long-lasting?", "As a light body mist it is softer and shorter-lived than a perfume, so it is designed to be reapplied whenever you want a sweet top-up."),
      ("Does it make a good stocking filler?", "Yes. Its cheerful purple bottle and easy-to-love sweet scent make it a fun small gift.")],
     "done",
     "EAN 5056179305250 = Notino FR product image file (Mellow Marshmallow brume corps) + range EAN sequence (Welzo/Notino) – moderately strong. 100ml, purple bottle = Tesco + McGrocer. "
     "Scent: marshmallow = McGrocer + Tesco; vanilla = Tesco + Notino reviews (Tesco's rose/jasmine/amber single-source, not used). Light, non-sticky, wear alone/layer = Tesco + Notino. "
     "Vegan/97% natural only on McGrocer – not used. Notino markets it for women; supplier gender Unisex kept. Range may be winding down (McGrocer 'DNR').")

import sys as _s
if "chk" in _s.argv:
    [print(len(p["seo"][0]), len(p["seo"][1]), p["title"]) for p in P]; _s.exit()
write_outputs()
