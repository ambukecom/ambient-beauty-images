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
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
CL, LT = "Clarins", "Lattafa"
LT, ZM = "Lattafa", "Zimaya"

def mist(bc, name, gender, qty, pyr, fam, best, of, fr, seo, hook, opening, love, faqs, status, note, tagx):
    title = f"Lattafa {name} Perfumed Body Mist 250ml"
    item("Bath & Body", bc, title, LT, gender, "18.99", qty, "Body Mist", "250", "ml", "body-mist", GPC["fragrance"],
         {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr},
         [LT, gender, "Bath & Body", "Body Mist", name, "Perfume Mist"] + tagx, seo, hook, opening,
         [("Fragrance Notes", kd(pyr)),
          how("Spray over the body after a shower, from a short distance.",
              "Refresh through the day whenever you like.",
              "Flammable – for external use only. Avoid the eyes.")],
         [("Brand", LT), ("Product Name", f"{name} Perfume Mist"), ("Product Type", "Perfumed body mist"),
          ("Volume", "250ml / 8.4 fl oz"), ("Gender", gender), ("Fragrance Family", fam), ("Best For", best)],
         love, faqs, status, note)

# ---------------------------------------------------------------- 1 Lattafa Ana Abiyedh Rouge EDP 60ml
frag(bc="6291107454412", vendor=LT, title="Lattafa Ana Abiyedh Rouge Eau de Parfum 60ml", gender="Unisex",
     size="60", price="23.99", qty=5,
     pyr=[("Top", "Pear, Bergamot"), ("Heart", "Caramel, Geranium"), ("Base", "Ambergris, Musk, Oakmoss")],
     family="Amber · Sweet · Fruity · Spicy", best_for="Evenings out and cosy days, autumn and winter",
     hook="A glowing, sweet amber – juicy pear and bergamot melting into caramel and a warm ambergris-musk finish.",
     opening="Lattafa Ana Abiyedh Rouge Eau de Parfum 60ml is a unisex amber fragrance and the warm, red-hued sister of Lattafa's Ana Abiyedh. "
             "It opens bright and juicy, with pear and a sparkle of bergamot. "
             "The heart turns sweet and slightly spicy as caramel meets green, peppery geranium, giving the scent its glowing, rosy-red character. "
             "It dries down to ambergris, musk and a touch of oakmoss for a smooth, airy warmth that sits close to the skin and leaves a sweet trail. "
             "As an eau de parfum it wears with good presence, and the compact 60ml bottle is easy to carry.",
     love=[("Sweet but airy", "caramel and amber feel luminous rather than heavy, thanks to the fresh fruity opening."),
           ("Easy to share", "a unisex scent that works just as well on anyone who loves warm, sweet fragrances."),
           ("Handbag-friendly size", "the 60ml bottle slips easily into a bag for evenings out."),
           ("Great-value gift", "a polished, luxurious-smelling fragrance at an affordable price.")],
     faqs=[("What does Ana Abiyedh Rouge smell like?", "Like warm spun sugar on skin: a fresh, juicy pear start, a glowing caramel heart with a green-spicy edge from geranium, and a soft, radiant amber-musk finish."),
           ("How is it different from the original Ana Abiyedh?", "The original Ana Abiyedh is a soft, clean musk. Rouge is warmer and sweeter, with caramel and ambergris giving it a richer, amber glow."),
           ("When is the best time to wear it?", "Its sweet amber warmth shines in autumn and winter and in the evening, though the fruity opening keeps it pleasant for cooler daytime wear too.")],
     note="EAN 6291107454412 = Safwa Boutique (60ml EDP). Pyramid = lattafa.com + Parfumo + allbeauty (pear/bergamot, caramel/geranium, ambergris/musk/oakmoss agree; kumquat brand + allbeauty only – left out). "
          "Amber/sweet/spicy = allbeauty + Parfumo + brand ('woody spicy'). Gender: supplier Unisex kept; brand site files it under Women but text says women and men, Parfumo women, allbeauty/Safwa women and men. "
          "BR540 comparison = Parfumo only – not used. Launch year single-source – left out.",
     seo_t="Lattafa Ana Abiyedh Rouge Eau de Parfum 60ml – Unisex Amber",
     seo_d="Shop Lattafa Ana Abiyedh Rouge 60ml Eau de Parfum, unisex. A sweet amber scent of pear, caramel, geranium and ambergris musk. Free UK delivery over £40.",
     of=["Oriental", "Fruity", "Spicy"], fr=["Fruity", "Oriental"], pname="Ana Abiyedh Rouge", **EDP)

# ---------------------------------------------------------------- 2 Lattafa Raghba Wood Intense EDP 100ml
frag(bc="6291106064070", vendor=LT, title="Lattafa Raghba Wood Intense Eau de Parfum 100ml", gender="Men",
     size="100", price="23.49", qty=3,
     pyr=[("Top", "Liquorice, Caramel, Guaiac Wood, Cedar"), ("Heart", "Oud, Sandalwood, Cashmere Wood, Sugar"),
          ("Base", "Incense, Amber, Vanilla, Oakmoss, Musk")],
     family="Woody · Oriental · Smoky · Sweet", best_for="Evenings and cold-weather wear, autumn and winter",
     hook="A dark, sweet woody oriental – liquorice and caramel over smoky oud, incense and vanilla.",
     opening="Lattafa Raghba Wood Intense Eau de Parfum 100ml is a men's woody oriental fragrance that takes the sweetness Raghba is known for and grounds it in deep, smoky woods. "
             "It opens with an unusual mix of liquorice and caramel set against dry guaiac wood and cedar. "
             "The heart lives up to the 'Wood Intense' name: oud, sandalwood and soft cashmere wood build a rich, dense core, lifted by a touch of sugar. "
             "Incense, amber, vanilla, oakmoss and musk give a warm, resinous dry-down with a gentle smoky edge that lingers on skin and clothes.",
     love=[("Sweet meets smoky", "liquorice and caramel give way to oud and incense for a scent that feels both cosy and bold."),
           ("Made for the cold", "dense woods and warm amber come into their own on winter evenings."),
           ("Big bottle, small price", "a full 100ml of a rich oriental fragrance at an everyday price."),
           ("A confident gift", "a strong choice for men who like warm, statement scents.")],
     faqs=[("What does Raghba Wood Intense smell like?", "Like a fireside treat: sticky liquorice and caramel up front, a deep heart of oud and smooth woods, and a resinous incense and vanilla finish with a soft smoky glow."),
           ("Is it very sweet?", "It has a clear sweetness from caramel, sugar and vanilla, but the oud, guaiac wood and incense keep it dark and woody rather than sugary."),
           ("Is it suitable for daytime wear?", "It is a rich, intense scent best suited to evenings and cooler days. For daytime or the office, one or two sprays is plenty.")],
     note="EAN 6291106064070 = Galaxus (100ml EDP). Pyramid = Parfumo + Notino UK + FragranceX + Galaxus (Galaxus omits musk). Woody oriental = Notino + Galaxus + Parfumo accords (smoky, sweet). "
          "Men = supplier + Notino + Parfumo + Galaxus (FragranceX/Perfumania list unisex). Launch year single-source – left out.",
     seo_t="Lattafa Raghba Wood Intense Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Lattafa Raghba Wood Intense 100ml Eau de Parfum for men. A smoky, sweet woody oriental with liquorice, caramel, oud and incense. Free UK delivery.",
     of=["Woody", "Oriental"], fr=["Woody", "Oriental", "Vanilla"], pname="Raghba Wood Intense", **EDP)

# ---------------------------------------------------------------- 3 Lattafa Pride Thouq EDP 80ml
frag(bc="6290360590127", vendor=LT, title="Lattafa Pride Thouq Eau de Parfum 80ml", gender="Unisex",
     size="80", price="26.99", qty=5,
     pyr=[("Top", "Lychee, Bergamot"), ("Heart", "Rose, Incense"), ("Base", "Amber, Vetiver")],
     family="Floral · Amber · Sweet · Powdery", best_for="Date nights, special occasions and everyday elegance, spring and autumn",
     hook="A sweet, powdery rose – juicy lychee and bergamot opening onto rose, soft incense and amber.",
     opening="Lattafa Pride Thouq Eau de Parfum 80ml is a unisex floral amber fragrance from Lattafa's Pride line. "
             "It opens with juicy lychee and a fresh twist of bergamot, sweet and sparkling at once. "
             "Rose takes centre stage in the heart, given a soft, misty depth by incense that keeps it from feeling simply pretty. "
             "The dry-down settles on warm amber and a clean, earthy touch of vetiver, leaving a smooth, powdery rose glow on the skin.",
     love=[("A modern rose", "lychee and incense give the rose a fresh, contemporary twist."),
           ("Short, elegant composition", "six well-chosen notes that blend into a smooth, polished scent."),
           ("Wear it anywhere", "soft enough for daytime, special enough for an evening out."),
           ("A thoughtful gift", "a lovely present for anyone who adores rose but wants something a little different.")],
     faqs=[("What does Thouq smell like?", "Like a bouquet of sweet roses with a bowl of fresh lychees beside it, wrapped in a soft veil of incense and warm amber."),
           ("Can men wear Thouq?", "Yes. It is a unisex fragrance; the incense, amber and vetiver give the rose a warmth that suits anyone who enjoys floral scents, though many find it leans slightly feminine."),
           ("When should I wear it?", "It is lovely in spring and autumn, and its powdery sweetness makes it a good choice for date nights, weddings and special occasions.")],
     note="EAN 6290360590127 = Bjutip (80ml EDP U). Lattafa Pride line = Parfumo + Notino UK + FragranceX. Pyramid = Parfumo + Notino UK + FragranceX + Bjutip (exact match). "
          "Floral amber = FragranceX + Notino ('oriental') + Bjutip ('floral') + Parfumo accords (sweet, powdery). Unisex = supplier + Notino + Bjutip + Parfumo (FragranceX 'leaning feminine'; Perfume.com files under women). "
          "Delina comparison = Parfumo only – not used. Title uses 'Lattafa Pride' like the existing Pride listings.",
     seo_t="Lattafa Pride Thouq Eau de Parfum 80ml – Unisex Floral Amber",
     seo_d="Shop Lattafa Pride Thouq 80ml Eau de Parfum, unisex. A sweet, powdery floral amber with lychee, rose, incense and amber. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Powdery"], fr=["Rose", "Floral", "Fruity"], pname="Pride Thouq", **EDP)

# ---------------------------------------------------------------- 4 Lattafa Velvet Oud EDP 100ml
frag(bc="6291106069525", vendor=LT, title="Lattafa Velvet Oud Eau de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Cardamom, Bergamot"), ("Heart", "Violet Leaf, Patchouli"), ("Base", "Suede, Oud, Amber, Musk, Oakmoss")],
     family="Woody · Amber · Leather", best_for="Evenings and special occasions, autumn and winter",
     hook="A smooth, suede-soft oud – spicy cardamom and bergamot over violet leaf, patchouli and warm amber.",
     opening="Lattafa Velvet Oud Eau de Parfum 100ml is a unisex amber woody fragrance that wraps oud in a soft, velvety leather. "
             "It opens with aromatic cardamom brightened by bergamot. "
             "Violet leaf and patchouli bring a green, earthy depth to the heart. "
             "The velvet of the name arrives in the base, where suede smooths the oud so it feels plush rather than sharp, while amber and musk add warmth and oakmoss a final earthy touch.",
     love=[("Oud made smooth", "suede and musk soften the oud for a rich scent that is easy to wear."),
           ("Warm and enveloping", "amber gives the dry-down a cosy glow that suits cold evenings."),
           ("Unisex depth", "a refined woody leather that anyone who loves oud can enjoy."),
           ("Generous 100ml", "a full-size bottle of a luxurious-smelling oud at an everyday price.")],
     faqs=[("What does Velvet Oud smell like?", "Like soft suede and warm wood by candlelight: a lightly spiced cardamom start, a green-earthy heart, and a smooth, ambery oud and leather finish."),
           ("Is Velvet Oud a strong, smoky oud?", "No. It is a softer, smoother take on oud: suede, amber and musk round off the wood, so it feels velvety rather than harsh or medicinal."),
           ("Is it the same as Velvet Rose or Velvet Musk?", "No. They are separate Lattafa fragrances. Velvet Oud focuses on oud, suede and amber, while the others centre on rose and musk.")],
     note="needs-review: notes – pyramid = Notino UK + allbeauty (agree); Superdrug and Notino's own composition list give a different flat list (leather, agarwood, citruses, incense, musk, amber, cinnamon); oud, amber, musk and leather/suede common to all. Please check the box. "
          "EAN 6291106069525 = Superdrug + Safwa Boutique (100ml EDP). Amber woody = Superdrug; leather/oriental = Notino; warm ambery = allbeauty. Unisex = supplier + all retailers. Launch year single-source – left out.",
     seo_t="Lattafa Velvet Oud Eau de Parfum 100ml – Unisex Woody Amber",
     seo_d="Shop Lattafa Velvet Oud 100ml Eau de Parfum, unisex. A smooth amber woody oud softened with suede, cardamom, patchouli and musk. Free UK delivery.",
     of=["Woody", "Oriental", "Leather"], fr=["Woody", "Oriental", "Spicy"], pname="Velvet Oud", status="needs-review", **EDP)

# ---------------------------------------------------------------- 5 Zimaya Anhaar Dune EDP 100ml
frag(bc="6290171074892", vendor=ZM, title="Zimaya Anhaar Dune Eau de Parfum 100ml", gender="Unisex",
     size="100", price="23.49", qty=1,
     pyr=[("Top", "Vanilla, Caramel"), ("Heart", "Coconut, Lemon"), ("Base", "Ambergris, Musk")],
     family="Gourmand · Amber · Vanilla", best_for="Relaxed days, holidays and cosy evenings, all year",
     hook="A sun-warmed gourmand – vanilla and caramel with creamy coconut, a twist of lemon and soft ambergris.",
     opening="Zimaya Anhaar Dune Eau de Parfum 100ml is a unisex gourmand amber fragrance from Zimaya, a house of Afnan Perfumes. "
             "Unusually, it opens straight away on its sweetest notes, vanilla and caramel, for an instantly warm, inviting start. "
             "Creamy coconut and a bright zest of lemon follow in the heart, giving it a breezy, holiday feel like warm sand and sunshine. "
             "Ambergris and musk settle it into a soft, skin-like dry-down that stays smooth and comforting.",
     love=[("Holiday in a bottle", "coconut and lemon bring a sunny, beachy lift to the sweet vanilla."),
           ("Cosy without being heavy", "ambergris and musk keep the finish soft and clean."),
           ("For everyone", "a unisex gourmand that suits anyone with a sweet tooth."),
           ("Easy to love gift", "a crowd-pleasing sweet scent in a full 100ml bottle.")],
     faqs=[("What does Anhaar Dune smell like?", "Like a vanilla-caramel dessert eaten on a warm beach: sweet and creamy, with coconut and a squeeze of lemon, drying down to soft ambergris and musk."),
           ("Is it too sweet for summer?", "The coconut and lemon keep it light and sunny, so it works in warm weather as well as on cosy winter evenings – just go easy on the sprays in the heat."),
           ("Is it the same as Anhaar Valley?", "No. Anhaar Dune and Anhaar Valley are different fragrances in Zimaya's Anhaar collection, each with its own character.")],
     note="needs-review: notes conflict online – pyramid = Notino UK (EAN in image paths) + Bjutip (EAN) + Lyko (agree); FragranceX gives a different pyramid (ginger, cardamom / jasmine, sandalwood / amber, cedar) and Parfumo lists an older 2017 Anhaar Dune (saffron, frangipani, oud…). The EAN-tied pyramid is used – please check the box. "
          "EAN 6290171074892 = Bjutip + Galaxus (100ml EDP). Gourmand = Notino; amber vanilla = Bjutip + Lyko. Unisex = supplier + all sources. Vendor Zimaya like existing Zimaya listings. Year/perfumer not used.",
     seo_t="Zimaya Anhaar Dune Eau de Parfum 100ml – Unisex Gourmand",
     seo_d="Shop Zimaya Anhaar Dune 100ml Eau de Parfum, unisex. A sweet gourmand amber of vanilla, caramel, coconut, lemon and ambergris. Free UK delivery.",
     of=["Gourmand", "Oriental"], fr=["Vanilla", "Citrus"], pname="Anhaar Dune", status="needs-review", **EDP)

# ---------------------------------------------------------------- 6 Zimaya Zukhruf Cherry EDP 100ml
frag(bc="6290171074700", vendor=ZM, title="Zimaya Zukhruf Cherry Eau de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=1,
     pyr=[("Top", "Black Cherry, Almond"), ("Heart", "Cherry, Plum, Jasmine"), ("Base", "Cedar, Sandalwood, Tonka Bean, Vanilla")],
     family="Fruity · Gourmand · Woody", best_for="Evenings out, parties and date nights, autumn and winter",
     hook="A rich, juicy cherry gourmand – black cherry and almond over plum, jasmine and creamy tonka-vanilla woods.",
     opening="Zimaya Zukhruf Cherry Eau de Parfum 100ml is a unisex fruity gourmand fragrance from Zimaya, a house of Afnan Perfumes, launched in 2024 as part of the Zukhruf collection. "
             "True to its name, it opens on dark, glossy black cherry paired with marzipan-like almond. "
             "Cherry carries on into the heart with ripe plum and a touch of jasmine, keeping the fruit lush and rounded. "
             "Cedar and sandalwood give it a smooth woody backbone, while tonka bean and vanilla leave a warm, sweet trail.",
     love=[("Cherry from start to finish", "black cherry and almond lead, and cherry stays at the heart of the scent."),
           ("Sweet with structure", "cedar and sandalwood stop the fruit and vanilla from turning sugary."),
           ("Head-turning evenings", "a playful, indulgent scent made for parties and nights out."),
           ("A fun gift", "a playful, indulgent present for anyone who loves cherry and sweet scents.")],
     faqs=[("What does Zukhruf Cherry smell like?", "Like a cherry and almond pastry: dark, juicy cherry and sweet marzipan, a ripe plum heart, and a creamy vanilla-tonka finish over smooth woods."),
           ("Can men wear Zukhruf Cherry?", "Yes. It is made as a unisex fragrance, and the cedar and sandalwood base gives the sweet cherry a warmth that works on anyone who likes gourmand scents."),
           ("How does it differ from the other Zukhruf fragrances?", "Each Zukhruf has its own theme; Cherry is the fruity-gourmand member, built around black cherry, almond, plum and vanilla.")],
     note="EAN 6290171074700 = Galaxus + Bjutip + Anabis (100ml EDP). Pyramid = Bjutip + Anabis + Fragplace + ArabicParfums (exact match). Fruity gourmand woody = Bjutip + Anabis + ArabicParfums. "
          "2024 = Parfumo + Fragplace. Gender: supplier Unisex kept; Bjutip/ArabicParfums unisex, Anabis + Notino URL women. Lost Cherry comparison single-source – not used.",
     seo_t="Zimaya Zukhruf Cherry Eau de Parfum 100ml – Unisex Fruity Gourmand",
     seo_d="Shop Zimaya Zukhruf Cherry 100ml Eau de Parfum, unisex. A rich fruity gourmand of black cherry, almond, plum and tonka vanilla. Free UK delivery.",
     of=["Fruity", "Gourmand", "Woody"], fr=["Fruity", "Vanilla", "Woody"], pname="Zukhruf Cherry", **EDP)

# ---------------------------------------------------------------- 7 Haya mist
mist("6290362348795", "Haya", "Women", 5,
     [("Top", "Champagne, Strawberry, Tangerine, Blood Orange, Rose"), ("Heart", "Gardenia, Jasmine, Vanilla Orchid"), ("Base", "Amber, Sandalwood, Chestnut")],
     "Fruity · Floral · Gourmand", "Everyday wear, celebrations and post-shower freshness, spring and summer",
     ["Fruity", "Floral", "Gourmand"], ["Fruity", "Floral", "Jasmine"],
     ("Lattafa Haya Perfumed Body Mist 250ml – Women's Fruity Floral",
      "Shop Lattafa Haya Perfumed Body Mist 250ml for women. A sparkling fruity floral of champagne, strawberry, gardenia and amber. Free UK delivery over £40."),
     "A glamorous, sparkling fruity floral – champagne and strawberry over gardenia, jasmine and warm chestnut-amber.",
     "Lattafa Haya Perfumed Body Mist 250ml is a women's body mist with a bright, celebratory fruity-floral character. "
     "It opens with a fizz of champagne, sweet strawberry, tangerine and blood orange, touched with rose. "
     "Gardenia, jasmine and vanilla orchid bloom in the heart for a soft, creamy floral feel. "
     "Amber, sandalwood and chestnut give a warm, gently nutty finish, in a light mist you can spray freely over the body.",
     [("Bubbly and bright", "champagne and juicy fruit make it feel like a celebration."),
      ("Creamy florals", "gardenia, jasmine and vanilla orchid give the sweetness a soft, pretty heart."),
      ("Generous 250ml", "a big bottle for spraying all over, every day."),
      ("Pairs with Haya", "wear alone or layer with Haya Eau de Parfum for a longer-lasting trail.")],
     [("What does Haya body mist smell like?", "Like a glass of pink champagne with strawberries and a bouquet of white flowers – fizzy and fruity at first, then creamy and floral, finishing warm and soft."),
      ("How do I make it last longer?", "Spray it over freshly showered skin and top up through the day, or layer it with Haya Eau de Parfum for more staying power."),
      ("Is it a good gift?", "Yes. It is an affordable, pretty present for anyone who likes sweet, fruity floral scents.")],
     "done",
     "EAN 6290362348795 = lattafa-usa.com (UPC, Haya Perfume Mist 250ml) + Toppreise.ch (Haya Body Mist 250ml, women). Notes = lattafa-usa + Arabic Parfums + Intense Oud (Arabic Parfums says mandarin for tangerine). "
     "Fruity floral = Arabic Parfums; gourmand floral = Intense Oud. Women = supplier + all sources. No ingredient claims found – none used.",
     ["Fruity Floral"])

# ---------------------------------------------------------------- 8 Layaan mist
mist("6290362348825", "Layaan", "Women", 5,
     [("Top", "Pear, Mandarin"), ("Heart", "Gardenia, Jasmine, Lily of the Valley"), ("Base", "Cedarwood, Musk")],
     "Floral · Fruity · Musky", "Everyday freshness, work and post-shower, spring and summer",
     ["Floral", "Fruity", "Musky"], ["Floral", "Jasmine", "Fruity"],
     ("Lattafa Layaan Perfumed Body Mist 250ml – Women's White Floral",
      "Shop Lattafa Layaan Perfumed Body Mist 250ml for women. A fresh white floral of pear, mandarin, gardenia, jasmine and soft musk. Free UK delivery."),
     "A fresh, clean white floral – crisp pear and mandarin opening onto gardenia, jasmine and soft musk.",
     "Lattafa Layaan Perfumed Body Mist 250ml is a women's body mist with a light, airy floral-fruity character. "
     "It opens with crisp green pear and juicy mandarin for a fresh, uplifting start. "
     "The heart is a bouquet of white flowers – gardenia, jasmine and lily of the valley – soft, bright and feminine. "
     "Cedarwood and musk leave a clean, gentle finish that feels like freshly washed skin.",
     [("Clean and fresh", "white florals and musk for a just-showered feeling."),
      ("Office-friendly", "light enough for work and everyday wear."),
      ("Spray freely", "the 250ml bottle is made for generous, all-over use."),
      ("Matches Layaan EDP", "shares the notes of Layaan Eau de Parfum for easy layering.")],
     [("What does Layaan body mist smell like?", "Like a fresh bunch of white flowers with a slice of pear: crisp and fruity at first, then soft gardenia and jasmine, finishing clean and musky."),
      ("Is it suitable for everyday wear?", "Yes. It is light and fresh, so it suits daily wear, work and warm weather, and you can reapply it whenever you like."),
      ("Does it contain alcohol?", "Yes. Like most perfume mists it is alcohol-based, so avoid spraying it on broken or irritated skin.")],
     "done",
     "EAN 6290362348825 = lattafa-usa.com (UPC, Layaan Perfume Mist 250ml) + Kruidvat.nl (women) + Arome.mx. Notes = Vivir (top/heart/base) + ScentAdvice (same notes), and match Layaan EDP on Notino UK. "
     "Floral fruity = Notino (EDP) + Vivir accords. Women = supplier + Kruidvat + Arome + Notino. Ingredients alcohol denat., parfum, aqua + flammable warning = Kruidvat. No moisturising claims found.",
     ["White Floral"])

# ---------------------------------------------------------------- 9 Mayar Natural Intense mist
mist("6290362348771", "Mayar Natural Intense", "Women", 5,
     [("Top", "Fig, Green Mandarin, Melon, Coconut Water"), ("Heart", "Lotus, Water Lily, Jasmine"), ("Base", "Ambroxan, Musk, Sandalwood, Vanilla")],
     "Fruity · Aquatic · Floral", "Hot days, holidays and everyday freshness, spring and summer",
     ["Fruity", "Aquatic", "Floral"], ["Fruity", "Aquatic", "Fresh"],
     ("Lattafa Mayar Natural Intense Body Mist 250ml – Women's Aquatic",
      "Shop Lattafa Mayar Natural Intense Perfumed Body Mist 250ml for women. A breezy fruity aquatic of fig, melon, coconut water and lotus. Free UK delivery."),
     "A breezy, tropical aquatic – fig, melon and coconut water over lotus, water lily and creamy musk.",
     "Lattafa Mayar Natural Intense Perfumed Body Mist 250ml is a women's body mist with a cool, refreshing fruity-aquatic character. "
     "It opens on green fig, green mandarin, juicy melon and coconut water, like a cold drink on a hot day. "
     "Lotus, water lily and jasmine give the heart a soft, watery floral freshness. "
     "Ambroxan, musk, sandalwood and vanilla bring a smooth, clean and slightly creamy finish to this light, all-over mist.",
     [("Instant refresh", "melon and coconut water feel cooling on warm days."),
      ("Clean and creamy", "musk, sandalwood and vanilla give the freshness a soft finish."),
      ("Summer essential", "a light, breezy scent that is ideal for holidays and heat."),
      ("Big 250ml bottle", "plenty for spraying generously after every shower.")],
     [("What does Mayar Natural Intense body mist smell like?", "Like a tropical fruit cooler by the pool: green fig, melon and coconut water, then watery lotus and lily, finishing clean, musky and softly creamy."),
      ("Is it good for hot weather?", "Yes. Its fresh, aquatic character makes it ideal for summer and warm climates, and you can top it up through the day."),
      ("Is there a matching perfume?", "Yes. Mayar Natural Intense is also made as an Eau de Parfum, so you can layer the mist with it for a longer-lasting fresh trail.")],
     "done",
     "EAN 6290362348771 = lattafa-usa.com (UPC, Mayar Natural Intense Perfume Mist 250ml) + Anabis (body mist 250ml, women). Notes = lattafa-usa + Arabic Parfums + Life Pharmacy (Anabis has gardenia instead of lotus – lotus used). "
     "Fruity aquatic floral = Arabic Parfums + Anabis; summer = Arabic Parfums + Anabis. Women = supplier + Arabic Parfums + Anabis + Life Pharmacy. No ingredient claims found. "
     "SEO title shortened ('Perfumed' dropped) to fit 70 characters.",
     ["Aquatic"])

# ---------------------------------------------------------------- 10 Teriaq mist
mist("6290362348863", "Teriaq", "Unisex", 5,
     [("Top", "Caramel, Bitter Almond, Apricot, Pink Pepper"), ("Heart", "Honey, Rhubarb, White Flowers, Rose"), ("Base", "Leather, Vanilla, Labdanum, Vetiver, Musk")],
     "Gourmand · Oriental · Sweet", "Evenings, cosy days and post-shower, autumn and winter",
     ["Gourmand", "Oriental", "Leather"], ["Vanilla", "Oriental", "Fruity"],
     ("Lattafa Teriaq Perfumed Body Mist 250ml – Unisex Gourmand",
      "Shop Lattafa Teriaq Perfumed Body Mist 250ml, unisex. A rich gourmand of caramel, bitter almond, honey, leather and vanilla. Free UK delivery over £40."),
     "A rich, honeyed gourmand – caramel and bitter almond over honey and rose, resting on soft leather and vanilla.",
     "Lattafa Teriaq Perfumed Body Mist 250ml is a unisex body mist that brings the sweet, addictive character of Lattafa's Teriaq to a lighter, all-over spray. "
     "It opens with caramel and bitter almond, brightened by apricot and a pinch of pink pepper. "
     "Honey, rhubarb, white flowers and rose make the heart sweet, slightly tart and floral. "
     "Leather, vanilla, labdanum, vetiver and musk give a warm, smooth finish with a soft, suede-like depth.",
     [("Sweet with a twist", "bitter almond, rhubarb and pink pepper keep the caramel and honey interesting."),
      ("Soft leather finish", "a warm, smooth base that feels cosy and grown-up."),
      ("Layer it up", "wear alone or with Teriaq Eau de Parfum for a stronger trail."),
      ("Spray generously", "the 250ml bottle makes it easy to refresh all day.")],
     [("What does Teriaq body mist smell like?", "Like caramelised almonds and honey drizzled over fruit, with a soft rose heart and a warm vanilla-leather finish."),
      ("Is it the same as Teriaq Eau de Parfum?", "It shares the notes of Teriaq Eau de Parfum in a lighter body-mist form, so it pairs naturally with the perfume."),
      ("Can men wear it?", "Yes. It is listed here as unisex; the leather, vetiver and labdanum base balances the sweetness, so it suits anyone who loves warm gourmand scents.")],
     "done",
     "EAN 6290362348863 = Parfuem365.de + Expobeauty.pt + Jomashop (Teriaq Body Mist 250ml); 250ml mist = lattafa.com. Notes = Expobeauty + Vivir + ScentAdvice + PerfumesDupes, identical to Teriaq EDP on Notino UK. "
     "Gourmand/oriental vanilla = Notino (EDP) + Expobeauty + Vivir accords. Gender: supplier Unisex kept; lattafa.com, lattafa-usa title, Jomashop and Parfuem365 market the mist to women, Vivir/PerfumesDupes unisex, EDP sold unisex. No ingredient claims found.",
     ["Gourmand"])

import sys as _s
if "chk" in _s.argv:
    [print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"]) for p in P]; _s.exit()
write_outputs()
