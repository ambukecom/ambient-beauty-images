import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
TC = dict(conc="Eau De Toilette", concl="Eau de Toilette")
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."

def GS(bc, vendor, title, seo_title, gender, size, price, cmp, qty, pyr, profile, hook, intro, contents, love, note, seo_d,
       of, fr, name, conc="Eau De Parfum", concl="Eau de Parfum", status="done", form_suffix=" Gift Set"):
    """Fragrance set (as runs/2026-11-28-b2)."""
    q2 = {"Men": ("Is it for men?", "Yes, it is a men's fragrance gift set."),
          "Women": ("Is it for women?", "Yes, it is a women's fragrance gift set."),
          "Unisex": ("Is it unisex?", "Yes, it is made for everyone.")}[gender]
    qs = ([(f"What does {name} smell like?", pyramid_answer(pyr))] if pyr else []) + [("What's in the set?", "; ".join(contents) + "."), q2]
    blocks = [("What's in the set", ul(contents))] + ([("Scent pyramid", kd(pyr))] if pyr else [])
    add(cat_name="Fragrances", bc=bc, title=title, vendor=vendor, type=TYPE[gender], gender=gender, cat=TAXON["perfume"],
        price=price, cmp=cmp, qty=qty, tags=[vendor, gender, conc], seo=(seo_title, f"{seo_title}: {seo_d}" + FREE), status=status,
        form=concl + form_suffix, size=size, unit="ml", note=note, gpc=GPC["fragrance"],
        mf={"age-group": ["Adults"], "product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": list(of), "fragrance": list(fr)},
        desc=body(hook, intro, blocks,
                  [("Brand", vendor), ("Concentration", concl), ("Contents", " + ".join(c.split(" (")[0] for c in contents)),
                   ("Scent profile", profile), ("Wear", gender)], love, qs))

DG, ES, EL, FW = "Dolce & Gabbana", "Escada", "Estée Lauder", "Fragrance World"

# 1 Dolce Blue Jasmine
t = "Dolce & Gabbana Dolce Blue Jasmine Eau de Parfum 50ml"
F("8057971187997", DG, t, "Women", "50", "37.99", "49.99", 5,
  [("Top", "Fig"), ("Heart", "Jasmine Sambac"), ("Base", "Cedarwood")],
  "Fruity · Floral", "A Mediterranean garden in a bottle.",
  f"{t} is the 2024 addition to the Dolce collection. A juicy blue fig opens the scent, luminous jasmine sambac blooms at its heart, and soft cedarwood gives it a gentle, woody finish – fresh, sunny and easy to wear every day.",
  ["A juicy fig opening", "A luminous jasmine sambac heart", "A soft cedarwood finish", "Handy 50ml size"],
  "Dolce Blue Jasmine EDP 50ml confirmed by TJ Hughes (50ml EDP) + Notino UK; brand UK page (75ml code 8057971188000). Supplier EAN 8057971187997 not found on any page (no conflicting EAN seen). Pyramid agreed by TJ Hughes, Notino, Scento. 2024 per TJ Hughes + Notino. Family fruity floral (brand, Notino). Women." + AW,
  "fig and jasmine sambac over soft cedarwood.", ["Floral", "Fruity"], ["Floral", "Jasmine", "Fruity", "Woody"],
  name="Dolce Blue Jasmine", **PC)

# 2 K EDP gift set
t = "Dolce & Gabbana K Eau de Parfum 100ml Gift Set with Deodorant Stick and Shower Gel"
GS("8056669924050", DG, t, "Dolce & Gabbana K Eau de Parfum 100ml Gift Set", "Men", "100", "57.49", "77.99", 5,
   [("Top", "Blood Orange, Juniper Berry, Cardamom"), ("Heart", "Fig, Clary Sage"), ("Base", "Cedarwood, Vetiver, Patchouli, Nagarmotha")],
   "Woody · Fruity · Aromatic", "The modern king, gift-wrapped.",
   f"{t} brings together K by Dolce & Gabbana Eau de Parfum – the 2020 take on the brand's regal men's fragrance – with a matching deodorant stick and shower gel. Blood orange, juniper and cardamom open bright and spicy, fig and clary sage give an aromatic heart, and cedarwood, vetiver and patchouli leave a warm woody trail.",
   ["K by Dolce & Gabbana Eau de Parfum 100ml", "K by Dolce & Gabbana Deodorant Stick 75g", "K by Dolce & Gabbana Shower Gel 50ml"],
   ["A full 100ml bottle of K Eau de Parfum", "Matching deodorant stick and shower gel", "Blood orange, fig and cedarwood signature", "A ready-made gift for him"],
   "EAN 8056669924050 matched on Dolce & Gabbana site (K by Dolce&Gabbana EDP Gift Set: EDP 100ml, shower gel 50ml, deodorant stick 75) + LookFantastic EU (same contents). Deodorant size: brand + LookFantastic write '75ml', supplier '75g' – title/contents use supplier 75g, please check the box. Pyramid agreed by Parfumo, The Perfume Shop, LookFantastic, Next (geranium/lavender/chilli left out – not on all). K EDP 2020 per Parfumo + The Perfume Shop. Men." + AW,
   "K EDP 100ml with deodorant stick and shower gel.", ["Woody", "Fruity", "Aromatic"], ["Citrus", "Fruity", "Woody", "Spicy"],
   name="K by Dolce & Gabbana Eau de Parfum", status="needs-review")

# 3 L'Imperatrice
t = "Dolce & Gabbana L'Imperatrice Eau de Toilette 100ml"
F("8057971182053", DG, t, "Women", "100", "41.49", "56.99", 4,
  [("Top", "Kiwi, Rhubarb"), ("Heart", "Watermelon, Pink Cyclamen"), ("Base", "Sandalwood, Musk")],
  "Fruity · Floral", "Juicy, playful and full of summer.",
  f"{t} – first launched in 2009 as 3 L'Impératrice from the Light Blue tarot collection – is a bright, mouth-watering fruity floral. Tangy kiwi and rhubarb sparkle at the top, cool watermelon and pink cyclamen form its heart, and it settles on a soft base of sandalwood and musk.",
  ["A tangy kiwi and rhubarb opening", "A cool watermelon and pink cyclamen heart", "A soft sandalwood and musk base", "A fresh, fruity everyday scent"],
  "EAN 8057971182053 matched on Superdrug (L'Imperatrice EDT 100ml) + Dolce & Gabbana US site URL. Pyramid: tiers agreed by Superdrug, Parfumo, Osmoz (red currant / grapefruit wood / jasmine not on all – left out). 2009 per Parfumo + Osmoz (renamed from 3 L'Impératrice). Family floral fruity (Osmoz, brand). Women." + AW,
  "kiwi and watermelon over sandalwood and musk.", ["Fruity", "Floral"], ["Fruity", "Floral", "Fresh"],
  name="L'Imperatrice", **TC)

# 4 The One for Men EDP
t = "Dolce & Gabbana The One for Men Eau de Parfum 100ml"
F("8057971180547", DG, t, "Men", "100", "59.49", "80.99", 5,
  [("Top", "Grapefruit, Coriander, Basil"), ("Heart", "Cardamom, Ginger, Orange Blossom"), ("Base", "Amber, Tobacco, Cedarwood")],
  "Aromatic · Amber", "Effortless, warm and quietly confident.",
  f"{t} is the deeper, richer version of the classic The One for Men. Fresh grapefruit, coriander and basil open the scent, warm cardamom, ginger and orange blossom give it a spicy heart, and it settles onto a sensual base of amber, tobacco and cedarwood.",
  ["A fresh grapefruit and basil opening", "A warm cardamom and ginger heart", "A sensual amber and tobacco base", "A modern men's classic"],
  "EAN 8057971180547 matched on SkySalesOnline (The One for Men EDP 100ml) + LookFantastic (The One Men's EDP 100ml); not the women's The One EDP (that uses 8057971180479). Pyramid agreed exactly by SkySales + LookFantastic. Note: brand relaunched the scent in 2026 under new EANs with a different pyramid (blood orange, clary sage) – this EAN is the earlier version, so the earlier pyramid is used. Launch year left out (2015 vs 2016). Family aromatic amber (LookFantastic, brand). Men." + AW,
  "grapefruit and cardamom over amber, tobacco and cedarwood.", ["Aromatic", "Oriental"], ["Spicy", "Citrus", "Woody", "Oriental"],
  name="The One for Men", **PC)

# 5 The One Gold Intense 50ml
t = "Dolce & Gabbana The One Gold Eau de Parfum Intense 50ml"
F("3423222015787", DG, t, "Women", "50", "46.49", "59.99", 5,
  [("Top", "Plum"), ("Heart", "Rose"), ("Base", "Jasmine")],
  "Floral · Fruity", "Golden, glowing and seductive.",
  f"{t} is a radiant, intense take on The One for women. Ripe plum opens the scent, a rich rose sits at its heart and jasmine leaves a warm, glowing floral trail – a luxurious evening fragrance in The One's golden bottle.",
  ["A ripe plum opening", "A rich rose heart", "A glowing jasmine finish", "Intense Eau de Parfum concentration"],
  "The One Gold EDP Intense 50ml (women) confirmed by LookFantastic (50ml) + Escentual + parfumdreams; brand AU page uses EAN 8057971188673 (supplier alt EAN). Supplier main EAN 3423222015787 not found anywhere – check barcode on the box. Pyramid agreed by LookFantastic, Escentual, parfumdreams. Launch year left out (one source). Family floral. Women (separate men's The One Gold exists)." + AW,
  "plum and rose over a glowing jasmine trail.", ["Floral", "Fruity"], ["Floral", "Rose", "Jasmine", "Fruity"],
  name="The One Gold Eau de Parfum Intense", conc="Eau De Parfum", concl="Eau de Parfum Intense", status="needs-review")

# 6 Escada Magnetism
t = "Escada Magnetism Eau de Parfum 50ml"
F("3614227293953", ES, t, "Women", "50", "31.99", "43.99", 5,
  [("Top", "Red Berries, Blackcurrant, Melon, Pineapple, Lychee"), ("Heart", "Basil, Iris, Freesia, Jasmine, Magnolia, Rose"), ("Base", "Vanilla, Caramel, Amber, Musk, Sandalwood, Vetiver")],
  "Oriental · Floral", "Irresistibly sweet and magnetic.",
  f"{t} is Escada's sensual 2003 classic. Juicy red berries, blackcurrant, melon and pineapple open with a burst of fruit, a bouquet of iris, freesia, jasmine, magnolia and rose forms its heart, and it melts into a warm, addictive base of vanilla, caramel, amber and musk.",
  ["A juicy red berry and pineapple opening", "A rich floral bouquet heart", "A warm vanilla, caramel and amber base", "An Escada classic since 2003"],
  "EAN 3614227293953 matched on Superdrug (Magnetism EDP 50ml for her) + aio.lv; Notino UK agrees. Pyramid = notes Superdrug and Notino both list (shortened selection; cassia, caraway, cumin, coconut not on both – left out). 2003 per Superdrug, Notino, Osmoz. Family varies (oriental / amber vanilla / chypre floral) – shown as oriental floral. Women." + AW,
  "red berries and florals over vanilla, caramel and amber.", ["Oriental", "Floral"], ["Fruity", "Floral", "Vanilla", "Oriental"],
  name="Magnetism", **PC)

# 7 Beautiful Magnolia
t = "Estée Lauder Beautiful Magnolia Eau de Parfum 50ml"
F("0887167525559", EL, t, "Women", "50", "41.99", "53.99", 5,
  [("Top", "Magnolia Petals, Maté, Water Lotus"), ("Heart", "Magnolia Oil, Solar Gardenia, Rose"), ("Base", "Cedarwood, Sandalwood, Musk")],
  "Floral · Green", "A modern magnolia in full bloom.",
  f"{t} is the 2021 floral from the Beautiful family. Fresh magnolia petals, green maté and water lotus open it, a radiant heart of magnolia, solar gardenia and rose blooms beneath, and it settles onto a soft, creamy base of cedarwood, sandalwood and musk.",
  ["A fresh magnolia and water lotus opening", "A radiant magnolia, gardenia and rose heart", "A soft cedarwood, sandalwood and musk base", "From Estée Lauder's Beautiful family"],
  "EAN 0887167525559 matched on Harvey Nichols (Beautiful Magnolia EDP 50ml) + Kruidvat (EDP 50ml). Pyramid agreed by LookFantastic, The Perfume Shop, Estée Lauder site (brand: rose; retailers: Turkish rose; base 'Illumina musk' shown as musk). 2021 per The Perfume Shop + NST. Family floral (green per brand). Women." + AW,
  "magnolia and gardenia over cedarwood and musk.", ["Floral", "Fresh"], ["Floral", "Rose", "Woody", "Sandalwood"],
  name="Beautiful Magnolia", **PC)

# 8 Brown Sugar
t = "Fragrance World Brown Sugar Artisan Perfumery Eau de Parfum 100ml"
F("6290360375038", FW, t, "Unisex", "100", "24.99", "32.99", 5,
  [("Top", "Red Wine, Davana, Raspberry"), ("Heart", "Geranium, Rose, Caramel"), ("Base", "Brown Sugar, Patchouli, Cedarwood")],
  "Gourmand · Woody", "Sweet, boozy and deliciously warm.",
  f"{t} is a rich gourmand from Fragrance World's Artisan Perfumery collection. Red wine, davana and raspberry open it with a fruity, boozy glow, geranium, rose and caramel sweeten the heart, and it settles onto a cosy base of brown sugar, patchouli and cedarwood.",
  ["A boozy red wine and raspberry opening", "A sweet caramel and rose heart", "A cosy brown sugar and patchouli base", "Long-lasting Eau de Parfum"],
  "EAN 6290360375038 matched on Safwa Boutique, Triple Traders, Bjutip – all list 80ml, supplier says 100ml: size kept as supplier, check the bottle. Pyramid agreed by Parfumo, Safwa, Triple Traders, Bjutip. Family gourmand woody (Bjutip, Safwa). Unisex." + AW,
  "red wine and raspberry over brown sugar and patchouli.", ["Gourmand", "Woody"], ["Fruity", "Vanilla", "Woody"],
  name="Brown Sugar", status="needs-review", **PC)

# 9 Colosseum
t = "Fragrance World Colosseum Eau de Parfum 100ml"
F("6298042001954", FW, t, "Unisex", "100", "26.49", "35.99", 5,
  [("Top", "Rum, Saffron, Peach, Apple"), ("Heart", "Patchouli, Vetiver, Jasmine"), ("Base", "Amber, Sandalwood, Tonka Bean, Vanilla")],
  "Oriental · Woody", "Boozy, fruity and grand.",
  f"{t} is a bold, warm scent built around a boozy rum accord. Rum and saffron open with peach and apple, patchouli, vetiver and jasmine form an earthy floral heart, and it finishes on a rich base of amber, sandalwood, tonka bean and vanilla.",
  ["A boozy rum and saffron opening", "Juicy peach and apple", "A rich amber, tonka and vanilla base", "Long-lasting Eau de Parfum"],
  "EAN 6298042001954 matched on Bjutip only (titled Fragrance World Colosseum EDP 100ml, description says French Avenue); Lyko sells it as French Avenue Colosseum; FilledWithBarakah, ArabicParfums, PerfumeOriental list it as Fragrance World. Vendor kept as supplier (Fragrance World) – check the box brand. Pyramid agreed by Bjutip, FilledWithBarakah, ArabicParfums, PerfumeOriental. Year left out (2025 vs 2026). Unisex (PerfumeOriental: men)." + AW,
  "rum and saffron over amber, tonka and vanilla.", ["Oriental", "Woody"], ["Fruity", "Spicy", "Woody", "Vanilla"],
  name="Colosseum", status="needs-review", **PC)

# 10 Nudo Sweet Berries
t = "Fragrance World Nudo Sweet Berries Eau de Parfum 100ml"
F("6290360376349", FW, t, "Women", "100", "21.49", "28.99", 5,
  [("Top", "Bergamot, Grapefruit, Mandarin, Orange"), ("Heart", "Blackcurrant, Raspberry, Orange Blossom"), ("Base", "Marshmallow, Cream, Musk, Ambrette")],
  "Fruity · Gourmand", "Sweet berries with a creamy twist.",
  f"{t} is a playful fruity gourmand. Sparkling bergamot, grapefruit and mandarin open it, juicy blackcurrant and raspberry with orange blossom form the heart, and it melts into a soft, creamy base of marshmallow, musk and ambrette.",
  ["A sparkling citrus opening", "A juicy blackcurrant and raspberry heart", "A soft marshmallow and musk base", "Sweet and easy to wear"],
  "EAN 6290360376349 matched on Bjutip (80ml) + Triple Traders (100ml) – size conflict, kept supplier 100ml, check the bottle. Pyramid agreed by both EAN pages (ArabicParfums agrees; base 'custard/cream' shown as cream). Year left out (one source). Family fruity gourmand. Women." + AW,
  "citrus and berries over a creamy marshmallow base.", ["Fruity", "Gourmand"], ["Fruity", "Citrus", "Floral", "Vanilla"],
  name="Nudo Sweet Berries", status="needs-review", **PC)

write_outputs()
# (after run) SEO title for Brown Sugar was shortened by hand to "Fragrance World Brown Sugar Eau de Parfum 100ml" (title[:60] left a trailing space)
