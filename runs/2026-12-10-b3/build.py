import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
Z = "Zimaya"

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)
def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
DEO = ("deodorant", GPC["personal-care"], {})
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
NR = "Narciso Rodriguez"; NM = "Nicki Minaj"

# 1 Zimaya Rajwah
FS("6290171074830", Z, "Zimaya Rajwah Eau de Parfum 100ml", "Unisex", "100", "24.49", 1,
   [("Top", "Lychee, Red Apple, Blackcurrant"), ("Heart", "Jasmine, Rose, Violet"), ("Base", "Vanilla, Amber, Musk, Sugar")],
   "Floral · Fruity · Gourmand", "Everyday wear, brunches and date nights; spring into autumn",
   "A juicy floral-fruity scent where lychee and red apple bloom into rose and jasmine over sugared vanilla.",
   "Zimaya Rajwah Eau de Parfum 100ml is a unisex fragrance from Zimaya, the house created by Afnan, launched in 2024. "
   "It opens bright and playful with succulent lychee, crisp red apple and tart blackcurrant. The fruit then gives way to a soft bouquet of jasmine, rose and powdery violet, "
   "and the dry-down turns warm and gently gourmand – vanilla, amber and musk dusted with a touch of sugar – leaving a sweet, cosy trail that stays pretty rather than heavy.",
   [("Fruit with a soft centre", "the juicy opening melts into florals, so it never feels sharp or synthetic."),
    ("Sweet but wearable", "a light sugar-and-vanilla finish that suits daytime as much as the evening."),
    ("For anyone", "a balanced unisex blend that works for whoever loves fruity florals."),
    ("Easy to gift", "a cheerful, crowd-pleasing style at a friendly price.")],
   [("What does Rajwah smell like?", "Like a bowl of ripe lychee, apple and berries set beside fresh flowers – juicy at first, then rosy and soft, finishing on warm, sugary vanilla and musk."),
    ("Is Rajwah a gourmand fragrance?", "Partly. It starts fruity and floral, and the gourmand side comes through in the dry-down, where sugar and vanilla add a soft, dessert-like warmth."),
    ("Can men wear Rajwah?", "Yes. It is sold as unisex – anyone who enjoys sweeter, fruity-floral scents can wear it.")],
   "Pyramid agreed by Bjutip (EAN 6290171074830 match, EDP 100ml unisex) + Ferwer + ArabicParfums (2024, floral fruity gourmand); Lyko same notes. Unisex everywhere (supplier Unisex)." + AW,
   "Zimaya Rajwah Eau de Parfum 100ml – Unisex Fruity Floral",
   "Shop Zimaya Rajwah 100ml Eau de Parfum, unisex. A juicy floral fruity gourmand with lychee, red apple, rose, jasmine and soft sugared vanilla.",
   ["Floral", "Fruity", "Gourmand"], ["Fruity", "Floral", "Vanilla"], "Rajwah", **EDP)

# 2 Zimaya Ramsh Diva (pyramid conflict -> needs-review)
FS("6290171075295", Z, "Zimaya Ramsh Diva Eau de Parfum 100ml", "Women", "100", "30.49", 1,
   [("Top", "Jasmine, Vanilla, Fruity Notes"), ("Heart", "Sugar, Tonka Bean, Vanilla"), ("Base", "Amber, Patchouli, Musk")],
   "Gourmand · Oriental · Floral", "Evenings, celebrations and special occasions; autumn and winter",
   "A creamy, glamorous vanilla scent – jasmine and fruit over spun sugar, tonka and warm amber.",
   "Zimaya Ramsh Diva Eau de Parfum 100ml is a women's fragrance from Zimaya by Afnan. "
   "It opens with jasmine softened by vanilla and a juicy hint of fruit, so the first impression is floral but already sweet. "
   "The heart doubles down on the vanilla, adding sugar and almondy tonka bean for a rich, creamy feel, and the dry-down settles into amber, earthy patchouli and musk – "
   "the kind of confident, show-stopping trail its 'Diva' name promises.",
   [("Vanilla lovers' choice", "vanilla runs from the first spray to the dry-down, creamy rather than sugary-thin."),
    ("Made for an entrance", "a rich, enveloping trail for dinners, parties and celebrations."),
    ("Cool-weather cosy", "the amber and patchouli base really comes alive in autumn and winter."),
    ("A treat to give", "a glamorous gift for anyone who loves sweet, feminine scents.")],
   [("What does Ramsh Diva smell like?", "Sweet and creamy: jasmine and a touch of fruit at first, then a smooth vanilla-sugar heart with tonka, settling into warm amber and musk with an earthy hint of patchouli."),
    ("When should I wear Ramsh Diva?", "It is at its best on evenings out, celebrations and special occasions, especially in the cooler months when its warmth feels most comforting."),
    ("Is it very sweet?", "It is a gourmand, so sweetness is central, but jasmine at the top and patchouli and musk in the base keep it rounded and grown-up rather than candy-like.")],
   "NEEDS REVIEW: pyramid agreed by TripleTraders (UPC 6290171075295 match, EDP 100ml) + Notino UK (women, gourmand), but FragranceX gives a different pyramid (pink pepper, cardamom, bergamot / jasmine sambac, gardenia, tuberose / vanilla, amber, musk) and Parfumo lists an older/different 'Ramsh Diva' (bergamot, davana...). Please check box. Women (Notino, FragranceX; supplier Women)." + AW,
   "Zimaya Ramsh Diva Eau de Parfum 100ml – Women's Vanilla Gourmand",
   "Shop Zimaya Ramsh Diva 100ml Eau de Parfum for women. A creamy vanilla gourmand with jasmine, sugar, tonka bean, amber and a hint of patchouli.",
   ["Gourmand", "Oriental", "Floral"], ["Vanilla", "Jasmine", "Oriental"], "Ramsh Diva", status="needs-review", **EDP)

# 3 Zimaya Sharaf Divine (Extrait per Notino/Perfume.com; supplier EDP -> needs-review)
FS("6290171077213", Z, "Zimaya Sharaf Divine Extrait de Parfum 100ml", "Unisex", "100", "34.49", 1,
   [("Top", "Bergamot, Cinnamon, Raspberry"), ("Heart", "Apple, Caramel, Rose"), ("Base", "Cognac, Tonka Bean, Moss, Vanilla, Amber")],
   "Oriental · Spicy · Gourmand", "Evenings and cosy nights in; autumn and winter",
   "A rich, boozy oriental where cinnamon and raspberry meet caramel apple and a warm cognac-vanilla base.",
   "Zimaya Sharaf Divine Extrait de Parfum 100ml is a unisex fragrance from Zimaya by Afnan, launched in 2025. "
   "It opens with a spark of bergamot, warm cinnamon and juicy raspberry. The heart is pure indulgence – baked apple drizzled with caramel, lifted by a soft rose – "
   "and the dry-down deepens into a boozy base of cognac, tonka bean and vanilla, grounded by amber and a whisper of moss. The result feels opulent and celebratory, "
   "living up to the 'divine' in its name with a warm, enveloping trail.",
   [("Boozy and indulgent", "a cognac and caramel warmth that feels like a winter treat."),
    ("Rich concentration", "an extrait-strength blend made for close, lasting warmth on cool days."),
    ("Shared luxury", "a unisex oriental that suits anyone who loves sweet, spiced scents."),
    ("A special-occasion gift", "an opulent choice for festive evenings and celebrations.")],
   [("What does Sharaf Divine smell like?", "Like spiced apple dessert by the fire – cinnamon and raspberry first, then caramelised apple and rose, settling into warm cognac, vanilla and amber."),
    ("Is it similar to Kilian Angels' Share?", "Some retailers compare it to Kilian's Angels' Share, thanks to its cognac, cinnamon and vanilla character. Zimaya does not present it as a copy, so think of it as a similar boozy, spiced mood."),
    ("Is Sharaf Divine better for winter?", "Yes. Its cognac, caramel and spice are made for cooler weather and evenings; on hot days a single spray is plenty.")],
   "NEEDS REVIEW: concentration – Notino UK, Perfume.com + EmiratesOud title say Extrait de Parfum; supplier + Justmylook say EDP; titled Extrait (Zimaya Sharaf line is Extrait in store) – please check box. Pyramid agreed by Notino UK + Justmylook + EmiratesOud + ArabicParfums (Notino 'liquor' = cognac). Unisex everywhere, 2025. Angels' Share comparison: EmiratesOud + ArabicParfums (version differs) – worded as retailer comparison. EAN not found online." + AW,
   "Zimaya Sharaf Divine Extrait de Parfum 100ml – Unisex Oriental",
   "Shop Zimaya Sharaf Divine 100ml Extrait de Parfum, unisex. A rich boozy oriental with cinnamon, raspberry, caramel apple, cognac and vanilla.",
   ["Oriental", "Spicy", "Gourmand"], ["Oriental", "Spicy", "Vanilla"], "Sharaf Divine", status="needs-review", **EXT)

# 4 Zimaya Tiramisu S'mores
FS("6290171077510", Z, "Zimaya Tiramisu S'mores Eau de Parfum 100ml", "Women", "100", "32.49", 1,
   [("Top", "Marshmallow, Chocolate, Coffee, Nectarine Blossom, Bergamot"), ("Heart", "Vanilla, Biscuit, Almond, Milk, Musk"),
    ("Base", "Caramel, Sugar, Creamy Notes, Amber, Musk")],
   "Gourmand · Oriental · Vanilla", "Cosy days, evenings and treat-yourself moments; autumn and winter",
   "A dessert-table gourmand of toasted marshmallow, chocolate and coffee over biscuit, vanilla and caramel.",
   "Zimaya Tiramisu S'mores Eau de Parfum 100ml is a women's fragrance from Zimaya by Afnan, launched in 2025. "
   "True to its name, it blends two desserts: it opens with soft marshmallow, cocoa and a dash of coffee – the tiramisu side – brightened by nectarine blossom and bergamot. "
   "The heart turns into a creamy s'more of biscuit, vanilla, almond and milk, and the dry-down melts into caramel, sugar, amber and musk for a warm, comforting trail "
   "that is sweet without tipping into heavy.",
   [("Two desserts in one", "coffee-and-cocoa tiramisu meets toasted marshmallow s'mores."),
    ("Comfort in a bottle", "creamy biscuit and vanilla make it feel snug on cold days."),
    ("Playful and fun", "a sweet, smile-inducing scent for anyone with a sweet tooth."),
    ("A gift with a twist", "a fun choice for gourmand lovers who already own a vanilla.")],
   [("What does Tiramisu S'mores smell like?", "Like a dessert table: fluffy marshmallow, chocolate and a hint of coffee, then buttery biscuit, vanilla and milk, finishing with caramel and soft amber."),
    ("Is it too sweet for everyday wear?", "It is unmistakably sweet, but the coffee and bergamot keep the opening lively and the musky base keeps it soft. One or two sprays work well for daytime."),
    ("Can men wear Tiramisu S'mores?", "We list it for women, as our supplier does, but several retailers sell it as unisex – anyone who loves gourmand scents can enjoy it.")],
   "Pyramid agreed by Bjutip (EAN 6290171077510 match) + EmiratesOud UK + Notino FR + BeautyHouse (Anabis CZ, EAN match, gives a simpler different list – outvoted). Gender: supplier Women kept (Notino, EmiratesOud, BeautyHouse women; Bjutip, Anabis, FragranceNet unisex). 2025 (FragranceNet)." + AW,
   "Zimaya Tiramisu S'mores Eau de Parfum 100ml – Women's Gourmand",
   "Shop Zimaya Tiramisu S'mores 100ml Eau de Parfum for women. A cosy gourmand of marshmallow, chocolate, coffee, biscuit, vanilla and caramel.",
   ["Gourmand", "Oriental"], ["Vanilla", "Oriental"], "Tiramisu S'mores", **EDP)

# 5 Zimaya Zukhruf Peach Please
FS("6290171077299", Z, "Zimaya Zukhruf Peach Please Eau de Parfum 100ml", "Unisex", "100", "26.99", 1,
   [("Top", "Peach, Vanilla, Guava"), ("Heart", "Caramel, Cinnamon, Vanilla Orchid"), ("Base", "Amber, Musk, Cardamom")],
   "Fruity · Oriental · Spicy", "Day to evening; autumn, winter and cool spring days",
   "A sunny fruity-oriental scent of ripe peach and guava over cinnamon caramel and warm cardamom.",
   "Zimaya Zukhruf Peach Please Eau de Parfum 100ml is a unisex fragrance from Zimaya by Afnan, launched in 2025. "
   "It opens exactly as the name promises – plump, juicy peach with tropical guava, smoothed by vanilla. The heart warms up with caramel and cinnamon "
   "and a creamy vanilla orchid, so the fruit feels baked and golden, and the dry-down settles into amber and musk with a spicy lift of cardamom: "
   "a comforting, sweetly spiced trail.",
   [("Peach front and centre", "a velvety, ripe peach that stays recognisable into the heart."),
    ("Fruit meets spice", "cinnamon and cardamom give the sweetness a warm, grown-up edge."),
    ("Unisex and versatile", "fruity enough for daytime, cosy enough for the evening."),
    ("Fun to gift", "a cheerful name and a crowd-pleasing scent for peach lovers.")],
   [("What does Peach Please smell like?", "Like a warm peach dessert – juicy peach and guava at first, then caramel and cinnamon, drying down to soft amber, musk and a touch of cardamom."),
    ("Is Peach Please a summer fragrance?", "Its fruit feels bright, but the caramel, cinnamon and amber make it richer than a typical summer scent. It shines most in autumn, winter and cooler spring days."),
    ("Who is Peach Please for?", "It is sold as unisex, so it suits anyone who enjoys fruity, sweet-spicy scents.")],
   "Pyramid agreed by Anabis UK (EAN 6290171077299 match, EDP 100ml unisex) + Notino UK (identical); FragranceNet same notes (2025, unisex). Tom Ford Bitter Peach comparison = Anabis only – not used." + AW,
   "Zimaya Zukhruf Peach Please Eau de Parfum 100ml – Unisex Fruity",
   "Shop Zimaya Zukhruf Peach Please 100ml Eau de Parfum, unisex. A sweet fruity oriental with ripe peach, guava, caramel, cinnamon, amber and cardamom.",
   ["Fruity", "Oriental", "Spicy"], ["Fruity", "Spicy", "Vanilla"], "Zukhruf Peach Please", **EDP)

# 6 Mont Blanc Legend Deodorant Stick 75g
item("3386460032735", "Mont Blanc Legend Deodorant Stick 75g", "Mont Blanc", "Men", "23.49", 4,
     "Deodorant Stick", "75", "g", *DEO,
     ["Mont Blanc", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Legend", "Aluminium-Free"],
     ("Mont Blanc Legend Deodorant Stick 75g – Men's Aromatic Fougère",
      "Shop Mont Blanc Legend Deodorant Stick 75g for men. An aluminium-free stick in the aromatic fougère scent of lavender, bergamot, oakmoss and tonka."),
     "The fresh, aromatic signature of Mont Blanc Legend – lavender, bergamot and oakmoss over warm tonka – in an aluminium-free stick.",
     "Mont Blanc Legend Deodorant Stick 75g is a men's deodorant scented with Legend, Montblanc's classic aromatic fougère. "
     "The scent opens fresh and clean with lavender and bergamot, moves into a heart of rose, geranium and mossy oakmoss, and settles on a smooth, warm base of tonka bean and sandalwood. "
     "It is a deodorant rather than an antiperspirant, made without aluminium salts, so it keeps you feeling fresh while leaving a light, refined veil of the fragrance.",
     [notes(("Top", "Lavender, Bergamot"), ("Heart", "Rose, Geranium, Oakmoss"), ("Base", "Tonka Bean, Sandalwood")),
      how("Twist up a little product and glide evenly over clean, dry underarms.",
          "Let it settle for a moment before dressing; reapply as needed.",
          "Do not use on irritated or broken skin.")],
     [("Brand", "Mont Blanc"), ("Product Name", "Legend Deodorant Stick"), ("Product Type", "Deodorant stick (aluminium-free)"),
      ("Size", "75g"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fougère"),
      ("Best For", "Everyday freshness; layering with Legend Eau de Toilette all year round")],
     [("A modern classic", "the clean, confident Legend scent in an everyday grooming step."),
      ("Aluminium-free", "a deodorant that keeps you fresh without aluminium salts."),
      ("Built for layering", "wear it under Legend Eau de Toilette for a fuller, more consistent scent."),
      ("Neat and spill-free", "a compact stick that is easy to pack in a gym or travel bag.")],
     [("What does Mont Blanc Legend smell like?", "Fresh and clean at first – lavender and zesty bergamot – then softly floral and mossy with rose and geranium, finishing on warm, smooth tonka and sandalwood."),
      ("Is it an antiperspirant?", "No. It is a deodorant without aluminium salts: it helps keep you smelling fresh but is not designed to stop sweating."),
      ("Does it match the Legend Eau de Toilette?", "Yes, it carries the same Legend fragrance, so it layers naturally with the Eau de Toilette and makes a good partner in a gift.")],
     "done",
     "EAN 3386460032735 matched on Galaxus, Kaufland + Glam4u (75g; some list 75ml – supplier 75g kept). Aluminium-free: Galaxus + Kaufland. Alcohol-free Galaxus only – not used. 24h vs 48h conflict – no hours stated. Notes = those agreed by 2+ sources (Kaufland, Glam4u, Frankfurt Airport, Tendance-parfums); pineapple/apple/jasmine left out. Men.")

# 7 Narciso Rodriguez All of Me Body Lotion 200ml
item("3423222081409", "Narciso Rodriguez All of Me Body Lotion 200ml", NR, "Women", "26.99", 1,
     "Body Lotion", "200", "ml", *LOTION,
     [NR, "Women", "Bath & Body", "Body Lotion", "All of Me", "Moisturising", "Musk"],
     ("Narciso Rodriguez All of Me Body Lotion 200ml – Women's Floral Musk",
      "Shop Narciso Rodriguez All of Me Body Lotion 200ml for women. A vegan shea butter lotion scented with rose, geranium and the signature musk accord."),
     "A silky, vegan body lotion wrapped in the luminous rose, geranium and creamy musk of All of Me.",
     "Narciso Rodriguez All of Me Body Lotion 200ml is a women's scented body lotion made to layer with the All of Me Eau de Parfum. "
     "Its moisturising formula with shea butter and glycerin softens the skin and leaves it comfortable, while the scent pairs a radiant rose with green, slightly spicy geranium "
     "over the house's signature musk accord – milky, creamy and soft. The result is a delicate, skin-close veil of the fragrance that feels intimate and polished.",
     [notes(("Floral notes", "Rose, Geranium"), ("Signature accord", "Musk")),
      keys(("Shea butter", "nourishes and softens the skin"),
           ("Glycerin", "helps skin hold on to moisture")),
      how("Apply after a bath or shower to clean skin.",
          "Massage in evenly until absorbed.",
          "Layer with All of Me Eau de Parfum for a longer-lasting scent.")],
     [("Brand", NR), ("Product Name", "All of Me Body Lotion"), ("Product Type", "Scented body lotion (vegan)"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Fragrance Family", "Floral · Musky"), ("Best For", "Daily after-shower care; layering with All of Me all year round")],
     [("Soft, cared-for skin", "shea butter and glycerin leave skin smooth and comfortable."),
      ("The All of Me signature", "the same rose-and-musk character as the Eau de Parfum."),
      ("Perfect for layering", "a scented base that helps the perfume feel fuller and last."),
      ("Elegant gift", "a pale pink bottle with a rose gold cap, lovely alone or with the perfume.")],
     [("What does All of Me body lotion smell like?", "Soft and luminous – a fresh rose with a green, gently spicy edge of geranium, wrapped in a creamy, skin-like musk."),
      ("Is the body lotion vegan?", "Yes. Retailers describe the All of Me Body Lotion as a vegan formula."),
      ("Should I wear it with the perfume?", "It is made for it: smooth it on after showering, then spray All of Me Eau de Parfum on top for a more lasting, cohesive scent.")],
     "done",
     "EAN 3423222081409 matched on Galaxus (GTIN) + Escentual image file. Notes rose, geranium, musk agreed by Escentual, Sephora UK, Galaxus ('centifolia'/'bourbon' origins left out; peony/sandalwood Escentual only). Shea butter, glycerin: Escentual + Sephora. Vegan: Sephora + Galaxus. All skin types: Galaxus. Pale pink bottle/rose gold lid: Escentual. Women.")

# 8 Narciso Rodriguez for Her Body Lotion 200ml (notes conflict)
item("3423470890037", "Narciso Rodriguez for Her Body Lotion 200ml", NR, "Women", "29.49", 5,
     "Body Lotion", "200", "ml", *LOTION,
     [NR, "Women", "Bath & Body", "Body Lotion", "for Her", "Moisturising", "Musk"],
     ("Narciso Rodriguez for Her Body Lotion 200ml – Women's Musky Floral",
      "Shop Narciso Rodriguez for Her Body Lotion 200ml. A silky shea butter body lotion scented with the iconic for Her musk, with rose, peach and amber."),
     "A silky, fast-absorbing body lotion carrying the iconic musk of Narciso Rodriguez for Her, softened by rose, peach and amber.",
     "Narciso Rodriguez for Her Body Lotion 200ml is a women's body lotion scented with for Her, the musk-centred fragrance Narciso Rodriguez introduced in the early 2000s. "
     "Enriched with shea butter, glycerin and vitamins, it absorbs quickly and leaves the skin soft and silky. The scent centres on the sensual musk the line is known for, "
     "lifted by rose and a soft touch of peach and warmed by amber – an intimate, skin-like veil that is never loud.",
     [notes(("Signature accord", "Musk"), ("Also featuring", "Rose, Peach, Amber")),
      keys(("Shea butter", "nourishes and softens the skin"),
           ("Glycerin", "helps skin hold on to moisture"),
           ("Vitamins", "help keep skin feeling cared for")),
      how("Massage into clean, dry skin after a bath or shower.",
          "Layer with Narciso Rodriguez for Her fragrance for a longer-lasting scent.")],
     [("Brand", NR), ("Product Name", "for Her Body Lotion"), ("Product Type", "Scented body lotion"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Fragrance Family", "Musky · Floral"), ("Best For", "Daily after-shower care; layering with for Her all year round")],
     [("The famous musk", "the soft, sensual heart of for Her, in an everyday body lotion."),
      ("Silky and quick to absorb", "leaves skin smooth without a heavy or sticky feel."),
      ("Builds your scent", "a lotion base helps the fragrance feel fuller when layered."),
      ("Generous 200ml", "a luxurious treat or a gift for any for Her fan.")],
     [("What does for Her body lotion smell like?", "Clean, warm and skin-like – a soft musk at the centre with a delicate rose and peach and a gentle amber warmth."),
      ("Is it suitable for dry skin?", "Yes. Shea butter and glycerin help moisturise, and retailers describe it as suitable for all skin types."),
      ("Which for Her fragrance does it match?", "It carries the original Narciso Rodriguez for Her scent, so it pairs naturally with the for Her fragrance and shower gel.")],
     "needs-review",
     "NEEDS REVIEW: notes conflict – The Perfume Shop (rose, peach / musk / patchouli, amber), LookFantastic (peach, rose, amber, woods; odd tier list), Sephora UK (musk, honey flower, amber) – only musk + rose, peach, amber (2+ sources) shown, no tiers. EAN 3423470890037 matched on The Perfume Shop IE + Escentual image file. Shea butter, glycerin: TPS, LookFantastic, Sephora. Vitamin E vs F conflict – written as 'vitamins'. All skin types: Escentual only. EDT/EDP version not stated by sources – title has no concentration. Women.")

# 9 Nicki Minaj Minajesty Fine Fragrance Mist 236ml
item("0812256026549", "Nicki Minaj Minajesty Fine Fragrance Mist 236ml", NM, "Women", "17.49", 5,
     "Body Mist", "236", "ml", *MIST(["Fruity", "Floral"], ["Fruity", "Floral", "Vanilla"]),
     [NM, "Women", "Bath & Body", "Body Mist", "Minajesty", "Fruity Floral"],
     ("Nicki Minaj Minajesty Fine Fragrance Mist 236ml – Women's Floral",
      "Shop Nicki Minaj Minajesty Fine Fragrance Mist 236ml for women. A fruity floral body mist with red berries, peach, orchid, magnolia and vanilla."),
     "A sweet, regal fruity floral – red berries and peach over orchid and magnolia, finished with creamy vanilla.",
     "Nicki Minaj Minajesty Fine Fragrance Mist 236ml is a women's body mist carrying Minajesty, the fruity floral Nicki Minaj launched in 2013, in a light all-over spray. "
     "It opens juicy and bright with red berries, lemon and peach, blooms into a soft floral heart of frangipani, orchid and magnolia, "
     "and settles on a warm, creamy base of tonka bean, vanilla and musk – a playful, feminine scent with a regal touch that suits its name.",
     [notes(("Top", "Red Berries, Lemon, Peach"), ("Heart", "Frangipani, Orchid, Magnolia"), ("Base", "Tonka Bean, Vanilla, Musk")),
      how("Hold about 15–20cm from the body and mist over clean, dry skin.",
          "Reapply through the day whenever you want a refresh.",
          "Avoid the eyes and broken or irritated skin.")],
     [("Brand", NM), ("Product Name", "Minajesty Fine Fragrance Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Everyday wear, top-ups on the go; spring and summer")],
     [("Light and fun", "a softer, airier way to wear Minajesty from head to toe."),
      ("Sweet floral glow", "juicy berries and creamy vanilla make it bright and cheerful."),
      ("Big 236ml bottle", "plenty to spritz freely, day after day."),
      ("Easy gift", "a fun present for Nicki Minaj fans and lovers of sweet florals.")],
     [("What does Minajesty smell like?", "Juicy and pretty – red berries and peach with a squeeze of lemon, then soft tropical flowers, drying down to creamy vanilla and musk."),
      ("How is a fragrance mist different from the perfume?", "A mist is lighter than the Eau de Parfum, so it feels softer on the skin and is made to be sprayed generously and refreshed through the day."),
      ("Is Minajesty good for summer?", "Yes. Its fruity, floral character feels bright in warm weather, and the light mist format is ideal for hot days.")],
     "done",
     "EAN 0812256026549 matched on Superdrug marketplace (fine fragrance mist 236ml, women's body mist) + Qogita (8oz/236ml). Pyramid from Superdrug, confirmed by Osmoz + NST (Minajesty scent). Family fruity floral (Osmoz). 2013 (NST). No skincare claims stated. Women.")

# 10 Nicki Minaj Onika Body Mist 236ml (EAN not found; notes from scent sources)
item("0810101503030", "Nicki Minaj Onika Body Mist 236ml", NM, "Women", "17.49", 5,
     "Body Mist", "236", "ml", *MIST(["Fruity", "Floral"], ["Fruity", "Floral"]),
     [NM, "Women", "Bath & Body", "Body Mist", "Onika", "Fruity Floral"],
     ("Nicki Minaj Onika Body Mist 236ml – Women's Fruity Floral",
      "Shop Nicki Minaj Onika Body Mist 236ml for women. A light fruity floral body mist with juicy pear and mandarin, soft orchid, cedar and musk."),
     "A bright, flirty fruity floral of juicy pear and mandarin over orchid, cedar and soft musk.",
     "Nicki Minaj Onika Body Mist 236ml is a women's body mist carrying Onika, the fruity floral named after Nicki Minaj's own first name, in a light all-over spray. "
     "It opens with juicy pear and sparkling mandarin, softens into a floral heart built around orchid, and settles on a gentle base of cedar and musk – "
     "a fresh, playful scent that is easy to wear every day.",
     [notes(("Top", "Pear, Mandarin"), ("Heart", "Orchid"), ("Base", "Cedar, Musk")),
      how("Hold about 15–20cm from the body and mist over clean, dry skin.",
          "Reapply through the day whenever you want a refresh.",
          "Avoid the eyes and broken or irritated skin.")],
     [("Brand", NM), ("Product Name", "Onika Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Daytime, school or work, and weekends; spring and summer")],
     [("Juicy and fresh", "pear and mandarin give a lively, mouth-watering start."),
      ("Soft finish", "orchid, cedar and musk keep it gentle and easy to wear."),
      ("Spray freely", "a generous 236ml bottle for all-over, all-day refreshes."),
      ("Fan favourite", "a fun gift for anyone who loves Nicki Minaj's fragrances.")],
     [("What does Onika smell like?", "Fresh and fruity – crisp pear and zesty mandarin, then a soft orchid bloom, drying down to light woods and clean musk."),
      ("Where does the name come from?", "Onika is Nicki Minaj's real first name, giving this fruity floral a personal touch."),
      ("Can I layer it with other fragrances?", "Yes. As a light mist it works well on its own or under a fruity or floral perfume to give your scent a fresh lift.")],
     "needs-review",
     "NEEDS REVIEW: EAN 0810101503030 not found online (The Perfume Spot lists Onika 8oz body mist as UPC 812256024040) – please check the barcode on the bottle. Body mist 236ml women: Cosmetify, Chemist Warehouse NZ, eCosmetics. Notes shown only where 2 sources agree: pear, mandarin, orchid, cedar, musk (eCosmetics mist list + Osmoz/Candy Perfume Boy EDP list); peach, jasmine, gardenia, vanilla single-source – left out. Vitamin claims single-source – not used. Name = Nicki Minaj's real first name (well known). Women.")

write_outputs()
