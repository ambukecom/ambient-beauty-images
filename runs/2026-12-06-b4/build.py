import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def MIST_HOW(extra=()):
    return ul(["Shake gently, then hold about 15–20cm from the body and mist over clean, dry skin.",
               "Spritz after a bath or shower, and refresh through the day whenever you like.",
               "Avoid the eyes and any irritated or broken skin."] + list(extra))

def item(bc, title, vendor, gender, price, qty, form, size, tags, seo, hook, opening, blocks, specs, love, faqs,
         status, note, kind="mist", of=(), fr=()):
    if kind == "mist":
        cat, gpc = TAXON["body-mist"], GPC["fragrance"]
        mf = {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": list(of), "fragrance": list(fr)}
    else:
        cat, gpc, mf = TAXON["deodorant"], GPC["personal-care"], {}
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=cat,
        price=price, cmp=None, qty=qty, form=form, size=size, unit="ml", gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(t, h, b): return ("Fragrance Notes", kd([("Top", t), ("Heart", h), ("Base", b)]))

# 1 Antonio Banderas Power of Seduction deodorant spray 150ml
item("8411061938232", "Antonio Banderas Power of Seduction Deodorant Spray 150ml", "Antonio Banderas", "Men", "14.49", 4,
     "Deodorant Spray", "150",
     ["Antonio Banderas", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Power of Seduction", "Citrus"],
     ("Antonio Banderas Power of Seduction Deodorant Spray 150ml – Men's",
      "Shop Antonio Banderas Power of Seduction Deodorant Spray 150ml for men. Apple and bergamot over lavender, sage and warm tonka. Free UK delivery over £40."),
     "A crisp, confident men's deodorant with a bright apple and bergamot opening, aromatic lavender and a warm tonka finish.",
     "Antonio Banderas Power of Seduction Deodorant Spray 150ml is a men's deodorant spray carrying Power of Seduction, the fresh citrus fragrance Banderas introduced in 2018. It starts with a clean, juicy snap of green apple and bergamot, turns more aromatic as lavender and sage come through, and settles into a warmer, smoother base of patchouli and tonka bean – fresh enough for the morning, with a little depth for the evening.",
     [notes("Apple, Bergamot", "Lavender, Sage", "Patchouli, Tonka Bean"),
      ("How to Use", ul(["Shake well and spray onto clean, dry underarms from about 15cm.",
                         "Use daily, after showering, and reapply as needed.",
                         "Do not use on irritated or broken skin, and keep away from the eyes."]))],
     [("Brand", "Antonio Banderas"), ("Product Name", "Power of Seduction"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml"), ("Gender", "Men"), ("Fragrance Family", "Citrus · Fresh · Woody"), ("Best For", "Everyday wear, work and the gym; all year")],
     [("Fresh but grown-up", "the apple and bergamot lift is balanced by herbs and a warm, woody base, so it never smells like a basic sports spray."),
      ("Matches the aftershave", "shares the Power of Seduction scent, so it layers easily with the Eau de Toilette."),
      ("Everyday essential", "a full 150ml spray at a friendly price – an easy top-up or stocking filler.")],
     [("What does Power of Seduction smell like?", "Clean and lively at first, like crisp green apple and citrus, then herbal and relaxed with lavender and sage, drying down warm and slightly sweet."),
      ("Is it the same scent as Power of Seduction Eau de Toilette?", "Yes, it carries the Power of Seduction fragrance, so you can wear it alone for a lighter touch or with the Eau de Toilette for a more lasting scent."),
      ("Is it different from King of Seduction or Blue Seduction?", "Yes. Power of Seduction is the fresh, apple-and-lavender scent in the Banderas range; King of Seduction and Blue Seduction are separate fragrances with their own deodorants.")],
     "done",
     "EAN 8411061938232 matched on GjirafaMall ('Deodorant sprej Antonio Banderas Power Of Seduction, 150 ml') and Época Cosméticos BR ('Desodorante Masculino 150ml'); Cosmetify UK lists the deo (no EAN). Notes agreed: top apple, bergamot (Parfumo, Época, Gjirafa); heart lavender, sage (Parfumo, Época, Cosmetify); base patchouli, tonka (Parfumo, Gjirafa, Cosmetify) – amber/musk left out (disagree). Family fresh citrus (Parfumo) / woody citrus (Gjirafa). 2018 = fragrance launch. '24H' only in product names – NOT claimed; aluminium/aerosol not confirmed. Google category Personal Care (2915). Men.",
     kind="deo")

# 2 Ariana Grande Ari Body Mist 236ml
item("0812256021674", "Ariana Grande Ari Body Mist 236ml", "Ariana Grande", "Women", "18.49", 5, "Body Mist", "236",
     ["Ariana Grande", "Women", "Bath & Body", "Body Mist", "Ari", "Fruity Floral", "Gourmand"],
     ("Ariana Grande Ari Body Mist 236ml – Women's Fruity Floral Gourmand",
      "Shop Ariana Grande Ari Body Mist 236ml for women. A sweet fruity floral body mist with juicy raspberry, pear, vanilla orchid and fluffy marshmallow."),
     "A sweet, playful fruity floral with juicy raspberry and pear, a vanilla orchid heart and a soft marshmallow finish.",
     "Ariana Grande Ari Body Mist 236ml is a women's body mist carrying Ari, the debut fragrance Ariana Grande launched in 2015. It opens bright and juicy with raspberry, pear and pink grapefruit, blooms into a creamy heart of vanilla orchid, rose buds and lily of the valley, then melts into the cosy sweetness that made Ari famous: fluffy marshmallow, soft musk and blonde woods. As a mist, it gives a lighter, airier veil of the scent that is easy to spritz on all over.",
     [notes("Raspberry, Pear, Pink Grapefruit", "Vanilla Orchid, Rose Buds, Lily of the Valley", "Marshmallow, Musk, Blonde Woods"),
      ("How to Use", MIST_HOW())],
     [("Brand", "Ariana Grande"), ("Product Name", "Ari"), ("Product Type", "Body mist"), ("Volume", "236ml / 8 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Gourmand"), ("Best For", "Everyday wear, school or work and sleepovers; all year")],
     [("The one that started it all", "Ariana's first fragrance, loved for its marshmallow-sweet signature."),
      ("Big, generous bottle", "236ml means you can mist freely from head to toe."),
      ("Light enough for every day", "a softer, airier take on the scent than the Eau de Parfum."),
      ("Fan-favourite gift", "an easy, affordable present for any Ariana fan.")],
     [("What does Ariana Grande Ari smell like?", "Like a sweet treat with a fruity twist – juicy berries and pear, creamy flowers, then fluffy marshmallow and soft musk that feel cosy and warm."),
      ("How is the body mist different from Ari Eau de Parfum?", "It is the same Ari scent in a lighter mist, so it feels softer and more casual. Mist it on after a shower, or wear it under the Eau de Parfum to build the scent."),
      ("Is it a good gift for a teenager?", "Yes. Its sweet, fun character and the large, affordable bottle make it a popular present for teens and young adults who love Ariana.")],
     "done",
     "EAN 0812256021674 matched on Superdrug ('Ariana Grande Ari Body Mist' 236ml, unavailable online). Notes for the mist agreed by Beauty Bay, Escentual, Parfumo (same tiers). Family fruity floral gourmand (Beauty Bay, Escentual). 236ml = 8 fl oz (Walmart, Perfume Spot). 2015 (Parfumo). No hair claim (separate Ari hair mist exists). Escentual ingredient list looks wrong – not used. Women.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla"])

# 3 Ariana Grande God Is A Woman Body Mist 236ml
item("0810101501715", "Ariana Grande God Is A Woman Body Mist 236ml", "Ariana Grande", "Women", "18.99", 2, "Body Mist", "236",
     ["Ariana Grande", "Women", "Bath & Body", "Body Mist", "God Is A Woman", "Floral", "Musky"],
     ("Ariana Grande God Is A Woman Body Mist 236ml – Women's Floral Musk",
      "Shop Ariana Grande God Is A Woman Body Mist 236ml for women. A floral musk with pear, ambrette, orris, rose and vanilla. Free UK delivery over £40."),
     "A soft, glowing floral musk with juicy pear and ambrette, powdery orris and rose, and a creamy vanilla-sandalwood base.",
     "Ariana Grande God Is A Woman Body Mist 236ml is a women's body mist inspired by the fragrance Ariana launched in 2021, named after her hit single. It opens with ripe pear and the warm, musky facets of ambrette seed, moves into an elegant heart of powdery orris and rose, and settles into a smooth, skin-like base of vanilla and sandalwood. The result feels radiant and self-assured rather than sugary – a more grown-up side of Ariana's scents, in a light, easy mist.",
     [notes("Pear, Ambrette", "Orris, Rose", "Vanilla, Sandalwood"), ("How to Use", MIST_HOW())],
     [("Brand", "Ariana Grande"), ("Product Name", "God Is A Woman"), ("Product Type", "Body mist"), ("Volume", "236ml / 8 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Musky"), ("Best For", "Daytime, dates and evenings out; autumn, winter and spring")],
     [("Softly sophisticated", "powdery orris and musky ambrette make it feel polished and grown-up."),
      ("Skin-close warmth", "the vanilla and sandalwood base gives a cosy, my-skin-but-better feel."),
      ("Head-to-toe mist", "a large 236ml bottle for a light, all-over veil of scent."),
      ("Empowering gift", "named after Ariana's hit single – a lovely present for a fan.")],
     [("What does God Is A Woman smell like?", "Soft and luminous: a hint of juicy pear, then powdery iris and rose wrapped in warm musk, finishing creamy with vanilla and smooth woods."),
      ("Is it sweet like Ari or Cloud?", "It is less sugary. God Is A Woman leans floral and musky with a creamy vanilla base, so it feels more refined than Ariana's candy-sweet scents."),
      ("Can I layer it with the Eau de Parfum?", "Yes. Mist it on after showering and add the Eau de Parfum on top for a fuller, longer-lasting version of the scent.")],
     "done",
     "EAN 0810101501715 matched on Superdrug ('God Is A Woman 236Ml Body Mist', unavailable online) and Triple Traders (UPC, 'Body Mist 8 fl oz'). Mist notes agreed by Perfumania + Triple Traders (EDP sources give cedarwood instead of sandalwood in the base – mist sources followed; 'Turkish' rose / 'Madagascar' vanilla origins left out). Family NOT agreed (Perfumania floral / oriental floral, Triple Traders fruity musk, TPS EDP fresh) – 'Floral · Fruity · Musky' is descriptive, check. 2021 = EDP launch. Vegan/clean claims only for EDP – not claimed. Women.",
     of=["Floral", "Musky"], fr=["Floral", "Rose", "Vanilla"])

# 4 Ariana Grande Mod Blush Body Mist 236ml
item("0810101503863", "Ariana Grande Mod Blush Body Mist 236ml", "Ariana Grande", "Women", "19.49", 5, "Body Mist", "236",
     ["Ariana Grande", "Women", "Bath & Body", "Body Mist", "Mod Blush", "Fruity Floral", "Woody"],
     ("Ariana Grande Mod Blush Body Mist 236ml – Women's Fruity Floral",
      "Shop Ariana Grande Mod Blush Body Mist 236ml for women. A rosy, flirty fruity floral with passion fruit, raspberry, magnolia, pear and Dreamwood."),
     "A rosy, flirty fruity floral of passion fruit and raspberry, dewy magnolia and a soft, woody Dreamwood glow.",
     "Ariana Grande Mod Blush Body Mist 236ml is a women's body mist from Ariana's MOD collection, launched in 2022 alongside MOD Vanilla. It opens with a juicy, sparkling burst of passion fruit, raspberry and Italian bergamot, softens into a heart of dewy magnolia, rose and pear, and dries down on a smooth, airy base of Ambrox, Dreamwood and musk. Fresh and pretty but with a warm, woody glow – a light, easy way to wear the scent every day.",
     [notes("Bergamot, Passion Fruit, Raspberry", "Magnolia, Rose, Pear", "Ambrox, Dreamwood, Musk"), ("How to Use", MIST_HOW())],
     [("Brand", "Ariana Grande"), ("Product Name", "Mod Blush"), ("Product Type", "Body mist"), ("Volume", "236ml / 8 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Woody"), ("Best For", "Daytime, brunch and holidays; spring and summer")],
     [("Pretty and fresh", "juicy tropical fruit and dewy petals make it feel bright and cheerful."),
      ("A modern woody finish", "Ambrox and Dreamwood give it a soft, glowing warmth instead of plain sweetness."),
      ("Part of the MOD duo", "pair it with MOD Vanilla on cooler days for a warmer, sweeter mood."),
      ("Generous size", "236ml for spritzing freely after every shower.")],
     [("What does Mod Blush smell like?", "Like a rosy blush in scent form – juicy passion fruit and raspberry, fresh magnolia and rose, then a creamy, softly woody glow."),
      ("How is Mod Blush different from Mod Vanilla?", "Mod Blush is the fruity floral one, bright with passion fruit and magnolia; Mod Vanilla is the warmer, sweeter gourmand of the pair."),
      ("When is the best time to wear it?", "It shines on warm days – spring and summer, brunches and holidays – but it is light enough to mist on any day you want a fresh, pretty lift.")],
     "done",
     "EAN 0810101503863 matched on Superdrug ('ARIANA GRANDE MOD BLUSH BODY MIST 236ML', unavailable online). Notes agreed by Ferwer (mist) + Parfumo EDP, consistent with Superdrug mist copy (pink pepper, sandalwood single-source for mist – left out; Walmart's differing notes ignored). Family fruity floral (Superdrug). 2022 (Ferwer, Parfumo). Mod Vanilla sibling (Parfumo). No hair claim. Women.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Rose"])

# 5 Ariana Grande Moonlight Body Mist 236ml
item("0812256023104", "Ariana Grande Moonlight Body Mist 236ml", "Ariana Grande", "Women", "18.99", 5, "Body Mist", "236",
     ["Ariana Grande", "Women", "Bath & Body", "Body Mist", "Moonlight", "Fruity Floral", "Sweet"],
     ("Ariana Grande Moonlight Body Mist 236ml – Women's Sweet Fruity Floral",
      "Shop Ariana Grande Moonlight Body Mist 236ml for women. A dreamy, sweet fruity floral body mist with plum, blackcurrant, marshmallow, peony and vanilla."),
     "A dreamy, moonlit fruity floral of dark plum and blackcurrant, toasted marshmallow and peony, with a warm vanilla-amber glow.",
     "Ariana Grande Moonlight Body Mist 236ml is a women's body mist carrying Moonlight, the dreamy fragrance Ariana launched in 2017. It opens with rich, juicy plum and blackcurrant, then softens into a sweet heart of toasted marshmallow and fluffy peony before settling into a warm, sensual base of sandalwood, vanilla and black amber. It is darker and more mysterious than Ari – a cosy evening take on Ariana's sweet style, in a light all-over mist.",
     [notes("Plum, Blackcurrant", "Marshmallow, Peony", "Sandalwood, Vanilla, Black Amber"), ("How to Use", MIST_HOW())],
     [("Brand", "Ariana Grande"), ("Product Name", "Moonlight"), ("Product Type", "Body mist"), ("Volume", "236ml / 8 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Sweet"), ("Best For", "Evenings, nights in and cosy days; autumn and winter")],
     [("Sweet with a twist of mystery", "dark plum and blackcurrant make it richer than a typical fruity mist."),
      ("Cosy evening scent", "marshmallow, vanilla and amber feel warm and comforting on cooler nights."),
      ("Mist from head to toe", "a large 236ml bottle for generous, all-over spritzing."),
      ("Gift-ready favourite", "a lovely present for Ariana fans who prefer a deeper, dreamier scent.")],
     [("What does Ariana Grande Moonlight smell like?", "Dreamy and sweet: dark juicy plum and blackcurrant, soft toasted marshmallow and peony, then a warm, creamy finish of vanilla, sandalwood and amber."),
      ("Is Moonlight sweeter than Ari?", "Both are sweet, but Moonlight is deeper and darker, with plum and amber, while Ari is lighter and brighter with raspberry, pear and marshmallow."),
      ("Is it better for day or night?", "Its warm, cosy character suits evenings and cooler months best, but as a light mist it is easy to wear any time.")],
     "done",
     "EAN 0812256023104 matched on Superdrug ('Ariana Grande Moonlight' body mist 236ml) and The Perfume Spot (UPC, '8 oz Body Mist for Women'). Mist notes agreed by Walmart mist + Perfume Spot; same as EDP on Parfumo + Ulta (black amber from Walmart mist + both EDP pages). Parfumo 'Moonlight (Body Mist)' page lists unrelated notes/unisex – looks wrong, ignored. Family fruity floral (Perfume Spot, Walmart). 2017. Women.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla", "Sandalwood"])

# 6 Ariana Grande Sweet Like Candy Body Mist 236ml
item("0812256022381", "Ariana Grande Sweet Like Candy Body Mist 236ml", "Ariana Grande", "Women", "19.49", 5, "Body Mist", "236",
     ["Ariana Grande", "Women", "Bath & Body", "Body Mist", "Sweet Like Candy", "Gourmand", "Fruity Floral"],
     ("Ariana Grande Sweet Like Candy Body Mist 236ml – Women's Gourmand",
      "Shop Ariana Grande Sweet Like Candy Body Mist 236ml for women. A candy-sweet gourmand with blackberry, pear, jasmine, marshmallow and vanilla."),
     "A candy-sweet gourmand of juicy blackberry and pear, sunny white flowers and a cloud of marshmallow and vanilla.",
     "Ariana Grande Sweet Like Candy Body Mist 236ml is a women's body mist carrying Sweet Like Candy, Ariana's third fragrance, launched in the UK in 2016. True to its name, it is unashamedly sweet: blackberry, pear and bergamot burst out first, a pretty heart of jasmine, honeysuckle and frangipani follows, and it melts into a dessert-like base of marshmallow, vanilla, crème de cassis and cashmere wood. In a mist it feels light and playful – like a sweet-shop treat you can spritz on all over.",
     [notes("Blackberry, Bergamot, Pear", "Jasmine, Honeysuckle, Frangipani", "Marshmallow, Vanilla, Crème de Cassis, Cashmere Wood"),
      ("How to Use", MIST_HOW())],
     [("Brand", "Ariana Grande"), ("Product Name", "Sweet Like Candy"), ("Product Type", "Body mist"), ("Volume", "236ml / 8 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Gourmand · Fruity · Floral"), ("Best For", "Everyday fun, parties and sleepovers; autumn and winter")],
     [("Pure sweet-tooth joy", "marshmallow, vanilla and berry liqueur make it a true treat of a scent."),
      ("Not just sugar", "jasmine, honeysuckle and frangipani add a pretty floral lift so it stays wearable."),
      ("Big and spritzable", "236ml for misting all over after every shower."),
      ("Perfect present", "a playful, affordable gift for teens and Ariana fans.")],
     [("What does Sweet Like Candy smell like?", "Like a pick-and-mix bag with flowers on the side – juicy blackberry and pear, soft white blossoms, then fluffy marshmallow and creamy vanilla."),
      ("Is it too sweet for everyday wear?", "It is definitely sweet, but the mist is light and airy, so it feels fun rather than heavy. If you love gourmand scents, it is an easy everyday pick."),
      ("Is it the same scent as Sweet Like Candy perfume?", "Yes, it is the same Sweet Like Candy fragrance in a lighter body mist, perfect for layering under the Eau de Parfum or wearing on its own.")],
     "done",
     "EAN 0812256022381 matched on Superdrug ('Sweet like Candy Body Mist 236ml', no longer online) and Proshop.no ('Body Mist Spray 236 ml'). Notes agreed by Parfumo mist + EDP, Escentual mist, Beauty Bay mist, Cosmetics Business launch article (Beauty Bay tiers differ for marshmallow/cassis; whipped cream, Ambrox, amber, vanilla orchid single-source – left out). Family fruity floral gourmand (Beauty Bay, Escentual, Parfumo). 2016 UK launch (Cosmetics Business, Parfumo). Contains alcohol. Women.",
     of=["Gourmand", "Fruity", "Floral"], fr=["Fruity", "Floral", "Jasmine", "Vanilla"])

# 7 Ariana Grande Thank U Next 2.0 Body Mist 236ml
item("0812256027591", "Ariana Grande Thank U, Next 2.0 Body Mist 236ml", "Ariana Grande", "Women", "19.49", 5, "Body Mist", "236",
     ["Ariana Grande", "Women", "Bath & Body", "Body Mist", "Thank U, Next 2.0", "Fruity Floral", "Sweet"],
     ("Ariana Grande Thank U, Next 2.0 Body Mist 236ml – Women's Fruity",
      "Shop Ariana Grande Thank U, Next 2.0 Body Mist 236ml for women. A juicy, fresh fruity floral with strawberry, apple, white orchid and marshmallow."),
     "A juicy, upbeat fruity floral of wild strawberry, crisp apple and pomegranate, white orchid and a soft marshmallow-musk finish.",
     "Ariana Grande Thank U, Next 2.0 Body Mist 236ml is a women's body mist carrying Thank U, Next 2.0, the 2021 follow-up to Ariana's much-loved Thank U, Next. Where the original is creamy and coconutty, 2.0 is brighter and juicier: it opens with wild strawberry, crisp apple and pomegranate, blooms into a heart of white orchid and jasmine, and settles on a soft, sweet base of marshmallow, musk and sandalwood. A fresh, fun scent that is easy to mist on every day.",
     [notes("Apple, Strawberry, Pomegranate", "White Orchid, Jasmine", "Marshmallow, Musk, Sandalwood"), ("How to Use", MIST_HOW())],
     [("Brand", "Ariana Grande"), ("Product Name", "Thank U, Next 2.0"), ("Product Type", "Body mist"), ("Volume", "236ml / 8 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"), ("Best For", "Daytime, weekends and holidays; spring and summer")],
     [("Bright and juicy", "strawberry, apple and pomegranate give it a sunny, feel-good energy."),
      ("Soft, sweet finish", "marshmallow and musk keep it cosy without being heavy."),
      ("Everyday spritz", "a light 236ml mist to wear from morning to night."),
      ("A fresh twist for fans", "a new take on Thank U, Next for anyone who loved the original.")],
     [("What does Thank U, Next 2.0 smell like?", "Like a bowl of fresh strawberries and crisp apples next to white flowers, finishing soft and sweet with marshmallow and musk."),
      ("How is 2.0 different from the original Thank U, Next?", "The original is creamy with pear, coconut and macaron notes; 2.0 is fruitier and fresher, led by strawberry, apple and pomegranate with white orchid."),
      ("Is it good for summer?", "Yes. Its juicy fruit and light floral heart make it a great warm-weather mist, and it is easy to reapply from the large bottle.")],
     "done",
     "EAN 0812256027591 matched on Superdrug ('Thank U Next 2.0 236Ml Body Mist', no longer online) and The Perfume Spot (UPC, '8 oz body mist'). Notes agreed by Perfume Spot mist, Perfumania mist, Parfumo EDP; Superdrug 2.0 blog names same notes. Woolworths SA 2.0 page lists ORIGINAL TUN notes – retailer error, ignored. Family floral fruity (Perfumania) / fruity (Perfume Spot). 2021 = EDP. Title written 'Thank U, Next 2.0' as the brand does. Women.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Jasmine", "Sandalwood"])

# 8 Ariana Grande Thank U, Next Body Mist 236ml
item("0812256025269", "Ariana Grande Thank U, Next Body Mist 236ml", "Ariana Grande", "Women", "19.49", 4, "Body Mist", "236",
     ["Ariana Grande", "Women", "Bath & Body", "Body Mist", "Thank U, Next", "Fruity Floral", "Gourmand"],
     ("Ariana Grande Thank U, Next Body Mist 236ml – Women's Fruity Floral",
      "Shop Ariana Grande Thank U, Next Body Mist 236ml for women. A creamy, sweet fruity floral with white pear, raspberry, coconut, rose and macaron."),
     "A creamy, carefree fruity floral of white pear and wild raspberry, coconut and pink rose, finished with sugary macaron and musk.",
     "Ariana Grande Thank U, Next Body Mist 236ml is a women's body mist carrying Thank U, Next, the 2019 fragrance named after Ariana's chart-topping single. It opens with juicy white pear and wild raspberry, turns creamy and tropical as coconut meets soft pink rose petals, and finishes on a sweet, powdery trail of macaron sugar and musk. Light, uplifting and a little bit indulgent – in a mist that is easy to spritz from head to toe.",
     [notes("White Pear, Wild Raspberry", "Coconut, Pink Rose", "Macaron Sugar, Musk"), ("How to Use", MIST_HOW())],
     [("Brand", "Ariana Grande"), ("Product Name", "Thank U, Next"), ("Product Type", "Body mist"), ("Volume", "236ml / 8 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Sweet"), ("Best For", "Everyday wear, holidays and nights out; spring and summer")],
     [("Creamy and tropical", "coconut gives it a sunny, holiday feel that sets it apart from other sweet mists."),
      ("Sweet, not sticky", "the macaron and musk finish is soft and powdery rather than sugary-heavy."),
      ("Spritz all over", "236ml of mist for a light, all-day veil of scent."),
      ("Instantly recognisable", "a fan-favourite Ariana scent and an easy gift.")],
     [("What does Thank U, Next smell like?", "Like a tropical dessert – juicy pear and raspberry, creamy coconut and soft rose, finishing with sweet macaron and clean musk."),
      ("Is this the original Thank U, Next or 2.0?", "This is the original Thank U, Next from 2019, with pear, coconut and macaron. Thank U, Next 2.0 is a fruitier version led by strawberry and apple."),
      ("Can I wear it every day?", "Yes. As a body mist it is lighter than the Eau de Parfum, so it suits everyday wear; reapply through the day whenever you want a refresh.")],
     "done",
     "EAN 0812256025269 matched on Superdrug ('Ariana Grande Thank U Next' body mist 236ml, in stores only) and The Perfume Spot (UPC, '8 oz Body Mist'); Tesco marketplace 236ml / 8 fl oz. Notes agreed by Perfume Spot mist, Parfumo mist, The Perfume Shop EDP (Tesco's extra notes ignored). Family floral (TPS) / fruity floral gourmand (Tesco) – 'Fruity · Floral · Sweet'. 2019 = EDP launch (TPS, GMA). Long-lasting NOT claimed (reviews mixed). Women.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Rose"])

# 9 Armaf Club de Nuit Blue Iconic Body Spray 200ml (needs-review)
item("6295199802373", "Armaf Club de Nuit Blue Iconic Body Spray 200ml", "Armaf", "Men", "13.99", 4, "Body Spray", "200",
     ["Armaf", "Men", "Bath & Body", "Body Spray", "Club de Nuit", "Blue Iconic", "Woody Citrus"],
     ("Armaf Club de Nuit Blue Iconic Body Spray 200ml – Men's Woody Citrus",
      "Shop Armaf Club de Nuit Blue Iconic Body Spray 200ml for men. A fresh, spicy woody citrus with grapefruit, mint, ginger, incense and sandalwood."),
     "A fresh, spicy woody citrus with zesty grapefruit and mint, warm ginger and a smooth incense-sandalwood trail.",
     "Armaf Club de Nuit Blue Iconic Body Spray 200ml is a men's perfumed body spray carrying the Club de Nuit Blue Iconic scent. It opens bright and invigorating with grapefruit, lemon, mint and a prickle of pink pepper, warms through a spicy heart of ginger, nutmeg and jasmine, and dries down to a deeper base of incense, amber, sandalwood and patchouli. Fresh enough for the daytime but with a smoky, woody depth – an easy all-over spray for before you head out.",
     [notes("Grapefruit, Lemon, Mint, Pink Pepper", "Ginger, Nutmeg, Jasmine", "Incense, Amber, Sandalwood, Patchouli"),
      ("How to Use", ul(["Shake well and hold about 15–20cm away.", "Spray onto clean skin – chest, neck and shoulders – or lightly over clothing.",
                         "Let it dry before dressing; avoid the eyes and irritated skin."]))],
     [("Brand", "Armaf"), ("Product Name", "Club de Nuit Blue Iconic"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
      ("Gender", "Men"), ("Fragrance Family", "Woody · Citrus · Aromatic"), ("Best For", "Work, the gym bag and evenings out; all year")],
     [("Fresh start, smoky finish", "zesty citrus and mint open up into warm spice and incense for real depth."),
      ("Wear it your way", "spray on skin or over clothes for a quick all-over refresh."),
      ("Partner to the EDP", "pairs with Club de Nuit Blue Iconic Eau de Parfum to keep the scent going."),
      ("Generous size, small price", "200ml of a crowd-pleasing scent at an everyday price.")],
     [("What does Club de Nuit Blue Iconic smell like?", "Fresh and energising at first – grapefruit, lemon and cool mint – then warmer with ginger and nutmeg, finishing smoky and woody with incense and sandalwood."),
      ("Can I use it with the Blue Iconic Eau de Parfum?", "Yes. It carries the same Blue Iconic scent, so spray it all over first and add the Eau de Parfum to pulse points for a fuller, longer-lasting effect."),
      ("Can I spray it on my clothes?", "Yes, it can be sprayed lightly over clothing as well as on skin; test on a hidden area first with delicate fabrics.")],
     "needs-review",
     "needs-review: EAN 6295199802373 NOT matched anywhere; Cosmetify lists 'Armaf Club De Nuit Blue Iconic Body Spray 200ml' (no EAN). Notes taken from 250ml body spray pages (o2morny, TheSkinFit) + IntenseOud EDP, agreed tiers only (coriander, melon, cedar, labdanum 2 sources – left out for safety; vetiver 1 source). Family woody citrus (o2morny) / aromatic woody (TheSkinFit). Use on skin or clothing (Cosmetify, TheSkinFit). Aerosol, long-lasting, fast-drying NOT confirmed – not claimed. Check can (size, notes). Men.",
     of=["Woody", "Citrus", "Aromatic"], fr=["Citrus", "Woody", "Spicy", "Sandalwood"])

# 10 Armaf Club de Nuit Milestone Body Spray 200ml (supplier Unisex)
item("6295199802397", "Armaf Club de Nuit Milestone Body Spray 200ml", "Armaf", "Unisex", "13.99", 5, "Body Spray", "200",
     ["Armaf", "Unisex", "Bath & Body", "Body Spray", "Club de Nuit", "Milestone", "Fresh Aquatic"],
     ("Armaf Club de Nuit Milestone Body Spray 200ml – Unisex Fresh Aquatic",
      "Shop Armaf Club de Nuit Milestone Body Spray 200ml, unisex. A fresh aquatic with bergamot, red fruits, sea notes, violet, sandalwood and musk."),
     "A fresh, airy aquatic of bergamot, red fruits and sea notes over soft violet, sandalwood and a clean musky trail.",
     "Armaf Club de Nuit Milestone Body Spray 200ml is a unisex perfumed body spray carrying the Club de Nuit Milestone scent. It opens with a bright, breezy mix of bergamot, red fruits and salty sea notes, softens into a heart of violet with creamy sandalwood and white woods, and dries down to a clean, modern base of vetiver, musk and Ambroxan. It feels like a sunlit sea breeze with a soft, woody glow – easy to spray on all over before you head out.",
     [notes("Bergamot, Red Fruits, Sea Notes", "Violet, Sandalwood, White Woods", "Vetiver, Musk, Ambroxan"),
      ("How to Use", ul(["Shake well and hold about 15–20cm away.", "Spray onto clean, dry skin – chest, neck and arms – and let it dry before dressing.",
                         "Avoid the eyes and any irritated skin."]))],
     [("Brand", "Armaf"), ("Product Name", "Club de Nuit Milestone"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
      ("Gender", "Unisex"), ("Fragrance Family", "Fresh · Aquatic · Woody"), ("Best For", "Daytime, holidays and the office; spring and summer")],
     [("Clean sea-breeze feel", "salty marine notes and bergamot keep it fresh and uplifting."),
      ("Soft, modern finish", "violet, sandalwood and Ambroxan give it a smooth, polished trail."),
      ("Shareable scent", "a fresh unisex profile that suits anyone who likes clean, airy fragrances."),
      ("Top up the EDP", "pairs with Club de Nuit Milestone Eau de Parfum for more lasting freshness.")],
     [("What does Club de Nuit Milestone smell like?", "Like a fresh sea breeze with a fruity spark – bergamot, red berries and salty air – softening into violet and creamy woods with a clean musky finish."),
      ("Is Milestone for men or women?", "It is sold here as unisex. Some retailers list the body spray for men, but its fresh, aquatic-woody character suits anyone who enjoys clean scents."),
      ("Is it good for hot weather?", "Yes. Its marine freshness makes it a great choice for spring, summer and holidays, and the generous 200ml size makes it easy to reapply through the day.")],
     "done",
     "EAN 6295199802397 matched on The Perfume Spot ('Club De Nuit Milestone 6.8 oz body spray for men'); Cosmetify + Kiwla list the 200ml body spray (no EAN). Notes agreed by Cosmetify spray, Perfume Spot spray, Parfumdreams EDP (lemon single source; Ambroxan 2 sources, Perfume Spot 'ambergris'). Family fresh aquatic woody (Kiwla, Perfume Spot, Cosmetify fresh). GENDER: supplier Unisex kept; Kiwla/Parfumdreams unisex, Cosmetify + Perfume Spot list it for MEN – owner to confirm. Long-lasting only generic retailer copy – not claimed. Unisex.",
     of=["Fresh", "Aquatic", "Woody"], fr=["Fresh", "Aquatic", "Fruity", "Sandalwood"])

write_outputs()
