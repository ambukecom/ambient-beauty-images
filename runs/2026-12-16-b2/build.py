import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
CU, DK, CL, CX, BB, NR, TB = "Cuba", "DKNY", "Clinique", "COSRX", "Bobbi Brown", "Narciso Rodriguez", "Ted Baker"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")

# ---------------------------------------------------------------- 1 Cuba Prestige Platinum EDT 90ml (men)
FS("5425017735755", CU, "Cuba Prestige Platinum Eau de Toilette 90ml", "Men", "90", "17.99", 2,
   [("Top", "Bergamot, Lavender"), ("Heart", "Floral Notes"), ("Base", "Oakmoss, Patchouli")],
   "Aromatic · Woody", "Everyday wear and the office; spring, autumn and all year round",
   "A crisp, classic men's scent – bright bergamot and lavender over a mossy, earthy patchouli base.",
   "Cuba Prestige Platinum Eau de Toilette 90ml is a men's fragrance from the Cuba Prestige line, made for easy, everyday confidence. "
   "It opens fresh and clean with sparkling bergamot and aromatic lavender – the traditional barbershop pairing that always feels well groomed. "
   "A soft floral heart smooths out the freshness, before the scent settles into a darker, more grown-up base of oakmoss and patchouli. "
   "The result is an aromatic woody Eau de Toilette that feels polished rather than loud, with a light-to-moderate presence that suits daily wear.",
   [("Classic and well groomed", "the bergamot-lavender opening has the clean, fresh feel of a traditional men's cologne."),
    ("Easy to wear every day", "an Eau de Toilette with a moderate presence that works at the office, weekends and casual evenings."),
    ("Earthy, grown-up finish", "oakmoss and patchouli give the dry-down depth and a quietly masculine character."),
    ("Great value for a full 90ml", "a generous bottle at a gift-friendly price – an easy present for a dad, partner or brother.")],
   [("What does Cuba Prestige Platinum smell like?", "Fresh and clean at first, with citrusy bergamot and aromatic lavender, then softer and slightly floral, drying down to an earthy, mossy finish of oakmoss and patchouli."),
    ("Is it suitable for everyday wear?", "Yes. As an Eau de Toilette with a fresh aromatic character, it is light enough for the office and daily use while still leaving a pleasant woody trail."),
    ("Is it a good gift for men?", "Yes – it has a familiar, crowd-pleasing aromatic style and comes in a full 90ml bottle, making it a practical, affordable present.")],
   "", "Cuba Prestige Platinum Eau de Toilette 90ml – Men's Aromatic Woody",
   "Shop Cuba Prestige Platinum 90ml Eau de Toilette for men. A fresh, aromatic woody fragrance with bergamot, lavender, oakmoss and patchouli notes.",
   ["Aromatic", "Woody"], ["Lavender", "Woody", "Citrus"], "Prestige Platinum", volume="90ml / 3 fl oz", **EDT)
P[-1]["note"] = ("Notes by tier, only those the sources agree on: Notino UK + Ferwer + Fragrancenet (top bergamot, lavender / heart floral notes / base oakmoss, patchouli; patchouli also BestBuy.ca spec). "
                 "perfume.com gives a different pyramid (mint, geranium, jasmine, cinnamon, cedar, amber, vetiver) – not used; heart is vague in every source, so given only as 'Floral Notes'. "
                 "Aromatic woody = Notino + perfume.com. 90ml = Notino, Ferwer, BestBuy. EAN seen only on aio.lv (90ml EDT, called men and women there); Men = supplier + all retailers. Bottle design not described (no 2 sources)." + AW)

# ---------------------------------------------------------------- 2 DKNY 24/7 Electric EDP 100ml (women)
FS("0085715962324", DK, "DKNY 24/7 Electric Eau de Parfum 100ml", "Women", "100", "34.99", 2,
   [("Top", "Bergamot, Mandarin, Mango"), ("Heart", "Gardenia, Jasmine, Orange Blossom"),
    ("Base", "Benzoin, Vanilla, Sandalwood, Patchouli, Musk, Moss")],
   "Fruity · Floral · Sweet", "Nights out, parties and celebrations; all year, especially autumn and winter",
   "A vibrant fruity floral – juicy mango and mandarin, a sunny white-flower heart and a warm vanilla-benzoin glow.",
   "DKNY 24/7 Electric Eau de Parfum 100ml is a women's fragrance and a 2025 addition to the DKNY 24/7 family, inspired by the energy of a city that never switches off. "
   "It opens with a lively burst of bergamot and mandarin, made juicier by ripe mango. "
   "The heart blooms into creamy gardenia, jasmine and orange blossom for a bright, radiant floral feel. "
   "As it dries down, benzoin and vanilla add a soft sweetness, while sandalwood, patchouli, musk and moss give it depth – that 'electric' charge comes from the contrast between the sparkling fruit and the warm, glowing base.",
   [("Full of energy", "a sparkling fruity opening that feels upbeat and modern from the first spray."),
    ("Sweet but grown-up", "white flowers and a warm vanilla-benzoin base keep it soft and wearable, not sugary."),
    ("Made for going out", "an Eau de Parfum with a warm, glowing finish that suits evenings, parties and celebrations."),
    ("Stand-out bottle", "the 24/7 hourglass shape makes it a lovely gift and a striking addition to any dressing table.")],
   [("What does DKNY 24/7 Electric smell like?", "Bright and juicy to start, like mango and mandarin with a squeeze of bergamot, then softly floral with gardenia, jasmine and orange blossom, settling into a warm, sweet vanilla and woody finish."),
    ("How is it different from the original DKNY 24/7?", "The original 24/7 is a floral woody musk built around rose and pink pepper. Electric is fruitier and sweeter, with mango, white flowers and a vanilla-benzoin base."),
    ("Is it a good gift?", "Yes – its upbeat fruity-floral character is easy to love, and the full 100ml bottle in the signature hourglass design makes it a generous present.")],
   "", "DKNY 24/7 Electric Eau de Parfum 100ml – Women's Fruity Floral",
   "Shop DKNY 24/7 Electric 100ml Eau de Parfum for women. A vibrant fruity floral with mango, mandarin, gardenia, jasmine, vanilla and sandalwood.",
   ["Fruity", "Floral"], ["Fruity", "Floral", "Jasmine", "Vanilla"], "24/7 Electric", volume="100ml / 3.4 fl oz", **EDP)
P[-1]["note"] = ("Notes = Parfumo + Notino UK + NST (14/11/2025) + Secret Sales, all tiers agree (frankincense/papyrus only on Notino + Secret Sales – not used). "
                 "Launch 2025 = Parfumo + Secret Sales + NST. EAN 0085715962324 = 100ml on beautytheshop.com. Family: fruity floral common ground (Notino 'citrus floral', Secret Sales 'oriental floral'). "
                 "Hourglass bottle = NST range + Lyko image; colour not stated. No brand explanation of 'Electric' found – opening paragraph explains it from the scent itself. Perfumer single-source – not used. Lyko marks it discontinued." + AW)

# ---------------------------------------------------------------- 3 DKNY 24/7 EDP 100ml (women)
FS("0085715950444", DK, "DKNY 24/7 Eau de Parfum 100ml", "Women", "100", "26.99", 5,
   [("Top", "Pink Pepper, Rhubarb, Quince"), ("Heart", "Rose, Jasmine Sambac, Tuberose"),
    ("Base", "Cedarwood, Sandalwood, Musk, Ambrox")],
   "Floral · Woody · Musky", "Day to night – work, weekends and evenings; all year round",
   "A bright, textured floral – tangy rhubarb and pink pepper, a lush rose and jasmine heart and a clean woody-musk finish.",
   "DKNY 24/7 Eau de Parfum 100ml is a women's fragrance created as a tribute to New York, the city that never sleeps, and to women who are always on. "
   "It opens with a crisp, juicy spark of pink pepper, rhubarb and quince. "
   "At its heart, rose, jasmine sambac and creamy tuberose give it a full, modern floral bouquet. "
   "The dry-down is soft and skin-like, with cedarwood, sandalwood, musk and ambrox – the woody-musk base that carries it from morning meetings to late nights, just as the 24/7 name promises.",
   [("Day-to-night versatility", "fresh enough for the office, rich enough for an evening out – one scent for the whole day."),
    ("A modern floral", "tangy rhubarb and quince give the classic rose-jasmine pairing a lively, contemporary twist."),
    ("Soft, lasting finish", "a woody-musk base with the staying power of an Eau de Parfum."),
    ("Iconic hourglass bottle", "a chrome hourglass design inspired by the New York skyline – beautiful to give and to display.")],
   [("What does DKNY 24/7 smell like?", "Fresh and slightly tart at first with rhubarb, quince and pink pepper, then floral with rose, jasmine and tuberose, drying down to a soft, clean blend of woods and musk."),
    ("Is DKNY 24/7 the same as DKNY 24/7 for Her?", "Yes – retailers sometimes call it 'for Her', but this is the original DKNY 24/7 Eau de Parfum, the floral woody musk launched in 2024."),
    ("When is the best time to wear it?", "Any time. It was designed to go from day to night, so it suits work, weekends and evenings throughout the year.")],
   "", "DKNY 24/7 Eau de Parfum 100ml – Women's Floral Woody Musk Fragrance",
   "Shop DKNY 24/7 100ml Eau de Parfum for women. A modern floral woody musk with pink pepper, rhubarb, rose, jasmine, cedarwood and a soft musk.",
   ["Floral", "Woody", "Musky"], ["Floral", "Rose", "Jasmine", "Woody"], "24/7", volume="100ml / 3.4 fl oz", **EDP)
P[-1]["note"] = ("Supplier name 'DKNY 24/7 For Her'; official name is 'DKNY 24/7 Eau de Parfum' – titled without 'For Her' (store's 50ml ACTIVE listing uses 'for Her'). "
                 "Notes = DKNY press release (PR Newswire 01/10/2024) + Escentual + Notino UK + Promofarma: quince top per press release/Notino/Promofarma (Escentual heart); tuberose not on Notino; ambrox not on Promofarma. "
                 "Floral woody musk = press release + Notino + Promofarma + Boots. Chrome hourglass / NY skyline bottle = press release + Escentual. EAN 0085715950444 = 100ml on proshop.nl. Parfumo 'DKNY 24/7' entry has different notes – ignored." + AW)

# ---------------------------------------------------------------- 4 DKNY Be Delicious Fresh Blossom EDP 50ml (women)
FS("0022548173701", DK, "DKNY Be Delicious Fresh Blossom Eau de Parfum 50ml", "Women", "50", "23.99", 5,
   [("Top", "Grapefruit, Apricot, Blackcurrant"), ("Heart", "Rose, Jasmine, Lily of the Valley"),
    ("Base", "Red Apple, Blond Woods")],
   "Floral · Fruity", "Daytime, spring and summer; weekends and casual days out",
   "A soft, sunny floral fruity – juicy apricot and grapefruit, a fresh bouquet of rose and lily of the valley, and a hint of red apple.",
   "DKNY Be Delicious Fresh Blossom Eau de Parfum 50ml is a women's fragrance and the floral, romantic sister to the original Be Delicious, first introduced in 2009. "
   "It opens bright and juicy with grapefruit, apricot and blackcurrant. "
   "The heart is a fresh bouquet of rose, jasmine and lily of the valley that gives the scent its blossoming, springtime character. "
   "It settles on soft blond woods with a touch of crisp red apple – a gentle nod to the famous apple bottle – leaving a light, feminine trail.",
   [("Springtime in a bottle", "a fresh, fruity floral that feels light, optimistic and easy to love."),
    ("Effortless daytime scent", "soft enough for work and errands, pretty enough for brunch and weekends away."),
    ("Signature apple bottle", "the instantly recognisable DKNY apple shape with a metallic cap – a favourite to gift and display."),
    ("Handy 50ml size", "a perfect size to try a modern classic or keep in your bag.")],
   [("What does Be Delicious Fresh Blossom smell like?", "Like a sunny spring morning – juicy grapefruit and apricot first, then a soft, fresh bouquet of rose, jasmine and lily of the valley, finishing with gentle woods and a touch of red apple."),
    ("How is it different from the original Be Delicious?", "The original Be Delicious is a crisp green-apple scent. Fresh Blossom is softer and more floral, with apricot, rose and lily of the valley taking the lead."),
    ("When should I wear it?", "It is at its best in daytime, spring and summer, but its soft floral character makes it easy to wear all year round.")],
   "", "DKNY Be Delicious Fresh Blossom Eau de Parfum 50ml – Women's Floral",
   "Shop DKNY Be Delicious Fresh Blossom 50ml Eau de Parfum for women. A fresh floral fruity with grapefruit, apricot, rose, jasmine and lily of the valley.",
   ["Floral", "Fruity"], ["Floral", "Fruity", "Rose", "Jasmine"], "Be Delicious Fresh Blossom", volume="50ml / 1.7 fl oz", **EDP)
P[-1]["note"] = ("Notes = Escentual + Perfumes Club + Osmoz + NST (2009) + Scentadvice (top grapefruit, apricot, cassis / heart rose, jasmine, lily of the valley / base blond woods); red apple base = Notino + Escentual + Perfumes Club + Scentadvice (Notino has no grapefruit). "
                 "Skin accord (Osmoz/NST only) not used. Launch 2009 = Notino, Perfume Shop, Osmoz, NST (Parfumo 2002 wrong). Apple bottle = Osmoz + Perfumes Club + Notino. EAN 0022548173701 = 50ml on Qogita. Store already has the 100ml (ACTIVE) – different size, not a duplicate." + AW)

# ---------------------------------------------------------------- 5 Clinique Take The Day Off Cleansing Balm 125ml
item("Skincare", "0020714215552", "Clinique Take The Day Off Cleansing Balm 125ml", CL, "Women", "28.49", 5,
     "Cleansing Balm", "125", "ml", "face-cleanser", GPC["skin-care"], {"age-group": ["Adults"]},
     [CL, "Women", "Skincare", "Cleanser", "Cleansing Balm", "Makeup Remover", "Take The Day Off", "Fragrance Free", "Sensitive Skin"],
     ("Clinique Take The Day Off Cleansing Balm 125ml – Makeup Remover",
      "Shop Clinique Take The Day Off Cleansing Balm 125ml. A fragrance-free balm-to-oil makeup remover that melts away long-wear makeup, SPF and daily grime."),
     "A silky balm-to-oil cleanser that melts away long-wear makeup, sunscreen and the day's grime – then rinses clean.",
     "Clinique Take The Day Off Cleansing Balm 125ml is a makeup remover for face and eyes that transforms from a solid balm into a silky oil as you massage it in. "
     "It dissolves even long-wearing makeup, sunscreen and pollutants, then emulsifies with water and rinses off completely – no greasy film, no tight, stripped feeling. "
     "Its key ingredient, safflower seed oil, helps break down makeup and the skin's natural oils. "
     "It is 100% fragrance free and allergy tested, and it is ophthalmologist tested, so it is gentle enough for sensitive skin and sensitive eyes.",
     [keys(("Safflower seed oil", "a plant oil rich in linoleic acid that helps dissolve makeup, SPF and excess oil."),
           ("Vitamin E (tocopherol)", "part of the simple, short ingredient list.")),
      how("Scoop a small amount and massage onto dry skin with dry fingertips, including over eye makeup.",
          "Add a little warm water and keep massaging until the balm turns milky.",
          "Rinse thoroughly with warm water (or remove with a warm cloth) and pat dry.",
          "Follow with your usual cleanser for a thorough double cleanse.")],
     [("Brand", CL), ("Product Name", "Take The Day Off Cleansing Balm"), ("Product Type", "Balm-to-oil makeup remover / first cleanse"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, including sensitive"),
      ("Good to Know", "100% fragrance free; allergy, dermatologist and ophthalmologist tested; non-comedogenic"),
      ("Best For", "Removing long-wear makeup, eye makeup and SPF at the end of the day")],
     [("Melts away everything", "dissolves long-wearing makeup, eye makeup and sunscreen with a gentle massage."),
      ("Rinses completely clean", "turns milky with water and washes off without leaving a greasy film."),
      ("Gentle on eyes and sensitive skin", "fragrance free and ophthalmologist tested, and suitable for sensitive eyes."),
      ("The perfect first cleanse", "the ideal start to a double-cleansing routine, leaving skin soft rather than tight.")],
     [("Does it remove eye makeup?", "Yes. It is designed for face and eyes: the balm melts into an oil that breaks down long-wearing makeup, including around the eyes, without harsh rubbing."),
      ("Can I use it if I have sensitive skin or sensitive eyes?", "Yes. It is 100% fragrance free, allergy tested and ophthalmologist tested, and Clinique says it is suitable for sensitive skin and sensitive eyes."),
      ("Will it clog pores or leave my skin oily?", "No – it is non-comedogenic and emulsifies with water so it rinses away cleanly. Follow with your usual cleanser if you like a double cleanse.")],
     "done",
     "Clinique UK + Clinique US + Boots + M&S + Sephora UK (balm-to-oil, dissolves long-wear makeup/SPF, safflower seed oil, 100% fragrance free, allergy/dermatologist/ophthalmologist tested, non-comedogenic, all skin types incl. sensitive; how to use = Boots + Apotea + Superdrug). "
     "INCI from Apotea (safflower seed oil, tocopherol). EAN 0020714215552 = 125ml on Superdrug + Apotea. Brand does not target a gender; supplier gender Women kept. "
     "Store has TTDO Charcoal Cleansing Balm + TTDO Makeup Remover – different products.")

# ---------------------------------------------------------------- 6 COSRX Advanced Snail Hydrogel Eye Patch 60 patches
item("Skincare", "8809598452305", "COSRX Advanced Snail Hydrogel Eye Patch – 60 Patches", CX, "Unisex", "25.49", 4,
     "Eye Patches", "60", "pcs", "eye-cream", GPC["skin-care"], {"product-form": ["Gel"]},
     [CX, "Unisex", "Skincare", "Eye Care", "Eye Patches", "Advanced Snail", "Snail Mucin", "Hydrating", "Korean Skincare"],
     ("COSRX Advanced Snail Hydrogel Eye Patch – 60 Patches",
      "Shop COSRX Advanced Snail Hydrogel Eye Patch, 60 patches. Snail mucin and niacinamide hydrogel patches to hydrate, plump and brighten tired eyes."),
     "Hydrogel eye patches with snail secretion filtrate and niacinamide – a quick boost of hydration for tired-looking eyes.",
     "COSRX Advanced Snail Hydrogel Eye Patch is a jar of 60 hydrogel patches designed to visibly hydrate, plump and brighten the delicate under-eye area. "
     "Each patch is infused with snail secretion filtrate (20,400 ppm), the hero ingredient of the COSRX Advanced Snail line, plus niacinamide to help the eye area look brighter and more even. "
     "The honeycomb-textured hydrogel clings comfortably and stays in place while it works, and the jar comes with two patch sizes and a pair of tweezers so you can apply them hygienically. "
     "Twenty to thirty minutes is all it takes to help tired, dehydrated-looking eyes look refreshed.",
     [keys(("Snail secretion filtrate (20,400 ppm)", "the signature COSRX ingredient, used to hydrate and nourish the skin."),
           ("Niacinamide", "helps the eye area look brighter and more even."),
           ("Allantoin and adenosine", "soothing and skin-conditioning ingredients in the hydrogel.")),
      how("After cleansing and toning, use the included tweezers to lift a patch from the jar.",
          "Place it under the eye (or on any area that needs a boost of hydration).",
          "Leave on for 20–30 minutes, then remove and gently pat in the remaining essence.",
          "Close the jar tightly after use and store away from direct sunlight.")],
     [("Brand", CX), ("Product Name", "Advanced Snail Hydrogel Eye Patch"), ("Product Type", "Hydrogel under-eye patches"),
      ("Contents", "60 patches in two sizes, with tweezers (90g)"), ("Gender", "Unisex"),
      ("Skin Concern", "Dehydrated, dull or tired-looking eye area"),
      ("Best For", "Morning refresh, before makeup or a pamper evening")],
     [("Instant pick-me-up", "a quick, easy way to help tired, puffy-looking eyes look fresher."),
      ("K-beauty favourite", "from COSRX's best-loved Advanced Snail range."),
      ("Stays put", "the honeycomb hydrogel clings comfortably, so you can carry on with your routine."),
      ("Great value", "60 patches in one jar, with two sizes and tweezers for clean, easy use.")],
     [("How long should I leave the patches on?", "20–30 minutes. They are single-use and not designed to be worn overnight."),
      ("What do the patches do?", "They are designed to visibly hydrate, plump and brighten the under-eye area, helping tired, dehydrated-looking eyes look more refreshed."),
      ("Are there any precautions?", "For external use only. Avoid getting the essence in your eyes, and stop using them if irritation occurs. Store out of direct sunlight.")],
     "done",
     "COSRX official + Soko Glam + Ulta + well.ca + Woolworths ZA (60 patches, 90g, two sizes, tweezers; snail secretion filtrate 20,400 ppm; niacinamide in INCI; hydrate/plump/brighten; 20–30 min; cautions = well.ca). "
     "Niacinamide % single-source (Soko Glam) – not stated. No formal skin type – none claimed. EAN 8809598452305 not found online. Brand written COSRX as the store's existing COSRX listings/collection. Taxonomy Eye Creams (eye care).")

# ---------------------------------------------------------------- 7 Bobbi Brown Crushed Oil-Infused Gloss 6ml – New Romantic
item("Makeup", "0716170228938", "Bobbi Brown Crushed Oil-Infused Gloss 6ml – New Romantic", BB, "Unisex", "25.99", 2,
     "Lip Gloss", "6", "ml", "lip-gloss", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lip Gloss", "Crushed Oil-Infused Gloss", "New Romantic", "Neutral Pink", "Hydrating"],
     ("Bobbi Brown Crushed Oil-Infused Gloss 6ml – New Romantic",
      "Shop Bobbi Brown Crushed Oil-Infused Gloss 6ml in New Romantic, a midtone neutral pink. A sheer, high-shine, non-sticky gloss with nourishing oils."),
     "A soft, glassy shine in New Romantic – a midtone neutral pink that gives lips a fresh, natural flush.",
     "Bobbi Brown Crushed Oil-Infused Gloss 6ml in New Romantic is a high-shine lip gloss with the comfort of a lip oil. "
     "New Romantic is a midtone neutral pink: on bare lips it gives a sheer, natural-looking wash of pink, and it builds easily for a little more colour. "
     "The non-sticky formula glides on smoothly and is infused with a blend of botanical oils – olive, apricot kernel, kukui, avocado and jojoba – so lips feel cushioned and moisturised while they shine.",
     [keys(("Botanical oil blend", "olive, apricot kernel, kukui, avocado and jojoba oils help keep lips soft and comfortable."),
           ("Sodium hyaluronate", "a form of hyaluronic acid that helps lips feel hydrated."),
           ("Vitamin E (tocopheryl acetate)", "a conditioning extra in the cushiony formula.")),
      how("Swipe across bare lips with the doe-foot applicator for a sheer, glossy tint.",
          "Layer over lipstick for extra shine and dimension.",
          "For a dewy glow, dab a touch onto the tops of the cheekbones.")],
     [("Brand", BB), ("Product Name", "Crushed Oil-Infused Gloss"), ("Shade", "New Romantic – midtone neutral pink"),
      ("Volume", "6ml / 0.2 fl oz"), ("Gender", "Unisex"), ("Finish / Coverage", "High shine / sheer, buildable"),
      ("Best For", "Everyday natural looks and 'no-makeup' makeup; all year")],
     [("The perfect everyday pink", "a neutral, midtone shade that looks natural and fresh on most skin tones."),
      ("Gloss without the stickiness", "smooth, cushiony shine that feels comfortable to wear."),
      ("Oils that care", "a botanical oil blend helps keep lips soft and moisturised."),
      ("Wear it your way", "alone, over lipstick or as a subtle highlight on the cheekbones.")],
     [("What colour is New Romantic?", "A midtone neutral pink. It gives a sheer, glossy, natural-looking flush of pink that you can build up for more colour."),
      ("Does it feel sticky?", "No. It is designed to give a high-shine finish without stickiness, with the comfortable, cushiony feel of a lip oil."),
      ("Does it contain fragrance?", "Yes, the formula contains fragrance, so check the ingredient list on the pack if you are sensitive to fragranced products.")],
     "done",
     "Bobbi Brown UK official (Crushed Oil-Infused Gloss 6ml; New Romantic 'A midtone neutral pink'; high shine, sheer; olive, apricot kernel, kukui, avocado, jojoba oils, sodium hyaluronate, tocopheryl acetate; contains parfum) "
     "+ Lookfantastic (same shade wording, high shine, sheer buildable, non-sticky) + Walmart (New Romantic 6ml). EAN 0716170228938 = 'Crushed Oil-Infused Gloss' on Open Food Facts (shade not shown). "
     "Taxonomy Lip Gloss (no target-gender metafield). Supplier gender Unisex kept (Walmart lists as women's).")

# ---------------------------------------------------------------- 8 Bobbi Brown Day-To-Night Glow set (needs-review)
item("Makeup", "0716170219738", "Bobbi Brown Day-To-Night Glow Eye, Cheek & Lip Set – 4 Pieces", BB, "Unisex", "29.99", 5,
     "Makeup Set", "4", "pcs", "makeup-kit", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Makeup Set", "Gift Set", "Highlighter", "Glow", "Day-To-Night"],
     ("Bobbi Brown Day-To-Night Glow Eye, Cheek & Lip Set – 4 Pieces",
      "Shop the Bobbi Brown Day-To-Night Glow Eye, Cheek & Lip Set, 4 pieces. A ready-made Bobbi Brown makeup kit for a radiant glow on eyes, cheeks and lips."),
     "A four-piece Bobbi Brown kit for a glowing look on eyes, cheeks and lips – from a fresh daytime glow to an evening shimmer.",
     "Bobbi Brown Day-To-Night Glow Eye, Cheek & Lip Set is a four-piece makeup kit that brings together everything you need for a radiant, coordinated look. "
     "Built around a highlighter for the cheeks, it pairs glow-giving colour with eye and lip essentials, so you can keep things soft and natural in the daytime and build up more shine for the evening. "
     "It is an easy way to try several Bobbi Brown favourites at once, and the ready-made set makes a thoughtful gift for anyone who loves a luminous finish.",
     [("What's Inside", ul(["Four Bobbi Brown makeup pieces for eyes, cheeks and lips, including a highlighter for a lit-from-within glow."])),
      how("Sweep the highlighter onto the tops of the cheekbones, the bridge of the nose and the cupid's bow.",
          "Use the eye and lip pieces lightly for daytime, then layer them up for a more defined evening look.")],
     [("Brand", BB), ("Product Name", "Day-To-Night Glow Eye, Cheek & Lip Set"), ("Product Type", "Makeup set"),
      ("Contents", "4 pieces – eyes, cheeks and lips"), ("Gender", "Unisex"), ("Finish", "Luminous / glowing"),
      ("Best For", "Gifting and party season; day-to-evening looks")],
     [("A complete glow look", "coordinated eye, cheek and lip pieces in one box."),
      ("Day to night", "wear it sheer and fresh in the daytime, then build it up for evenings out."),
      ("Ready to give", "a gift set that is perfect for birthdays and the festive season."),
      ("Try more for less", "several Bobbi Brown pieces together, ideal for discovering the brand.")],
     [("What is the set for?", "It is designed for a glowing look across eyes, cheeks and lips, with a highlighter at its heart, so you can create a soft daytime glow and build it into an evening look."),
      ("Is it a good gift?", "Yes – a ready-made, boxed set of four Bobbi Brown pieces is an easy and thoughtful present for anyone who enjoys makeup."),
      ("Who is it suitable for?", "Anyone who likes a radiant, luminous finish. The pieces can be applied lightly for a natural look or layered for more impact.")],
     "needs-review",
     "NEEDS REVIEW: set contents confirmed by only one source – Cosmetify (aggregator, from Perfume Click): Highlighting Powder 'Sunrise Glow', Eyeshadow 'Golden Pink', Mascara 'Black', Lip Gloss 'Buff' (no sizes). "
     "Not on Bobbi Brown site, John Lewis, Lookfantastic, Boots or Sephora; EAN not found online. Supplier form 'Highlighter' supports the highlighter. "
     "Description kept general (no item names, shades or sizes) – please check the box and add the exact contents. Not the 'Illuminating Essentials' set. Taxonomy Makeup Kits & Sets (no target-gender attribute).")

# ---------------------------------------------------------------- 9 Narciso Rodriguez All Of Me Shower Gel 200ml (women)
item("Bath & Body", "3423222081416", "Narciso Rodriguez All Of Me Shower Gel 200ml", NR, "Women", "29.49", 1,
     "Shower Gel", "200", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     [NR, "Women", "Bath & Body", "Shower Gel", "All Of Me", "Floral Musk", "Vegan"],
     ("Narciso Rodriguez All Of Me Shower Gel 200ml – Women's Floral Musk",
      "Shop Narciso Rodriguez All Of Me Shower Gel 200ml for women. A vegan foaming shower gel scented with rose, geranium, creamy musk and sandalwood."),
     "A soft floral musk for the shower – rose and geranium wrapped in creamy musk and sandalwood.",
     "Narciso Rodriguez All Of Me Shower Gel 200ml is a women's shower gel scented with the all of me Eau de Parfum. "
     "It lathers into a creamy foam that cleanses the skin and leaves it delicately scented with the fragrance's luminous rose and geranium heart, wrapped in Narciso Rodriguez's signature musk with a smooth touch of sandalwood. "
     "The vegan formula makes a lovely first step in a fragrance ritual – use it before applying the Eau de Parfum to layer the scent and help it feel fuller on the skin.",
     [("Scent", kd([("Notes", "Rose, Geranium, Musk, Sandalwood"), ("Character", "Soft floral musk")])),
      how("Lather a small amount onto wet skin in the shower or bath.",
          "Rinse thoroughly.",
          "Follow with the all of me Eau de Parfum to layer the fragrance."),
      ("Good to Know", ul(["Vegan formula.", "Avoid contact with the eyes; if contact occurs, rinse thoroughly with water."]))],
     [("Brand", NR), ("Product Name", "all of me Shower Gel"), ("Product Type", "Scented shower gel"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Women"), ("Scent Family", "Floral · Musky"),
      ("Best For", "Daily showers and layering with the matching Eau de Parfum; all year")],
     [("Your fragrance in the shower", "a gentle, lasting veil of the all of me scent from the very start of the day."),
      ("Perfect for layering", "prepares the skin for the matching Eau de Parfum for a fuller, longer-feeling scent."),
      ("Creamy, luxurious lather", "turns an everyday shower into a small luxury."),
      ("A lovely gift", "an elegant way to give the all of me fragrance or add to a perfume present.")],
     [("What does the All Of Me shower gel smell like?", "Like the all of me Eau de Parfum: a soft, radiant floral of rose and geranium, wrapped in creamy musk with a smooth sandalwood touch."),
      ("Can I layer it with the perfume?", "Yes – it is designed to be used with the all of me Eau de Parfum. Shower first, then apply the fragrance to layer the scent."),
      ("Is it vegan?", "Yes, the shower gel has a vegan formula.")],
     "done",
     "Sephora UK + Escentual + Brown Thomas + allbeauty (scented with the all of me EDP; rose, geranium, musk on all four; sandalwood = Escentual + Brown Thomas; white peony/magnolia single-source – not used; vegan = Sephora + Brown Thomas; lather on wet skin and rinse = Escentual + allbeauty; avoid eyes = Escentual). "
     "Lookfantastic page shows For Her shower gel content – ignored. EAN 3423222081416 only in an Escentual image file name (weak). Women = supplier + allbeauty." )

# ---------------------------------------------------------------- 10 Ted Baker Fusion Cosmic Crush Body Wash 250ml (unisex)
item("Bath & Body", "5060412679459", "Ted Baker Fusion Cosmic Crush Uplifting Body Wash 250ml", TB, "Unisex", "18.49", 4,
     "Body Wash", "250", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     [TB, "Unisex", "Bath & Body", "Body Wash", "Fusion", "Cosmic Crush", "Fruity Floral"],
     ("Ted Baker Fusion Cosmic Crush Uplifting Body Wash 250ml – Floral",
      "Shop Ted Baker Fusion Cosmic Crush Uplifting Body Wash 250ml. A fruity floral body wash with melon, coconut, vanilla and orchid, with hibiscus extract."),
     "A sweet, sunny fruity floral – melon and coconut, a creamy vanilla-orchid heart and a warm amber and musk finish.",
     "Ted Baker Fusion Cosmic Crush Uplifting Body Wash 250ml is a fruity floral body wash from the Ted Baker Fusion collection, made to lift your mood from the moment you step into the shower. "
     "It opens with a playful mix of pink pepper, juicy melon and coconut, moves into a creamy heart of vanilla, orchid and orange flower, and leaves a soft, warm trail of amber, musk and sandalwood. "
     "The lathering formula cleanses and leaves skin feeling refreshed, with hibiscus flower extract and orange flower water in the mix.",
     [notes(("Top", "Pink Pepper, Melon, Coconut"), ("Heart", "Vanilla, Orchid, Orange Flower"), ("Base", "Amber, Musk, Sandalwood")),
      keys(("Hibiscus flower extract", "included to gently refresh and revive the skin."),
           ("Orange flower water", "adds an uplifting, energising touch.")),
      how("Massage onto damp skin in the bath or shower to create a lather.",
          "Rinse thoroughly, avoiding the eyes.",
          "Pair with the Cosmic Crush Body & Hair Mist to layer the scent.")],
     [("Brand", TB), ("Product Name", "Fusion Cosmic Crush Uplifting Body Wash"), ("Product Type", "Body wash"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Floral · Gourmand"),
      ("Best For", "Morning showers and a daily mood boost; all year")],
     [("A mood-lifting shower", "sweet melon, coconut and vanilla make every wash feel like a treat."),
      ("Cleanses and refreshes", "a generous lather that leaves skin feeling clean and refreshed."),
      ("Pairs with the mist", "matches the Ted Baker Cosmic Crush Body & Hair Mist for an easy scent wardrobe."),
      ("Fun to gift", "a bright, playful Ted Baker body wash that makes a great stocking filler.")],
     [("What does Cosmic Crush smell like?", "Sweet, fruity and creamy: juicy melon and coconut with a hint of pink pepper, a soft vanilla and orchid heart, and a warm finish of amber, musk and sandalwood."),
      ("Is it suitable for sensitive skin?", "It contains fragrance, so do not use it on irritated or broken skin, and stop using it if redness or itching develops."),
      ("Does it match the Cosmic Crush mist?", "Yes – it shares its scent with the Ted Baker Fusion Cosmic Crush Body & Hair Mist, so you can layer the two.")],
     "done",
     "Superdrug (EAN 5060412679459 confirmed, 250ml; notes pink pepper, melon, coconut / vanilla, orchid, orange flower / amber, musk, sandalwood; INCI incl. hibiscus extract + orange flower water; how to use; cautions) "
     "+ Cosmetify + Next x2 (same notes, hibiscus 'gently exfoliate and revive', orange flower water 'uplift'). 'Vegan' single-source – not used. Official name includes 'Fusion' – added to title. "
     "Supplier gender Unisex kept (Superdrug bundle sits in 'gift sets for her').")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-16-b2")
