import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c00"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

AAM, ET, EM = "Ahmed Al Maghribi", "Ellen Tracy", "Embark"
EMB_NOTE = ("Embark = Indian brand by Divine Cosmetics LLP (Elle India). EAN prefix 8906096 is Embark's (Floral/Marine Oud EANs matched on Welzo/Glow Empire). ")

# ---------------------------------------------------------------- 1 Rose Noir EDP 75ml
frag(bc="6290360615875", vendor=AAM, title="Ahmed Al Maghribi Rose Noir Eau de Parfum 75ml", gender="Women", size="75", price="32.49", qty=5,
     pyr=[("Top", "Jasmine, Orange, Ginger"), ("Heart", "Vanilla, Powdery Notes, Sea Notes"), ("Base", "Sandalwood, Cashmere Wood, Musk, Ambergris")],
     family="Floral · Vanilla · Woody", best_for="Evenings, special occasions and cooler days – autumn and winter especially",
     hook="A soft, creamy floral-vanilla scent – bright jasmine and orange melting into powdery vanilla, a salty sea breeze and warm cashmere wood.",
     opening="Ahmed Al Maghribi Rose Noir Eau de Parfum 75ml is an elegant women's fragrance presented in a distinctive rose-shaped bottle. "
             "It opens with jasmine and juicy orange, lifted by a gentle spark of ginger. "
             "As it settles, a creamy heart of vanilla and powdery notes appears, given an unexpected airy freshness by a subtle salty, sea-like accord. "
             "The dry-down is smooth and warm, with sandalwood, cashmere wood, musk and ambergris wrapping the vanilla in a soft, skin-close glow. "
             "As an eau de parfum, it is made to linger comfortably from evening plans to late nights.",
     love=[("Creamy but fresh", "the sea-salt accord keeps the vanilla from ever feeling heavy or cloying."),
           ("A bottle to display", "the sculpted rose-shaped flacon looks beautiful on a dressing table."),
           ("Evening-ready warmth", "cashmere wood and ambergris give a cosy, sensual finish for dinners and nights out."),
           ("Easy to gift", "a romantic, feminine scent in a presentation that feels special to unwrap.")],
     faqs=[("Does Rose Noir smell strongly of rose?", "Not mainly. Despite the name and the rose-shaped bottle, it opens on jasmine and orange and centres on a creamy vanilla heart, with only a soft, rosy-citrus nuance."),
           ("What makes it different from typical vanilla perfumes?", "A faint salty, marine note runs through the heart, so the vanilla feels airy and modern rather than sugary."),
           ("Is this the Eau de Parfum or the Extrait?", "This listing is the 75ml Eau de Parfum. Ahmed Al Maghribi also sells Rose Noir in an Extrait de Parfum version.")],
     note="NEEDS REVIEW – possible overlap: store already has ACTIVE 'Ahmed Al Maghribi Rose Noir Extrait de Parfum 75ml' (id 12341152416084, barcode 6290360614649) with the same notes. "
          "Sources conflict on which barcode is EDP/Extrait: Superdrug mp-00434534 'Rose Noir 75ml EDP' = 6290360614649, while Superdrug mp-00451792 'Rose Noir Extrair de Parfum 75ml' = 6290360615875 (but its text says EDP). "
          "6290360615875 = bjutip 'Rose Noir EDP W 75ml' + Notino FR 'Eau de parfum pour femme 75ml' (EAN in image path). Supplier says EDP – used EDP. Please check the pack: if identical to the existing listing, archive this draft. "
          "Notes = bjutip + Notino (jasmine, orange, ginger / vanilla, powdery, sea notes / sandalwood, cashmeran, musk, ambergris; Notino 'amber' – ambergris also on Superdrug). Sicilian (bjutip only) left out. Superdrug gives a shorter pyramid (mandarin, rose / vanilla, salt / ambergris, sandalwood, cashmere wood). "
          "Floral vanilla = bjutip; gourmand = Notino. Rose-shaped bottle = Superdrug x2 + Notino. Evening/cool days = bjutip + Notino. Women = supplier + bjutip + Notino (Superdrug Extrait page says unisex).",
     seo_t="Ahmed Al Maghribi Rose Noir Eau de Parfum 75ml – Women's Vanilla",
     seo_d="Shop Ahmed Al Maghribi Rose Noir 75ml Eau de Parfum for women. A creamy floral vanilla with jasmine, orange, salty sea notes and warm sandalwood.",
     of=["Floral", "Gourmand", "Powdery", "Woody"], fr=["Floral", "Jasmine", "Vanilla", "Sandalwood"], pname="Rose Noir Eau de Parfum",
     status="needs-review")

# ---------------------------------------------------------------- 3 Ellen Tracy Classic Florals 4 x 15ml
frag(bc="0849017016327", vendor=ET, title="Ellen Tracy Classic Florals Eau de Parfum Gift Set 4 x 15ml", gender="Women", size="15", price="23.49", qty=5,
     pyr=[],
     family="Floral", best_for="Gifting, discovering a new favourite, travel and handbag top-ups – all year round",
     hook="A pretty four-piece floral wardrobe – Bloom, Dashing, Luminous and Sparkling eau de parfums in a blush-pink gift box.",
     opening="The Ellen Tracy Classic Florals Eau de Parfum Gift Set for women brings together four 15ml eau de parfum sprays: Bloom, Dashing, Luminous and Sparkling. "
             "Each one is a floral fragrance with its own mood, so the set moves from crisp and sparkling to warmer, more romantic styles. "
             "It is a simple way to try several Ellen Tracy scents before choosing a favourite, or to switch fragrance to suit the day. "
             "The compact 15ml bottles are easy to carry in a handbag or travel bag, and the coffret makes it ready to give.",
     extra_blocks=[("What's Inside", ul(["Ellen Tracy Bloom Eau de Parfum spray, 15ml", "Ellen Tracy Dashing Eau de Parfum spray, 15ml",
                                         "Ellen Tracy Luminous Eau de Parfum spray, 15ml", "Ellen Tracy Sparkling Eau de Parfum spray, 15ml"]))],
     love=[("Four scents in one box", "a mini fragrance wardrobe for changing your scent with your plans."),
           ("Handbag friendly", "15ml sprays are light and compact enough to take anywhere."),
           ("Try before you commit", "a gentle way to discover which Ellen Tracy floral suits you best."),
           ("Gift-ready coffret", "a blush-pink presentation box that needs no extra wrapping.")],
     faqs=[("What is in the Ellen Tracy Classic Florals gift set?", "Four 15ml eau de parfum sprays: Bloom, Dashing, Luminous and Sparkling."),
           ("Are the four fragrances very different from each other?", "They all belong to the floral family, but each has its own character – ranging from crisp and sparkling to warm and romantic – so the set offers real variety."),
           ("Who is this set a good gift for?", "Anyone who enjoys floral perfumes, likes to vary her scent, or wants travel-size bottles – it also works well as a stocking filler or secret Santa present.")],
     note="NEEDS REVIEW: individual notes for Bloom, Dashing, Luminous and Sparkling could not be confirmed from 2 sources – described generally, no notes section. "
          "UPC 849017016327 = The Perfume Spot ('Ellen Tracy 4 Piece Floral Set for Women', Bloom, Dashing, Luminous, Sparkling, 4 x 0.5oz EDP; it gives one generic pyramid for the whole set – not used). "
          "Contents 4 x 15ml EDP = Superdrug mp-00531300 ('Classic Florals Pink Coffret 4 Piece Gift Set 4 x 15ml EDP') + Cosmetify ('Classic Florals EDP Gift Set Bloom, Dashing, Luminous, Sparkling 15ml') + Perfume Spot. "
          "'Classic Florals' name + floral family = Superdrug + Cosmetify; 'crisp and sparkling to warm and romantic' + blush-pink coffret = Superdrug. Women = supplier + all sources.",
     seo_t="Ellen Tracy Classic Florals Eau de Parfum Gift Set 4 x 15ml – Women's",
     seo_d="Shop the Ellen Tracy Classic Florals set for women: four 15ml Eau de Parfum sprays – Bloom, Dashing, Luminous and Sparkling. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral"], pname="Classic Florals Eau de Parfum Gift Set",
     volume="4 x 15ml / 0.5 fl oz Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 4 Embark Floral Oud 100ml
frag(bc="8906096162320", vendor=EM, title="Embark Floral Oud Eau de Parfum 100ml", gender="Unisex", size="100", price="22.49", qty=5,
     pyr=[],
     family="Floral · Woody · Oud", best_for="Everyday wear, the office and evenings out – all year round",
     hook="A graceful meeting of flowers and oud – bright florals softened by the warm, woody depth of agarwood.",
     opening="Embark Floral Oud Eau de Parfum 100ml is a unisex fragrance from the Embark Oud Range, made for anyone who wants oud with a lighter, more floral touch. "
             "It opens fresh and bright before a romantic floral heart comes through; the brand points to blossoms such as rose and carnation. "
             "Underneath, oud gives the flowers a smooth, woody warmth with soft earthy undertones, so the scent feels balanced rather than smoky or heavy. "
             "That pairing is the point of the name: florals keep the oud wearable, while the oud gives the bouquet depth. "
             "As an eau de parfum, it is made for steady, everyday wear.",
     love=[("Oud made gentle", "a soft introduction to oud for anyone who finds traditional oud too intense."),
           ("Shareable", "a unisex scent that suits him, her or both."),
           ("Office to evening", "polished enough for work, warm enough for dinner plans."),
           ("Generous 100ml", "a large bottle at a friendly price for daily spritzing.")],
     faqs=[("Is Floral Oud a heavy oud fragrance?", "No. The flowers lead and the oud adds warmth underneath, so it is softer and more wearable than a classic smoky oud."),
           ("How is it different from Embark Marine Oud?", "Floral Oud pairs oud with blossoms for a romantic, woody feel, while Marine Oud pairs it with fresh sea-inspired notes for a cooler, breezier style."),
           ("Can both men and women wear it?", "Yes. It is part of Embark's gender-neutral Oud Range and is made for everyone.")],
     note="NEEDS REVIEW: no full note pyramid found in 2 sources – described generally, no notes section. " + EMB_NOTE +
          "EAN 8906096162320 = Welzo (Floral Oud EDP, 100ml + 50ml). 100ml EDP unisex = Welzo + Red Label Outlet + Cosmetify. Floral + oud + woody = Welzo + Red Label (Floral, Woody) + Cosmetify (floral, woody, oriental, oud). "
          "Rose and carnation = Elle India (Embark launch article) only – attributed to the brand in the text. Citrus opening = Red Label only ('fresh and bright' kept general). Earthy undertones = Cosmetify. Unisex = supplier + Elle + Red Label (Cosmetify lists under men's).",
     seo_t="Embark Floral Oud Eau de Parfum 100ml – Unisex Floral Woody Oud",
     seo_d="Shop Embark Floral Oud 100ml Eau de Parfum, a unisex floral woody fragrance where soft blossoms meet warm, smooth oud. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody"], pname="Floral Oud Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 5 Embark Marine Oud 100ml
frag(bc="8906096162344", vendor=EM, title="Embark Marine Oud Eau de Parfum 100ml", gender="Unisex", size="100", price="22.49", qty=5,
     pyr=[],
     family="Aquatic · Woody · Oud", best_for="Daytime, the office and warmer days – spring and summer especially",
     hook="A cool, aquatic take on oud – fresh sea-inspired notes washing over a warm, woody agarwood base.",
     opening="Embark Marine Oud Eau de Parfum 100ml is a unisex fragrance from Embark's gender-neutral Oud Range that pairs marine freshness with the richness of oud. "
             "It opens with a breezy, sea-fresh feel, like salt air on the coast. "
             "As it develops, the marine accord stays in the foreground while oud slowly rises beneath it, adding a smooth, woody warmth. "
             "The name is delivered exactly as promised: the freshness of the sea and the depth of oud in balance, so it feels refreshing rather than heavy. "
             "As an eau de parfum, it is made for confident everyday wear.",
     love=[("Oud for warm days", "the aquatic freshness makes oud easy to wear even in summer."),
           ("Fresh yet grown-up", "the woody base gives a marine scent more depth than a typical fresh spray."),
           ("For everyone", "a gender-neutral scent that is easy to share."),
           ("Great value", "a 100ml bottle that makes a niche-style oud easy to try.")],
     faqs=[("What does Marine Oud smell like?", "Fresh and breezy at first with a sea-air character, settling into a warm, woody oud base – cool and warm at the same time."),
           ("Is it suitable for the office?", "Yes. Its marine freshness keeps it clean and easy-going, so it works well for daytime and work."),
           ("Should I choose Marine Oud or Floral Oud?", "Pick Marine Oud if you like fresh, aquatic scents; choose Floral Oud if you prefer a softer, more romantic floral style.")],
     note="NEEDS REVIEW: note pyramids conflict – Welzo: saffron, lemon / rose / oud, leather; Glow Empire: sea breeze, bergamot / marine accord, aromatic herbs / oud, amber, moss. Only marine notes + oud agree (also Red Label + Elle) – described generally, no notes section. " + EMB_NOTE +
          "EAN 8906096162344 = Welzo + Glow Empire (Marine Oud EDP 100ml). 100ml EDP = Welzo + Glow Empire + Red Label Outlet. Marine freshness + oud = Elle India + Red Label + Glow Empire + Welzo. Unisex = supplier + Glow Empire + Red Label + Elle.",
     seo_t="Embark Marine Oud Eau de Parfum 100ml – Unisex Aquatic Oud",
     seo_d="Shop Embark Marine Oud 100ml Eau de Parfum, a unisex aquatic woody fragrance that pairs fresh marine notes with warm oud. Free UK delivery over £40.",
     of=["Aquatic", "Woody"], fr=["Aquatic", "Woody", "Fresh"], pname="Marine Oud Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 6 Embark My Dream Intense For Her 100ml
frag(bc="8906096161644", vendor=EM, title="Embark My Dream Intense For Her Eau de Parfum 100ml", gender="Women", size="100", price="19.99", qty=5,
     pyr=[],
     family="Fruity · Floral · Woody", best_for="Evenings, dates and special occasions – autumn and winter especially",
     hook="A rich, feminine fruity floral – vibrant fruit and flowers settling onto a warm, woody base.",
     opening="Embark My Dream Intense For Her Eau de Parfum 100ml is a women's fragrance with a vibrant, luxurious character. "
             "It opens with lively fruity notes that give it an immediately bright, joyful feel. "
             "Florals follow at the heart, adding softness and elegance, before the scent settles into a warm, woody base. "
             "The 'Intense' in the name shows in that deeper, warmer finish, which gives the fruit and flowers more richness and presence on the skin. "
             "As an eau de parfum, it is made for a lasting, confident trail.",
     love=[("Bright and warm", "juicy fruit up top balanced by a cosy, woody dry-down."),
           ("Made for occasions", "a richer, more intense style that suits evenings and celebrations."),
           ("Elegant everyday luxury", "a polished scent for the modern woman at a very approachable price."),
           ("A thoughtful gift", "a generous 100ml bottle for anyone who loves fruity florals.")],
     faqs=[("What kind of scent is My Dream Intense?", "A fruity floral with a warm, woody base – bright and feminine at first, richer and cosier as it wears."),
           ("Is it sweet?", "It has a fruity sweetness at the start, balanced by florals and a warm woody finish, so it feels elegant rather than sugary."),
           ("Is it suitable for daytime?", "Yes, with a light hand. Its intense, warm character really shines in the evening and in cooler months.")],
     note="NEEDS REVIEW: no note pyramid found anywhere – described generally, no notes section. EAN 8906096161644 not found on any retailer page (Embark prefix). " + EMB_NOTE +
          "My Dream Intense EDP For Her 100ml = Tira Beauty (100ml + 30ml, For Her) + Red Label Outlet (30ml + 100ml, For Her). Fruity + woody family, vibrant fruit, florals and warm base, 'modern women' = Red Label only; Tira has no description. Women = supplier + Tira + Red Label.",
     seo_t="Embark My Dream Intense For Her Eau de Parfum 100ml – Fruity Floral",
     seo_d="Shop Embark My Dream Intense For Her 100ml Eau de Parfum. A rich fruity floral fragrance for women with a warm woody base. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Woody"], pname="My Dream Intense For Her Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 7 Embark My Freedom For Him 100ml
frag(bc="8906096162023", vendor=EM, title="Embark My Freedom For Him Eau de Parfum 100ml", gender="Men", size="100", price="19.99", qty=5,
     pyr=[],
     family="Citrus · Woody · Fresh · Spicy", best_for="Everyday wear, casual weekends and smart occasions – all year round",
     hook="A fresh, easy-going men's scent – crisp citrus and a hint of spice over clean, modern woods.",
     opening="Embark My Freedom For Him Eau de Parfum 100ml is a men's fragrance with a fresh, versatile character made for the modern man. "
             "It opens on a bright citrus note that feels clean and energising. "
             "A touch of spice then adds warmth and character, before the scent settles into a smooth, woody base. "
             "The result is light enough for casual days yet polished enough for more formal plans, which suits the carefree spirit of its name. "
             "As an eau de parfum, it is made for steady, all-day wear.",
     love=[("Fresh and versatile", "citrus and woods that work from weekday mornings to weekend plans."),
           ("A subtle warmth", "a gentle spice keeps it from feeling plain or generic."),
           ("Casual or formal", "smart enough for occasions, relaxed enough for every day."),
           ("Great value 100ml", "a large bottle for a daily signature without the designer price.")],
     faqs=[("What does My Freedom For Him smell like?", "Fresh and clean, with zesty citrus, a light spicy warmth and a smooth woody finish."),
           ("Is it a good everyday fragrance?", "Yes. Its fresh, balanced style makes it easy to wear daily, at work or at the weekend."),
           ("Is there a women's version?", "Yes, Embark also makes My Freedom For Her, a separate fragrance in the same line.")],
     note="NEEDS REVIEW: no note pyramid found – described generally from scent tags, no notes section. EAN 8906096162023 not found on any retailer page (Embark prefix). " + EMB_NOTE +
          "My Freedom For Him EDP 100ml = Tira Beauty (100ml + 30ml, Mens) + Cosmetify (100ml) + Bestprice.gr (100ml, men's). Citrus, woody, fresh, spicy + 'modern man' + casual or formal = Cosmetify only. My Freedom For Her exists = embarkperfumes.com. Men = supplier + all sources.",
     seo_t="Embark My Freedom For Him Eau de Parfum 100ml – Men's Fresh Woody",
     seo_d="Shop Embark My Freedom For Him 100ml Eau de Parfum for men. A fresh, versatile citrus woody fragrance with a touch of spice. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Fresh", "Spicy"], fr=["Citrus", "Woody", "Fresh", "Spicy"], pname="My Freedom For Him Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 8 Embark My Journey Kashmir 100ml
frag(bc="8906096161583", vendor=EM, title="Embark My Journey Kashmir Eau de Parfum 100ml", gender="Unisex", size="100", price="21.49", qty=5,
     pyr=[("Top", "Saffron, Bergamot"), ("Heart", "Rose"), ("Base", "Oud, Amber")],
     family="Floral · Woody · Oud · Amber", best_for="Evenings, special occasions and cold weather – autumn and winter especially",
     hook="A deep, spiced rose-oud inspired by Kashmir – glowing saffron and bergamot, a velvety rose heart and a rich oud-amber base.",
     opening="Embark My Journey Kashmir Eau de Parfum 100ml is a unisex fragrance from Embark's Journey collection, inspired by the cool valleys and mountains of Kashmir. "
             "It opens with warm, golden saffron brightened by bergamot. "
             "A rich rose blooms at the heart, adding a romantic softness to the spice. "
             "It dries down to oud and amber, giving the scent a deep, resinous warmth and a strong presence that lingers. "
             "As an eau de parfum, it makes a rich, statement-making impression that is made to last.",
     love=[("A classic pairing", "saffron, rose and oud – a much-loved combination at an accessible price."),
           ("Big presence", "a deep, rich scent for those who like their fragrance to be noticed."),
           ("Made to share", "a gender-neutral 'For All' fragrance."),
           ("Inspired by travel", "part of a collection where each scent captures a different region of India.")],
     faqs=[("What does My Journey Kashmir smell like?", "Saffron and bergamot first, then a velvety rose, finishing with warm oud and amber – rich, spiced and enveloping."),
           ("Is it better for winter or summer?", "Its warm saffron, oud and amber make it ideal for cooler months and evenings, though a light spray works on cooler summer nights."),
           ("How does it compare with the other Journey scents?", "Kashmir is the richest and deepest of the four Journey scents; Kerala is green and aromatic, Rajasthan warm and sweetly spiced, and Goa fresh and breezy.")],
     note="Notes = embarkperfumes.com product page + Red Label Outlet (identical: saffron, bergamot / rose / oud, amber); brand blog agrees. Family floral woody oud = brand; amber spicy woody = Red Label. "
          "Kashmir/Himalaya inspiration + 'deep, intense, strong presence' = brand page + brand blog. Journey collection (Goa, Kerala, Rajasthan, Kashmir) = brand collection page. 100ml EDP = brand + Red Label + Flipkart. "
          "EAN 8906096161583 not found on a retailer page (Embark prefix). Longevity hours from Red Label not used. " + EMB_NOTE + "Unisex = supplier + brand ('For All') + Red Label.",
     seo_t="Embark My Journey Kashmir Eau de Parfum 100ml – Unisex Rose Oud",
     seo_d="Shop Embark My Journey Kashmir 100ml Eau de Parfum, a unisex spiced floral woody scent with saffron, rose, oud and amber. Free UK delivery over £40.",
     of=["Floral", "Woody", "Oriental", "Spicy"], fr=["Rose", "Spicy", "Woody", "Oriental"], pname="My Journey Kashmir Eau de Parfum")

# ---------------------------------------------------------------- 9 Embark My Journey Kerala 100ml
frag(bc="8906096160999", vendor=EM, title="Embark My Journey Kerala Eau de Parfum 100ml", gender="Women", size="100", price="21.49", qty=5,
     pyr=[("Top", "Bergamot, Juniper Berry"), ("Heart", "Vetiver"), ("Base", "Sandalwood, Patchouli")],
     family="Aromatic · Fougère · Woody", best_for="Daytime, relaxed weekends and outdoor plans – spring and summer especially",
     hook="A green, grounding escape to Kerala – zesty bergamot and juniper over grassy vetiver and soft sandalwood.",
     opening="Embark My Journey Kerala Eau de Parfum 100ml is a fresh aromatic fragrance from Embark's Journey collection, listed here for women and inspired by Kerala's calm coastline and lush forests. "
             "It opens bright and clean with bergamot and the crisp, slightly resinous lift of juniper berry. "
             "At the heart, vetiver brings a green, grassy earthiness that recalls damp leaves and tropical greenery. "
             "It settles on a soft, woody base of sandalwood and patchouli, clean and quietly grounding. "
             "As an eau de parfum, it gives this natural, outdoorsy style lasting presence.",
     love=[("Nature in a bottle", "green, earthy and fresh, like a walk through the forest after rain."),
           ("Clean and calming", "a grounded, relaxed scent that never feels loud."),
           ("Easy to share", "the brand makes it 'For All', so it suits anyone who loves green fragrances."),
           ("Perfect for downtime", "made for weekends, nature walks and slow days.")],
     faqs=[("What does My Journey Kerala smell like?", "Bergamot and juniper first, then a green vetiver heart, finishing with sandalwood and patchouli – fresh, green and earthy."),
           ("Is it a unisex fragrance?", "Embark presents the Journey collection as 'For All', so although it is listed here as a women's fragrance, its green aromatic style is easy for anyone to wear."),
           ("When is the best time to wear it?", "It shines in the daytime and in warmer weather, especially for relaxed weekends and time outdoors.")],
     note="Notes = embarkperfumes.com product page + Red Label Outlet (identical: bergamot, juniper berry / vetiver / sandalwood, patchouli). Aromatic fougère = brand + Red Label. Coastal calm/forests inspiration = brand page; weekends/nature walks = brand blog. "
          "Spelling: supplier 'Kerela' (also Red Label title); brand and Tira use 'Kerala' – title uses Kerala. 100ml EDP = brand + Red Label + Beauty Store. EAN 8906096160999 not found on a retailer page (Embark prefix). " + EMB_NOTE +
          "GENDER: supplier Women kept (Tira lists it under women's), but brand and Red Label say unisex/'For All'.",
     seo_t="Embark My Journey Kerala Eau de Parfum 100ml – Aromatic Fougère",
     seo_d="Shop Embark My Journey Kerala 100ml Eau de Parfum. A fresh aromatic fougère with bergamot, juniper, vetiver and sandalwood. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Woody"], fr=["Fresh", "Woody", "Sandalwood"], pname="My Journey Kerala Eau de Parfum")

# ---------------------------------------------------------------- 10 Embark My Journey Rajasthan 100ml
frag(bc="8906096160982", vendor=EM, title="Embark My Journey Rajasthan Eau de Parfum 100ml", gender="Unisex", size="100", price="21.49", qty=5,
     pyr=[("Top", "Mandarin, Pink Peppercorn"), ("Heart", "Geranium"), ("Base", "Tonka Bean, Vanilla")],
     family="Chypre · Woody · Amber · Spicy", best_for="Evenings, festive gatherings and cooler days – autumn and winter especially",
     hook="A warm, sweet-spiced tribute to Rajasthan – sparkling mandarin and pink pepper over geranium and a cosy tonka-vanilla base.",
     opening="Embark My Journey Rajasthan Eau de Parfum 100ml is a unisex fragrance from Embark's Journey collection, inspired by the desert land and vibrant heritage of Rajasthan. "
             "It opens with juicy mandarin and a lively crackle of pink peppercorn, evoking colourful, bustling markets. "
             "Geranium forms the heart, a floral touch that the brand likens to desert flowers. "
             "It dries down to tonka bean and vanilla, wrapping the scent in a warm, gently sweet finish like a desert night. "
             "As an eau de parfum, it is a warm, characterful evening scent without being overpowering.",
     love=[("Warm and inviting", "tonka and vanilla make it cosy and sweet without being sugary."),
           ("A spicy sparkle", "pink pepper and mandarin give the opening real energy."),
           ("For everyone", "a 'For All' fragrance that suits any wearer."),
           ("Evening favourite", "a natural choice for dinners, celebrations and festive nights.")],
     faqs=[("What does My Journey Rajasthan smell like?", "Mandarin and pink pepper first, then a floral geranium heart, finishing with warm tonka bean and vanilla – sweet, spicy and warm."),
           ("Is it very sweet?", "It is gently sweet thanks to tonka and vanilla, but the citrus and pepper keep it lively and balanced."),
           ("Is it suitable for daytime?", "It can be worn by day, but its warm, spicy character is at its best in the evening and in cooler weather.")],
     note="Notes = embarkperfumes.com product page + Red Label Outlet (identical: mandarin, pink peppercorn / geranium / tonka bean, vanilla); brand blog agrees. The Beauty Store gives a different description (citrus, florals, cardamom, sandalwood) – not used. "
          "Chypre-woody = brand; amber & spicy, citrus = Red Label. Markets / desert flowers / desert night imagery = brand page; evening scent = brand blog. 100ml EDP = brand + Red Label + Beauty Store + Tira. "
          "EAN 8906096160982 not found on a retailer page (Embark prefix). " + EMB_NOTE + "Unisex = supplier + brand + Red Label.",
     seo_t="Embark My Journey Rajasthan Eau de Parfum 100ml – Unisex Spicy",
     seo_d="Shop Embark My Journey Rajasthan 100ml Eau de Parfum, a unisex warm spicy scent with mandarin, pink pepper, tonka and vanilla. Free UK delivery over £40.",
     of=["Spicy", "Woody", "Oriental", "Citrus"], fr=["Spicy", "Vanilla", "Citrus", "Floral"], pname="My Journey Rajasthan Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
