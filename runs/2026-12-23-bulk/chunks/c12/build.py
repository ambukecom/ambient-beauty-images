import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

LF, LC, MA = "Le Falconé", "Louis Cardin", "Maison Alhambra"

# ---------------------------------------------------------------- 1 Symphony Melody (Men)
frag(bc="6294019027323", vendor=LF, title="Le Falconé Symphony Melody Eau de Parfum 100ml", gender="Men", size="100", price="33.49", qty=1,
     pyr=[("Top", "Grapefruit, Bergamot, Lime, Lemon, Galbanum, Artemisia, Thyme"),
          ("Heart", "Apple, Blackcurrant, Juniper Berries, Pink Pepper, Vetiver, Lily of the Valley, Jasmine, Rose"),
          ("Base", "Ambergris, Vanilla, Benzoin, Labdanum, Leather, Cedar")],
     family="Aromatic · Citrus · Woody", best_for="Day-to-evening wear all year round – especially spring and autumn",
     hook="A crisp, aromatic composition – zesty grapefruit and herbal thyme over juicy apple, finishing on warm ambergris and smooth leather.",
     opening="Le Falconé Symphony Melody Eau de Parfum 100ml is a fresh, aromatic fragrance for men that moves easily from daytime to evening. "
             "It opens with a burst of grapefruit, bergamot, lime and lemon, sharpened by green galbanum, artemisia and thyme. "
             "The heart turns fruitier and a touch spicy, with apple, blackcurrant, juniper berries and pink pepper woven through vetiver and soft florals. "
             "As it settles, ambergris, vanilla, benzoin and labdanum add warmth, while leather and cedar give the dry-down a polished, masculine finish – the 'melody' here is the way bright citrus resolves into a smooth, resinous base. "
             "As an eau de parfum, it offers good staying power for a fresh-styled scent.",
     love=[("Fresh but not fleeting", "the citrus and herbal opening is lifted by a warm amber-leather base, so it keeps its character well past the first spray."),
           ("An easy all-rounder", "clean enough for the office and smart enough for a night out."),
           ("Interesting layers", "the fruity, peppery heart makes it more distinctive than a simple citrus cologne."),
           ("Great value 100ml", "a generous bottle for a fragrance you can reach for every day.")],
     faqs=[("Is Symphony Melody a fresh or a warm fragrance?", "Both, in turn. It starts fresh, citrusy and herbal, then warms up through a fruity, peppery heart into amber, vanilla and leather on the skin."),
           ("Can I wear it to work?", "Yes. Its bright, aromatic opening and smooth woody dry-down are polished and not overpowering, which makes it a good choice for the office."),
           ("Is it the same as Le Falconé Symphony Harmony?", "No. Symphony Harmony is a separate fragrance in the Le Falconé range – this listing is for Symphony Melody.")],
     note="EAN 6294019027323 not found online (supplier only). Notes = Intense Oud UK + Just My Look (identical pyramid); FilledWithBarakah gives a different fruity-floral pyramid (raspberry, violet, iris…) – majority used. "
          "EDP 100ml = Intense Oud + Just My Look + FilledWithBarakah. Family: Just My Look = fresh oriental fougère, tags aromatic/citrus/woody; Intense Oud = amber/floral. "
          "Men = supplier + Just My Look; Intense Oud lists it as unisex.",
     seo_t="Le Falconé Symphony Melody Eau de Parfum 100ml – Men's Aromatic",
     seo_d="Shop Le Falconé Symphony Melody 100ml Eau de Parfum for men. A fresh aromatic scent with grapefruit, ambergris and leather. Free UK delivery over £40.",
     of=["Aromatic", "Citrus", "Woody"], fr=["Citrus", "Fresh", "Woody"], pname="Symphony Melody Eau de Parfum")

# ---------------------------------------------------------------- 2 Juman Exclusive (Women)
frag(bc="6294019030798", vendor=LF, title="Le Falconé Juman Exclusive Eau de Parfum 100ml", gender="Women", size="100", price="31.99", qty=1,
     pyr=[("Top", "Champagne Rosé, Lychee, Pink Pepper"), ("Heart", "Peach Blossom, Rose, Bitter Almond"), ("Base", "White Musk, Woody Notes")],
     family="Floral · Fruity · Musky", best_for="Celebrations, brunches and date nights – spring and summer especially",
     hook="A sparkling, feminine fruity floral – fizzy rosé champagne and lychee melting into peach blossom, rose and soft white musk.",
     opening="Le Falconé Juman Exclusive Eau de Parfum 100ml is a bright, effervescent fragrance for women with a soft, elegant finish. "
             "It opens with a celebratory fizz of champagne rosé and juicy lychee, given a gentle kick by pink pepper. "
             "The heart blooms into peach blossom and rose, with a touch of bitter almond adding a smooth, slightly creamy nuance. "
             "It dries down to clean white musk and light woods, leaving a delicate, skin-close trail. "
             "What makes it feel exclusive is the contrast between sparkle and musk: lively at first, then quietly refined. As an eau de parfum, it is made to last well through the day.",
     love=[("A scent with sparkle", "the champagne rosé and lychee opening feels joyful and instantly uplifting."),
           ("Soft and pretty", "peach blossom and rose keep the heart romantic without becoming heavy."),
           ("Clean musky finish", "white musk and woods give a gentle, elegant dry-down that suits everyday wear."),
           ("A lovely gift", "a generous 100ml bottle for anyone who loves fruity-floral perfumes.")],
     faqs=[("Does Juman Exclusive smell of real champagne?", "It uses a champagne rosé accord for a fizzy, fruity opening – it gives the impression of sparkle and celebration rather than an alcoholic scent."),
           ("Is it a sweet fragrance?", "It is fruity and softly sweet at the start thanks to lychee and peach blossom, but pink pepper and bitter almond stop it from becoming sugary, and the base is clean and musky."),
           ("How does it differ from Juman Precious?", "Juman Precious is a separate fragrance in the same Le Falconé Juman line. Juman Exclusive is the sparkling champagne-and-lychee fruity floral.")],
     note="EAN 6294019030798 not found online (supplier only). Notes = Intense Oud UK + FilledWithBarakah + Dubai Perfume Shop IE (identical pyramid). EDP 100ml = all three. "
          "Floral/fruity floral = Intense Oud + FilledWithBarakah; musky drydown = FWB + Dubai Perfume Shop. Women = supplier + Intense Oud + Dubai Perfume Shop.",
     seo_t="Le Falconé Juman Exclusive Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Le Falconé Juman Exclusive 100ml Eau de Parfum for women. A sparkling fruity floral with champagne rosé, lychee and musk. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Musky"], fr=["Floral", "Fruity", "Rose"], pname="Juman Exclusive Eau de Parfum")

# ---------------------------------------------------------------- 3 Credible Oud (Unisex)
frag(bc="6299800201463", vendor=LC, title="Louis Cardin Credible Oud Eau de Parfum 100ml", gender="Unisex", size="100", price="34.99", qty=5,
     pyr=[("Top", "Saffron, Rum, Fruits"), ("Heart", "Jasmine, Orange Blossom, Rose"), ("Base", "Amber, Cashmeran, Sandalwood, Oud")],
     family="Oriental · Woody · Floral", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A rich, warming oud – spiced saffron and a splash of rum over jasmine and rose, resting on amber, sandalwood and oud.",
     opening="Louis Cardin Credible Oud Eau de Parfum 100ml is a deep, opulent unisex fragrance built around the warmth of oud. "
             "It opens with glowing saffron, a boozy hint of rum and a fruity edge that softens the spice. "
             "The heart is generously floral, with jasmine, orange blossom and rose adding a smooth, rounded richness. "
             "It settles on amber, cashmeran and sandalwood, where the oud comes through as a dark, woody thread that ties the whole composition together – this is the 'Oud' in the name, present but polished rather than smoky or harsh. "
             "As an eau de parfum, it is made for a lasting, noticeable presence.",
     love=[("Oud made approachable", "saffron, florals and amber wrap the oud in warmth so it feels luxurious rather than intimidating."),
           ("Made for cooler nights", "a cosy, enveloping scent that comes into its own in autumn and winter."),
           ("Share it", "a unisex oriental that works beautifully on anyone who loves rich, woody perfumes."),
           ("A generous gift", "a full 100ml eau de parfum that makes a rich, memorable present for oud lovers.")],
     faqs=[("Is Credible Oud a heavy fragrance?", "It is rich and warm rather than heavy: the rum, fruit and florals keep it smooth, while amber, sandalwood and oud give depth. A few sprays are plenty for an evening."),
           ("How is it different from Louis Cardin Credible?", "Credible Oud is a separate fragrance in the Credible family, with a saffron-and-oud oriental character; Credible, Credible Musk and Credible Noir each have their own scent profiles."),
           ("When is the best time to wear it?", "It shines on evenings out and special occasions, and suits autumn and winter best, when its warm spice and woods feel most comforting.")],
     note="EAN 6299800201463 = Superdrug (Credible Oud EDP 100ml) + Glow Empire. Notes = Superdrug product information + Rackhams (saffron, rum, fruits / jasmine, orange blossom, rose / amber, cashmeran, oud); "
          "sandalwood = Rackhams + Superdrug features list. Glow Empire gives a different simplified pyramid (spices, rose / oud, leather, amber / musk, sandalwood, vanilla). "
          "Oriental = Glow Empire; woody/floral = Rackhams. Bottle colour left out (Rackhams red/purple vs Glow Empire dark/gold). Autumn/winter, evening = Superdrug + Rackhams + Glow Empire. "
          "Unisex = supplier + Rackhams + Glow Empire; Superdrug lists it under men.",
     seo_t="Louis Cardin Credible Oud Eau de Parfum 100ml – Unisex Oriental Oud",
     seo_d="Shop Louis Cardin Credible Oud 100ml Eau de Parfum, unisex. A rich oriental oud with saffron, rum, jasmine and sandalwood. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Floral"], fr=["Oriental", "Woody", "Jasmine", "Sandalwood"], pname="Credible Oud Eau de Parfum")

# ---------------------------------------------------------------- 4 Sacred (Unisex) – needs-review
frag(bc="9911100200010", vendor=LC, title="Louis Cardin Sacred Eau de Parfum 100ml", gender="Unisex", size="100", price="31.49", qty=5,
     pyr=[("Key Notes", "Vanilla, Sandalwood, Musk")],
     family="Amber · Gourmand · Woody", best_for="Cosy evenings and cooler days – autumn and winter especially",
     hook="A sweet, comforting amber-vanilla scent – creamy vanilla wrapped in soft sandalwood and a gentle musky finish.",
     opening="Louis Cardin Sacred Eau de Parfum 100ml is a warm, sweet unisex fragrance with vanilla at its heart. "
             "It opens opulently sweet, with vanilla setting the tone from the first spray. "
             "As it develops, sandalwood brings a creamy, woody depth that keeps the sweetness grounded. "
             "The dry-down is soft and musky, leaving a smooth, close-to-skin warmth that feels intimate and reassuring. "
             "As an eau de parfum, it is made to linger comfortably through the day or evening.",
     love=[("Comfort in a bottle", "a soft, sweet vanilla warmth that feels cosy and familiar."),
           ("Balanced sweetness", "sandalwood and musk stop the vanilla from becoming sugary, giving it a grown-up finish."),
           ("For anyone", "a unisex scent that suits both men and women who love warm, gourmand fragrances."),
           ("Generous 100ml", "a large bottle for a scent many people wear as an everyday signature.")],
     faqs=[("What kind of fragrance is Sacred?", "A warm amber-vanilla scent with a sweet, slightly gourmand character, softened by woody sandalwood and musk."),
           ("Is it suitable for men?", "Yes. Sacred is a unisex fragrance – its woody, musky base gives the vanilla a balanced feel that works well on men as well as women."),
           ("Is it the same as Louis Cardin Sacred Deodorant Spray?", "No. This is the 100ml Eau de Parfum, a more concentrated, longer-lasting spray. The deodorant body spray is a separate product.")],
     note="EAN 9911100200010 = Superdrug (Sacred EDP 100ml) + Anabis UK + Glow Empire. No top/heart/base pyramid confirmed: Superdrug lists caramel, vanilla, dark chocolate, spice, powdery, sandalwood, white/black musk, amber; "
          "Anabis lists musk, sandalwood, vanilla; Glow Empire gives a conflicting pyramid (saffron, rose, sugar / jasmine, nutmeg, clove / oud, amber, cedarwood). Only vanilla, sandalwood, musk agreed (Superdrug + Anabis) – shown as Key Notes. "
          "Amber vanilla = Superdrug; gourmand/woody/sweet = Anabis. Autumn/winter = Superdrug + Glow Empire. Unisex = supplier + Superdrug + Glow Empire. NEEDS REVIEW: notes pyramid not confirmed.",
     seo_t="Louis Cardin Sacred Eau de Parfum 100ml – Unisex Amber Vanilla",
     seo_d="Shop Louis Cardin Sacred 100ml Eau de Parfum, unisex. A warm, sweet amber vanilla scent with creamy sandalwood and soft musk. Free UK delivery over £40.",
     of=["Gourmand", "Woody", "Musky"], fr=["Vanilla", "Sandalwood"], pname="Sacred Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 5 Luxe Chic (Women)
frag(bc="6290362341147", vendor=MA, title="Maison Alhambra Luxe Chic Eau de Parfum 100ml", gender="Women", size="100", price="30.49", qty=1,
     pyr=[("Top", "Mandarin, Freesia"), ("Heart", "Lily of the Valley, Jasmine, Rose"), ("Base", "Amber, Sandalwood, Musk")],
     family="Floral · Woody · Citrus", best_for="Everyday elegance, the office and special occasions – all year round",
     hook="An elegant, polished floral – sunny mandarin and freesia opening onto jasmine and rose, with a warm amber-sandalwood finish.",
     opening="Maison Alhambra Luxe Chic Eau de Parfum 100ml is a refined floral-woody fragrance for women that lives up to its name with an effortlessly put-together feel. "
             "It opens bright and fresh with juicy mandarin and airy freesia. "
             "The heart is a graceful bouquet of lily of the valley, jasmine and rose, soft and feminine without being sweet. "
             "It settles into amber, sandalwood and musk, giving a warm, creamy and sensual trail. "
             "As an eau de parfum, it carries that chic finish comfortably through the day.",
     love=[("Effortlessly chic", "a clean, sophisticated floral that suits tailored outfits and relaxed weekends alike."),
           ("Fresh-to-warm journey", "citrus brightness gives way to a soft, velvety amber and sandalwood base."),
           ("Wear it anywhere", "polished enough for special occasions, gentle enough for every day."),
           ("Easy to gift", "a 100ml bottle that makes a stylish present for lovers of classic florals.")],
     faqs=[("What does Luxe Chic smell like overall?", "A fresh, sophisticated floral: bright citrus at first, a soft bouquet of white flowers and rose in the middle, and a warm, woody-musky finish."),
           ("Is it a heavy or a light fragrance?", "It sits in the middle – fresh and floral rather than heavy, but with enough amber and sandalwood in the base to feel warm and lasting."),
           ("Is Luxe Chic part of a range?", "Yes. It belongs to Maison Alhambra's Luxe line, alongside scents such as Luxe Emerald, each with its own character.")],
     note="EAN 6290362341147 = Anabis UK (Luxe Chic EDP 100ml, women). Notes = arabicparfums.com + Beauty House (identical pyramid; tangerine = mandarin). Anabis gives a related but fuller pyramid "
          "(bergamot, mandarin / jasmine, rose, peach, blackcurrant leaf / white musk, sandalwood, cedar, patchouli, benzoin) – agreed majority used. Woody & floral = Anabis; citrus/floral/woody balance = arabicparfums. "
          "EDP 100ml = all three. Women = supplier + all three sources.",
     seo_t="Maison Alhambra Luxe Chic Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Maison Alhambra Luxe Chic 100ml Eau de Parfum for women. An elegant floral with mandarin, jasmine, rose and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody", "Citrus"], fr=["Floral", "Jasmine", "Rose", "Sandalwood"], pname="Luxe Chic Eau de Parfum")

# ---------------------------------------------------------------- 6 Luxe Emerald (Unisex) – needs-review
frag(bc="6290362341109", vendor=MA, title="Maison Alhambra Luxe Emerald Eau de Parfum 100ml", gender="Unisex", size="100", price="30.49", qty=1,
     pyr=[("Base", "Amber, Vanilla, Musk")],
     family="Fruity · Floral · Amber", best_for="Daily elegance and evenings out – all year round",
     hook="A jewel-inspired unisex scent – a luminous, fruity-fresh opening, a lush floral heart and a warm amber, vanilla and musk base.",
     opening="Maison Alhambra Luxe Emerald Eau de Parfum 100ml is a polished unisex fragrance inspired by the glow of an emerald. "
             "It opens luminous and fresh, with bright fruity sparkle. "
             "A lush floral heart follows, adding softness and elegance. "
             "It settles on a comforting, resinous base of amber, vanilla and musk that gives the scent warmth and a smooth, sweet-musky finish. "
             "As an eau de parfum, it is made to unfold gently through the day.",
     love=[("Gem-like bottle", "a faceted flacon designed to evoke a cut emerald – a beautiful piece to display."),
           ("Bright then cosy", "a fresh, sparkling start that warms into amber and vanilla."),
           ("Shareable", "a unisex scent that works for anyone who likes clean, polished fragrances."),
           ("From desk to dinner", "refined enough for daytime and warm enough for evening wear.")],
     faqs=[("Why is it called Luxe Emerald?", "The scent and its faceted bottle are inspired by the emerald gemstone, aiming for a jewel-like, luminous and sophisticated feel."),
           ("Is Luxe Emerald for men or women?", "It is a unisex fragrance – the fresh opening and warm amber-musk base suit men and women alike."),
           ("Is it a long-lasting fragrance?", "As an eau de parfum it has good staying power; for the best wear, spray onto pulse points and let it develop on the skin rather than rubbing it in.")],
     note="EAN 6290362341109 = Superdrug (Luxe Emerald EDP 100ml, unisex) + jameela.my. Notes conflict: arabicparfums.com (lychee, cassis, mandarin / lily, peony, jasmine / amber, praline, vanilla, oakmoss, musk) vs jameela.my "
          "(bergamot, green apple, lemon zest / cedarwood, amber, patchouli / musk, tonka, vanilla); Cosmetify lists citrus, floral, fresh, musk. Only amber, vanilla and musk agreed (arabicparfums + jameela) – base only shown; top/heart described generally. "
          "Luminous opening, floral heart, resinous base, emerald/faceted bottle = Superdrug; fruit + florals + sweet-musky base = eCosmetics. Unisex = supplier + Superdrug + jameela + eCosmetics. NEEDS REVIEW: top/heart notes not confirmed.",
     seo_t="Maison Alhambra Luxe Emerald Eau de Parfum 100ml – Unisex Floral",
     seo_d="Shop Maison Alhambra Luxe Emerald 100ml Eau de Parfum, unisex. A luminous fruity floral with an amber, vanilla and musk base. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Oriental"], fr=["Fruity", "Floral", "Vanilla"], pname="Luxe Emerald Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 7 Victorioso Heroic (Men) – needs-review
frag(bc="6290362340584", vendor=MA, title="Maison Alhambra Victorioso Heroic Eau de Parfum 100ml", gender="Men", size="100", price="26.49", qty=1,
     pyr=[("Top", "Violet, Lavender"), ("Heart", "Geranium, Cedarwood, Chamomile"), ("Base", "Tonka Bean, Cashmere Wood, Sandalwood")],
     family="Aromatic · Woody", best_for="Everyday wear, from morning meetings to evening events – all year round",
     hook="A bold, aromatic woody scent – lavender and violet over geranium and cedarwood, with a smooth tonka and sandalwood finish.",
     opening="Maison Alhambra Victorioso Heroic Eau de Parfum 100ml is a confident, aromatic-woody fragrance for men who like to make an impression. "
             "It opens with herbal lavender softened by a powdery touch of violet. "
             "The heart brings geranium, dry cedarwood and calming chamomile for a clean, aromatic character. "
             "It dries down on tonka bean, cashmere wood and sandalwood, giving the 'Heroic' strength in a warm, smooth and lasting base. "
             "As an eau de parfum, it is made to carry you from day into evening.",
     love=[("Confident character", "a bold yet versatile scent for men who lead with confidence."),
           ("Clean and aromatic", "lavender, geranium and chamomile give it a fresh, well-groomed feel."),
           ("Smooth woody finish", "tonka and sandalwood round it off with gentle warmth."),
           ("Day-to-night", "easy to wear at work, at the weekend and on evenings out.")],
     faqs=[("Is Victorioso Heroic part of the Victorioso range?", "Yes. It is one of several Maison Alhambra Victorioso fragrances, each with its own scent – Heroic is the aromatic, woody interpretation."),
           ("Is it a fresh or a warm fragrance?", "It is aromatic and fresh at the start with lavender and geranium, becoming warmer and woodier as tonka and sandalwood come through."),
           ("How should I apply it?", "Spray onto pulse points such as the wrists and neck from around 15–20cm and let it dry naturally rather than rubbing it in.")],
     note="EAN 6290362340584 = Superdrug (Victorioso Heroic for Men EDP 100ml) + Anabis. Notes = Notino UK + arabicparfums.com (identical pyramid). Conflicting pyramids elsewhere: Anabis (EAN match: sea notes, grapefruit, lemon / bay leaf, jasmine, lavender / ambroxan, guaiac, oakmoss, patchouli), "
          "TJ Hughes (bergamot, grapefruit, black pepper / lavender, geranium, clary sage / cedar, vetiver, amber) and Parfumo (different again). Aromatic woody = Notino; woody fresh = Anabis. "
          "Bold/confident, morning meetings to evening = Superdrug. Application advice = TJ Hughes. Men = supplier + Superdrug + Anabis + arabicparfums; Notino lists unisex. NEEDS REVIEW: notes disagree with EAN-matched Anabis listing.",
     seo_t="Maison Alhambra Victorioso Heroic Eau de Parfum 100ml – Men's Aromatic",
     seo_d="Shop Maison Alhambra Victorioso Heroic 100ml Eau de Parfum for men. An aromatic woody scent with lavender, cedarwood and tonka. Free UK delivery over £40.",
     of=["Aromatic", "Woody"], fr=["Lavender", "Woody", "Sandalwood"], pname="Victorioso Heroic Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 8 Victorioso Legacy (Unisex) – needs-review
frag(bc="6290362340607", vendor=MA, title="Maison Alhambra Victorioso Legacy Eau de Parfum 100ml", gender="Unisex", size="100", price="22.49", qty=1,
     pyr=[],
     family="Spicy · Woody · Amber", best_for="Evenings and occasions when you want to make an impression – all year round",
     hook="A bold yet polished scent – warm spice and luminous florals settling into an amber-woody dry-down.",
     opening="Maison Alhambra Victorioso Legacy Eau de Parfum 100ml is a unisex fragrance that balances grandeur with quiet sophistication. "
             "It opens with a lively, spiced freshness that sets a confident tone. "
             "As it develops, luminous floral facets add brightness and refinement to the warmth beneath. "
             "Over time it settles into an intimate, lasting dry-down of amber and woods – the 'Legacy' is in this lingering, memorable finish. "
             "As an eau de parfum, it is made to stay with you through the day or evening.",
     love=[("Bold yet refined", "a fragrance for people who appreciate presence without excess."),
           ("Warm and luminous", "spice and florals give it both glow and depth."),
           ("Unisex appeal", "its amber-woody character suits men and women alike."),
           ("Excellent value", "a full 100ml eau de parfum at an accessible price.")],
     faqs=[("What does Victorioso Legacy smell like?", "It is a warm, spiced scent with bright floral touches, drying down to a smooth, intimate blend of amber and woods."),
           ("How is it different from the original Victorioso?", "Legacy is a separate fragrance within the Maison Alhambra Victorioso range, with its own warm, spicy character – it is not a different strength of the original."),
           ("Who is it for?", "It is a unisex fragrance, ideal for anyone who enjoys confident, warm scents with a polished finish.")],
     note="EAN 6290362340607 = Superdrug (Victorioso Legacy EDP 100ml, unisex) + jameela.my. No notes pyramid confirmed – every source differs: FragranceX (bergamot, plum / cinnamon, rosemary / cedar, vetiver, vanilla, with a different FAQ list), "
          "arabicparfums.com (marine, salt, grapefruit / bay leaf, geranium, spices / guaiac, amber), jameela.my (generic citrus, spices / woods, amber / musk, dry woods). Description kept general: warmth, spice, luminous florals, lasting dry-down = Superdrug; "
          "spicy = FragranceX + arabicparfums + jameela; amber and woods = arabicparfums + jameela + FragranceX FAQ. Unisex = supplier + Superdrug; other sources say men or women. NEEDS REVIEW: no notes confirmed, notes section omitted.",
     seo_t="Maison Alhambra Victorioso Legacy Eau de Parfum 100ml – Unisex Spicy",
     seo_d="Shop Maison Alhambra Victorioso Legacy 100ml Eau de Parfum, unisex. A bold, polished spicy scent with luminous florals and amber woods. Free UK delivery.",
     of=["Spicy", "Woody", "Oriental"], fr=["Spicy", "Woody"], pname="Victorioso Legacy Eau de Parfum", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c12")
