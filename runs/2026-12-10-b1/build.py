import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MB = "Molton Brown"
V300 = "300ml / 10.1 fl oz"
HCREAM = ("hand-cream", GPC["skin-care"], {})
HWASH = ("hand-soap", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Liquid"]})

# 1 Afnan Ornament Purple Allure
t = "Afnan Ornament Purple Allure Eau de Parfum 100ml"
FS("6290171070375", "Afnan", t, "Women", "100", "39.49", 1,
   [("Top", "Raspberry, Grapefruit, Mandarin"), ("Heart", "White Flowers, Anise, Cardamom"), ("Base", "Musk, Vanilla, Patchouli")],
   "Floral · Fruity · Musky", "Daytime, dates and gifting; spring and autumn",
   "A juicy, playful floral where raspberry and white flowers meet a soft vanilla-musk finish.",
   "Afnan Ornament Purple Allure Eau de Parfum 100ml is a women's fragrance from the Dubai house Afnan, part of its Ornament line. "
   "It opens bright and fruity, with tart raspberry and sparkling grapefruit and mandarin. As it settles, a bouquet of white flowers appears, given an unusual, gently spiced edge by anise and cardamom. "
   "The dry-down is soft and skin-close: clean musk and creamy vanilla grounded by a touch of earthy patchouli, so the sweetness never turns cloying.",
   [("Fruity but grown-up", "the raspberry opening is cheerful, while the spiced white-flower heart keeps it elegant."),
    ("Easy to wear", "soft enough for the office, pretty enough for a dinner date."),
    ("A gift that looks the part", "the purple Ornament bottle makes it a lovely present to unwrap."),
    ("Eau de Parfum strength", "a richer concentration that settles into a warm vanilla-musk trail.")],
   [("What does Purple Allure smell like?", "Like a bowl of fresh raspberries and citrus set beside white flowers, with a whisper of anise and cardamom, finishing on soft vanilla and musk."),
    ("Is it too sweet for everyday wear?", "Not really. The fruit and vanilla are balanced by citrus, spice and patchouli, so it reads as fresh-sweet rather than sugary and works well during the day."),
    ("Is Purple Allure a good gift?", "Yes. It is a crowd-pleasing fruity floral in a striking purple bottle, a safe choice for someone who likes pretty, feminine scents.")],
   "EAN 6290171070375 matched on Superdrug (EDP 100ml). Pyramid agreed by Superdrug + Emirates Oud UK (Notino UK matches; toffee apple in Emirates Oud/Notino only – left out). Floral Woody Musk (Superdrug, Emirates Oud). Women (all sources). Parfumo/FragranceX list different notes – ignored." + AW,
   "Afnan Ornament Purple Allure Eau de Parfum 100ml – Women's Floral",
   "Shop Afnan Ornament Purple Allure 100ml Eau de Parfum for women. A fruity floral musk with raspberry, white flowers, cardamom and soft vanilla.",
   ["Floral", "Fruity", "Musky"], ["Floral", "Fruity", "Vanilla"], "Ornament Purple Allure", **EDP)

# 2 Afnan Portrait Abstract (concentration EDP vs Extrait)
t = "Afnan Portrait Abstract Eau de Parfum 100ml"
FS("6290171073925", "Afnan", t, "Unisex", "100", "39.49", 1,
   [("Top", "Vetiver, Rhubarb, Incense"), ("Heart", "Rose, Tonka Bean"), ("Base", "Sandalwood, Leather, Cedarwood, Amber")],
   "Amber · Fougère · Woody", "Evenings and cooler months; autumn and winter",
   "A smoky, modern amber scent where tart rhubarb and incense meet rose, leather and warm woods.",
   "Afnan Portrait Abstract Eau de Parfum 100ml is a unisex fragrance from Afnan's Portrait collection. "
   "It opens in an unexpected way: earthy vetiver and tangy rhubarb cut through a thread of smoky incense. The heart softens with rose and the sweet, almond-like warmth of tonka bean, "
   "before the scent dries down to a rich, textured base of sandalwood, cedarwood, amber and a supple leather accord that lingers on skin and clothing.",
   [("Artful contrast", "sharp rhubarb against soft rose and smoky incense makes it feel creative and a little unconventional."),
    ("Warm, lasting base", "leather, amber and woods give it depth that carries well into the evening."),
    ("Wear it your way", "balanced enough to suit anyone who enjoys smoky, woody scents."),
    ("Statement bottle", "the bold red bottle with its black cap looks striking on a dressing table.")],
   [("What does Portrait Abstract smell like?", "Smoky and slightly tart at first, like incense drifting over fresh rhubarb, then softer and rosier, finishing warm and leathery with amber and woods."),
    ("Is it more of a day or night scent?", "Its incense, leather and amber make it best suited to evenings, cooler weather and occasions when you want to be noticed; a light spray works in the daytime too."),
    ("Can both men and women wear it?", "Yes. It is made as a unisex fragrance, and the mix of rose, woods and leather sits comfortably on anyone.")],
   "NEEDS REVIEW: concentration – Afnan UAE page title says EDP but its Type field says Extrait de Parfum; Lyko title Extrait, description EDP; Superdrug (EAN 6290171073925 match) and supplier say EDP – EDP kept, please check the box. Pyramid identical on uae.afnan.com + Lyko; Superdrug description agrees (rhubarb, incense, vetiver, leather). Family: Amber Fougère (Lyko), oriental fougère (Superdrug). Unisex (all). FragranceX/Parfumo entries differ – ignored." + AW,
   "Afnan Portrait Abstract Eau de Parfum 100ml – Unisex Amber Woody",
   "Shop Afnan Portrait Abstract 100ml Eau de Parfum, unisex. A smoky amber woody scent with rhubarb, incense, rose, leather and creamy sandalwood.",
   ["Oriental", "Woody", "Leather"], ["Woody", "Rose", "Sandalwood"], "Portrait Abstract", status="needs-review", **EDP)

# 3 Rue Broca League Premiere
t = "Rue Broca League Premiere Eau de Parfum 100ml"
FS("6290171075059", "Rue Broca", t, "Unisex", "100", "26.49", 1,
   [("Top", "Hibiscus, Rose"), ("Heart", "Leather, Blackcurrant, Vanilla"), ("Base", "Peppermint, Cinnamon, Musk")],
   "Floral · Leather · Spicy", "Evenings and special occasions; autumn and winter",
   "A bold floral leather scent: hibiscus and rose over blackcurrant, vanilla and a cool twist of mint.",
   "Rue Broca League Premiere Eau de Parfum 100ml is a unisex fragrance from Rue Broca, the French-inspired house from Afnan. "
   "It opens with a vivid floral burst of hibiscus and rose. At its heart, smooth leather is softened by juicy blackcurrant and creamy vanilla, "
   "and the dry-down surprises with cool peppermint and warm cinnamon over clean musk – a contrast of fresh and spicy that keeps the leather lively rather than heavy.",
   [("Unusual pairing", "floral hibiscus and supple leather make it feel confident and different."),
    ("Fresh-meets-warm finish", "mint and cinnamon give the dry-down a cool-warm tingle."),
    ("Sharable", "a unisex blend that suits anyone who likes floral leather scents."),
    ("Great value statement scent", "a 100ml Eau de Parfum in a gold and red bottle that feels luxurious.")],
   [("What does League Premiere smell like?", "Bright red flowers first, then a smooth, slightly sweet leather with dark berries and vanilla, ending on an intriguing mix of cool mint and warm cinnamon."),
    ("Is it for men or women?", "It is sold as unisex. Some retailers place it in men's or women's ranges, but the floral-leather blend is designed to be shared."),
    ("Is it similar to any well-known fragrance?", "Some reviewers and similarity sites compare it to hibiscus-leather scents such as Hibiscus Mahajad; Rue Broca does not claim it as an inspired version, so think of it as being in the same style rather than a copy.")],
   "EAN 6290171075059 matched (Triple Traders UPC; Notino FR image path). Pyramid agreed by Notino FR, Lyko, Scentverdict, Triple Traders. Floral leather (Notino FR); Oriental-Floral (Lyko). Gender mixed: Notino FR + Scentverdict unisex (supplier Unisex kept); Lyko men, Triple Traders women. Hibiscus Mahajad comparison = reviews/similarity site only (worded as such)." + AW,
   "Rue Broca League Premiere Eau de Parfum 100ml – Unisex Floral Leather",
   "Shop Rue Broca League Premiere 100ml Eau de Parfum, unisex. A floral leather scent with hibiscus, rose, blackcurrant, vanilla and warm cinnamon.",
   ["Floral", "Leather", "Spicy"], ["Floral", "Rose", "Vanilla"], "League Premiere", **EDP)

# 4 Rue Broca Penthouse Versailles (size 80ml vs 100ml)
t = "Rue Broca Penthouse Versailles Eau de Parfum 100ml"
FS("6290171010463", "Rue Broca", t, "Unisex", "100", "25.49", 1,
   [("Top", "Spices, Caramel, Amber"), ("Heart", "Woody Notes, Oud, Flowers"), ("Base", "Resins, Musk")],
   "Amber · Woody · Spicy", "Evenings and winter nights",
   "A rich amber-woody scent: spiced caramel warming into oud, flowers and resin.",
   "Rue Broca Penthouse Versailles Eau de Parfum is a unisex fragrance from Rue Broca, the Afnan house inspired by Parisian style. "
   "It opens warm and inviting, with spices and a glaze of caramel over golden amber. The heart deepens into woods and oud, softened by a floral touch, "
   "and the scent settles into a smooth, resinous base with musk – an opulent, cosy fragrance that lives up to its palatial name.",
   [("Opulent warmth", "caramel, amber and oud make it feel indulgent and cocooning."),
    ("Made for cold evenings", "rich and resinous, it comes into its own in autumn and winter."),
    ("Unisex luxury", "a warm, shareable scent for anyone who loves amber and oud."),
    ("Regal presentation", "a red and gold bottle engraved with the house's beehive emblem.")],
   [("What does Penthouse Versailles smell like?", "Like spiced caramel and warm amber at first, then smooth woods and a touch of oud with soft flowers, finishing on resin and musk."),
    ("When is the best time to wear it?", "It is a rich, warm fragrance, so it shines on cooler days and evenings – dinners, celebrations and winter nights out."),
    ("Is it a good gift?", "Yes, especially for someone who loves sweet, ambery or oud scents; the red-and-gold bottle and box look luxurious.")],
   "NEEDS REVIEW: size – supplier says 100ml, but Notino UK (image URL contains EAN 6290171010463), Lyko, Bjutip, Oasis list 80ml and Soho/Nearstore 2.7oz; only Walmart says 3.4oz. Title kept at supplier 100ml – please check the box. Pyramid identical on Walmart (EAN match) + Lyko (Notino UK structured list matches). Amber Woody (Lyko, Walmart). Unisex (Notino, Walmart, Lyko)." + AW,
   "Rue Broca Penthouse Versailles Eau de Parfum 100ml – Unisex Amber",
   "Shop Rue Broca Penthouse Versailles Eau de Parfum, unisex. A warm amber woody fragrance with spices, caramel, oud and resins. Free UK delivery over £40.",
   ["Oriental", "Woody", "Spicy"], ["Woody", "Spicy", "Oriental"], "Penthouse Versailles", status="needs-review", **EDP)

# 5 Swiss Arabian Incense 01 Extrait de Parfum 50ml
t = "Swiss Arabian Incense 01 Extrait de Parfum 50ml"
FS("6295124047763", "Swiss Arabian", t, "Unisex", "50", "48.99", 1,
   [("Top", "Frankincense, Juniper, Rum, Bergamot"), ("Heart", "Fig, Lily of the Valley, Roasted Almond, Hazelnut"),
    ("Base", "Sandalwood, Cedarwood, Vanilla, Dark Chocolate, Moss, Frankincense")],
   "Oriental · Gourmand · Smoky", "Evenings, winter and festive occasions",
   "A smoky, gourmand incense: frankincense and rum over roasted nuts, fig and dark chocolate.",
   "Swiss Arabian Incense 01 Extrait de Parfum 50ml is a unisex fragrance from the Dubai house Swiss Arabian, launched in 2025. "
   "True to its name, frankincense leads from the first spray, lifted by crisp juniper, bergamot and a boozy touch of rum. "
   "The heart turns soft and nutty with fig, roasted almond and hazelnut brushed with lily of the valley, and the dry-down layers sandalwood, cedar and moss with vanilla, dark chocolate and a final curl of incense smoke.",
   [("Incense, made cosy", "the smoke is wrapped in nuts, chocolate and vanilla, so it feels warm rather than austere."),
    ("Extrait strength", "a concentrated formula, so a couple of sprays go a long way."),
    ("A conversation starter", "rum, fig and dark chocolate make it unlike any other incense scent."),
    ("Compact and collectable", "the 50ml metal bottle is easy to carry and stands out on a shelf.")],
   [("What does Incense 01 smell like?", "Like church incense meeting a winter dessert table: smoky frankincense and rum first, then fig and toasted nuts, finishing on chocolate, vanilla and soft woods."),
    ("Is it a heavy fragrance?", "It is rich and best in cooler weather, but the juniper and bergamot keep the opening fresh. Start with one or two sprays as it is an Extrait de Parfum."),
    ("Can men and women both wear it?", "Yes. Swiss Arabian presents it as unisex, and the mix of smoky, sweet and woody notes suits anyone.")],
   "Concentration: Extrait de Parfum per Nahdi (official Saudi retailer), Justmylook UK, Ulta and the supplier stockfile name; supplier form column says EDP (Centrepoint also EDP) – Extrait used. Pyramid agreed by swissarabian.com, Parfumo and Nahdi (cashmere wood in Parfumo only – left out). 2025 (Parfumo). Unisex (Parfumo, Nahdi). EAN 6295124047763 not found online (identity clear by name/size)." + AW,
   "Swiss Arabian Incense 01 Extrait de Parfum 50ml – Unisex Oriental",
   "Shop Swiss Arabian Incense 01 50ml Extrait de Parfum, unisex. A smoky gourmand scent of frankincense, rum, roasted almond and dark chocolate.",
   ["Oriental", "Gourmand", "Woody"], ["Woody", "Sandalwood", "Vanilla"], "Incense 01", volume="50ml / 1.7 fl oz", **EXT)

# 6 Swiss Arabian Musk 01 (Parfumo conflict)
t = "Swiss Arabian Musk 01 Eau de Parfum 50ml"
FS("6295124036798", "Swiss Arabian", t, "Unisex", "50", "48.99", 1,
   [("Top", "Bergamot, Pink Pepper, Elemi"), ("Heart", "Orange Blossom, Lily, Musk"), ("Base", "Musk, Sandalwood, Vanilla, Tonka Bean")],
   "Musky · Floral · Woody", "Everyday wear all year round",
   "A soft, clean musk scent brightened by bergamot and pink pepper and warmed by vanilla and sandalwood.",
   "Swiss Arabian Musk 01 Eau de Parfum 50ml is a unisex fragrance from Swiss Arabian built around musk. "
   "It opens with fresh bergamot and a gentle prickle of pink pepper and resinous elemi. The heart is soft and luminous, with orange blossom and lily woven through clean musk, "
   "and the dry-down wraps the musk in creamy sandalwood, vanilla and tonka bean – a comforting, skin-like warmth that stays close and smooth.",
   [("Clean comfort", "a soft, polished musk that feels like freshly washed skin and warm cashmere."),
    ("Effortless every day", "subtle enough for the office, cosy enough for weekends."),
    ("Great for layering", "a smooth musk base that pairs easily with other fragrances."),
    ("Travel-friendly size", "the 50ml bottle fits neatly in a bag.")],
   [("What does Musk 01 smell like?", "Clean and soft: a bright citrus-pepper opening, then gentle orange blossom and lily over musk, settling into a creamy, slightly sweet vanilla-sandalwood finish."),
    ("Can I layer it with other perfumes?", "Yes. Its smooth musk, sandalwood and vanilla base works well under florals, ouds or citrus scents to add softness."),
    ("Is it suitable for men?", "Yes. It is a unisex musk, and its clean, woody warmth suits men and women alike.")],
   "NEEDS REVIEW: pyramid agreed by Emirates Oud UK, Perfume.com and FilledWithBarakah, but Parfumo's 'Musk 01' lists different notes (cotton flower, lychee blossom, oud – marked discontinued, probably an older product); official swissarabian.com page not found. EDP 50ml (3 retailers). Unisex (Emirates Oud, Perfume.com, Parfumo). EAN 6295124036798 not found online." + AW,
   "Swiss Arabian Musk 01 Eau de Parfum 50ml – Unisex Musky Fragrance",
   "Shop Swiss Arabian Musk 01 50ml Eau de Parfum, unisex. A clean, soft musky fragrance with bergamot, orange blossom, sandalwood and warm vanilla.",
   ["Musky", "Floral", "Woody"], ["Floral", "Sandalwood", "Vanilla"], "Musk 01", status="needs-review", volume="50ml / 1.7 fl oz", **EDP)

# 7 Swiss Arabian Shumoukh Al Ghutra
t = "Swiss Arabian Shumoukh Al Ghutra Eau de Parfum 100ml"
FS("6295124027727", "Swiss Arabian", t, "Men", "100", "52.99", 1,
   [("Top", "Green Notes, Apple, Violet"), ("Heart", "Leather, Cedarwood"), ("Base", "Musk, Vanilla")],
   "Leather · Woody · Green", "Work, evenings and smart occasions; autumn and winter",
   "A crisp, green leather scent: fresh apple and violet leading into polished leather and cedar.",
   "Swiss Arabian Shumoukh Al Ghutra Eau de Parfum 100ml is a men's leather fragrance from the Dubai house Swiss Arabian. "
   "It opens fresh and green, with crisp apple and a powdery touch of violet. The heart is built on smooth leather and dry cedarwood, giving it a confident, tailored feel, "
   "while the dry-down softens into musk and a hint of vanilla that rounds off the leather without making it sweet.",
   [("Refined leather", "green freshness keeps the leather clean and wearable rather than heavy."),
    ("From desk to dinner", "polished enough for work, characterful enough for an evening out."),
    ("A smart gift", "a classic, refined leather profile makes it an easy present for him."),
    ("Eau de Parfum depth", "the cedar, musk and vanilla base gives it a satisfying finish.")],
   [("What does Shumoukh Al Ghutra smell like?", "Fresh green apple and violet at first, then smooth leather and dry cedar, finishing softly on musk with a touch of vanilla."),
    ("Is it a heavy leather scent?", "No. The apple, violet and green notes keep the opening fresh, and the leather sits on a soft musk-vanilla base, so it feels polished rather than smoky or heavy."),
    ("Is it suitable for the office?", "Yes. The green, woody leather is refined rather than loud; one or two sprays work well for daytime wear.")],
   "Pyramid agreed by FragranceNet and Nahdi (uae.swissarabian.com consistent; galbanum shown as green notes). Leather family (uae.swissarabian.com); woody, green and leathery (FragranceNet). Men (all sources). EDP 100ml (Nahdi). EAN 6295124027727 not found online (identity clear by name/size)." + AW,
   "Swiss Arabian Shumoukh Al Ghutra Eau de Parfum 100ml – Men's Leather",
   "Shop Swiss Arabian Shumoukh Al Ghutra 100ml Eau de Parfum for men. A refined green leather fragrance with apple, violet, cedarwood and soft musk.",
   ["Leather", "Woody", "Fresh"], ["Woody", "Fresh", "Floral"], "Shumoukh Al Ghutra", **EDP)

# 8 Swiss Arabian Valencia
t = "Swiss Arabian Valencia Eau de Parfum 100ml"
FS("6295124027710", "Swiss Arabian", t, "Unisex", "100", "36.99", 1,
   [("Top", "Lemon, Bergamot, Apple"), ("Heart", "Rose, Jasmine, Gardenia, Peony"), ("Base", "Amber, Sandalwood, Musk")],
   "Floral · White Floral · Amber", "Daytime, weddings and summer evenings; spring and summer",
   "A sunny white floral: zesty lemon and apple opening onto jasmine, gardenia and rose over soft amber.",
   "Swiss Arabian Valencia Eau de Parfum 100ml is a unisex floral fragrance from Swiss Arabian, named after the sunlit Spanish city. "
   "It opens bright and fresh with lemon, bergamot and crisp apple. The heart is a lush bouquet of rose, jasmine, gardenia and peony – creamy and radiant – "
   "before the flowers settle onto a smooth, warm base of amber, sandalwood and musk that keeps the scent soft and sensual.",
   [("Bouquet in a bottle", "four classic flowers create a full, radiant floral heart."),
    ("Bright to begin with", "citrus and apple make the first spray feel light and uplifting."),
    ("Soft, warm finish", "amber and sandalwood give the flowers a smooth, lasting base."),
    ("Perfect for celebrations", "a romantic choice for weddings, summer parties and dates.")],
   [("What does Valencia smell like?", "Like a fresh-cut bouquet in the sunshine: zesty lemon and apple, then creamy jasmine, gardenia and rose, drying down to warm amber and sandalwood."),
    ("Is it a unisex fragrance?", "Swiss Arabian lists it as unisex, though its rich floral heart will especially appeal to anyone who loves white flowers; some retailers place it in women's ranges."),
    ("Is this the same as Spirit of Valencia?", "No. Valencia is the original Eau de Parfum; Spirit of Valencia is a separate Extrait de Parfum with its own composition.")],
   "Plain Valencia EDP 100ml (not Spirit of Valencia). Pyramid agreed by Nahdi, FragranceNet and Fragrance Hub UK. White floral (FragranceNet). Unisex (Nahdi, FragranceNet) – supplier Unisex kept; Notino FR lists it as women's. EAN 6295124027710 not found online (identity clear by name/size)." + AW,
   "Swiss Arabian Valencia Eau de Parfum 100ml – Unisex Floral Fragrance",
   "Shop Swiss Arabian Valencia 100ml Eau de Parfum, unisex. A radiant, sunny white floral with lemon, jasmine, gardenia, rose and soft, warm amber.",
   ["Floral", "Citrus", "Oriental"], ["Floral", "Jasmine", "Rose"], "Valencia", **EDP)

# 9 Molton Brown Orange & Bergamot Hand Lotion
item("5030805003482", "Molton Brown Orange & Bergamot Hand Lotion 300ml", MB, "Women", "27.49", 3,
     "Hand Cream", "300", "ml", *HCREAM,
     [MB, "Women", "Bath & Body", "Hand Lotion", "Hand Cream", "Orange & Bergamot", "Citrus", "Shea Butter"],
     ("Molton Brown Orange & Bergamot Hand Lotion 300ml – Citrus Hand Care",
      "Shop Molton Brown Orange & Bergamot Hand Lotion 300ml. A lightly hydrating hand lotion with shea butter and a bright, zesty, uplifting citrus scent."),
     "A lightly hydrating hand lotion that leaves a fresh, sunny trail of zesty citrus.",
     "Molton Brown Orange & Bergamot Hand Lotion 300ml is a women's hand lotion from the London brand Molton Brown, made to soften hands with a vibrant citrus scent. "
     "The lightweight lotion smooths in easily after washing, helping to nourish dry skin with shea butter and glycerine, "
     "and leaves hands feeling soft with an uplifting, clean citrus fragrance that matches the Orange & Bergamot range.",
     [keys(("Shea butter", "helps nourish and soften dry hands"),
           ("Glycerine", "helps skin hold on to moisture so hands feel supple")),
      how("Massage a generous amount into clean hands, focusing on dry areas.",
          "Use as often as you like through the day.",
          "Keep it beside the matching Orange & Bergamot hand wash for an easy routine.")],
     [("Brand", MB), ("Product Name", "Orange & Bergamot Hand Lotion"), ("Product Type", "Hand lotion (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "Dry hands"), ("Fragrance Family", "Citrus · Fresh"),
      ("Best For", "Beside the sink, all year round")],
     [("A burst of sunshine", "the zesty citrus scent lifts your mood every time you use it."),
      ("Light, softening texture", "a lightly hydrating lotion that leaves hands soft."),
      ("Generous pump bottle", "300ml is ideal for a shared bathroom or kitchen."),
      ("Smart housewarming gift", "the classic Molton Brown bottle looks good on any basin.")],
     [("What does Orange & Bergamot smell like?", "Fresh and zesty – bright, juicy citrus that feels clean and uplifting rather than sweet."),
      ("Is it suitable for dry hands?", "Yes. Shea butter and glycerine help nourish and soften dry skin; apply after washing and as often as your hands need it."),
      ("Does it pair with the hand wash?", "Yes. Use it after the matching Molton Brown Orange & Bergamot hand wash for a fragrance that carries through your hand-care routine.")],
     "needs-review",
     "NEEDS REVIEW: EAN 5030805003482 matched on Superdrug (marketplace, no longer available). Only 'citrus' scent agreed by 2 sources (John Lewis lists neroli, orange, musk – single source, not listed). Shea butter + glycerine and directions: Superdrug only. Vegan/cruelty-free/paraben-free: John Lewis only – left out. Supplier gender Women kept; retailers state no gender. Molton Brown site not read.")

# 10 Molton Brown Orange & Bergamot Hand Wash (EAN mismatch)
item("0008080042439", "Molton Brown Orange & Bergamot Fine Liquid Hand Wash 300ml", MB, "Women", "25.99", 1,
     "Hand Wash", "300", "ml", *HWASH,
     [MB, "Women", "Bath & Body", "Hand Wash", "Liquid Soap", "Orange & Bergamot", "Citrus"],
     ("Molton Brown Orange & Bergamot Hand Wash 300ml – Citrus Liquid Soap",
      "Shop Molton Brown Orange & Bergamot Fine Liquid Hand Wash 300ml. A luxury citrus hand wash with orange, bergamot and neroli for soft, clean hands."),
     "A luxurious citrus hand wash that fills the basin with zesty orange, bergamot and neroli.",
     "Molton Brown Orange & Bergamot Fine Liquid Hand Wash 300ml is a women's luxury liquid hand wash from the London brand Molton Brown. "
     "It lathers into a fragrant foam that cleanses hands and leaves them feeling soft, "
     "with a vibrant scent of juicy orange and zesty bergamot softened by delicate neroli – a fresh, sunny citrus that brightens every hand wash.",
     [notes(("Signature notes", "Orange, Bergamot, Neroli")),
      how("Pump one or two measures onto wet hands.",
          "Lather for at least 20 seconds, then rinse well.",
          "Follow with the matching Orange & Bergamot hand lotion.")],
     [("Brand", MB), ("Product Name", "Orange & Bergamot Fine Liquid Hand Wash"), ("Product Type", "Liquid hand wash (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "All skin types"), ("Fragrance Family", "Citrus · Fresh"),
      ("Best For", "Bathroom, cloakroom or kitchen sink, all year round")],
     [("An uplifting ritual", "the bright citrus scent turns a quick hand wash into a small pick-me-up."),
      ("Soft, cared-for hands", "a rich, fragrant lather that cleanses without leaving hands feeling stripped."),
      ("A basin upgrade", "the signature Molton Brown bottle instantly smartens up a cloakroom."),
      ("Easy gift", "pair it with the matching hand lotion for a ready-made present.")],
     [("What does it smell like?", "Like freshly peeled oranges with a zesty bergamot sparkle and a soft, floral neroli edge – clean, sunny and uplifting."),
      ("How much should I use?", "One or two pumps on wet hands is plenty; lather for at least 20 seconds before rinsing."),
      ("Is it a good gift?", "Yes. It is a thoughtful housewarming or host gift, especially paired with the matching Orange & Bergamot hand lotion.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 0008080042439 not found online – Superdrug shows 5030805003468 for 'Orange & Bergamot Fine Liquid Hand Wash 300ml'; please check the box barcode. Current name 'Fine Liquid Hand Wash' (Superdrug, Lookfantastic, Cult Beauty). Notes agreed by Superdrug + John Lewis: orange, bergamot, neroli (full pyramid John Lewis only). Directions: Superdrug + John Lewis. Supplier gender Women kept; retailers state no gender.")

write_outputs(".")
