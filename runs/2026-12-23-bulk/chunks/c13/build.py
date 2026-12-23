import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c13"

# runtime additions (reported in result.json)
TAXON["reed-diffuser"] = "hg-3-40-7"   # Home & Garden > Decor > Home Fragrances > Reed Diffusers (taxonomy search)
GPC["home-fragrance"] = 592             # Google: Home & Garden > Decor > Home Fragrances

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def how(*steps): return ("How to Use", ul(list(steps)))
MA, MC, MB = "Maison Alhambra", "Mancera", "Mercedes-Benz"

# ---------------------------------------------------------------- 1 Maison Alhambra Your Touch Oud EDP 100ml
frag(bc="6290362341000", vendor=MA, title="Maison Alhambra Your Touch Oud Eau de Parfum 100ml", gender="Unisex", size="100", price="26.49", qty=1,
     pyr=[("Top", "Lavender"), ("Heart", "Vanilla"), ("Base", "Oud")],
     family="Woody · Oriental", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A warm, smooth oud for everyone – aromatic lavender softened by creamy vanilla over a deep oud base.",
     opening="Maison Alhambra Your Touch Oud Eau de Parfum 100ml is a unisex woody-oriental fragrance that keeps its structure simple and its character rich. "
             "It opens with a clean, aromatic lift of lavender, which quickly mellows as vanilla rises in the heart and gives the scent a soft, almost gourmand warmth. "
             "The dry down is where the name delivers: a dark, resinous oud settles beneath the vanilla, adding depth and a slightly smoky woodiness that lingers close to the skin. "
             "As an eau de parfum it has good presence and staying power for its concentration.",
     love=[("Oud made approachable", "the vanilla rounds off the oud's edges, so it feels cosy rather than challenging."),
           ("Shared between partners", "a balanced unisex scent that sits as well on her as it does on him."),
           ("Cold-weather comfort", "warm and enveloping on chilly evenings, with a softly sweet trail."),
           ("Big bottle, gentle price", "a generous 100ml for anyone who wants to wear oud every day.")],
     faqs=[("Is Your Touch Oud very smoky or animalic?", "No. The oud is softened by vanilla and opened by lavender, so it reads as warm and smooth rather than harsh or barnyard-like."),
           ("How is it different from Your Touch Amber?", "Your Touch Oud centres on lavender, vanilla and a woody oud base, while Your Touch Amber is a separate fragrance in the same Maison Alhambra line built around amber."),
           ("Where should I apply it for the best wear?", "Spray onto warm pulse points such as the wrists, neck and inner elbows, and avoid rubbing the wrists together so the notes unfold naturally.")],
     note="Notes lavender / vanilla / oud = Notino UK + TJ Hughes (TJH adds agarwood, same as oud); IntenseOud lists a different pyramid (honey, amber, resin / vanilla, agarwood / tobacco, patchouli, woods) – majority used. "
          "Woody family = Notino + IntenseOud; oriental woody = TJ Hughes. Cold weather/evening = Notino + TJ Hughes. 100ml EDP = Notino, TJH, IntenseOud, Emirates Oud. Your Touch Amber exists in store (draft 15707340308820) – different scent, not a duplicate. "
          "EAN 6290362341000 not found online (Maison Alhambra 6290362 prefix fits). Unisex = supplier + Notino + TJH.",
     seo_t="Maison Alhambra Your Touch Oud Eau de Parfum 100ml – Unisex Woody",
     seo_d="Shop Maison Alhambra Your Touch Oud 100ml Eau de Parfum, unisex. A warm woody oriental scent of lavender, vanilla and oud. Free UK delivery over £40.",
     of=["Woody", "Oriental"], fr=["Woody", "Vanilla", "Lavender"], pname="Your Touch Oud")

# ---------------------------------------------------------------- 2 Mancera Black Intensitive Aoud EDP 120ml
frag(bc="3760265190362", vendor=MC, title="Mancera Black Intensitive Aoud Eau de Parfum 120ml", gender="Unisex", size="120", price="70.99", qty=1,
     volume="120ml / 4 fl oz",
     pyr=[("Top", "Peach, Clove"), ("Heart", "Rose, Jasmine, Violet, Saffron"), ("Base", "Oud, Gurjun Balsam, Cedar, Sandalwood")],
     family="Oriental · Spicy · Woody", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A dark, opulent oud – juicy peach and clove leading into rose and saffron over resinous agarwood and sandalwood.",
     opening="Mancera Black Intensitive Aoud Eau de Parfum 120ml is a unisex oriental-woody fragrance from the Parisian house of Mancera, built around a commanding oud accord. "
             "It opens on a striking contrast of soft, ripe peach and warm, spicy clove. "
             "The heart turns floral and rich, with rose, jasmine and violet threaded with golden saffron. "
             "Underneath, the 'Black Aoud' comes through clearly: smoky oud joined by balsamic gurjun, dry cedar and creamy sandalwood, giving a deep, lingering, intense trail. "
             "As an eau de parfum it is made to make a statement and to last well on skin and clothes.",
     love=[("Oud with a floral heart", "rose and saffron give the dark woods a luxurious, almost Turkish-delight sweetness."),
           ("Statement sillage", "a bold, room-filling character for nights when you want to be remembered."),
           ("Truly shareable", "rich enough for men, floral enough for women – a genuine unisex oud."),
           ("Generous 120ml", "Mancera's large signature bottle, a strong gift for an oud lover.")],
     faqs=[("Is Black Intensitive Aoud suitable for daytime?", "It is a rich, intense oud, so it shines most in the evening and in cooler weather. For daytime, one or two sprays is plenty."),
           ("Is this the same as Mancera Black Gold or Gold Intensitive Aoud?", "No. Black Intensitive Aoud is its own fragrance, pairing oud with peach, clove, rose and saffron; Black Gold and Gold Intensitive Aoud are separate Mancera scents."),
           ("Why is it spelt 'Aoud'?", "Aoud is Mancera's French-style spelling of oud (agarwood), the dark, resinous wood at the base of this fragrance.")],
     note="EAN 3760265190362 = Superdrug (Mancera Paris Black Intensitive Aoud EDP 120ml, oriental-woody, oud accord, unisex). Supplier name 'Black Intensive Aoud' corrected to the official 'Black Intensitive Aoud' (Superdrug, Notino, Rackhams, Allbeauty). "
          "Notes = Notino UK + Rackhams agree (peach, clove / rose, jasmine, violet, saffron / oud, gurjun balsam, cedar, sandalwood); Notino 'pimiento' vs Rackhams 'pepper' and Notino 'sugar' left out (disagree). "
          "Family oriental/spicy = Notino, oriental-woody = Superdrug, woody = Rackhams. Evening/cooler weather = Superdrug + Rackhams. Unisex = supplier + Superdrug + Notino.",
     seo_t="Mancera Black Intensitive Aoud Eau de Parfum 120ml – Unisex Oud",
     seo_d="Shop Mancera Black Intensitive Aoud 120ml Eau de Parfum, unisex. An intense oriental oud with peach, rose, saffron and cedar. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Woody"], fr=["Rose", "Spicy", "Woody"], pname="Black Intensitive Aoud")

# ---------------------------------------------------------------- 3 Mancera Cosmic Pepper EDP 120ml
frag(bc="3760265194452", vendor=MC, title="Mancera Cosmic Pepper Eau de Parfum 120ml", gender="Unisex", size="120", price="76.49", qty=1,
     volume="120ml / 4 fl oz",
     pyr=[("Top", "Pink Pepper, Black Pepper, Lemon, Tangerine, Sage"), ("Heart", "Black Pepper, Rose, Oud"),
          ("Base", "Tonka Bean, Amber, Oakmoss, White Musk, Labdanum")],
     family="Spicy · Woody · Citrus", best_for="Day-to-night wear, the office and evenings out – all year round",
     hook="A fizzing, peppery burst – pink and black pepper with zesty lemon and tangerine, warmed by amber, tonka and musk.",
     opening="Mancera Cosmic Pepper Eau de Parfum 120ml is a unisex spicy fragrance with real energy and a fresh, universal appeal. "
             "It opens with a sparkling double hit of pink and black pepper, lifted by bright lemon and tangerine and an aromatic edge of sage. "
             "In the heart, black pepper continues alongside rose and a subtle touch of oud, so the spice gains depth without losing its freshness. "
             "It dries down to a sensual, woody base of tonka bean, amber, oakmoss, white musk and labdanum. "
             "The 'Pepper' is the thread from first spray to final trail, and as an eau de parfum it wears with confident presence.",
     love=[("Pepper, front and centre", "a vivid, crackling spice that feels modern and full of life."),
           ("Fresh yet sensual", "citrus brightness on top, warm amber and musk underneath – it moves easily from day to night."),
           ("Sporty confidence", "a magnetic, energetic scent for people who like their fragrance to be noticed."),
           ("Large 120ml bottle", "plenty to wear daily, and an impressive niche gift.")],
     faqs=[("Is Cosmic Pepper more fresh or more warm?", "Both, in turn. It opens fresh and zesty with pepper and citrus, then settles into a warm, woody base of amber, tonka and musk."),
           ("Does it contain oud?", "Only a touch. Oud sits in the heart beside rose and black pepper, adding depth, but this is a spicy-citrus scent rather than an oud fragrance."),
           ("Can women wear Cosmic Pepper?", "Yes. It is sold as unisex; the pepper-and-citrus opening and the rose heart suit anyone who enjoys a bold, spicy scent.")],
     note="Notes = Notino UK + Niche Beauty agree exactly (pink & black pepper, lemon, tangerine, sage / black pepper, rose, oud / tonka, amber, oakmoss, white musk, labdanum). Parfumo shows an unrelated pyramid (blueberry, almond, pastry…) – treated as erroneous, ignored. "
          "'Damask' rose not used (origin). sporty/confident + woody sensual base = Niche Beauty; oriental woody = Notino. Family citrus/musk = Notino. 120ml EDP = Notino + Niche Beauty + Myer. "
          "EAN 3760265194452 not found online (Mancera 3760265 prefix fits). Unisex = supplier + Notino (Niche Beauty calls it 'distinctly masculine' in text).",
     seo_t="Mancera Cosmic Pepper Eau de Parfum 120ml – Unisex Spicy Citrus",
     seo_d="Shop Mancera Cosmic Pepper 120ml Eau de Parfum, unisex. A vibrant spicy fragrance with pink pepper, lemon, rose and amber. Free UK delivery over £40.",
     of=["Spicy", "Woody", "Citrus"], fr=["Spicy", "Citrus", "Woody"], pname="Cosmic Pepper")

# ---------------------------------------------------------------- 4 Mancera Gold Incense EDP 120ml
frag(bc="3760265192113", vendor=MC, title="Mancera Gold Incense Eau de Parfum 120ml", gender="Unisex", size="120", price="72.49", qty=3,
     volume="120ml / 4 fl oz",
     pyr=[("Top", "Incense, Pink Pepper, Mandarin, Coffee"), ("Heart", "Violet, Rose, Jasmine, Patchouli Leaf"),
          ("Base", "Benzoin, Vanilla, White Musk")],
     family="Amber · Floral · Spicy", best_for="Evenings, celebrations and cooler months – autumn and winter",
     hook="A glowing, mystical incense scent – smoky resin and a hint of coffee over violet and rose, finished with vanilla and benzoin.",
     opening="Mancera Gold Incense Eau de Parfum 120ml is a unisex amber-floral fragrance that blends Eastern and Western perfumery with French refinement. "
             "It opens with a soft plume of incense, brightened by pink pepper and mandarin and deepened by a touch of coffee. "
             "The heart is powdery and floral, with violet, rose and jasmine resting on earthy patchouli leaves. "
             "The base turns warm and resinous with benzoin, vanilla and white musk, so the incense of the name glows rather than smoulders. "
             "As an eau de parfum, it gives a rich, lasting wear.",
     love=[("Incense with warmth", "smoky resin balanced by vanilla and benzoin for a golden, comforting finish."),
           ("An unexpected coffee twist", "a subtle roasted note in the opening adds intrigue."),
           ("Floral elegance", "violet, rose and jasmine keep it refined and wearable for both men and women."),
           ("A luxurious gift", "Mancera's 120ml bottle makes a striking present for lovers of resinous scents.")],
     faqs=[("Is Gold Incense very smoky?", "It is gently smoky rather than churchy: the incense is softened by florals, vanilla and benzoin for a warm, resinous glow."),
           ("When is the best time to wear Gold Incense?", "Its warm amber-floral character is perfect for evenings, festive occasions and the colder months, though a light application works for daytime too."),
           ("Does Gold Incense smell sweet?", "Lightly. Vanilla and benzoin give a soft sweetness in the dry down, while incense, pepper and patchouli keep it from becoming sugary.")],
     note="Notes = Lyko + Bloomingdales SA + Europacosmetica agree (incense, pink pepper, mandarin, coffee / violet, rose, jasmine, patchouli leaves / benzoin, vanilla, white musk); Nahdi lists a shorter pyramid with cedarwood – not used. Origins (Oman, Sumatra) left out. "
          "Amber floral = Lyko + Europacosmetica; resinous/spicy = Europacosmetica + Nahdi. East-West inspiration = Lyko + Bloomingdales. 120ml EDP = Lyko, Europacosmetica, Nahdi. "
          "EAN 3760265192113 not found online (Mancera prefix fits). Unisex = supplier + Europacosmetica + Nahdi (Lyko files under men).",
     seo_t="Mancera Gold Incense Eau de Parfum 120ml – Unisex Amber Floral",
     seo_d="Shop Mancera Gold Incense 120ml Eau de Parfum, unisex. A warm amber floral scent of incense, violet, rose and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Spicy"], fr=["Floral", "Vanilla", "Spicy"], pname="Gold Incense")

# ---------------------------------------------------------------- 5-8 Mercedes-Benz reed diffusers 200ml
DIFF_HOW = how("Remove the stopper and place the reeds in the glass bottle.",
               "Use more reeds for a stronger scent and fewer for a lighter one.",
               "Turn the reeds from time to time to refresh the fragrance, keeping drips off furniture.",
               "Keep out of reach of children and pets; if you have an allergy to fragrance ingredients, check the label before use.")
DIFF_CAT = "Bath & Body"   # candle precedent (12/13 b4): home fragrance listed under Bath & Body

def diff(bc, scent, title, tags_extra, seo_t, seo_d, hook, opening, blocks, family, love, faqs, status, note, fr):
    item(DIFF_CAT, bc, title, MB, "Unisex", "28.49", 5, "Reed Diffuser", "200", "ml", "reed-diffuser", GPC["home-fragrance"],
         {"fragrance": fr} if fr else {},
         [MB, "Unisex", "Bath & Body", "Home Fragrance", "Reed Diffuser"] + tags_extra, (seo_t, seo_d), hook, opening,
         blocks + [DIFF_HOW],
         [("Brand", MB), ("Product Name", f"{scent} Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
          ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Scent Family", family)] +
         ([("Reeds", "10 fragrance sticks")] if status == "done" else []) +
         [("Best For", "Living rooms, hallways and bedrooms – all year round")],
         love, faqs, status, note, ptype=DIFF_CAT)

diff("3595471029249", "Amber Cinnamon", "Mercedes-Benz Amber Cinnamon Diffuser 200ml", ["Amber", "Cinnamon", "Spicy"],
     "Mercedes-Benz Amber Cinnamon Diffuser 200ml – Reed Diffuser",
     "Shop Mercedes-Benz Amber Cinnamon Diffuser 200ml, a warm, spicy reed diffuser that brings amber and cinnamon into your home. Free UK delivery over £40.",
     "A cosy, spiced home fragrance – warm amber and cinnamon to make any room feel inviting.",
     "Mercedes-Benz Amber Cinnamon Diffuser 200ml is a reed diffuser from the Mercedes-Benz home fragrance collection, bringing the house's sense of design into your living space. "
     "As the name promises, its character is built on the warmth of amber and the gentle spice of cinnamon, creating a comforting atmosphere that suits darker evenings and festive gatherings. "
     "The reeds draw the fragrance up from the glass bottle and release it steadily into the room, and you can adjust the intensity simply by changing the number of reeds.",
     [], "Amber · Spicy",
     [("Instant warmth", "amber and cinnamon give a room a welcoming, cosy feel."),
      ("Flame-free fragrance", "scents the room continuously with no candle to watch."),
      ("Mercedes-Benz design", "a refined glass bottle that sits elegantly on a shelf or side table."),
      ("A gift for car lovers", "a stylish present for anyone who admires the Mercedes-Benz name.")],
     [("How do I make the scent stronger?", "Add more reeds to the bottle. Fewer reeds give a softer, more subtle fragrance."),
      ("Which room suits Amber Cinnamon best?", "Its warm, spiced character is lovely in a living room or hallway, especially in autumn, winter and over the festive season."),
      ("Is it a spray or a reed diffuser?", "It is a reed diffuser: the fragrance is released passively through reeds placed in the glass bottle, with no spraying or heat needed.")],
     "needs-review",
     "NEEDS REVIEW: only one source found (parfums.mercedes-benz.com Amber Cinnamon diffuser, 200ml; notes cinnamon, rum, amber, with vanilla and smoked oak accents; reeds control strength; allergen warning) – no second retailer or EAN match, so the description is kept general (amber + cinnamon from the name only). "
     "Supplier form 'Atomiser' corrected to reed diffuser (brand page). Listed as Bath & Body / Reed Diffusers taxonomy like earlier candles; supplier category Fragrance. EAN 3595471029249 not found online. Unisex = supplier.",
     ["Spicy"])

diff("3595471024473", "Leather Woods", "Mercedes-Benz Leather Woods Diffuser 200ml", ["Leather Woods", "Woody", "Tobacco"],
     "Mercedes-Benz Leather Woods Diffuser 200ml – Woody Reed Diffuser",
     "Shop Mercedes-Benz Leather Woods Diffuser 200ml, a spicy, woody reed diffuser with tobacco, cedar wood, sandalwood and amber. Free UK delivery over £40.",
     "A rich, woody atmosphere for the home – tobacco and cedar wood warmed by sandalwood and amber.",
     "Mercedes-Benz Leather Woods Diffuser 200ml is a reed diffuser from the Mercedes-Benz home fragrance collection, created to give a room the refined, enveloping feel of a luxury interior. "
     "Its spicy, woody scent combines the dry warmth of tobacco with cedar wood, then softens into creamy sandalwood and glowing amber. "
     "The leather of the name comes through as an impression rather than a single note: the smoky tobacco and polished woods recall a well-crafted leather-and-wood cabin. "
     "It comes with 10 fragrance sticks, so you can control how strongly the scent fills the room.",
     [("Fragrance Notes", kd([("Key notes", "Tobacco, Cedar Wood, Sandalwood, Amber")]))], "Woody · Spicy · Amber",
     [("Luxury-interior mood", "a warm, sophisticated scent that makes a study or lounge feel tailored."),
      ("Adjustable strength", "10 reeds included, so you can go subtle or more pronounced."),
      ("Ideal for darker months", "smoky tobacco and woods are especially comforting in autumn and winter."),
      ("A gift for drivers and design fans", "a stylish home accessory carrying the Mercedes-Benz name.")],
     [("Does Leather Woods smell like real leather?", "It gives a leathery impression through smoky tobacco and polished woods rather than a literal leather note, alongside cedar wood, sandalwood and amber."),
      ("How many reeds come with it?", "It comes with 10 fragrance sticks. Use all of them for a stronger scent, or fewer in smaller rooms."),
      ("Is it suitable for an office or study?", "Yes. Its refined woody character is a natural fit for a study, home office or lounge.")],
     "done",
     "Notes tobacco, cedar wood, sandalwood, amber + spicy woody character + 200ml + 10 sticks = Mercedes-Benz Accessories IE (art. B66959755) + Trivellato Mercedes store (Raumduft Leather Woods Reed Diffuser 200ml). Official name 'Leather Woods' (both + brand candle page) – supplier 'Leather Wood' corrected. "
     "'Leather' explained as impression (no leather note listed by either source). Supplier form 'Atomiser' corrected to reed diffuser. Listed as Bath & Body / Reed Diffusers taxonomy like earlier candles; supplier category Fragrance. EAN 3595471024473 not found online. Unisex = supplier.",
     ["Woody"])

diff("3595471024619", "Fig Tree", "Mercedes-Benz Fig Tree Diffuser 200ml", ["Fig Tree", "Fruity", "Fresh"],
     "Mercedes-Benz Fig Tree Diffuser 200ml – Fresh Fruity Reed Diffuser",
     "Shop Mercedes-Benz Fig Tree Diffuser 200ml, a fresh, fruity reed diffuser with bergamot, mandarin, ripe fig, orange blossom and musk. Free UK delivery.",
     "A sunny Mediterranean escape – zesty bergamot and mandarin with ripe fig, orange blossom and soft musk.",
     "Mercedes-Benz Fig Tree Diffuser 200ml is a reed diffuser from the Mercedes-Benz home fragrance collection that brings the feeling of a summer garden indoors. "
     "It opens fresh and bright with bergamot, mandarin and lemon, then reveals the sweet, green warmth of ripe fig, lifted by orange blossom. "
     "A soft musk keeps the scent clean and gentle as it settles in the room, so the fig of the name feels natural and sun-warmed rather than sugary. "
     "It comes with 10 fragrance sticks to adjust the strength to the size of your space.",
     [("Fragrance Notes", kd([("Top", "Bergamot, Mandarin, Lemon"), ("Heart & Base", "Fig, Orange Blossom, Musk")]))], "Fruity · Fresh · Floral",
     [("Summer all year", "a bright, fruity scent that lifts a kitchen, hallway or living room."),
      ("Fresh, never heavy", "citrus and musk keep the fig light and airy."),
      ("Set and forget", "10 reeds release the fragrance continuously, with no flame or plug."),
      ("Elegant gift", "a stylish home present from a name associated with design and quality.")],
     [("What does Fig Tree smell like?", "Fresh citrus – bergamot, mandarin and lemon – followed by ripe fig and orange blossom, all rounded off with clean musk."),
      ("Which rooms suit Fig Tree?", "Its light, fruity character works well in kitchens, hallways, bathrooms and living rooms, especially in spring and summer."),
      ("How do I keep the scent fresh?", "Turn the reeds every few days to refresh the fragrance, and add or remove reeds to make it stronger or lighter.")],
     "done",
     "Notes bergamot, mandarin, lemon, fig, orange blossom, musk + fresh/floral/fruity = parfums.mercedes-benz.com (Fig Tree diffuser) + Mercedes-Benz Accessories IE (art. B66959757); Trivellato gives the same tiers (top citrus; heart/base fig, orange blossom, 'moss' – read as musk). "
     "200ml + 10 sticks = Accessories IE + Trivellato. 'Italian' bergamot origin left out. Supplier form 'Atomiser' corrected to reed diffuser. Listed as Bath & Body / Reed Diffusers taxonomy like earlier candles; supplier category Fragrance. EAN 3595471024619 not found online. Unisex = supplier.",
     ["Fruity", "Citrus"])

diff("3595471029263", "Matcha Tea", "Mercedes-Benz Matcha Tea Diffuser 200ml", ["Matcha Tea", "Green Tea", "Fresh"],
     "Mercedes-Benz Matcha Tea Diffuser 200ml – Green Tea Reed Diffuser",
     "Shop Mercedes-Benz Matcha Tea Diffuser 200ml, a calming green tea reed diffuser that brings the serene scent of matcha into your home. Free UK delivery.",
     "A calm, green tea ritual for the home – the soft, serene freshness of matcha.",
     "Mercedes-Benz Matcha Tea Diffuser 200ml is a reed diffuser from the Mercedes-Benz home fragrance collection, designed to bring a sense of calm into your space. "
     "As its name suggests, the scent centres on matcha tea, giving a fresh, green and soothing character that suits a bedroom, bathroom or quiet corner for reading. "
     "The reeds draw the fragrance up from the bottle and release it gently into the room, and the intensity can be adjusted by the number of reeds you use.",
     [], "Green · Fresh",
     [("A calming atmosphere", "a fresh, green tea scent that helps a room feel peaceful."),
      ("Subtle and continuous", "reeds diffuse the fragrance steadily with no flame or electricity."),
      ("Easy to place", "sits neatly on a shelf, windowsill or bedside table."),
      ("Thoughtful gift", "a stylish home accessory for anyone who loves tea or Mercedes-Benz design.")],
     [("What does Matcha Tea smell like?", "It is built around green matcha tea – a fresh, soothing and slightly earthy scent rather than a sweet one."),
      ("Where is the best place to put it?", "Somewhere with gentle air movement, such as a hallway, bedroom or bathroom shelf, away from direct sunlight and heat."),
      ("Can I adjust how strong it is?", "Yes. Use more reeds for a stronger scent or fewer for a softer one, and turn them now and then to refresh it.")],
     "needs-review",
     "NEEDS REVIEW: only one source found (parfums.mercedes-benz.com Matcha Tea diffuser, 200ml; blend of mate, matcha and cedar leaves with cardamom, lavender, vetiver, cedar; made in France, phthalate-free vegetable alcohol base, thin reeds, narrow-necked glass bottle; allergen warning) – no second retailer or EAN match, so the description is kept general (matcha from the name only). "
     "Supplier form 'Atomiser' corrected to reed diffuser. Listed as Bath & Body / Reed Diffusers taxonomy like earlier candles; supplier category Fragrance. EAN 3595471029263 not found online. Unisex = supplier.",
     ["Fresh"])

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
