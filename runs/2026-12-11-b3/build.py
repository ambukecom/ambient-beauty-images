import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
DEO = ("deodorant", GPC["personal-care"], {})
WASH = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Cream"]})
CREAM = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]})
GIFT = ("bath-gift-set", GPC["body-wash"], {"age-group": ["Adults"]})
SC = "Sabrina Carpenter"; SJP = "Sarah Jessica Parker"; SH = "Shakira"; SDJ = "Sol de Janeiro"
MIST_HOW = how("Spray onto pulse points – wrists, neck and behind the ears – or mist lightly over the body after showering.",
               "Top up through the day whenever you like.",
               "Keep away from the eyes; flammable – keep away from heat and flames.")
DEO_HOW = how("Shake well before use.",
              "Hold about 15cm away and spray onto clean, dry underarms or lightly over the body.",
              "Reapply as needed.",
              "Do not use on broken or irritated skin; flammable – keep away from heat and flames.")

# 1 Sabrina Carpenter Sweet Tooth Me Espresso Body Mist 236ml
item("0810023678878", "Sabrina Carpenter Sweet Tooth Me Espresso Body Mist 236ml", SC, "Women", "16.99", 5,
     "Body Mist", "236", "ml", *MIST(["Gourmand"], ["Vanilla"]),
     [SC, "Women", "Bath & Body", "Body Mist", "Me Espresso", "Sweet Tooth", "Gourmand"],
     ("Sabrina Carpenter Me Espresso Body Mist 236ml – Women's Gourmand Mist",
      "Shop Sabrina Carpenter Me Espresso Body Mist 236ml for women. A cosy coffee gourmand mist with cappuccino, biscotti, caramel and whipped cream."),
     "A coffee-shop gourmand – frothy cappuccino and espresso bean melting into biscotti, caramel and whipped cream.",
     "Sabrina Carpenter Sweet Tooth Me Espresso Body Mist 236ml is a women's body mist that wraps you in the playful Me Espresso fragrance from a light, spray-all-over bottle. "
     "As the name promises, coffee leads: cappuccino, cocoa powder and roasted espresso bean open the scent like a fresh brew. "
     "Vanilla orchid, night-blooming jasmine and crunchy biscotti soften it into something sweeter, before it settles into caramel drizzle, sugared amber and whipped cream for a cosy, dessert-like finish.",
     [notes(("Top", "Cappuccino, Cocoa Powder, Espresso Bean"),
            ("Heart", "Vanilla Orchid, Night-Blooming Jasmine, Biscotti"),
            ("Base", "Caramel Drizzle, Sugared Amber, Whipped Cream")),
      MIST_HOW],
     [("Brand", SC), ("Product Name", "Sweet Tooth Me Espresso Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Gourmand"),
      ("Best For", "Everyday wear, coffee dates and cosy days; autumn and winter especially")],
     [("Coffee lover's dream", "a real espresso-and-cappuccino opening rather than a generic sweet scent."),
      ("Cosy and comforting", "caramel, amber and whipped cream make it feel warm and snug on cold days."),
      ("Generous 236ml bottle", "plenty for spritzing all over and topping up whenever you like."),
      ("A fan favourite to gift", "an easy present for anyone who loves Sabrina Carpenter's Sweet Tooth world.")],
     [("What does Me Espresso smell like?", "Like a sweet coffee-shop treat – frothy cappuccino and cocoa first, then biscotti and soft florals, finishing with caramel and whipped cream."),
      ("Is Me Espresso the same as the original Sweet Tooth?", "No. The original Sweet Tooth is a creamy dessert scent, while Me Espresso is built around coffee, with cappuccino and espresso bean leading the way."),
      ("Can I layer it with the eau de parfum?", "Yes. Spritzing the mist all over and adding the Me Espresso eau de parfum on pulse points is an easy way to build a fuller coffee-gourmand trail.")],
     "done",
     "Supplier stockfile lists both EANs 0810023678878 + 0810023679219. 0810023678878 on Jomashop, Drogaraia, redperfumes.cl; UK EAN 0810023679219 on Superdrug (856136) + The Perfume Shop (35750BSPYBL). Name/236ml: Superdrug, Lookfantastic, Beauty Bay, TPS. Notes by tier agreed by Superdrug, Lookfantastic, Beauty Bay, TPS. Gourmand: Superdrug, Lookfantastic, Beauty Bay. Contains alcohol denat. (Lookfantastic, Beauty Bay). Different scent from original Sweet Tooth mist (Superdrug). Women (supplier, Superdrug, Drogaraia).")

# 2 Sarah Jessica Parker Lovely Body Mist 250ml
item("5060426151958", "Sarah Jessica Parker Lovely Body Mist 250ml", SJP, "Women", "17.49", 5,
     "Body Mist", "250", "ml", *MIST(["Woody", "Floral", "Musky"], ["Floral", "Woody"]),
     [SJP, "Women", "Bath & Body", "Body Mist", "Lovely", "White Amber"],
     ("Sarah Jessica Parker Lovely Body Mist 250ml – Women's White Amber Mist",
      "Shop Sarah Jessica Parker Lovely Body Mist 250ml for women. A soft white amber mist with lavender, orchid, patchouli and musk. Free UK delivery over £40."),
     "Soft, silky and quietly sophisticated – lavender and apple martini over orchid, white amber and musk.",
     "Sarah Jessica Parker Lovely Body Mist 250ml is a women's body mist fragranced with Lovely, the much-loved original Sarah Jessica Parker scent. "
     "It opens bright and slightly playful, with bergamot, lavender and a crisp apple martini accord. "
     "Patchouli, paperwhites and orchid give the heart a gentle, airy floral feel, and it dries down to cedarwood, white amber and musk – the silky, skin-like warmth that makes Lovely so easy to wear.",
     [notes(("Top", "Bergamot, Lavender, Apple Martini"),
            ("Heart", "Patchouli, Paperwhites, Orchid"),
            ("Base", "Cedarwood, White Amber, Musk")),
      MIST_HOW],
     [("Brand", SJP), ("Product Name", "Lovely Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "White Amber · Woody · Floral"),
      ("Best For", "Everyday and office wear, all year round")],
     [("A modern classic", "the original Lovely scent in a light mist you can wear head to toe."),
      ("Soft and polished", "white amber and musk give a clean, close-to-skin warmth that never feels heavy."),
      ("Big 250ml bottle", "generous enough for daily spritzing after the shower."),
      ("Easy to gift", "a safe, elegant choice for anyone who likes soft, understated scents.")],
     [("What does Lovely smell like?", "Soft and silky – a fresh hint of lavender and apple to start, then airy florals and a warm, clean finish of white amber, woods and musk."),
      ("Is the body mist the same scent as Lovely eau de parfum?", "Yes. The mist is fragranced with the original Lovely scent, in a lighter form that is ideal for spritzing all over or layering under the eau de parfum."),
      ("Is it suitable for the office?", "Yes. Lovely is gentle and polished rather than loud, so it works well for work and daytime wear.")],
     "done",
     "EAN 5060426151958 on Superdrug (708672, 'Lovely Body Mist Spray 250ml') + Harris Teeter URL digits. 250ml: Superdrug + Justmylook (brand US site lists 236ml – UK 250ml used, matches supplier). Notes = original Lovely (brand says mist is fragranced with the EDP); tiers agreed Superdrug + brand site (brand extra mandarin/rosewood not used). White amber: brand + Justmylook. Cruelty-free (Justmylook only) not used. Women (supplier, Superdrug, Justmylook).")

# 3 Sarah Jessica Parker Lovely You Body Mist 150ml
item("5060967730384", "Sarah Jessica Parker Lovely You Body Mist 150ml", SJP, "Women", "18.99", 5,
     "Body Mist", "150", "ml", *MIST(["Floral", "Musky"], ["Floral"]),
     [SJP, "Women", "Bath & Body", "Body Mist", "Lovely You", "Floral"],
     ("Sarah Jessica Parker Lovely You Body Mist 150ml – Women's Floral Mist",
      "Shop Sarah Jessica Parker Lovely You Body Mist 150ml for women. A soft floral mist with freesia, pink peony, orange blossom and vanilla orchid."),
     "A tender, luminous floral – freesia and plum blossom drifting into peony, orange blossom and soft musk.",
     "Sarah Jessica Parker Lovely You Body Mist 150ml is a women's body mist carrying Lovely You, a soft floral from Sarah Jessica Parker's Lovely family. "
     "It opens fresh and dewy with freesia, plum blossom and water lily. "
     "Orange blossom, pink peony and jasmine bloom in the heart, and the scent settles into a soft base of musk, vanilla orchid and benzoin that keeps it warm and comforting rather than sweet.",
     [notes(("Top", "Freesia, Plum Blossom, Water Lily"),
            ("Heart", "Orange Blossom, Pink Peony, Jasmine"),
            ("Base", "Musk, Vanilla Orchid, Benzoin")),
      MIST_HOW],
     [("Brand", SJP), ("Product Name", "Lovely You Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Musky"),
      ("Best For", "Daytime and everyday wear; spring and summer especially")],
     [("Fresh, feel-good florals", "a bouquet of freesia, peony and orange blossom that feels light and uplifting."),
      ("Soft, cosy finish", "musk, vanilla orchid and benzoin add a gentle warmth as it settles."),
      ("Handy 150ml size", "easy to keep on the dressing table or in a gym bag for quick refreshes."),
      ("A thoughtful gift", "perfect for fans of Lovely who want something brighter and more floral.")],
     [("What does Lovely You smell like?", "Like a fresh spring bouquet – dewy freesia and water lily first, then peony and orange blossom, finishing soft and musky with a touch of vanilla orchid."),
      ("How is Lovely You different from Lovely?", "Lovely is a silky white amber scent with lavender and patchouli; Lovely You is brighter and more openly floral, built around peony, orange blossom and freesia."),
      ("When is the best time to wear it?", "Its fresh floral character is lovely for daytime, warmer weather and whenever you want a light, pretty scent to spritz all over.")],
     "done",
     "EAN 5060967730384 matched on Beautyol (1 site) + supplier stockfile; 150ml size: Beautyol + Cosmetify (also lists 250ml; older US mist is 236ml/UPC 5060426156601). Notes agreed by theperfumespot (8oz mist) + Well (EDP 100ml). Floral: Well, theperfumespot, Cosmetify. Women (supplier, theperfumespot). No major UK retailer lists the 150ml – identity otherwise clear.")

# 4 Sarah Jessica Parker NYC Body Mist 250ml
item("5060426151972", "Sarah Jessica Parker NYC Body Mist 250ml", SJP, "Women", "16.99", 5,
     "Body Mist", "250", "ml", *MIST(["Fruity", "Floral"], ["Fruity", "Floral", "Vanilla"]),
     [SJP, "Women", "Bath & Body", "Body Mist", "SJP NYC", "Fruity Floral"],
     ("Sarah Jessica Parker NYC Body Mist 250ml – Women's Fruity Floral Mist",
      "Shop Sarah Jessica Parker NYC Body Mist 250ml for women. A juicy fruity floral mist with wild strawberries, gardenia, rose, rum and creamy vanilla."),
     "A city-chic fruity floral – wild strawberries and mandarin over gardenia and rose, warmed with rum and vanilla.",
     "Sarah Jessica Parker NYC Body Mist 250ml is a women's body mist in the SJP NYC fragrance, a bright and feminine fruity floral. "
     "It opens juicy and bright with Italian mandarin, white osmanthus and wild strawberries. "
     "A lush floral heart of gardenia, honeysuckle, mimosa and red rose follows, before it dries down to a smooth, slightly boozy base of vanilla absolute, sandalwood, rum and creamy musk.",
     [notes(("Top", "Italian Mandarin, White Osmanthus, Wild Strawberries"),
            ("Heart", "Gardenia, Honeysuckle, Mimosa, Red Rose"),
            ("Base", "Vanilla Absolute, Sandalwood, Rum, Creamy Musk")),
      MIST_HOW],
     [("Brand", SJP), ("Product Name", "NYC Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Days out, evenings and weekends; spring and summer especially")],
     [("Fun and flirty", "juicy strawberry and mandarin give it an instant feel-good lift."),
      ("Smooth, warm dry-down", "rum, vanilla and sandalwood add depth beyond a typical fruity mist."),
      ("Generous 250ml bottle", "plenty for spritzing over skin after the shower and topping up later."),
      ("Gift-ready", "a cheerful choice for anyone who loves fruity florals – or New York.")],
     [("What does SJP NYC smell like?", "Fruity and feminine – juicy strawberry and mandarin up top, a lush heart of gardenia and rose, and a warm, creamy finish with a hint of rum and vanilla."),
      ("Is the mist the same scent as SJP NYC eau de parfum?", "Yes. It carries the same SJP NYC notes in a lighter, spray-all-over form, so you can layer it with the eau de parfum."),
      ("Is it a sweet scent?", "It is fruity and gently sweet, but the floral heart and the sandalwood and musk base keep it smooth rather than sugary.")],
     "done",
     "EAN 5060426151972 on Superdrug (708676, 'NYC Body Mist Spray 250ml', no longer sold online). 250ml: Superdrug, Justmylook, Red Label Outlet. Notes by tier agreed by Superdrug, Justmylook, The Beauty Store + brand SJP NYC EDP page. Fruity floral: Superdrug + Justmylook. Hair use (Beauty Store only) and cruelty-free (Justmylook only) not used. Women (supplier, Superdrug, Justmylook).")

# 5 Shakira Dream Deodorant Spray 150ml
item("8411061964651", "Shakira Dream Deodorant Spray 150ml", SH, "Women", "12.99", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     [SH, "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "Dream"],
     ("Shakira Dream Deodorant Spray 150ml – Women's Fruity Floral Deodorant",
      "Shop Shakira Dream Deodorant Spray 150ml for women. A fragranced deodorant with blood orange, pink pepper, rose and caramel. Free UK delivery over £40."),
     "A fun, feminine body spray – blood orange and pink pepper over rose, caramel and vanilla.",
     "Shakira Dream Deodorant Spray 150ml is a women's fragranced deodorant spray scented with Dream, from Shakira's 'You Only Live Once' fragrance line. "
     "It opens with a juicy, zesty burst of blood orange lifted by a little pink pepper. "
     "A soft rose heart is sweetened by caramel, and the scent settles into a warm, creamy base of vanilla and musk, leaving you feeling fresh and lightly fragranced.",
     [notes(("Top", "Blood Orange, Pink Pepper"),
            ("Heart", "Rose, Caramel"),
            ("Base", "Vanilla, Musk")),
      DEO_HOW],
     [("Brand", SH), ("Product Name", "Dream Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Everyday freshness, the gym and on the go; all year round")],
     [("Feel-fresh fragrance", "juicy blood orange and pink pepper wake you up first thing."),
      ("Sweet, creamy finish", "caramel and vanilla give it a cosy warmth that lingers softly."),
      ("Matches the eau de toilette", "spray it alongside Shakira Dream EDT for a longer-lasting scent."),
      ("Great value top-up", "an affordable way to wear a favourite scent every day.")],
     [("What does Shakira Dream smell like?", "Bright and sweet – zesty blood orange with a hint of pepper, a rosy heart with caramel, and a soft vanilla and musk finish."),
      ("Is it an antiperspirant?", "No. It is a fragranced deodorant body spray that keeps you feeling fresh and scented; it is not described as an antiperspirant."),
      ("Can I use it with the Dream perfume?", "Yes. It shares the Dream scent, so it layers nicely with Shakira Dream eau de toilette.")],
     "done",
     "EAN 8411061964651 on Superdrug marketplace (mp-00488814, 'Dream You Only Live Once Deodorant Spray 150ml'), Branded Household + Beautyol. Notes = parent Dream EDT (2018), agreed by FragranceNet + theperfumespot (Rackhams similar); deodorant pages only say fruity top / floral heart / warm creamy base. Family not agreed (floral gourmand / citrus-floral / fruity) – 'Fruity · Floral' from Superdrug description. No 24h/antiperspirant claim. Women (supplier, Superdrug, Branded Household).")

# 6 Shakira Rock! Deodorant Spray 150ml
item("8411061964668", "Shakira Rock! Deodorant Spray 150ml", SH, "Women", "12.99", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     [SH, "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "Rock!"],
     ("Shakira Rock! Deodorant Spray 150ml – Women's Floral Deodorant",
      "Shop Shakira Rock! Deodorant Spray 150ml for women. A fragranced deodorant with citrus, passion fruit, orange blossom, jasmine and patchouli."),
     "A bold, sunny floral – citrus and passion fruit over orange blossom and jasmine, grounded with patchouli and amber.",
     "Shakira Rock! Deodorant Spray 150ml is a women's fragranced deodorant spray scented with Shakira's Rock! fragrance. "
     "It opens with sparkling bergamot, lemon and mandarin alongside juicy passion fruit. "
     "Orange blossom and jasmine bring a radiant floral heart, while patchouli, cedar, amber and musk give the dry-down a little edge and warmth.",
     [notes(("Top", "Bergamot, Lemon, Passion Fruit, Mandarin"),
            ("Heart", "Orange Blossom, Jasmine"),
            ("Base", "Patchouli, Cedar, Amber, Musk")),
      DEO_HOW],
     [("Brand", SH), ("Product Name", "Rock! Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Citrus"),
      ("Best For", "Everyday freshness, workouts and nights out; spring and summer especially")],
     [("Energising citrus start", "bergamot, lemon and passion fruit feel bright and upbeat."),
      ("Floral with attitude", "patchouli and amber give the pretty florals a confident edge."),
      ("Pairs with Rock! EDT", "layer it with the eau de toilette for a fuller scent."),
      ("Everyday essential", "a handy 150ml can for the bathroom shelf or gym bag.")],
     [("What does Shakira Rock! smell like?", "Fresh and fruity at first, with citrus and passion fruit, then floral with orange blossom and jasmine, finishing warmer with patchouli, amber and musk."),
      ("Is it more of a day or night scent?", "Both. The citrus opening suits daytime and workouts, while the patchouli and amber base gives it enough depth for an evening out."),
      ("How is Rock! different from Shakira Dream?", "Rock! is fresher and more floral with a patchouli edge, while Dream is sweeter, with caramel and vanilla in the mix.")],
     "done",
     "EAN 8411061964668 on Superdrug marketplace (mp-00505900, 'Rock! Deodorant Spray 150ml') + Beautyol (another Superdrug listing uses 8411061783436, likely older code). Notes = parent Rock! EDT (2014), agreed by Notino + FragranceNet (Notino tangerine = mandarin; lily/tiare single-source not used). Family: Notino floral chypre vs FragranceNet fruity floral – only 'floral' agreed. No 24h/antiperspirant claim. Women (supplier, Superdrug, Notino, FragranceNet).")

# 7 Sol de Janeiro Beija Flor Body Wash 385ml
item("0810912033757", "Sol de Janeiro Beija Flor Body Wash 385ml", SDJ, "Women", "28.49", 5,
     "Body Wash", "385", "ml", *WASH,
     [SDJ, "Women", "Bath & Body", "Body Wash", "Beija Flor", "Cheirosa 68", "Cacay Oil", "Vegan"],
     ("Sol de Janeiro Beija Flor Body Wash 385ml – Renewing Cream Body Wash",
      "Shop Sol de Janeiro Beija Flor Body Wash 385ml. A creamy, sulfate-free renewing body wash with cacay oil and squalane in the Cheirosa 68 scent."),
     "A creamy, skin-renewing wash in the juicy Cheirosa 68 scent – pink dragonfruit, lychee and Brazilian jasmine.",
     "Sol de Janeiro Beija Flor Body Wash 385ml is a creamy, low-lather body wash for women that cleanses gently while helping skin look renewed. "
     "Cacay oil, a gentle retinol alternative, encourages skin renewal, vegan squalane helps skin hold on to moisture, and flower acids lightly exfoliate as you wash. "
     "Every shower is scented with Cheirosa 68: juicy pink dragonfruit and lychee, a floral heart of Brazilian jasmine and a soft finish of sheer vanilla.",
     [keys(("Cacay oil", "A gentle retinol alternative that encourages skin renewal"),
           ("Vegan squalane", "Helps replenish skin and prevent moisture loss"),
           ("Flower acids", "Lightly exfoliate for smoother-feeling skin")),
      ("Scent", kd([("Fragrance", "Cheirosa 68 – fruity floral"), ("Key notes", "Pink Dragonfruit, Lychee, Brazilian Jasmine, Vanilla")])),
      how("Massage into wet skin all over the body for 30–60 seconds.",
          "Rinse away thoroughly.",
          "Follow with Beija Flor Elasti-Cream for the full Cheirosa 68 routine.")],
     [("Brand", SDJ), ("Product Name", "Beija Flor Body Wash"), ("Product Type", "Cream body wash"),
      ("Volume", "385ml / 13 fl oz"), ("Gender", "Women"), ("Formula", "Sulfate-free, vegan, cruelty-free"),
      ("Best For", "Daily showers; all year round")],
     [("Shower that works harder", "cacay oil and flower acids help skin look smoother and renewed while you wash."),
      ("Creamy, gentle lather", "a sulfate-free cream wash that leaves skin feeling soft, not stripped."),
      ("Holiday-worthy scent", "the fruity floral Cheirosa 68 fragrance makes every shower feel like a getaway."),
      ("Vegan and cruelty-free", "a formula you can feel good about using every day.")],
     [("What does Beija Flor body wash smell like?", "Fresh and fruity-floral – juicy pink dragonfruit and lychee with Brazilian jasmine and a soft touch of vanilla. It is the Cheirosa 68 scent."),
      ("Does it lather like a normal shower gel?", "It is a creamy, low-lather wash, so it feels more like a cleansing cream than a bubbly gel – a little massaged over wet skin is enough."),
      ("What should I pair it with?", "Follow with Beija Flor Elasti-Cream and the Cheirosa 68 Perfume Mist, which share the same scent, for a layered, longer-lasting fragrance.")],
     "done",
     "EAN match on Space NK UK (UK200040186, code 8109120337576 = UPC 0810912033757). Brand name 'Beija Flor Renewing Body Wash'; UK retailers 'Beija Flor Body Wash' (Space NK, Cult Beauty, Sephora UK). 385ml: brand + Cult Beauty + Space NK. Cacay oil retinol alternative: brand, Cult Beauty, Sephora UK, Space NK. Vegan squalane: brand + Sephora UK/Space NK. Flower acids exfoliate: brand + Cult Beauty. Cheirosa 68: brand, Sephora UK, Space NK; notes dragonfruit/lychee/jasmine/vanilla: brand + Cult Beauty. Sulfate-free (brand + Cult Beauty), vegan (brand + Sephora UK), cruelty-free (brand + Cult Beauty). Paraben-free (brand only) and collagen claims not used. Women (supplier; brand unisex positioning; Harvey Nichols/Walmart women's).")

# 8 Sol de Janeiro Beija Flor Elasti-Cream Body Cream 75ml
item("0810912032224", "Sol de Janeiro Beija Flor Elasti-Cream Body Cream 75ml", SDJ, "Women", "20.99", 5,
     "Body Cream", "75", "ml", *CREAM,
     [SDJ, "Women", "Bath & Body", "Body Cream", "Beija Flor", "Cheirosa 68", "Cacay Oil", "Vegan"],
     ("Sol de Janeiro Beija Flor Elasti-Cream 75ml – Women's Body Cream",
      "Shop Sol de Janeiro Beija Flor Elasti-Cream 75ml. A rich body cream with cacay oil and squalane for bouncy-feeling skin, in the Cheirosa 68 scent."),
     "A rich, bouncy body cream wrapped in Cheirosa 68 – pink dragonfruit, lychee and Brazilian jasmine.",
     "Sol de Janeiro Beija Flor Elasti-Cream Body Cream 75ml is a rich daily body cream for women, made to support skin's elasticity and bounce. "
     "Cacay oil, a plant-based retinol alternative, supports skin renewal, while plant squalane hydrates and helps prevent moisture loss, leaving skin feeling soft, smooth and supple. "
     "It is scented with Cheirosa 68, opening with juicy pink dragonfruit and lychee, blooming into Brazilian jasmine, hibiscus and ocean air, and settling into sheer vanilla and sun musk.",
     [keys(("Cacay oil", "A plant-based retinol alternative that supports skin renewal"),
           ("Plant squalane", "Hydrates and helps prevent moisture loss")),
      ("Scent", kd([("Fragrance", "Cheirosa 68 – fruity floral"),
                    ("Top", "Pink Dragonfruit, Lychee Essence"),
                    ("Heart", "Brazilian Jasmine, Ocean Air, Hibiscus"),
                    ("Base", "Sheer Vanilla, Sun Musk")])),
      how("Warm a little cream between your hands.",
          "Massage all over the body in circular motions, morning and night.",
          "For body use; avoid the eyes.")],
     [("Brand", SDJ), ("Product Name", "Beija Flor Elasti-Cream"), ("Product Type", "Body cream"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Formula", "Vegan, cruelty-free; paraben-, phthalate- and mineral-oil-free"),
      ("Best For", "Daily body care, morning and night; all year round")],
     [("Bouncy-feeling skin", "a rich cream designed to support elasticity and leave skin smooth and supple."),
      ("Skin-renewing care", "cacay oil offers a gentle, plant-based alternative to retinol."),
      ("Irresistible scent", "Cheirosa 68's fruity, floral freshness lingers softly on skin."),
      ("Travel-friendly 75ml", "a handy size for your bag, gym kit or holiday wash bag.")],
     [("What does Elasti-Cream smell like?", "Juicy and fresh – pink dragonfruit and lychee over Brazilian jasmine and hibiscus, drying down to soft vanilla and musk. It is the Cheirosa 68 scent."),
      ("Does it match the Beija Flor Body Wash?", "Yes. Both are scented with Cheirosa 68, so using the wash in the shower and then the Elasti-Cream gives a layered, longer-lasting fruity floral scent."),
      ("How often should I use it?", "Massage it in twice a day, morning and night, for skin that feels consistently soft and supple.")],
     "needs-review",
     "NEEDS REVIEW: EAN 0810912032224 not found on any retailer page (Space NK page shows only 0810912032200, likely 240ml) – check pack/size. Formula doubt: UK retailers (Sephora UK, Look Fantastic, Space NK) say plant collagen; current US brand page lists polypeptides instead – collagen NOT claimed in copy. Name/75ml: brand, Sephora UK, Look Fantastic. Cacay oil: brand, Sephora UK, Look Fantastic, Space NK. Plant squalane: brand + Sephora UK. Cheirosa 68 notes: brand + Look Fantastic. How to use: brand, Sephora UK, LF, Space NK. Vegan + cruelty-free + paraben/phthalate/mineral-oil-free: brand + Space NK. Clinical stats (brand only) not used. Women (supplier).")

# 9 Sol de Janeiro Beija Flor Jet Set
item("0810912034150", "Sol de Janeiro Beija Flor Jet Set Gift Set – Body Wash 90ml, Elasti-Cream 50ml & Perfume Mist 30ml", SDJ, "Women", "35.99", 5,
     "Gift Set", "90", "ml", *GIFT,
     [SDJ, "Women", "Bath & Body", "Gift Set", "Beija Flor", "Cheirosa 68", "Travel Size"],
     ("Sol de Janeiro Beija Flor Jet Set – Women's Body Care Gift Set",
      "Shop the Sol de Janeiro Beija Flor Jet Set: body wash, Elasti-Cream and Cheirosa 68 Perfume Mist in travel sizes. Free UK delivery over £40."),
     "A travel-ready Beija Flor routine – wash, cream and mist, all in the fruity floral Cheirosa 68 scent.",
     "The Sol de Janeiro Beija Flor Jet Set is a women's body care gift set bringing together three Beija Flor favourites in travel sizes: a 90ml Body Wash, a 50ml Elasti-Cream and a 30ml Brazilian Crush Cheirosa '68 Perfume Mist. "
     "The creamy wash with cacay oil and squalane cleanses and renews, the rich Elasti-Cream leaves skin feeling soft and bouncy, and the mist finishes the routine with a sheer veil of scent. "
     "All three share Cheirosa 68 – juicy pink dragonfruit and lychee, Brazilian jasmine and hibiscus, drying down to sheer vanilla and sun musk.",
     [("What's Inside", ul(["Beija Flor Body Wash 90ml", "Beija Flor Elasti-Cream 50ml", "Brazilian Crush Cheirosa '68 Perfume Mist 30ml"])),
      ("Scent", kd([("Fragrance", "Cheirosa 68 – fruity floral"),
                    ("Top", "Pink Dragonfruit, Lychee Essence"),
                    ("Heart", "Brazilian Jasmine, Ocean Air, Hibiscus"),
                    ("Base", "Sheer Vanilla, Sun Musk")])),
      how("Body Wash: massage into wet skin and rinse.",
          "Elasti-Cream: massage all over the body in circular motions, morning and night.",
          "Perfume Mist: spray all over the body, hair and clothes. Flammable – keep away from heat and flames.")],
     [("Brand", SDJ), ("Product Name", "Beija Flor Jet Set"), ("Product Type", "Body care gift set"),
      ("Contents", "Body Wash 90ml, Elasti-Cream 50ml, Cheirosa '68 Perfume Mist 30ml"), ("Gender", "Women"),
      ("Best For", "Gifting, travel and trying the Beija Flor range; all year round")],
     [("Complete routine in one", "wash, moisturise and mist with one coordinated scent that lasts longer when layered."),
      ("Travel-friendly sizes", "compact bottles ideal for holidays, weekends away and the gym bag."),
      ("Gift-ready", "a beautiful present for anyone who loves Sol de Janeiro or fruity floral scents."),
      ("Try before you commit", "an easy way to discover Beija Flor and Cheirosa 68 before buying full sizes.")],
     [("What is in the Beija Flor Jet Set?", "A 90ml Beija Flor Body Wash, a 50ml Beija Flor Elasti-Cream and a 30ml Brazilian Crush Cheirosa '68 Perfume Mist."),
      ("Are the sizes suitable for hand luggage?", "Each item is 90ml or smaller, so they fit within the usual 100ml limit for liquids in hand luggage – always check your airline's current rules."),
      ("What does Cheirosa 68 smell like?", "A fresh, juicy fruity floral – pink dragonfruit and lychee with Brazilian jasmine and hibiscus, finishing with sheer vanilla and musk.")],
     "done",
     "Supplier stockfile EANs 0810912034150 + 0810912038165. EAN match Space NK UK (UK200039748, 8109120341504). Name 'Beija Flor Jet Set' + contents (90ml wash, 50ml Elasti-Cream, 30ml Brazilian Crush Cheirosa '68 Perfume Mist) agreed by Look Fantastic, Cult Beauty, Space NK, Harrods, Sephora UK. Notes: Look Fantastic + Sephora UK. How to use: LF + Cult Beauty. Mist flammable (Space NK). Travel pouch (Harrods explicit only) not claimed. Set-level vegan (Sephora UK only) not claimed. Title made descriptive (supplier 'Gift Set 90ml Body Wash + 50ml Body Cream + 30ml Cheiorosa 68 Body Mist'). Women (supplier).")

# 10 Sol de Janeiro Bom Dia Bright Body Cream 75ml
item("0851604006710", "Sol de Janeiro Bom Dia Bright Body Cream 75ml", SDJ, "Women", "26.99", 5,
     "Body Cream", "75", "ml", *CREAM,
     [SDJ, "Women", "Bath & Body", "Body Cream", "Bom Dia", "Cheirosa 40", "AHA", "Vitamin C", "Vegan"],
     ("Sol de Janeiro Bom Dia Bright Body Cream 75ml – AHA & Vitamin C Cream",
      "Shop Sol de Janeiro Bom Dia Bright Body Cream 75ml. A retexturising daily body cream with fruit AHAs and vitamin C for brighter, smoother skin."),
     "A glow-giving daily body cream – fruit AHAs and vitamin C wrapped in warm Cheirosa 40, with black amber plum and vanilla woods.",
     "Sol de Janeiro Bom Dia Bright Body Cream 75ml is a retexturising, nourishing daily body cream for women that reveals visibly brighter, smoother skin. "
     "Fruit AHAs from mango and banana gently exfoliate and smooth rough texture, a vitamin C ester helps even out tone and add radiance, and cupuaçu butter keeps skin hydrated. "
     "It is scented with Cheirosa 40, a warm, rich blend of black amber plum and crème de cassis with jasmine and Brazilian orchid, drying down to vanilla woods and warm musk.",
     [keys(("Fruit AHAs (mango and banana)", "Gently exfoliate and retexturise for smoother, brighter-looking skin"),
           ("Vitamin C ester", "Helps even out skin tone and boost radiance"),
           ("Cupuaçu butter", "Hydrates and softens")),
      ("Scent", kd([("Fragrance", "Cheirosa 40 – warm and rich"),
                    ("Top", "Black Amber Plum, Crème de Cassis"),
                    ("Heart", "Jasmine, Brazilian Orchid"),
                    ("Base", "Vanilla Woods, Warm Musk")])),
      how("Apply daily, morning or night, all over the body.",
          "For faster results, use twice a day on rough or bumpy areas such as upper arms, thighs and legs.",
          "For body use only, not the face; as it contains AHAs, wear daily SPF on exposed skin.")],
     [("Brand", SDJ), ("Product Name", "Bom Dia Bright Body Cream"), ("Product Type", "Body cream"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Skin Concerns", "Rough or bumpy texture, dullness, uneven tone"),
      ("Best For", "Daily body care; all year round, especially before holidays and summer")],
     [("Brighter, smoother skin", "fruit AHAs and vitamin C target dullness and rough, bumpy texture."),
      ("Exfoliates as it moisturises", "a body cream and gentle resurfacing treatment in one step."),
      ("Warm, addictive scent", "Cheirosa 40's plum, cassis and vanilla woods feel cosy and glamorous."),
      ("Vegan and cruelty-free", "a feel-good formula for everyday use.")],
     [("Does Bom Dia Bright help with bumpy skin?", "It is designed for rough or bumpy texture – the fruit AHAs gently exfoliate, so areas like upper arms and thighs feel smoother with regular use."),
      ("Can I use it every day?", "Yes, it is a daily cream. Use it once a day, or twice a day on rough patches, and wear SPF on exposed skin as it contains AHAs."),
      ("What does Cheirosa 40 smell like?", "Warm and fruity – juicy black amber plum and cassis with soft jasmine and orchid, settling into creamy vanilla woods and musk.")],
     "done",
     "EAN 0851604006710 = Space NK code 8516040067108 (UK200030254; page covers 75ml + 240ml). Name/75ml: brand, Selfridges, Boots IE, Look Fantastic. Fruit AHAs (mango/banana) + vitamin C: brand, Sephora UK, Space NK, Boots IE. Cupuaçu butter: Sephora UK + Space NK. Cheirosa 40 notes: brand + Selfridges. How to use: brand, LF, Sephora UK, Boots IE, Selfridges. Body only + SPF: brand. Vegan: brand, Space NK, Selfridges, Sephora UK; cruelty-free: brand + Sephora UK. Willow bark, cajá, clinical stats, paraben-free (single-source) not used. Women (supplier).")

write_outputs()
