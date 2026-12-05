import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
CAV = (" Brand: no brand website, Fragrantica or Parfumo entry; sources are Morele.net (PL, EAN match), noon.com UAE (titles only – pages not readable)"
       " and EU price-comparison feeds. Name echoes a designer scent – no 'inspired by' claim or designer name used (trademark risk).")
NR = "needs-review: no scent pyramid found in 2 sources – listing kept general, no notes list. "
ORCH = " Morele lists the brand field as 'Orchid' with producer Cavalier – check box branding."

# 1 Girl Moon
FS("3534886898118", "Cavalier", "Cavalier Girl Moon Eau de Parfum 100ml", "Women", "100", "19.49", 5, [],
   "Women's Eau de Parfum", "Everyday wear and special occasions; all year round",
   "A feminine women's Eau de Parfum with a dreamy, moonlit name and an easy, wear-anywhere character.",
   "Cavalier Girl Moon Eau de Parfum 100ml is a women's fragrance that retailers present for daily use as well as special occasions. Its scent composition is not published, so we describe it simply: a feminine Eau de Parfum made to be worn from morning plans to evenings out, with the fuller concentration giving it more presence on the skin than a light body mist or Eau de Toilette.",
   [("Day-to-night wear", "sold for everyday use and for occasions, so one bottle covers both."),
    ("Eau de Parfum strength", "a richer concentration than an Eau de Toilette for longer wear."),
    ("Generous 100ml", "plenty of fragrance at a budget-friendly price."),
    ("Fun to give", "a pretty, affordable present for friends, sisters and daughters.")],
   [("What notes are in Girl Moon?", "The fragrance notes have not been published by the brand, so we don't list them. It is sold as a feminine women's Eau de Parfum for daily and special-occasion wear."),
    ("Is Girl Moon suitable for everyday wear?", "Yes. Retailers recommend it for daily use as well as special occasions – two or three sprays are usually enough."),
    ("How long does an Eau de Parfum last?", "An Eau de Parfum usually lasts longer than an Eau de Toilette. Wear time varies with skin type and weather; spraying on pulse points helps.")],
   NR + "EAN matched on Morele.net (women, EDP 100ml, generic text, no family/notes) and fasnacht24.ch (EAN in SKU, women, EDP 100ml, 'daily use and special occasions'). No scent family from any source – no olfactory metafields set." + ORCH + CAV + AW,
   "Cavalier Girl Moon Eau de Parfum 100ml – Women's Fragrance",
   "Shop Cavalier Girl Moon 100ml Eau de Parfum for women, a feminine fragrance made for everyday wear and special occasions. Free UK delivery over £40.",
   [], [], "Girl Moon", status="needs-review", **EDP)

# 2 Grees Silver Moon
FS("3534886897241", "Cavalier", "Cavalier Grees Silver Moon Eau de Parfum 100ml", "Men", "100", "19.99", 5, [],
   "Aromatic · Floral · Fruity", "Daytime, office and warm-weather days; spring and summer",
   "A bright, fruity-aromatic men's scent with a soft floral touch and a clean, airy feel.",
   "Cavalier Grees Silver Moon Eau de Parfum 100ml is a men's fragrance from the aromatic, floral and fruity families. Retailers describe it as fresh and fruity at first, with a green, aromatic lift, before a gentle floral touch softens it on the skin. It feels clean and easy rather than heavy, and the Eau de Parfum concentration gives that freshness more staying power than a typical splash.",
   [("Fresh and fruity", "a clean, uplifting style that is easy to wear in the daytime."),
    ("Office-friendly", "light enough for work, polished enough for smart plans."),
    ("Warm-weather pick", "its airy, fruity character suits spring and summer."),
    ("Value Eau de Parfum", "a full 100ml for under £20.")],
   [("What does Grees Silver Moon smell like?", "Think of a crisp, fruity freshness with green, aromatic herbs and a soft floral edge – bright and clean rather than sweet or smoky."),
    ("Can women wear Grees Silver Moon?", "It is sold here as a men's fragrance, but some retailers market it as unisex, so anyone who enjoys fresh, fruity scents can wear it."),
    ("When is the best time to wear it?", "Its light, fresh style makes it ideal for daytime, the office and warmer months.")],
   NR + "EAN matched on Morele.net (men, EDP 100ml, family Aromatic, Floral, Fruity). noon.com UAE title: unisex, 'fresh fruity green fragrance with floral aromatic touch' (page not readable). Aromatic/floral/fruity agreed; fresh/green noon only. Gender: supplier Men kept – noon says unisex. Iranian shop compares it to a Creed scent (not used)." + CAV + AW,
   "Cavalier Grees Silver Moon Eau de Parfum 100ml – Men's Fresh Fruity",
   "Shop Cavalier Grees Silver Moon 100ml Eau de Parfum for men, a fresh, fruity aromatic fragrance with a soft floral touch. Free UK delivery over £40.",
   ["Aromatic", "Floral", "Fruity"], ["Fruity", "Floral", "Fresh"], "Grees Silver Moon", status="needs-review", **EDP)

# 3 Invicto
FS("3534886896596", "Cavalier", "Cavalier Invicto Eau de Parfum 100ml", "Men", "100", "19.49", 5, [],
   "Aromatic · Spicy · Aquatic · Amber", "Sport, daytime and nights out; all year round",
   "A sporty, fresh-spicy men's scent with an aquatic splash and a warm amber finish.",
   "Cavalier Invicto Eau de Parfum 100ml is a men's fragrance built on a fresh, spicy and aromatic character. Retailers describe a cool aquatic freshness at the start, a spicy-aromatic heart and a warmer amber accord as it dries down – a contrast of fresh and warm that gives it plenty of energy. Its winning name suits the style: confident, lively and made to be noticed, with Eau de Parfum depth.",
   [("Fresh meets warm", "a cool aquatic lift balanced by warm amber in the dry-down."),
    ("Energetic character", "a confident, sporty scent for active days and nights out."),
    ("All-year wearable", "fresh enough for summer, warm enough for cooler evenings."),
    ("Easy gift", "a crowd-pleasing style for sons, partners and dads.")],
   [("What does Invicto smell like?", "It opens fresh and watery, turns spicy and aromatic, then settles into a warm amber glow – lively and masculine."),
    ("Is Invicto a fresh or a warm fragrance?", "Both: the aquatic freshness comes first, and the amber warmth shows more as it wears."),
    ("Is Cavalier Invicto the same as Invicto Legend?", "No. This is Cavalier Invicto Eau de Parfum 100ml; Invicto Legend is a separate Cavalier fragrance.")],
   NR + "EAN matched on Morele.net (men, EDP 100ml, groups Aromatic, Amber, Citrus, Woody, Spicy, Aquatic). noon.com UAE title: men, 'fresh spicy aromatic fragrance with amber aquatic accords' (page not readable). Spicy/aromatic/amber/aquatic agreed; citrus/woody Morele only. Not to be confused with Cavalier Invicto Legend (Morele 600515397)." + CAV + AW,
   "Cavalier Invicto Eau de Parfum 100ml – Men's Aromatic Spicy Aquatic",
   "Shop Cavalier Invicto 100ml Eau de Parfum for men, a fresh, spicy aromatic fragrance with aquatic accents and a warm amber base. Free UK delivery over £40.",
   ["Aromatic", "Spicy", "Aquatic"], ["Spicy", "Aquatic", "Fresh"], "Invicto", status="needs-review", **EDP)

# 4 Just Club Intense Man
FS("3534886897388", "Cavalier", "Cavalier Just Club Intense Man Eau de Parfum 100ml", "Men", "100", "19.99", 5, [],
   "Woody · Spicy", "Evenings, nights out and year-round wear",
   "A cool, woody-spicy men's Eau de Parfum with an intense, confident edge.",
   "Cavalier Just Club Intense Man Eau de Parfum 100ml is a men's fragrance its retailer describes as woody and spicy with a cool, crisp character, suitable for every season. The \"Intense\" in the name comes through in its depth: an Eau de Parfum concentration and a woody-spicy core give it a strong, masculine presence that builds from a fresh, cool start into a warmer, drier woody finish.",
   [("Intense but cool", "woody-spicy depth with a crisp, cool character."),
    ("Night-out presence", "made for clubs, dinners and evenings when you want to be noticed."),
    ("Any season", "its retailer recommends it for every time of year."),
    ("Big bottle, small price", "100ml of Eau de Parfum for under £20.")],
   [("How intense is Just Club Intense Man?", "It is an Eau de Parfum with a woody-spicy character, so it has a strong, noticeable presence – one or two sprays are enough indoors."),
    ("Is it suitable for the office?", "Lightly applied, yes, but its intensity shines most on evenings and nights out."),
    ("Can I wear it in summer?", "Yes. Its cool, crisp side keeps it wearable in warm weather – just go lighter with the sprays.")],
   "needs-review: ONLY ONE SOURCE found (Morele.net, EAN match, 'Just Club Intense' EDP 100ml, men, woody group, woody-spicy and cool, all seasons). No second source and no notes – family is single-source. Supplier name keeps 'Man' (Morele omits it)." + CAV + AW,
   "Cavalier Just Club Intense Man Eau de Parfum 100ml – Men's Woody Spicy",
   "Shop Cavalier Just Club Intense Man 100ml Eau de Parfum, a cool, woody-spicy men's fragrance with an intense finish, any season. Free UK delivery over £40.",
   ["Woody", "Spicy"], ["Woody", "Spicy"], "Just Club Intense Man", status="needs-review", **EDP)

# 5 Just Madmaselle
FS("3534886898057", "Cavalier", "Cavalier Just Madmaselle Eau de Parfum 100ml", "Women", "100", "19.49", 5, [],
   "Floral", "Daytime, work and dinners; spring and autumn",
   "An elegant floral women's Eau de Parfum with a chic, grown-up feel.",
   "Cavalier Just Madmaselle Eau de Parfum 100ml is a women's fragrance from the floral family. True to its French-inspired name, it is a polished, ladylike scent: a floral heart that feels graceful and refined rather than sugary, made for women who like a classic, put-together signature. As an Eau de Parfum it stays with you longer than a light mist.",
   [("Elegant florals", "a refined, feminine style that never feels too sweet."),
    ("Signature-scent material", "polished enough to wear every day, from desk to dinner."),
    ("Eau de Parfum depth", "a fuller concentration for longer wear."),
    ("Thoughtful gift", "a chic present for mums, sisters and friends.")],
   [("What kind of scent is Just Madmaselle?", "It is a floral women's fragrance – graceful and elegant, like a fresh bouquet worn with a smart outfit."),
    ("Is Just Madmaselle good for work?", "Yes. Its refined floral style is office-appropriate; two sprays are usually plenty."),
    ("Is it a good gift?", "Yes. Floral fragrances are a safe choice for most women, and the 100ml bottle is great value.")],
   "needs-review: ONLY ONE SOURCE found (Morele.net, EAN match, women, EDP 100ml, family Floral, no notes). No second source – family single-source." + ORCH + CAV + AW,
   "Cavalier Just Madmaselle Eau de Parfum 100ml – Women's Floral",
   "Shop Cavalier Just Madmaselle 100ml Eau de Parfum for women, an elegant floral fragrance with a chic, grown-up feel. Free UK delivery over £40.",
   ["Floral"], ["Floral"], "Just Madmaselle", status="needs-review", **EDP)

# 6 King Man
FS("3534886897395", "Cavalier", "Cavalier King Man Eau de Parfum 100ml", "Men", "100", "19.49", 5, [],
   "Aromatic · Citrus · Woody · Spicy", "Office, daytime and evenings; autumn and winter",
   "A regal men's scent of fresh citrus, aromatic herbs and warm, spicy woods.",
   "Cavalier King Man Eau de Parfum 100ml is a men's fragrance with an aromatic, citrus and woody character. It opens bright and fruity with a fresh-spicy citrus sparkle, moves into an aromatic, herbal heart, and settles into warm, spicy woods. The result has the confident, commanding feel its name suggests, while staying smooth enough for everyday wear.",
   [("Fresh to warm", "a citrus lift that turns into warm, spicy woods."),
    ("Masculine and versatile", "works for the office, weekends and dinners."),
    ("Confident character", "a commanding scent that still feels smooth and wearable."),
    ("Great value gift", "a 100ml Eau de Parfum that looks generous under the tree.")],
   [("What does King Man smell like?", "Fresh citrus and fruit at first, then aromatic herbs, finishing in warm, spicy woods – clean and masculine."),
    ("Is King Man good for everyday wear?", "Yes. Its fresh-to-woody balance suits work and daytime, and it has enough warmth for evenings."),
    ("Does King Man suit cold weather?", "Yes. Its warm, spicy-woody base makes it a good pick for autumn and winter.")],
   NR + "EAN matched on Morele.net (men, EDP 100ml, origin France; groups Aromatic, Citrus, Woody, Fruity, Spicy, Herbal). noon.com UAE (men, EDP 100ml) gives a descriptor pyramid (top citrus, fresh spicy, fruity / heart aromatic, lavender, sweet / base woody, warm spicy, earthy) – single source, so no notes list; lavender left out. Character (citrus, fruity, aromatic, woody, spicy) agreed by both." + CAV + AW,
   "Cavalier King Man Eau de Parfum 100ml – Men's Aromatic Woody",
   "Shop Cavalier King Man 100ml Eau de Parfum for men, a fresh citrus and aromatic fragrance that settles into warm, spicy woods. Free UK delivery over £40.",
   ["Aromatic", "Citrus", "Woody", "Spicy"], ["Citrus", "Woody", "Spicy"], "King Man", status="needs-review", **EDP)

# 7 La Vie Bella
FS("3534886896640", "Cavalier", "Cavalier La Vie Bella Eau de Parfum 100ml", "Women", "100", "19.49", 5, [],
   "Floral · Fruity", "Dates, weekends and celebrations; spring and autumn",
   "A joyful floral-fruity women's Eau de Parfum with a sweet, happy glow.",
   "Cavalier La Vie Bella Eau de Parfum 100ml is a women's fragrance from the floral family, described by its retailer as a floral-fruity blend. Fitting its name – 'life is beautiful' – it has an optimistic, feel-good character: a fruity freshness up front and a soft floral heart. The Eau de Parfum concentration keeps it lingering through the day.",
   [("Feel-good scent", "a cheerful floral-fruity style that lifts your mood."),
    ("Romantic wear", "lovely for dates, weekends and celebrations."),
    ("Longer-lasting", "Eau de Parfum concentration for more time on the skin."),
    ("Gift she'll enjoy", "a happy, feminine present at a friendly price.")],
   [("What does La Vie Bella smell like?", "Like a bright bowl of fruit beside a bunch of fresh flowers – sweet, cheerful and feminine, softening as it wears."),
    ("What does the name mean?", "'La Vie Bella' plays on the idea of a beautiful life, and the scent's joyful floral-fruity style matches that mood."),
    ("When should I wear La Vie Bella?", "It suits daytime outings, dates and celebrations, and works especially well in spring and autumn.")],
   "needs-review: ONLY ONE SOURCE (Morele.net, EAN match, women, EDP 100ml, origin France, family Floral, description floral-fruity; gives pyramid fresh fruit, bergamot / jasmine, iris / patchouli, vanilla – single source, so no notes list). Name close to a Lancôme trademark – no comparison made." + ORCH + CAV + AW,
   "Cavalier La Vie Bella Eau de Parfum 100ml – Women's Floral Fruity",
   "Shop Cavalier La Vie Bella 100ml Eau de Parfum for women, a joyful floral-fruity fragrance with a sweet, feel-good glow. Free UK delivery over £40.",
   ["Floral", "Fruity"], ["Floral", "Fruity"], "La Vie Bella", status="needs-review", **EDP)

# 8 Legendary
FS("3534886896633", "Cavalier", "Cavalier Legendary Eau de Parfum 100ml", "Men", "100", "19.49", 5, [],
   "Spicy", "Evenings and cooler days; autumn and winter",
   "A warm, spicy Eau de Parfum with a bold, legendary-sized presence.",
   "Cavalier Legendary Eau de Parfum 100ml is a men's fragrance with a spicy character. Its retailer places it in the spicy family, giving it warmth and confidence from the first spray, and the Eau de Parfum concentration lets that spiced warmth linger on the skin. It is a straightforward, characterful scent for men who like something with a bit of heat.",
   [("Spiced warmth", "a bold, warming character that stands out."),
    ("Evening-ready", "great for dinners, nights out and cooler weather."),
    ("Shareable style", "one retailer lists it as unisex, so it isn't strictly for men."),
    ("Affordable 100ml", "a full-size Eau de Parfum at a pocket-friendly price.")],
   [("What kind of fragrance is Legendary?", "It is a spicy fragrance – warm and lively rather than fresh or sweet."),
    ("Can women wear Legendary?", "Yes. We list it as a men's scent, as our supplier does, but one retailer sells it as unisex, so anyone who enjoys spicy scents can wear it."),
    ("Is Legendary good for winter?", "Yes. Spicy fragrances feel especially cosy in autumn and winter.")],
   "needs-review: ONLY ONE SOURCE (Morele.net, EAN match, EDP 100ml, scent group Spicy, no notes). GENDER CONFLICT: supplier Men (kept), Morele lists Unisex in spec and category. Not to be confused with Cavalier Invicto Legend." + CAV + AW,
   "Cavalier Legendary Eau de Parfum 100ml – Men's Spicy Fragrance",
   "Shop Cavalier Legendary 100ml Eau de Parfum for men, a warm, spicy fragrance with a bold character for evenings and cooler days. Free UK delivery over £40.",
   ["Spicy"], ["Spicy"], "Legendary", status="needs-review", **EDP)

# 9 Liberty
FS("3534886898101", "Cavalier", "Cavalier Liberty Eau de Parfum 100ml", "Women", "100", "19.49", 5, [],
   "Floral", "Daytime, weekends and gifting; spring and summer",
   "A soft, free-spirited floral women's scent with a light, subtle touch.",
   "Cavalier Liberty Eau de Parfum 100ml is a women's fragrance from the floral family. Its retailer describes subtle, delicate notes, so it reads as a gentle, easy floral rather than a heavy statement perfume – a scent for feeling light and free, as the name suggests. The Eau de Parfum concentration gives that softness a little more staying power.",
   [("Soft and subtle", "a delicate floral that sits close and never overwhelms."),
    ("Easy everyday scent", "light enough for daytime, work and weekends."),
    ("Spring and summer friendly", "its gentle floral style suits warmer days."),
    ("Budget-friendly 100ml", "a full bottle for under £20.")],
   [("What does Liberty smell like?", "It is a gentle floral – soft and fresh, like a light bouquet rather than a heavy perfume."),
    ("Is Liberty a strong perfume?", "No. It is described as subtle and delicate, so it is a good choice if you prefer a soft scent."),
    ("Is this connected with Liberty London?", "No. Cavalier Liberty is an independent fragrance and is not connected with Liberty London's perfumes.")],
   NR + "EAN matched on Morele.net (women, family Floral, 'subtle notes'; page says EDP in title but its type field and text say eau de toilette – supplier EDP kept). kaina24.lt (LT price feed, no EAN): women, EDP 100ml, floral. Women/floral agreed. Check concentration on the box." + ORCH + CAV + AW,
   "Cavalier Liberty Eau de Parfum 100ml – Women's Floral Fragrance",
   "Shop Cavalier Liberty 100ml Eau de Parfum for women, a soft, subtle floral fragrance that feels light and easy every day. Free UK delivery over £40.",
   ["Floral"], ["Floral"], "Liberty", status="needs-review", **EDP)

# 10 Liliq Black
FS("3534886897401", "Cavalier", "Cavalier Liliq Black Eau de Parfum 100ml", "Unisex", "100", "19.49", 5, [],
   "Citrus", "Daytime and evenings; all year round",
   "A citrus-bright unisex Eau de Parfum with a clean, modern feel.",
   "Cavalier Liliq Black Eau de Parfum 100ml is a unisex fragrance with a citrus character. Both of its retailers point to citrus as its signature, giving it a bright, clean opening that feels fresh and modern, and one describes a softer, warmer finish as it settles. It is an easy-going Eau de Parfum that anyone can wear, from daytime errands to evenings out.",
   [("Bright citrus character", "a clean, uplifting scent from the first spray."),
    ("Made for everyone", "a unisex fragrance to share or wear as your own."),
    ("Day-to-evening", "fresh enough for daytime, polished enough for later."),
    ("Great value", "a 100ml Eau de Parfum at a friendly price.")],
   [("What does Liliq Black smell like?", "It opens bright and citrusy – fresh and zesty – before softening as it wears."),
    ("Is Liliq Black for men or women?", "It is a unisex fragrance, so it suits anyone who likes a fresh citrus scent."),
    ("Is Liliq Black made by Lalique?", "No. It is a Cavalier fragrance and is not made by or connected with Lalique.")],
   NR + "EAN matched on Morele.net (unisex, EDP 100ml, scent note Citrus). noon.com UAE (women, EDP 100ml): woody-amber with fruity/powdery touch, descriptor pyramid citrus, fruity, floral / rose, aromatic, woody / musk, amber, powdery – single source, not used. Citrus agreed. GENDER CONFLICT: supplier Unisex (kept) + Morele/kaina24 unisex, noon says women." + CAV + AW,
   "Cavalier Liliq Black Eau de Parfum 100ml – Unisex Citrus Fragrance",
   "Shop Cavalier Liliq Black 100ml Eau de Parfum, a bright citrus unisex fragrance for men and women to wear from day to evening. Free UK delivery over £40.",
   ["Citrus"], ["Citrus"], "Liliq Black", status="needs-review", **EDP)

write_outputs()
