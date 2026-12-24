import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e24"

# runtime addition (looked up via metaobjects(type:"shopify--dispenser-type")): Bottle
MO["dispenser-type"]["Bottle"] = "652353339732"

def frag(oil=False, **k):
    k["note"] = k["note"] + AW
    FS(**k)
    if oil:  # perfume oils are not sprays: liquid in a bottle
        P[-1]["mf"]["product-form"] = ["Liquid"]
        P[-1]["mf"]["dispenser-type"] = ["Bottle"]

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
CPO = dict(conc="Perfume Oil", concl="Concentrated Perfume Oil", abbr="CPO")
SA = "Swiss Arabian"

# ---------------------------------------------------------------- 1 Surrati Dolce Marina EDP 140ml
frag(bc="6281085036939", vendor="Surrati", title="Surrati Dolce Marina Eau de Parfum 140ml", gender="Unisex", size="140", price="27.49", qty=1,
     pyr=[("Top", "Bergamot, Lemon, Mandarin"), ("Heart", "Orange Blossom, Jasmine, Water Lily"), ("Base", "Musk, Cedarwood, Amber")],
     family="Citrus · Floral · Woody", best_for="Daytime, holidays and everyday wear – spring and summer especially",
     hook="A sunny, seaside-bright scent – zesty bergamot and mandarin, airy orange blossom and water lily, and a soft musky-amber finish.",
     opening="Surrati Dolce Marina Eau de Parfum 140ml is a unisex fragrance from the Surrati Heritage Collection, made to feel like a light-hearted escape to the coast. "
             "It opens with a sparkling squeeze of bergamot, lemon and mandarin that feels instantly fresh. "
             "As it settles, a gentle floral heart of orange blossom, jasmine and watery lily adds softness without weighing the citrus down. "
             "The dry-down turns warmer and smoother, with musk, cedarwood and amber leaving a clean, skin-close trail. "
             "As an eau de parfum, it carries more presence than a simple citrus splash.",
     love=[("Holiday mood in a bottle", "a bright, breezy character that suits sunny days, weekends away and easy everyday wear."),
           ("Shareable by design", "a unisex blend that works just as well on him as on her."),
           ("Generous 140ml", "a large bottle for anyone who likes to spray freely through the warmer months."),
           ("Fresh, not fleeting", "a musky amber base gives the citrus opening a warmer, more lasting finish.")],
     faqs=[("What kind of scent is Dolce Marina?", "A fresh citrus floral: zesty citrus first, a light floral heart of orange blossom and water lily, and a smooth musk, cedar and amber base."),
           ("Is Dolce Marina suitable for the office?", "Yes. Its clean, bright character is easy-going and not overpowering, so it works well for daytime and work."),
           ("Is it a summer fragrance?", "It shines most in spring and summer, but the soft woody-amber base also lets it be worn on milder days the rest of the year.")],
     note="EAN 6281085036939 = Onarys (UPC 6281085036939, Surrati Dolce Marina unisex 4.7oz EDP; its notes list differs: lavender/vanilla/white floral – not used). "
          "EDP 140ml = Almanaar UK + FilledWithBarakah + Intense Oud. Notes = Almanaar + FilledWithBarakah + Intense Oud (identical pyramid). Heritage Collection = Almanaar + FilledWithBarakah. "
          "Citrus/floral/woody = Almanaar; seaside escape = FilledWithBarakah. Unisex = supplier + Almanaar + Onarys.",
     seo_t="Surrati Dolce Marina Eau de Parfum 140ml – Unisex Citrus Floral",
     seo_d="Shop Surrati Dolce Marina 140ml Eau de Parfum, a unisex citrus floral with bergamot, orange blossom, musk and amber. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Woody"], fr=["Citrus", "Floral", "Fresh"], pname="Dolce Marina Eau de Parfum",
     volume="140ml / 4.7 fl oz")

# ---------------------------------------------------------------- 2 Swiss Arabian Amaali CPO 15ml
frag(oil=True, bc="6295124027826", vendor=SA, title="Swiss Arabian Amaali Concentrated Perfume Oil 15ml", gender="Women", size="15", price="23.99", qty=1,
     pyr=[("Top", "Pineapple, Lemon, Apple"), ("Heart", "Jasmine, Rose"), ("Base", "Cedarwood, Sandalwood, Musk, Vanilla, Amber, Caramel")],
     family="Fruity · Floral · Gourmand · Woody", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A sweet, glowing perfume oil – juicy pineapple and apple, a jasmine-rose heart, and a creamy vanilla and caramel base.",
     opening="Swiss Arabian Amaali Concentrated Perfume Oil 15ml is a women's fragrance in rich oil form, with a fruity opening and a warm, gourmand finish. "
             "It begins with ripe pineapple, sharp lemon and crisp apple for a lively, juicy start. "
             "The heart softens into jasmine and rose, giving the blend a feminine floral centre. "
             "It then melts into cedarwood, sandalwood and musk, sweetened by vanilla, amber and caramel for a creamy, comforting trail. "
             "As a concentrated oil, it is applied in small amounts and sits close to the skin.",
     love=[("Fruit to dessert", "a playful journey from bright tropical fruit to a warm vanilla-caramel glow."),
           ("A little goes a long way", "a concentrated oil, so a single touch on the pulse points is enough."),
           ("Compact 15ml", "a small bottle that slips easily into a handbag or travel bag."),
           ("A thoughtful present", "a lovely gift for someone who enjoys sweet, Arabian-style fragrances.")],
     faqs=[("How do I apply a concentrated perfume oil?", "Apply a small amount to pulse points such as the wrists, neck and behind the ears, and let it settle on the skin rather than rubbing it in."),
           ("Is Amaali a sweet fragrance?", "Yes. It opens fruity and fresh, but its vanilla, caramel and amber base gives it a distinctly sweet, gourmand character."),
           ("Can I layer it with a spray perfume?", "Yes. Perfume oils are often worn under a spray fragrance; Amaali's sweet woody base pairs well with vanilla, amber or floral scents.")],
     note="EAN 6295124027826 = eprice.it (Swiss Arabian Amaali concentrated perfume oil 0.5oz women) + eBay.de + Faire listings in EAN search. "
          "CPO 15ml = Swiss Arabian UAE site + Lyko + Nahdi. Notes = Lyko + Nahdi (identical); Swiss Arabian UAE description agrees (pineapple, apple, lemon / jasmine, rose / vanilla, caramel; its short list gives cedarwood base). "
          "Fruity/gourmand = SA site + Nahdi; woody = SA site + Nahdi. Evening/cooler weather = Lyko. Applicator type not confirmed – not described. "
          "Women = supplier + SA site ('for her') + Nahdi; Lyko calls it unisex.",
     seo_t="Swiss Arabian Amaali Concentrated Perfume Oil 15ml – Women's Gourmand",
     seo_d="Shop Swiss Arabian Amaali 15ml Concentrated Perfume Oil for women. A fruity gourmand with pineapple, jasmine, rose, vanilla and caramel. Free UK delivery.",
     of=["Fruity", "Gourmand", "Floral"], fr=["Fruity", "Floral", "Vanilla", "Rose"], pname="Amaali Concentrated Perfume Oil",
     volume="15ml / 0.5 fl oz", **CPO)

# ---------------------------------------------------------------- 3 Swiss Arabian Gharaam CPO 12ml
frag(oil=True, bc="6295124047138", vendor=SA, title="Swiss Arabian Gharaam Concentrated Perfume Oil 12ml", gender="Unisex", size="12", price="32.99", qty=1,
     pyr=[("Top", "Jasmine, Saffron"), ("Heart", "Amber"), ("Base", "Resins, Cedarwood")],
     family="Amber · Aromatic · Woody", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A warm, ardent perfume oil – saffron and jasmine over glowing amber, resins and dry cedar.",
     opening="Swiss Arabian Gharaam Concentrated Perfume Oil 12ml is a unisex, alcohol-free perfume oil whose name evokes the first rush of romantic infatuation. "
             "It opens with saffron and jasmine, a warm and gently spiced floral pairing. "
             "At its heart sits amber, giving the blend a rich, glowing softness. "
             "It settles on resins and cedarwood with a dry, piney edge, leaving a smooth, woody-amber trail on the skin. "
             "In concentrated oil form it is worn in small dabs and stays intimate and close.",
     love=[("Romance in the name", "a warm, enveloping amber woody that lives up to Gharaam's theme of passion."),
           ("Alcohol-free oil", "a concentrated perfume oil that suits anyone who prefers to wear fragrance without alcohol."),
           ("Made for cooler days", "its saffron and amber warmth comes into its own in autumn and winter."),
           ("Travel-friendly 12ml", "a small bottle that is easy to carry for a top-up during the day.")],
     faqs=[("How should I apply Gharaam perfume oil?", "Dab a small amount onto pulse points such as the wrists and neck and let it settle without rubbing. Store the bottle somewhere cool."),
           ("What does Gharaam smell like?", "Warm and spiced: saffron and jasmine first, then soft amber, drying down to resins and cedarwood with a dry pine-like edge."),
           ("Is Gharaam unisex?", "Yes. Its amber-woody character is designed to be worn by both men and women.")],
     note="EAN 6295124047138 = Superdrug marketplace (Swiss Arabian Gharaam Oil Concentrated Perfume Oil 12ml, unisex, alcohol-free). "
          "CPO 12ml = Superdrug + Nahdi + Ferwer + Zaytuna. Notes = Nahdi + Ferwer + Zaytuna (identical: jasmine, saffron / amber / resins, cedarwood); Superdrug agrees (saffron, jasmine, amber, fir, cedar). "
          "Amber aromatic woody = Superdrug + Nahdi; pine/fir dry-down = Nahdi + Zaytuna + Superdrug. Infatuation theme = Nahdi; cooler seasons = Nahdi + Ferwer. "
          "Perfumer J-F Thizon (Ferwer only) left out. Alcohol-free = Superdrug. Apply to pulse points without rubbing, store cool = Ferwer. Unisex = supplier + sources. Not a duplicate of the Gharaam EDP 50ml listing (other format).",
     seo_t="Swiss Arabian Gharaam Concentrated Perfume Oil 12ml – Unisex Amber",
     seo_d="Shop Swiss Arabian Gharaam 12ml Concentrated Perfume Oil, a unisex amber woody oil with saffron, jasmine and cedarwood. Free UK delivery over £40.",
     of=["Oriental", "Aromatic", "Woody"], fr=["Spicy", "Woody", "Oriental"], pname="Gharaam Concentrated Perfume Oil",
     volume="12ml / 0.4 fl oz", **CPO)

# ---------------------------------------------------------------- 4 Swiss Arabian Shaghaf Oud CPO 12ml
frag(oil=True, bc="6295124044489", vendor=SA, title="Swiss Arabian Shaghaf Oud Concentrated Perfume Oil 12ml", gender="Unisex", size="12", price="29.99", qty=1,
     pyr=[("Top", "Saffron, Oud"), ("Heart", "Rose, Praline, Oud"), ("Base", "Oud, Vanilla")],
     family="Oud · Oriental · Gourmand", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A deep, sweet oud perfume oil – saffron and agarwood, a rose-praline heart and a smooth vanilla finish.",
     opening="Swiss Arabian Shaghaf Oud Concentrated Perfume Oil 12ml is a unisex oriental oud fragrance in alcohol-free oil form. "
             "It opens with warm saffron and oud, setting a rich, resinous tone from the first touch. "
             "In the heart, rose and praline wrap the oud in softness and sweetness, so it feels inviting rather than smoky or harsh. "
             "Oud runs right through to the base, where vanilla rounds it off into a warm, sweet, skin-hugging finish. "
             "This is how the name delivers: oud is present at every stage, balanced by rose and gourmand sweetness.",
     love=[("Oud from start to finish", "agarwood carries through every layer, softened by rose, praline and vanilla."),
           ("Approachable oud", "the gourmand sweetness makes it a good first oud for anyone new to the style."),
           ("Concentrated and alcohol-free", "a few dabs are enough for a rich, close-wearing scent."),
           ("A gift for oud lovers", "a compact 12ml bottle that makes a considered present for fans of Arabian perfumery.")],
     faqs=[("How is a perfume oil different from a spray?", "A concentrated perfume oil contains no alcohol and is dabbed on rather than sprayed, so it tends to wear closer to the skin than a spray fragrance."),
           ("Is Shaghaf Oud very smoky?", "Not especially. Saffron and oud give it depth, but rose, praline and vanilla make it warm and sweet rather than smoky."),
           ("When is it best to wear?", "Its rich oud and vanilla character suits evenings and cooler seasons, especially autumn and winter.")],
     note="EAN 6295124044489 = Bjutip (Swiss Arabian Shaghaf Oud concentrated perfume oil U 12ml, alcohol-free). 12ml perfume oil = Bjutip + Centrepoint (title). "
          "Notes = Swiss Arabian official site (Shaghaf Oud CPO) + Bjutip (identical: saffron, oud / rose, praline, oud / oud, vanilla). Oud/gourmand family = SA site; oriental oud = SA site + Bjutip. "
          "Cooler seasons = SA site + Bjutip. Parfumo lists only 'Bhutanese oud' and says possibly discontinued – origin word not used. Unisex = supplier + SA site + Bjutip. "
          "Not a duplicate of the Shaghaf Oud EDP 75ml listing (other format).",
     seo_t="Swiss Arabian Shaghaf Oud Concentrated Perfume Oil 12ml – Unisex Oud",
     seo_d="Shop Swiss Arabian Shaghaf Oud 12ml Concentrated Perfume Oil, a unisex oriental oud with saffron, rose, praline and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand", "Woody"], fr=["Oriental", "Rose", "Vanilla", "Woody"], pname="Shaghaf Oud Concentrated Perfume Oil",
     volume="12ml / 0.4 fl oz", **CPO)

# ---------------------------------------------------------------- 5 Victorinox Swiss Army Black Steel EDT 100ml
frag(bc="7611160127679", vendor="Victorinox", title="Victorinox Swiss Army Black Steel Eau de Toilette 100ml", gender="Men", size="100", price="26.99", qty=5,
     pyr=[("Top", "Black Pepper, Ginger"), ("Heart", "Larch, Leather"), ("Base", "Pine, Almond")],
     family="Woody · Spicy · Aromatic", best_for="Evenings and everyday wear – autumn and winter especially",
     hook="A warm, smouldering men's scent – peppery spice, Swiss larch and leather, and a smoky pine finish.",
     opening="Victorinox Swiss Army Black Steel Eau de Toilette 100ml is a spicy woody fragrance for men from the Victorinox Signature Collection, created by perfumer Daphné Bugey. "
             "It is inspired by steel glowing in the heat of a fire, and opens with a hot crackle of black pepper and ginger. "
             "The heart brings in a Swiss larch accord with a touch of leather, giving it a rugged, outdoorsy depth. "
             "It dries down on smoky pine softened by a smooth almond accord. "
             "That is where the 'Black Steel' comes through: a darker, warmer and smokier take than a typical fresh woody.",
     love=[("Forged, not fresh", "a warm, smoky woody character that stands apart from everyday citrus colognes."),
           ("Swiss heritage", "a fragrance from the makers of the Swiss Army Knife, with an alpine larch and pine signature."),
           ("Versatile strength", "an eau de toilette that is easy to wear by day yet has enough warmth for evenings."),
           ("A great-value gift", "a generous 100ml bottle that makes a strong present for him.")],
     faqs=[("How is Black Steel different from Victorinox Steel?", "Steel is the earlier fragrance; Black Steel takes the idea into darker, warmer territory with pepper, leather and smoky pine."),
           ("Is Black Steel a winter fragrance?", "Its smoky, spicy woody character feels most at home in autumn and winter, though as an eau de toilette it is light enough for milder days too."),
           ("Who created Black Steel?", "It was created by perfumer Daphné Bugey for Victorinox.")],
     note="EAN 7611160127679 = Oasis Fashion (SKU M7611160127679, Victorinox Swiss Army Black Steel EDT 100ml spray). EDT 100ml = Victorinox press page + Oasis + FragranceNet (3.4oz). "
          "Notes: Victorinox official product + press pages give black pepper / larch accord / smoky pine; Oasis + FragranceNet add ginger / leather / almond (same tiers) – used. "
          "Perfume.com gives a different pyramid (grapefruit, lavender, vetiver) – not used. Daphné Bugey = Victorinox + Oasis. Steel-in-fire inspiration + Signature Collection = Victorinox. "
          "Spicy woody = Victorinox; aromatic woody = Oasis + Perfume.com. Launch year left out (2016 vs 2020 conflict). Steel predecessor = Victorinox press. Men = supplier + sources. "
          "Title uses 'Victorinox Swiss Army' as in existing Victorinox listings.",
     seo_t="Victorinox Swiss Army Black Steel Eau de Toilette 100ml – Men's Woody",
     seo_d="Shop Victorinox Swiss Army Black Steel 100ml Eau de Toilette for men. A spicy woody with black pepper, larch and smoky pine. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Aromatic"], fr=["Woody", "Spicy"], pname="Swiss Army Black Steel Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Taylor of London Chique Concentrated Cologne 100ml
frag(bc="0025929180732", vendor="Taylor of London", title="Taylor of London Chique Concentrated Cologne 100ml", gender="Women", size="100", price="20.49", qty=5,
     pyr=[("Top", "Green Aldehydes, Rose"), ("Heart", "Jasmine, Ylang-Ylang"), ("Base", "Patchouli, Cedarwood, Musk")],
     family="Chypre · Floral · Green", best_for="Daytime, work and everyday wear – all year round",
     hook="A polished, classic chypre – sparkling green aldehydes and rose, a jasmine and ylang-ylang heart, and a warm patchouli-musk base.",
     opening="Taylor of London Chique Concentrated Cologne 100ml is a classic chypre floral for women from the long-established English house Taylor of London. "
             "It opens with a fresh, green aldehydic sparkle lifted by rose. "
             "The heart is a rich, feminine bouquet of jasmine and ylang-ylang. "
             "It settles on patchouli, cedarwood and musk, giving the florals a warm, woody and musky finish that feels refined rather than sweet. "
             "As a concentrated cologne, it is stronger than an ordinary splash cologne while staying light and easy to wear.",
     love=[("Timeless British style", "a traditional chypre character for anyone who loves classic, elegant fragrances."),
           ("Everyday elegance", "polished enough for work, easy enough for casual days."),
           ("Big 100ml bottle", "plenty of fragrance to wear daily and spray generously."),
           ("Affordable classic", "a budget-friendly way to wear a vintage-style chypre floral.")],
     faqs=[("What is a concentrated cologne?", "It is a cologne made with a higher fragrance strength than a standard eau de cologne, so the scent lasts longer while still feeling light."),
           ("What does Chique smell like?", "Fresh and green to start, with aldehydes and rose, then a floral heart of jasmine and ylang-ylang, finishing on a warm base of patchouli, cedar and musk."),
           ("Is there a matching body spray?", "Yes. Taylor of London also makes a Chique body spray, which can be layered with the concentrated cologne.")],
     note="EAN 0025929180732 = Welzo (GTIN 25929180732, Taylor of London Chique 100ml cologne spray, women). Concentrated cologne 100ml = Express Chemist + McGrocer (Superdrug). "
          "Notes = Express Chemist (green aldehydic + rose / jasmine, ylang ylang, orris / patchouli, cedarwood, musk, oakmoss) + Desertcart (green aldehydes / rose, jasmine, ylang-ylang / patchouli, cedarwood, musk); "
          "only agreed notes used; tiers differ for rose (top in Express Chemist, heart in Desertcart) – Express Chemist tier used. Orris/oakmoss only one source – left out. "
          "Chypre = Express Chemist + Welzo (chypre floral). English house est. 1887 = McGrocer (not used in copy as year). Chique body spray exists (store listing). Women = supplier + Welzo. "
          "Not a duplicate of the 50ml listing (other size).",
     seo_t="Taylor of London Chique Concentrated Cologne 100ml – Women's Chypre",
     seo_d="Shop Taylor of London Chique 100ml Concentrated Cologne for women. A classic chypre floral with aldehydes, rose, jasmine and patchouli. Free UK delivery.",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Jasmine"], pname="Chique Concentrated Cologne",
     conc="Eau De Cologne", concl="Concentrated Cologne", abbr="EDC")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
