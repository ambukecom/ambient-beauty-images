import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
BO, BR, CL, AV = "Boucheron", "Brut", "Clinique", "Aveda"

# ---------------------------------------------------------------- 1 Boucheron Quatre Iconic EDP 100ml (women)
frag(bc="3386460129398", vendor=BO, title="Boucheron Quatre Iconic Eau de Parfum 100ml", gender="Women", size="100", price="43.99", qty=2,
     pyr=[("Top", "Ginger, Pink Pepper, Mandarin"), ("Heart", "Tuberose, Peru Balsam, Blackcurrant"), ("Base", "Amber, Patchouli, Vetiver")],
     family="Amber · Floral · Spicy", best_for="Evenings, celebrations and the cooler months",
     hook="A warm, glowing amber floral where spicy ginger and pink pepper meet creamy tuberose and a rich amber trail.",
     opening="Boucheron Quatre Iconic Eau de Parfum 100ml is an amber floral fragrance for women, launched in 2022 and created by perfumers Ane Ayo and Pierre Negrin. "
             "It opens with a lively, tingling spark of ginger and pink pepper, brightened by juicy mandarin. "
             "At its heart, luminous tuberose is wrapped in the resinous sweetness of Peru balsam, with a tart touch of blackcurrant keeping it modern. "
             "The drydown is deep and enveloping, as amber, earthy patchouli and dry vetiver give the florals a sensual, lasting warmth. "
             "It is a richer, more opulent reading of the Quatre line, made for moments when you want your fragrance to be noticed.",
     love=[("Spice that sparkles", "ginger and pink pepper give the opening a vivid, confident energy."),
           ("Tuberose with warmth", "the white flower is softened by balsam and amber, so it feels plush rather than heady."),
           ("A natural evening scent", "rich enough for dinners, parties and winter celebrations."),
           ("Jewellery-house glamour", "a gold-accented bottle from the Parisian jeweller behind the Quatre ring.")],
     faqs=[("How is Quatre Iconic different from the original Boucheron Quatre?", "The original Quatre is a bright floral fruity scent built on citrus, rose and jasmine. Quatre Iconic is warmer and spicier – an amber floral with ginger, tuberose, Peru balsam and amber."),
           ("Is Quatre Iconic a good winter fragrance?", "Yes. Its spicy opening, creamy tuberose and amber-patchouli base feel especially at home in autumn and winter and on evenings out."),
           ("Would it make a good gift for someone who loves rich florals?", "It is a lovely choice for anyone drawn to warm, sensual florals such as tuberose, and the Boucheron name and gold-accented bottle make it feel special to unwrap.")],
     note="EAN 3386460129398 = mcgrocer (Quatre Iconic EDP Women's 100ml) + tendance-parfums + cosma (image file names; 30/50ml have other EANs). "
          "Notes = mcgrocer + tendance + perfume.com + fragrancex + cosma (agreed tiers; fragrancex 'orange', cosma 'Ambrox'); NST lists the same 9 notes untiered; Ellos tiers differ – not used. "
          "Amber floral = NST + mcgrocer + perfume.com + tendance; 2022 = NST + fragrancex + mcgrocer + perfume.com; perfumers Ane Ayo + Pierre Negrin = NST + perfume.com. "
          "Ring-shaped cap/brown stones only on Ellos – not used; 'gold accents' kept general. Women = supplier + all sources.",
     seo_t="Boucheron Quatre Iconic Eau de Parfum 100ml – Women's Amber Floral",
     seo_d="Shop Boucheron Quatre Iconic 100ml Eau de Parfum for women: a warm amber floral of ginger, tuberose, Peru balsam and amber. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Spicy"], fr=["Floral", "Spicy", "Oriental"], pname="Quatre Iconic")

# ---------------------------------------------------------------- 2 Boucheron Quatre Pour Homme EDT 100ml (men)
frag(bc="3386460066136", vendor=BO, title="Boucheron Quatre Pour Homme Eau de Toilette 100ml", gender="Men", size="100", price="31.99", qty=5,
     pyr=[("Top", "Violet Leaf, Lime, Bergamot"), ("Heart", "Artemisia, Geranium, Lavender"), ("Base", "Labdanum, Driftwood, Patchouli")],
     family="Woody · Aromatic · Fresh", best_for="Daytime, the office and smart-casual weekends, spring and summer",
     hook="Green and zesty, with violet leaf and lime over aromatic lavender and a dry base of driftwood and patchouli.",
     opening="Boucheron Quatre Pour Homme Eau de Toilette 100ml is a fresh woody fragrance for men, launched in 2015 and composed by perfumer Christophe Raynaud. "
             "It opens crisp and green, as cool violet leaf meets sharp lime and sparkling bergamot. "
             "The heart turns aromatic and herbal with artemisia, geranium and lavender, giving the scent a clean, well-groomed character. "
             "In the drydown, labdanum, driftwood and patchouli bring a dry, slightly salty woodiness that keeps it masculine and grounded. "
             "As an eau de toilette it wears light and easy, ideal for everyday freshness.",
     love=[("Fresh without being sporty", "green violet leaf and lime feel refined rather than generic."),
           ("Herbal elegance", "lavender and artemisia add a classic, well-dressed aromatic touch."),
           ("Easy everyday wear", "light enough for the office, polished enough for a smart weekend."),
           ("A ring on the bottle", "the cap echoes Boucheron's iconic multi-band Quatre ring.")],
     faqs=[("What does Boucheron Quatre Pour Homme smell like?", "Clean and green at first – violet leaf, lime and bergamot – then herbal and aromatic with lavender and geranium, settling into a dry, woody finish of driftwood and patchouli."),
           ("Is it a good choice for warm weather?", "Yes. Its citrus and green opening and light eau de toilette concentration make it refreshing in spring and summer and easy to wear in the daytime."),
           ("Is it related to the women's Boucheron Quatre?", "It belongs to the same Quatre family, inspired by Boucheron's Quatre ring, but it is a separate men's fragrance with its own fresh, woody aromatic character.")],
     note="EAN 3386460066136 = Superdrug UK (Quatre Pour Homme EDT 100ml) + Qogita + parisparfums + Notino FR image paths. "
          "Notes = tendance-parfums (exact tiers) + scentadvice (same groups) + NST (same notes untiered); Notino FR/fragrancex give a different pyramid (lemon, jasmine, rose, cedar, cashmere wood, musk) – not used, both agree on violet leaf + lime. "
          "Family: Superdrug + tendance 'woody floral musk', Notino woody citrus – described as fresh woody aromatic from the agreed notes. 2015 = NST + tendance + Notino + parisparfums (scentadvice 2016). "
          "Christophe Raynaud = NST + scentadvice. Ring-inspired cap = Notino + Superdrug. Men = supplier + all sources.",
     seo_t="Boucheron Quatre Pour Homme Eau de Toilette 100ml – Men's Woody",
     seo_d="Shop Boucheron Quatre Pour Homme 100ml Eau de Toilette for men: fresh violet leaf, lime, lavender and driftwood in a woody mix. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fresh"], fr=["Woody", "Fresh", "Lavender"], pname="Quatre Pour Homme", **EDT)

# ---------------------------------------------------------------- 3 + 4 Boucheron Serpent Bohème EDP 30ml / 50ml (women)
SB_PYR = [("Top", "Mandarin, Blackcurrant"), ("Heart", "Turkish Rose, Jasmine Sambac, Desert Rose"), ("Base", "White Musk, Patchouli, Labdanum, Sandalwood")]
SB_NOTE = ("Notes = Superdrug + mcgrocer + tendance + cosma + parisparfums + fragrancex (consistent; tendance/cosma 'desert rose mallow'); NST same notes untiered; Parfumo notes unusable – not used. "
           "Floral chypre = Superdrug + tendance + parisparfums + fragrancex + NST; 2020 = Superdrug + mcgrocer + fragrancex + NST; Anne Flipo = NST + tendance + fragrancex; "
           "inspired by the Serpent Bohème jewellery line = Superdrug + NST + parisparfums. Bottle description only on Lyko – not used. Women = supplier + all sources. Lyko lists the line as discontinued.")
frag(bc="3386460114349", vendor=BO, title="Boucheron Serpent Bohème Eau de Parfum 30ml", gender="Women", size="30", price="19.49", qty=5,
     pyr=SB_PYR, family="Chypre · Floral · Musky", best_for="Everyday elegance, handbag top-ups and travel, all year round",
     hook="A free-spirited floral chypre – juicy mandarin and blackcurrant over Turkish rose and jasmine, on a soft bed of musk and patchouli.",
     opening="Boucheron Serpent Bohème Eau de Parfum 30ml is a floral chypre for women, launched in 2020 and created by perfumer Anne Flipo. "
             "It begins with a bright, fruity burst of mandarin and blackcurrant that feels playful and fresh. "
             "The heart unfolds into a romantic bouquet of Turkish rose, jasmine sambac and desert rose, feminine but never heavy. "
             "A chypre-style base of white musk, patchouli, labdanum and sandalwood gives it a smooth, slightly earthy elegance on skin. "
             "The scent takes its name from Boucheron's Serpent Bohème jewellery, and this compact 30ml size is easy to carry wherever you go.",
     love=[("A modern chypre", "fruit and florals on top of earthy patchouli and labdanum, the classic chypre contrast made light and wearable."),
           ("Rose with a twist", "Turkish rose and jasmine sambac lifted by juicy blackcurrant."),
           ("Perfect for discovering it", "the 30ml size is an easy way to try the scent or keep it in your bag."),
           ("Jewellery inspiration", "a fragrance named after Boucheron's Serpent Bohème jewellery collection.")],
     faqs=[("What is a floral chypre?", "A chypre pairs fresh, bright top notes with an earthy, mossy-woody base. In Serpent Bohème, juicy mandarin and blackcurrant and a rose-jasmine heart sit on patchouli, labdanum, sandalwood and musk."),
           ("Is the 30ml a good size to travel with?", "Yes. At 30ml it fits easily into a handbag or wash bag, so you can top up during the day or take it away with you."),
           ("Is Serpent Bohème suitable for daytime?", "Yes. It is fresh and fruity enough for daytime and the office, while the musky, patchouli base gives it enough depth for an evening out.")],
     note="EAN 3386460114349 = Superdrug UK (Serpent Boheme EDP 30ml) + mcgrocer (URL 30ml) + parisparfums (EAN in URL). " + SB_NOTE,
     seo_t="Boucheron Serpent Bohème Eau de Parfum 30ml – Women's Floral Chypre",
     seo_d="Shop Boucheron Serpent Bohème 30ml Eau de Parfum for women: a floral chypre of mandarin, Turkish rose, jasmine and patchouli. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Musky"], fr=["Floral", "Rose", "Jasmine"], pname="Serpent Bohème")

frag(bc="3386460114332", vendor=BO, title="Boucheron Serpent Bohème Eau de Parfum 50ml", gender="Women", size="50", price="29.49", qty=3,
     pyr=SB_PYR, family="Chypre · Floral · Musky", best_for="Work, weekends and dinners, from spring through autumn",
     hook="Bohemian and romantic – rose and jasmine sambac brightened by blackcurrant, settling into earthy patchouli and creamy sandalwood.",
     opening="Boucheron Serpent Bohème Eau de Parfum 50ml is a musky floral chypre for women from the Parisian jewellery house, introduced in 2020 by perfumer Anne Flipo. "
             "Mandarin and tangy blackcurrant open the scent with a sunny, fruity freshness. "
             "As it warms, the heart reveals a soft floral trio of Turkish rose, jasmine sambac and desert rose. "
             "The base is where its chypre character shows: white musk, patchouli, labdanum and sandalwood give the flowers a polished, slightly earthy depth that lingers softly. "
             "Inspired by the Serpent Bohème jewellery line, it is a fragrance for a confident, free-spirited woman.",
     love=[("Effortlessly chic", "a floral chypre that feels polished but relaxed."),
           ("Soft but present", "musk and sandalwood give the florals a smooth, close-to-skin glow."),
           ("Day-to-evening scent", "fresh enough for the office, deep enough for dinner."),
           ("The ideal everyday size", "a 50ml bottle for regular wear without committing to a large size.")],
     faqs=[("What does Boucheron Serpent Bohème smell like?", "Fruity and sunny at first with mandarin and blackcurrant, then softly romantic with rose and jasmine, drying down to a smooth, earthy-musky blend of patchouli, labdanum, sandalwood and white musk."),
           ("Is it a heavy fragrance?", "No. It is a floral chypre with a soft musky base, so it feels elegant and easy to wear rather than overpowering, while the eau de parfum concentration gives it good presence."),
           ("Is it a good gift?", "Yes – its fresh-yet-romantic character suits many tastes, and the Boucheron name and jewellery-inspired story make it a thoughtful present.")],
     note="EAN 3386460114332 = Superdrug UK (Serpent Boheme EDP 50ml) + frenchfragrance (barcode only). " + SB_NOTE,
     seo_t="Boucheron Serpent Bohème Eau de Parfum 50ml – Women's Floral Chypre",
     seo_d="Shop Boucheron Serpent Bohème 50ml Eau de Parfum for women: blackcurrant, rose and jasmine sambac on a musky patchouli base. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Musky"], fr=["Floral", "Rose", "Jasmine"], pname="Serpent Bohème")

# ---------------------------------------------------------------- 5 Brut Original EDT 100ml
frag(bc="3014230021039", vendor=BR, title="Brut Original Eau de Toilette 100ml", gender="Men", size="100", price="15.99", qty=2,
     pyr=[("Top", "Lavender, Bergamot, Lemon, Anise, Basil"), ("Heart", "Geranium, Jasmine, Ylang-Ylang"),
          ("Base", "Sandalwood, Patchouli, Oakmoss, Tonka Bean, Vanilla, Vetiver, Musk")],
     family="Aromatic · Fougère · Spicy", best_for="Everyday wear and the office, all year round",
     hook="The unmistakable barbershop classic – aromatic lavender, anise and basil over geranium and a warm sandalwood-moss base.",
     opening="Brut Original Eau de Toilette 100ml is the classic aromatic fougère for men that has been a grooming staple since the 1960s. "
             "It opens with a familiar, clean-shaven freshness of lavender, bergamot and lemon, sharpened by aniseed and basil. "
             "Geranium leads a slightly floral, spicy heart with jasmine and ylang-ylang. "
             "The drydown is warm and comforting, as sandalwood, patchouli, oakmoss, tonka bean, vanilla and vetiver build the rich, mossy base that defines the Brut signature. "
             "This eau de toilette is a spray version of the scent many men know from the splash-on lotion.",
     love=[("A true icon", "the original Brut scent, instantly recognisable and much loved."),
           ("Classic fougère character", "lavender and moss give it that timeless, well-groomed feel."),
           ("Everyday value", "a generous 100ml bottle that is easy to wear daily."),
           ("Nostalgic gift", "a great present for anyone who grew up with Brut – or wants to discover it.")],
     faqs=[("Is this the original Brut scent?", "Yes. This is Brut Original Eau de Toilette, the classic aromatic fougère, in a 100ml spray."),
           ("How is the Eau de Toilette different from Brut Splash-On Lotion?", "Both carry the Brut signature. The Eau de Toilette is a spray for pulse points, while the Splash-On Lotion is a lighter fragrance you splash over the face, neck and body."),
           ("How should I apply it?", "Spray onto pulse points such as the wrists, forearms and neck. As an eau de toilette it has a lighter presence than an eau de parfum, so you can refresh it during the day.")],
     note="EAN 3014230021039 = Auchan + Kaufland FR + Perfumes Club UK + eBay UK catalogue + Notino UK image paths ('Brut Original' EDT 100ml). "
          "Notes = Notino + Perfumes Club (near-identical lists, possibly same database) + Osmoz (geranium, sandalwood, patchouli, musk, orange blossom); orange blossom (Notino + Osmoz) left out for brevity; coumarin/mint single source – not used. "
          "Aromatic fougère = Osmoz + Auchan + Notino. Launch year conflicts (1964 Osmoz/Parfumo/Kaufland, 1965 Auchan, 1968 Perfumes Club) – written as 'since the 1960s'. Pulse-point use = Auchan. Title adds 'Original' (all EAN sources). Men = supplier + all sources.",
     seo_t="Brut Original Eau de Toilette 100ml – Men's Aromatic Fougère",
     seo_d="Shop Brut Original 100ml Eau de Toilette for men: the classic aromatic fougère of lavender, anise, geranium and sandalwood. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Spicy"], fr=["Lavender", "Spicy", "Sandalwood"], pname="Brut Original", **EDT)

# ---------------------------------------------------------------- 6 Brut Splash-On Lotion 200ml
t = "Brut Splash-On Lotion 200ml"
item("Fragrances", "5010612808562", t, BR, "Men", "14.99", 5, "Aftershave Lotion (Splash)", "200", "ml", "aftershave", GPC["fragrance"],
     {"product-form": ["Liquid"]}, [BR, "Men", "Aftershave"],
     ("Brut Splash-On Lotion 200ml – Men's Classic Splash Fragrance",
      "Shop Brut Splash-On Lotion 200ml for men: the classic Brut scent in a lighter splash, with crisp citrus top notes and warm hints of spicy woods."),
     "The classic Brut scent in its lightest form – crisp citrus top notes with hints of spicy woods, splashed on for an instant refresh.",
     "Brut Splash-On Lotion 200ml is a men's splash-on fragrance lotion with the original Brut signature, presented in the brand's iconic bottle. "
     "It carries a slightly lighter version of the scent than the eau de toilette, opening with crisp citrus top notes before settling into hints of spicy woods. "
     "Splash it on the face and neck or use it liberally all over the body for a clean, toned, freshly groomed feel. "
     "It is made for everyday use and can be layered with other Brut products for a longer-lasting trail.",
     [("Scent", "<p>Crisp citrus top notes with hints of spicy woods – the familiar Brut Original character in a lighter splash.</p>"),
      how("Splash onto the face and neck, or use liberally all over the body.",
          "Use daily, for example after shaving or showering.",
          "Layer with other Brut products if you want the scent to last longer.")],
     [("Brand", BR), ("Product Name", "Splash-On Lotion"), ("Product Type", "Splash-on fragrance lotion"), ("Volume", "200ml / 6.8 fl oz"),
      ("Gender", "Men"), ("Scent", "Brut Original – citrus and spicy woods"), ("Best For", "Daily freshening up, all year round")],
     [("The original Brut feel", "the scent generations of men know, in its classic splash-on form."),
      ("Lighter and refreshing", "a softer take on the fragrance for an easy everyday splash."),
      ("Head-to-toe freshness", "use it on the face and neck or all over the body."),
      ("Big 200ml bottle", "plenty to last for daily use.")],
     [("Is Brut Splash-On Lotion an aftershave?", "It is a splash-on fragrance lotion in the classic Brut bottle. Many men splash it on after shaving, but it can also be used all over the body to freshen up."),
      ("Does it smell the same as Brut Eau de Toilette?", "It carries the same Brut Original signature but is slightly lighter, with crisp citrus top notes and warm hints of spicy woods."),
      ("How do I make the scent last longer?", "Splash it on generously and layer it with other Brut products, such as the eau de toilette or deodorant.")],
     "done",
     "EAN 5010612808562 = MyShop UK only (Brut Splash-On Lotion 200ml). Name/200ml = Sainsbury's + Morrisons + Tesco IE + mcgrocer (Unilever). "
     "Lighter fragrance + iconic bottle = Morrisons + Tesco + mcgrocer; citrus top notes + spicy woods = Sainsbury's + Morrisons + Tesco; daily use = Sainsbury's + Tesco; "
     "face/neck/all over body + layering = Morrisons + mcgrocer. Supermarkets don't call it an aftershave; supplier form 'Aftershave Lotion (Splash)' – filed like CK Eternity aftershave lotion (17/12). "
     "MyShop pyramid/antibacterial claims single source – not used. 'Since 1964' only Morrisons – not used. Men = supplier + all sources.",
     ptype=TYPE["Men"])

# ---------------------------------------------------------------- 7 Clinique iD Active Cartridge Concentrate for Fatigue 10ml
item("Skincare", "0020714949563", "Clinique iD Active Cartridge Concentrate for Fatigue 10ml",
     CL, "Women", "19.99", 2, "Face Serum", "10", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [CL, "Women", "Skincare", "Face Concentrate", "Clinique iD", "Fatigue", "Taurine", "Radiance"],
     ("Clinique iD Active Cartridge Concentrate for Fatigue 10ml",
      "Shop Clinique iD Active Cartridge Concentrate for Fatigue 10ml. A taurine booster for your Clinique iD base to energise tired, dull-looking skin."),
     "An energising taurine booster that clicks into your Clinique iD moisturiser to revive tired, dull-looking skin.",
     "Clinique iD Active Cartridge Concentrate for Fatigue 10ml is a targeted skincare concentrate that you insert into a Clinique iD Dramatically Different hydrating base (sold separately). "
     "Each pump then delivers your moisturiser and the concentrate together – roughly 90% base and 10% cartridge – so hydration and skin energising happen in one step. "
     "Its key active is taurine, which helps energise tired-looking skin and revive its glow for a visible reduction in the signs of fatigue. "
     "It is suitable for all skin types and, like all Clinique products, fragrance free.",
     [keys(("Taurine", "the key active, used to energise tired, dull-looking skin and help revive its glow."),
           ("Caffeine and green tea leaf extract", "also listed in the formula.")),
      how("Remove the plastic covering, then insert the cartridge into your Clinique iD hydrating base and twist to close.",
          "Use morning and night.",
          "Apply to the face and neck.")],
     [("Brand", CL), ("Product Name", "Clinique iD Active Cartridge Concentrate for Fatigue"), ("Product Type", "Active cartridge concentrate for Clinique iD"),
      ("Volume", "10ml / 0.34 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Formula", "Fragrance free"), ("Best For", "Tired, dull-looking skin, morning and night")],
     [("Wake up tired skin", "taurine helps energise skin and bring back a fresher, more radiant look."),
      ("Your routine, your way", "pair it with the Clinique iD base that suits your skin."),
      ("Simple to use", "one pump gives moisturiser and concentrate together."),
      ("Fragrance free", "Clinique's fragrance-free approach for everyday comfort.")],
     [("Do I need a Clinique iD base to use this?", "Yes. The cartridge is a concentrate only and must be inserted into a Clinique iD Dramatically Different hydrating base, which is sold separately."),
      ("Who is the Fatigue cartridge for?", "It is for anyone whose skin looks tired or dull, for example after late nights or a busy week, and it suits all skin types."),
      ("How is it different from the Imperfections cartridge?", "The Fatigue cartridge uses taurine to energise and revive glow, while the Imperfections cartridge uses salicylic acid to target blemishes – choose the one that matches your main skin concern.")],
     "done",
     "Beauty Bay + Notino IE + McElhinneys + Lookfantastic (iD Active Cartridge Concentrate for Fatigue 10ml). Insert into iD base sold separately = Beauty Bay + Notino + John Lewis; 90/10 dose = John Lewis. "
     "Taurine key active = Beauty Bay + Notino + JL + Lookfantastic; caffeine + green tea in INCI = Beauty Bay + Lookfantastic. Energise/revive glow/tired dull skin = Beauty Bay + JL + McElhinneys. "
     "How to use = Beauty Bay + JL (+ Notino, Lookfantastic); all skin types = McElhinneys + Notino; fragrance free = Notino + JL + Clinique UK. Cartridge colour not confirmed – left out. "
     "EAN only in Notino image paths. Supplier gender Women kept (product is not gendered by any source).")

# ---------------------------------------------------------------- 8 Clinique for Men Face Wash Oily Skin Formula 200ml
item("Skincare", "0192333120767", "Clinique for Men Face Wash Oily Skin Formula 200ml",
     CL, "Men", "28.99", 5, "Face Wash", "200", "ml", "face-cleanser", GPC["skin-care"], {"age-group": ["Adults"]},
     [CL, "Men", "Skincare", "Face Wash", "Clinique for Men", "Oily Skin", "Cleanser", "Shave Prep"],
     ("Clinique for Men Face Wash Oily Skin Formula 200ml – Men's Cleanser",
      "Shop Clinique for Men Face Wash Oily Skin Formula 200ml: an oil-free liquid face wash that removes excess oil and softens the beard for shaving."),
     "An oil-free liquid face wash that clears away excess oil and preps your skin and beard for a comfortable shave.",
     "Clinique for Men Face Wash Oily Skin Formula 200ml is an oil-free liquid cleanser for men with normal to oily skin, formerly known as Oil-Control Face Wash. "
     "It thoroughly cleanses and removes excess surface oil, leaving skin feeling fresh and comfortable – never tight or dry. "
     "Used before shaving, it also softens the beard, helping to prepare skin for a more comfortable shave. "
     "Like all Clinique products it is fragrance free, and it is designed for use morning and night.",
     [how("Use twice a day, morning and night.",
          "Lather between your palms with tepid water.",
          "Massage over damp skin to remove dirt and oil and soften the beard.",
          "Rinse well and towel dry. In the morning, shave as usual.")],
     [("Brand", CL), ("Product Name", "Clinique for Men Face Wash Oily Skin Formula"), ("Product Type", "Oil-free liquid face wash"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Men"), ("Skin Type", "Normal to oily skin"),
      ("Formula", "Oil free; fragrance free"), ("Best For", "Daily cleansing and pre-shave prep, morning and night")],
     [("Cuts through excess oil", "cleans thoroughly without leaving skin tight or dry."),
      ("Better shaves", "softens the beard so your razor glides more comfortably."),
      ("Simple two-a-day routine", "one wash, morning and night, for a fresher-feeling face."),
      ("Fragrance free", "no added fragrance, in line with Clinique's approach.")],
     [("Is it suitable for very oily skin?", "It is made for normal to oily skin and removes excess surface oil, so it suits men whose skin gets shiny during the day."),
      ("Can I use it before shaving?", "Yes. Massaging it over damp skin softens the beard, so in the morning you can rinse, towel dry and shave as usual."),
      ("Will it dry out my skin?", "It is designed to leave skin feeling fresh and comfortable, never tight or dry, even with twice-daily use.")],
     "done",
     "EAN 0192333120767 = Superdrug marketplace (Clinique for Men Face Wash 200ml – Oily Skin Formula, unavailable). Name/200ml = Lookfantastic + M&S + Beauty Bay (+ Boots). "
     "Normal to oily = M&S + Boots + Lookfantastic (Beauty Bay 'normal to sensitive' – not used); oil free = M&S + Beauty Bay + Lookfantastic; cleanses/removes excess oil/never tight or dry/preps for shave = M&S + Boots; "
     "softens beard = Boots + Beauty Bay + Lookfantastic; how to use = Boots + Beauty Bay + Lookfantastic; formerly Oil-Control Face Wash = M&S. Fragrance free = Superdrug + Clinique UK. "
     "No salicylic acid; not sulphate-free; two INCI versions exist – no ingredient list given. Title order adjusted from supplier name. Men = supplier + all sources.")

# ---------------------------------------------------------------- 9 Aveda Full Spectrum Pure Tone Light B/B 28g
item("Haircare", "0018084033258", "Aveda Full Spectrum Permanent Pure Tone Hair Colour Light B/B (Light Blue) 28g",
     AV, "Unisex", "21.49", 5, "Hair Colourant", "28", "g", "hair-color", GPC["hair-care"], {"product-form": ["Cream"]},
     [AV, "Unisex", "Haircare", "Hair Colour", "Full Spectrum", "Pure Tone", "Permanent Colour", "Vegan", "Professional"],
     ("Aveda Full Spectrum Pure Tone Light B/B Hair Colour 28g – Permanent",
      "Shop Aveda Full Spectrum Permanent Pure Tone Light B/B (Light Blue) 28g: a vegan permanent cream colour tone for custom salon colour formulas."),
     "A concentrated light blue tone from Aveda's vegan Full Spectrum permanent colour system, for building custom colour formulas.",
     "Aveda Full Spectrum Permanent Pure Tone Hair Colour Light B/B (Light Blue) 28g is a permanent cream hair colour tone from Aveda's professional Full Spectrum system, suitable for everyone. "
     "Pure Tones are the system's secondary tones: they are combined with Pure Pigments or Pastel Tones and with natural or colourless bases to build a tailor-made shade. "
     "It is mixed with developer before use, as part of a colourist's formula rather than as a stand-alone box dye. "
     "Aveda's hair colours are 100% vegan and cruelty free.",
     [("What's Inside", "<p>One 28g (1 oz) tube of Full Spectrum Permanent Pure Tone cream colour in Light B/B (Light Blue).</p>"),
      how("For professional use: combine with other Full Spectrum shades and bases as part of a custom formula.",
          "Mix with developer as directed by Aveda's Full Spectrum colour guidance before applying.",
          "Carry out the usual allergy alert and strand tests before every colour service.")],
     [("Brand", AV), ("Product Name", "Full Spectrum Permanent Pure Tone – Light B/B (Light Blue)"), ("Product Type", "Permanent cream hair colour tone"),
      ("Size", "28g / 1 oz"), ("Gender", "Unisex"), ("Colour Type", "Permanent, mixed with developer"),
      ("Formula", "100% vegan and cruelty free"), ("Best For", "Colourists building custom Full Spectrum formulas")],
     [("Custom colour, your way", "a concentrated tone for tailoring Full Spectrum formulas."),
      ("Part of a complete system", "works with Aveda's Pure Pigments, Pastel Tones and bases."),
      ("Vegan colour", "Aveda hair colours are 100% vegan and cruelty free."),
      ("Handy tube size", "a 28g tube for precise, small additions to a formula.")],
     [("Can I use this on its own as a hair dye?", "It is designed as a tone within Aveda's Full Spectrum system, combined with other shades or bases and mixed with developer, so it is best used by a colourist rather than as a stand-alone home colour."),
      ("Is it permanent colour?", "Yes. Light B/B is part of the Full Spectrum Permanent range and is mixed with developer before application."),
      ("Is Aveda hair colour vegan?", "Yes. Aveda states that its hair colours are 100% vegan and cruelty free.")],
     "needs-review",
     "NEEDS REVIEW: salon/professional colour (aveda.com: colour created only at an Aveda salon) – owner to confirm it should be sold online; EAN match on one retailer only. "
     "EAN 18084033258 = Galaxus AT/IT (Aveda Permanent Hair Colour Light B/B Pure Tone Creme 1oz 28g, slug 'light-blue'); EAN sits in the Pure Tone run (Light V/B …033265, Light Y/V …033296). "
     "28g/1oz = Galaxus + Newegg; permanent + mixed with developer = Galaxus + Newegg + aio.lv; Pure Tones = secondary tones combined with pure pigments/pastel tones/bases = Aveda UK brochure 2019 + joinaveda brochure + aveda.co.uk; "
     "vegan + cruelty free = Galaxus + Aveda brochures + aveda.com. Specific use of Light B/B (e.g. neutralising) not confirmed – left out; naturally-derived % conflicts – left out. Supplier gender Unisex kept.")

write_outputs()
