import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def ki(*pairs): return ("Key Ingredients", ul([f"<strong>{a}:</strong> {b}" for a, b in pairs]))

STICK_HOW = ("How to Use", ul(["Twist up a little product and glide it evenly over clean, dry underarms.",
                               "Let it settle for a moment before dressing, and reapply as needed.",
                               "Do not use on irritated or broken skin."]))
SPRAY_HOW = ("How to Use", ul(["Shake well and hold the can about 15cm from clean, dry underarms; spray briefly.",
                               "Use in the morning or after a shower, and reapply during the day as needed.",
                               "Avoid the eyes and broken or irritated skin. Use in a well-ventilated area and keep away from flames and heat."]))
DEO = ("deodorant", GPC["personal-care"], {})
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})
MIST = ("body-mist", GPC["fragrance"])
def mmf(of, fr): return {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr}

# 1 Hugo Boss Boss Bottled Deodorant Stick 75ml
item("0737052354996", "Hugo Boss Boss Bottled Deodorant Stick 75ml", "Hugo Boss", "Men", "18.49", 5,
     "Deodorant Stick", "75", "ml", *DEO,
     ["Hugo Boss", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Boss Bottled", "Woody Spicy"],
     ("Hugo Boss Boss Bottled Deodorant Stick 75ml – Men's Woody Spicy",
      "Shop Hugo Boss Boss Bottled Deodorant Stick 75ml for men. The woody, spicy scent of apple, cinnamon and sandalwood in a stick. Free UK delivery over £40."),
     "The familiar warmth of Boss Bottled – crisp apple, spicy cinnamon and clove, and a smooth sandalwood finish – in a neat everyday stick.",
     "Hugo Boss Boss Bottled Deodorant Stick 75ml is a men's deodorant stick scented with Boss Bottled, the signature Hugo Boss fragrance created by Annick Ménardo in 1998. "
     "The scent starts fresh and fruity with apple, then warms through a spicy heart of cinnamon, clove and geranium, "
     "before settling on a dry, woody base of sandalwood, cedar and vetiver. "
     "It is the same polished, approachable character that has made Boss Bottled a modern classic, laid down gently with every swipe while the stick keeps you feeling fresh from morning to evening.",
     [notes(("Top", "Apple"), ("Heart", "Cinnamon, Clove, Geranium"), ("Base", "Sandalwood, Cedar, Vetiver")), STICK_HOW],
     [("Brand", "Hugo Boss"), ("Product Name", "Boss Bottled Deodorant Stick"), ("Product Type", "Deodorant stick"),
      ("Size", "75ml"), ("Gender", "Men"), ("Fragrance Family", "Woody · Fruity · Spicy"),
      ("Best For", "Daily wear at work and at weekends; all year round")],
     [("A modern classic", "the warm apple-and-spice signature of Boss Bottled, one of the best-known men's scents."),
      ("Clean, no-fuss application", "a solid stick that glides on easily – no spray cloud, no waiting."),
      ("Layer your scent", "use it with the Boss Bottled Eau de Toilette for a consistent fragrance through the day."),
      ("Travel-friendly", "a compact stick that is easy to pack for the gym or a weekend away.")],
     [("What does Boss Bottled smell like?", "Clean and confident with a warm edge: a crisp apple opening, a spicy cinnamon-and-clove middle and a smooth, woody finish."),
      ("Is it an antiperspirant?", "No. It is a scented deodorant that keeps odour at bay and leaves a layer of fragrance; it is not sold as an antiperspirant."),
      ("Does it contain alcohol?", "Yes, the ingredient list includes alcohol, so if your skin is sensitive it is best to wait a little after shaving before applying.")],
     "done",
     "EAN 0737052354996 on hugoboss.com/uk ('BOSS Bottled deodorant stick 75ml', art. 58000030) + Flaconi.de; 75ml Next UK too. Deodorant, not antiperspirant (Flaconi 'protects against perspiration' wording not used). Contains Alcohol Denat (Hugo Boss + Flaconi INCI). No 24h claim. Notes 2+ sources each: Hugo Boss deo page, Parfumo, Notino, Next; 1998 Annick Ménardo (Parfumo + Next). Men.")

# 2 Hugo Boss Boss The Scent Deodorant Spray 150ml
item("0737052992785", "Hugo Boss Boss The Scent Deodorant Spray 150ml", "Hugo Boss", "Men", "19.99", 1,
     "Deodorant Spray", "150", "ml", *DEO,
     ["Hugo Boss", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Boss The Scent", "Spicy Leather"],
     ("Hugo Boss Boss The Scent Deodorant Spray 150ml – Men's Spicy Leather",
      "Shop Hugo Boss Boss The Scent Deodorant Spray 150ml for men. Seductive ginger, exotic maninka fruit and leather in a deodorant spray. Free UK delivery."),
     "Magnetic and warm – fiery ginger, exotic maninka fruit and a smooth leather trail.",
     "Hugo Boss Boss The Scent Deodorant Spray 150ml is a men's deodorising spray in the scent of Boss The Scent, the 2015 fragrance by perfumer Bruno Jovanovic built around the idea of seduction. "
     "It opens with a hot, sparkling hit of ginger, then turns sweeter and more intriguing with maninka, a rare African fruit with a rich, almost boozy character, softened by a touch of lavender. "
     "Underneath, a supple leather accord gives the scent its sensual, after-dark warmth. "
     "As a spray it covers quickly and leaves a light veil of that signature trail, ideal before an evening out.",
     [notes(("Top", "Ginger"), ("Heart", "Maninka Fruit, Lavender"), ("Base", "Leather")), SPRAY_HOW],
     [("Brand", "Hugo Boss"), ("Product Name", "Boss The Scent Deodorant Spray"), ("Product Type", "Deodorant spray (aerosol)"),
      ("Volume", "150ml"), ("Gender", "Men"), ("Fragrance Family", "Spicy · Leather · Oriental"),
      ("Best For", "Evenings, dates and going out; autumn and winter")],
     [("Seductive signature", "the warm ginger-and-leather character that made Boss The Scent a modern favourite."),
      ("Quick all-over freshness", "a fast, light spray for underarms and chest before you head out."),
      ("Builds your fragrance", "wear it under the Boss The Scent Eau de Toilette for a longer-lasting, layered trail."),
      ("Easy gift", "a smart, affordable present for anyone who already loves the fragrance.")],
     [("What does Boss The Scent smell like?", "Warm and sensual: a spark of ginger first, then a sweet, exotic fruitiness from maninka, settling into soft leather."),
      ("What is maninka?", "Maninka is an African fruit used for its rich, sweet and slightly heady character – it is what gives The Scent its distinctive warmth."),
      ("Is it better for day or night?", "It shines in the evening and in cooler months thanks to its leather base, but a light spray works for daytime too.")],
     "done",
     "EAN 0737052992785 on hugoboss.com/uk ('BOSS The Scent deodorant spray 150ml', art. 58045771) + The Perfume Shop IE ('Boss The Scent For Him Deodorant Spray 150ML'); Lookfantastic 150ml. Deodorant aerosol, contains Alcohol Denat; not antiperspirant; no duration claim. Notes: ginger/maninka/leather – Hugo Boss, The Perfume Shop (deo + EDT), Parfumo, Notino; lavender TPS deo + Notino. 2015 Bruno Jovanovic (Parfumo). Supplier stock 1. Men.")

# 3 Hugo Boss Hugo Man Deodorant Spray 150ml
item("0737052320397", "Hugo Boss Hugo Man Deodorant Spray 150ml", "Hugo Boss", "Men", "18.49", 1,
     "Deodorant Spray", "150", "ml", *DEO,
     ["Hugo Boss", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Hugo Man", "Aromatic Green"],
     ("Hugo Boss Hugo Man Deodorant Spray 150ml – Men's Aromatic Green",
      "Shop Hugo Boss Hugo Man Deodorant Spray 150ml. The fresh, green aromatic scent of apple, mint, sage and fir in a fast-drying deodorant spray for men."),
     "Fresh, green and unmistakably Hugo – crunchy green apple and cool mint over sage and a woody fir finish.",
     "Hugo Boss Hugo Man Deodorant Spray 150ml is a men's deodorant spray in the scent of Hugo Man, the green aromatic fragrance that has been a Hugo Boss favourite since 1995. "
     "It bursts open with green apple, grapefruit and mint, sharpened by basil and lavender, "
     "then moves into an herbal heart of sage, geranium and jasmine. "
     "The finish is crisp and outdoorsy, with fir balsam, cedar and patchouli giving it a clean woody backbone. "
     "The lightweight, fast-drying spray gives effective odour protection with that easy, energetic freshness.",
     [notes(("Top", "Green Apple, Grapefruit, Mint, Basil, Lavender"), ("Heart", "Sage, Geranium, Jasmine"),
            ("Base", "Fir Balsam, Cedar, Patchouli")), SPRAY_HOW],
     [("Brand", "Hugo Boss"), ("Product Name", "Hugo Man Deodorant Spray"), ("Product Type", "Deodorant spray (aerosol)"),
      ("Volume", "150ml"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Green · Fresh"),
      ("Best For", "Everyday freshness, sport and the office; spring and summer")],
     [("Iconic freshness", "the green, energetic scent of Hugo Man, a go-to for decades."),
      ("Fast-drying formula", "a lightweight spray that dries quickly, so you can dress straight away."),
      ("Easy to wear anywhere", "a clean, green scent that suits the office, the gym and weekends alike."),
      ("Matches your fragrance", "pair it with Hugo Man Eau de Toilette for a seamless scent from shower to evening.")],
     [("What does Hugo Man smell like?", "Like a fresh, green morning: crisp apple and cool mint up front, herbal sage in the middle and a clean pine-and-woods finish."),
      ("Is it an antiperspirant?", "No. It is a deodorant spray that gives effective odour protection; it is not sold as an antiperspirant."),
      ("Is it good for the gym?", "Yes. Its fresh, green scent and quick-drying spray make it an easy choice before or after a workout.")],
     "done",
     "EAN 0737052320397 on Rossmann.de ('Hugo Man, Deodorant Spray 150 ml') + Galaxus.ch; 150ml Next UK + parfumdreams.co.uk. Supplier stockfile row lists 3 barcodes (0737052320397, 3616306679498, 8005610340784) – the first used. Aluminium-free per Galaxus only – not claimed. Lightweight fast-drying, odour protection, all-day freshness (Next). Alcohol content NOT confirmed – no claim made. Notes agreed Notino, ScentVerdict, Galaxus, parfumdreams, Rossmann; 1995 (ScentVerdict). Supplier stock 1. Men.")

# 4 Hugo Boss Hugo Man Deodorant Stick 75ml
item("0737052320441", "Hugo Boss Hugo Man Deodorant Stick 75ml", "Hugo Boss", "Men", "17.99", 5,
     "Deodorant Stick", "75", "ml", *DEO,
     ["Hugo Boss", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Hugo Man", "Alcohol-Free"],
     ("Hugo Boss Hugo Man Deodorant Stick 75ml – Men's Aromatic Green",
      "Shop Hugo Boss Hugo Man Deodorant Stick 75ml for men. An alcohol-free stick with the green scent of apple, mint, sage and fir. Free UK delivery over £40."),
     "Hugo's crisp green energy in a gentle, alcohol-free stick – apple, mint and sage over a fresh fir finish.",
     "Hugo Boss Hugo Man Deodorant Stick 75ml is a men's alcohol-free deodorant stick scented with Hugo Man, the fresh green fragrance first launched by Hugo Boss in 1995. "
     "The scent begins with a lively mix of green apple, grapefruit and mint, "
     "slips into an aromatic heart of sage and geranium, "
     "and ends on a cool, woody trail of fir, cedar and patchouli – the scent of the outdoors rather than the office. "
     "The stick formula is kind to the skin while keeping odours at bay, so you stay fresh all day.",
     [notes(("Top", "Green Apple, Grapefruit, Mint, Lavender"), ("Heart", "Sage, Geranium"),
            ("Base", "Fir, Cedar, Patchouli")), STICK_HOW],
     [("Brand", "Hugo Boss"), ("Product Name", "Hugo Man Deodorant Stick"), ("Product Type", "Deodorant stick (alcohol-free)"),
      ("Size", "75ml"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Green · Fresh"),
      ("Best For", "Daily freshness, the gym and travel; all year round")],
     [("Gentle on skin", "an alcohol-free stick that feels comfortable even on sensitive underarms."),
      ("Fresh all day", "keeps odour at bay with the easy, uplifting Hugo Man scent."),
      ("Mess-free", "no spray, no residue cloud – just swipe and go."),
      ("Great for packing", "a compact stick that is ideal for travel bags and hand luggage.")],
     [("Is the Hugo Man stick alcohol-free?", "Yes. It is an alcohol-free formula, which many men find more comfortable than a spray, especially after shaving."),
      ("Will the scent clash with my aftershave?", "It carries the fresh, green Hugo Man scent, so it pairs perfectly with Hugo Man Eau de Toilette, and its light fragrance sits well under most fresh scents."),
      ("Can I take it on a plane?", "As a solid stick it is usually easier to pack than an aerosol, but always check your airline's current rules for toiletries.")],
     "done",
     "EAN 0737052320441 on hugoboss.com ('HUGO Man deodorant stick 75ml', art. 58000223) + Rossmann.de. SIZE: Hugo Boss, Next PDF, parfumdreams say 75ml; Rossmann also shows 75 g; John Lewis has a 'Hugo Deodorant Stick 70g' (older?) – kept supplier 75ml. Alcohol-free: parfumdreams explicit + Hugo Boss/Next INCI has no alcohol. 'Stay fresh all day' (Hugo Boss). Notes agreed Notino, ScentVerdict, Rossmann, Galaxus, parfumdreams. 1995. Men.")

# 5 Jean Paul Gaultier Le Male Deodorant Stick 75g
item("8435415060400", "Jean Paul Gaultier Le Male Deodorant Stick 75g", "Jean Paul Gaultier", "Men", "28.49", 5,
     "Deodorant Stick", "75", "g", *DEO,
     ["Jean Paul Gaultier", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Le Male", "Alcohol-Free"],
     ("Jean Paul Gaultier Le Male Deodorant Stick 75g – Men's Amber Fougère",
      "Shop Jean Paul Gaultier Le Male Deodorant Stick 75g for men. An alcohol-free stick with the iconic scent of mint, lavender and vanilla. Free UK delivery."),
     "The sailor's signature – cool mint, clean lavender and a warm, sensual vanilla – in a gentle, alcohol-free stick.",
     "Jean Paul Gaultier Le Male Deodorant Stick 75g is a men's alcohol-free deodorant scented with Le Male, the 1995 amber fougère that became one of the most recognisable men's fragrances of its generation. "
     "It opens fresh and bracing with mint, cardamom and bergamot, "
     "moves into the clean, barbershop heart of lavender with a warm touch of cinnamon, "
     "and finishes on the creamy vanilla, tonka bean and sandalwood that give Le Male its addictive, skin-like warmth. "
     "The stick is gentle on the skin and effective, so you get freshness and a soft echo of the fragrance in one step.",
     [notes(("Top", "Mint, Cardamom, Bergamot"), ("Heart", "Lavender, Cinnamon"),
            ("Base", "Vanilla, Tonka Bean, Sandalwood, Cedar, Amber")), STICK_HOW],
     [("Brand", "Jean Paul Gaultier"), ("Product Name", "Le Male Deodorant Stick"), ("Product Type", "Deodorant stick (alcohol-free)"),
      ("Size", "75g"), ("Gender", "Men"), ("Fragrance Family", "Amber · Fougère · Aromatic"),
      ("Best For", "Everyday freshness; layering with Le Male, especially in autumn and winter")],
     [("An icon in your routine", "the fresh-meets-warm Le Male signature, from the man who put a sailor torso on the dressing table."),
      ("Gentle formula", "alcohol-free and comfortable on the skin, yet effective against odour."),
      ("Barbershop freshness", "clean lavender and cool mint make every morning feel like a fresh shave."),
      ("Layer for longer", "wear it under Le Male Eau de Toilette so the scent lasts and stays consistent.")],
     [("What does Le Male smell like?", "Clean and comforting at once: a cool minty freshness and classic lavender, melting into a warm, creamy vanilla that feels like freshly washed skin."),
      ("Does it stop sweating?", "No. It is a deodorant, not an antiperspirant – it neutralises odour without blocking perspiration."),
      ("Is it suitable for sensitive skin?", "It is alcohol-free and designed to be gentle on the skin. Avoid applying it to irritated, broken or freshly waxed skin.")],
     "done",
     "EAN 8435415060400 on perfumesclub.us ('Le Male deodorant stick alcohol free') + kelkoo.es GTIN (75 g). SIZE: supplier says 75ml; JPG UK site, TJ Hughes, Sephora FR all 75g – title uses 75g (check box). Alcohol-free: Sephora FR + perfumesclub; brand INCI has no alcohol. Vegan badge Sephora FR only – not claimed. Deodorant not antiperspirant (perfumesclub). Notes: JPG UK (mint, lavender, vanilla; Amber Aromatic), The Perfume Shop, Parfumo – lavender tier differs (top Parfumo / heart TPS), heart used. 1995. Men.")

# 6 Jean Paul Gaultier Scandal Body Lotion 200ml
item("8435415007542", "Jean Paul Gaultier Scandal Body Lotion 200ml", "Jean Paul Gaultier", "Women", "31.99", 3,
     "Body Lotion", "200", "ml", *LOTION,
     ["Jean Paul Gaultier", "Women", "Bath & Body", "Body Lotion", "Scandal", "Honey", "Perfumed"],
     ("Jean Paul Gaultier Scandal Body Lotion 200ml – Women's Perfumed Lotion",
      "Shop Jean Paul Gaultier Scandal Body Lotion 200ml for women. A rich perfumed lotion with honey, gardenia and patchouli for silky skin. Free UK delivery."),
     "Bold and golden – a creamy body lotion wrapped in Scandal's honey, gardenia and patchouli.",
     "Jean Paul Gaultier Scandal Body Lotion 200ml is a women's perfumed body lotion in the scent of Scandal, the daring honey chypre Jean Paul Gaultier launched in 2017. "
     "The fragrance opens with a juicy flash of blood orange, then pours into its signature heart of honey and creamy gardenia, "
     "before settling into a deep, earthy patchouli that makes it feel more seductive than sweet. "
     "The rich, creamy formula nourishes and hydrates, leaving skin silky-smooth with a soft glow and a lingering trace of the scent.",
     [notes(("Top", "Blood Orange"), ("Heart", "Honey, Gardenia"), ("Base", "Patchouli")),
      ki(("Glycerin", "helps draw moisture into the skin for lasting hydration."),
         ("Sunflower seed oil", "a light plant oil that helps soften and condition."),
         ("Vitamin E (tocopherol)", "supports the formula's nourishing, skin-comforting feel.")),
      ("How to Use", ul(["After a shower or bath, smooth generously over clean skin and massage until absorbed.",
                         "Use it before spraying Scandal Eau de Parfum to layer and lock in the scent.",
                         "For external use only; avoid the eyes."]))],
     [("Brand", "Jean Paul Gaultier"), ("Product Name", "Scandal Body Lotion"), ("Product Type", "Perfumed body lotion"),
      ("Size", "200ml"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Fragrance Family", "Chypre · Amber Woody"), ("Best For", "Evening body care and nights out; autumn and winter")],
     [("Scent that lingers", "a perfumed lotion that leaves skin softly scented with Scandal's honeyed signature."),
      ("Silky, glowing skin", "a rich, creamy texture that hydrates and leaves a smooth, luminous finish."),
      ("The layering secret", "apply before your Scandal perfume so the fragrance holds on to skin for longer."),
      ("A statement gift", "perfect for a Scandal fan – or pair it with the Eau de Parfum for a luxurious set.")],
     [("What does Scandal smell like?", "Sweet but daring: a bright citrus opening, then warm, golden honey and creamy white flowers, finishing with dark, earthy patchouli."),
      ("Is it sticky or heavy?", "It is a rich, creamy lotion, but it massages in to a silky, smooth finish rather than a greasy one."),
      ("Can I use it on its own?", "Yes. It hydrates and scents the skin by itself, and it is also designed to layer under Scandal Eau de Parfum.")],
     "done",
     "EAN 8435415007542 on perfumesclub.us ('SCANDAL perfumed body lotion' 6.7 fl oz); Galaxus 'Scandal Body Cream 200 ml' in EAN search (not fetched). Name/200ml JPG UK (£36) + Lookfantastic. Claims: JPG UK (perfumed hydration, nourishes), Lookfantastic (rich creamy, silky-smooth, glowy, layering). Ingredients from brand INCI (Lookfantastic shows an older formula with panthenol/hyaluronate – not used). How to use perfumesclub + Lookfantastic layering. Notes: Lookfantastic, Escentual, NST – blood orange/honey/gardenia/patchouli agreed; black vanilla, grapefruit 1 source – left out. 2017. Not the 2006 Parfumo 'Scandal'. Women.")

# 7 Jean Paul Gaultier Scandal Pour Homme Deodorant Spray 150ml
item("8435415052375", "Jean Paul Gaultier Scandal Pour Homme Deodorant Spray 150ml", "Jean Paul Gaultier", "Men", "28.49", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     ["Jean Paul Gaultier", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Scandal Pour Homme", "Amber Woody"],
     ("Jean Paul Gaultier Scandal Pour Homme Deodorant Spray 150ml – Men's",
      "Shop Jean Paul Gaultier Scandal Pour Homme Deodorant Spray 150ml for men. Clary sage, caramel, tonka and vetiver in a woody amber deodorant spray."),
     "Cheeky and addictive – herbal clary sage, a lick of caramel and tonka, grounded by smoky vetiver.",
     "Jean Paul Gaultier Scandal Pour Homme Deodorant Spray 150ml is a men's deodorant spray scented with Scandal Pour Homme, the 2021 amber woody fragrance that brought Gaultier's provocative Scandal attitude to men. "
     "It opens with the fresh, aromatic bite of clary sage, "
     "then turns gourmand and irresistible as caramel and tonka bean melt in, "
     "before vetiver adds a dry, earthy woodiness that keeps the sweetness in check. "
     "The spray delivers long-lasting freshness and comfort through the day, trailed by that warm, woody-amber signature.",
     [notes(("Top", "Clary Sage"), ("Heart", "Caramel, Tonka Bean"), ("Base", "Vetiver")), SPRAY_HOW],
     [("Brand", "Jean Paul Gaultier"), ("Product Name", "Scandal Pour Homme Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml"), ("Gender", "Men"), ("Fragrance Family", "Amber · Woody · Gourmand"),
      ("Best For", "Nights out and weekends; autumn and winter")],
     [("Sweet with an edge", "caramel and tonka made grown-up by sage and vetiver – the Scandal Pour Homme twist."),
      ("All-day comfort", "long-lasting freshness that keeps you feeling at ease from morning to night."),
      ("A complete scent ritual", "spray it before Scandal Pour Homme Eau de Toilette for a seamless, longer-lasting trail."),
      ("Gift with personality", "a playful, premium present for fans of the Scandal bottle and its attitude.")],
     [("What does Scandal Pour Homme smell like?", "Like warm caramel balanced with fresh herbs: aromatic clary sage, sweet caramel and tonka, and a dry, woody vetiver finish."),
      ("Is it the same as the women's Scandal?", "No. The women's Scandal is a honey and gardenia scent; Scandal Pour Homme is a separate men's fragrance built on caramel, tonka and vetiver."),
      ("Is it suitable for all skin types?", "It is described as suitable for all skin types. Avoid spraying on freshly shaved, broken or irritated skin, as the formula contains alcohol.")],
     "needs-review",
     "EAN 8435415052375 on glam4u.gr ('Scandal Pour Homme Deodorant Spray' 150ml). Name/150ml JPG UK (£34), Escentual, Lookfantastic. Deodorant, no antiperspirant claim. ALCOHOL: brand/Escentual/glam4u say 'alcohol-free protection' but every INCI incl. brand starts Alcohol Denat – alcohol-free NOT claimed; check box. Notes: JPG UK EDT, Lookfantastic, glam4u, NST, Parfumo – clary sage / caramel, tonka / vetiver agreed (mandarin 1 source). 2021 (Parfumo + NST). Amber woody (JPG). Men.")

# 8 Jean Paul Gaultier Scandal Pour Homme Deodorant Stick 75g
item("8435415052382", "Jean Paul Gaultier Scandal Pour Homme Deodorant Stick 75g", "Jean Paul Gaultier", "Men", "28.49", 5,
     "Deodorant Stick", "75", "g", *DEO,
     ["Jean Paul Gaultier", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Scandal Pour Homme", "Alcohol-Free"],
     ("Jean Paul Gaultier Scandal Pour Homme Deodorant Stick 75g – Men's",
      "Shop Jean Paul Gaultier Scandal Pour Homme Deodorant Stick 75g. An alcohol-free stick with a woody amber trail of clary sage, tonka and vetiver for men."),
     "Scandal Pour Homme's warm caramel-and-vetiver signature in a comfortable, alcohol-free stick.",
     "Jean Paul Gaultier Scandal Pour Homme Deodorant Stick 75g is a men's alcohol-free deodorant stick in the scent of Scandal Pour Homme, Gaultier's 2021 amber woody fragrance. "
     "The fragrance starts with fresh, herbal clary sage, "
     "warms into a smooth, slightly gourmand heart of caramel and tonka bean, "
     "and dries down to earthy vetiver for a masculine, woody finish. "
     "The gentle stick leaves a fresh, comfortable feeling from morning to night, with a soft trail that follows the Eau de Toilette.",
     [notes(("Top", "Clary Sage"), ("Heart", "Caramel, Tonka Bean"), ("Base", "Vetiver")), STICK_HOW],
     [("Brand", "Jean Paul Gaultier"), ("Product Name", "Scandal Pour Homme Deodorant Stick"), ("Product Type", "Deodorant stick (alcohol-free)"),
      ("Size", "75g"), ("Gender", "Men"), ("Fragrance Family", "Amber · Woody · Gourmand"),
      ("Best For", "Everyday comfort and evenings out; all year round, especially cooler months")],
     [("Comfortable from morning to night", "an alcohol-free stick that keeps you fresh without any sting."),
      ("A subtle signature", "leaves a gentle trace of the Scandal Pour Homme scent rather than a loud cloud."),
      ("Neat and precise", "a solid stick you can apply quickly, with no overspray."),
      ("Pairs with the bottle", "use with Scandal Pour Homme Eau de Toilette for a full, layered scent wardrobe.")],
     [("Stick or spray – which should I choose?", "Choose the stick if you prefer an alcohol-free, comfortable feel; the spray is quicker to apply over a larger area."),
      ("What does it smell like?", "Fresh herbs meeting warm sweetness: clary sage, then caramel and tonka, finishing on dry, woody vetiver."),
      ("Is it an antiperspirant?", "No. It is a deodorant that keeps you feeling fresh; it is not sold as an antiperspirant.")],
     "done",
     "EAN 8435415052382 on perfumesclub.us ('SCANDAL POUR HOMME deo stick') + glam4u.gr (75 g). Name/75g JPG UK (£31) + BigBuy. Alcohol-free: JPG UK ('alcohol-free deodorant stick', INCI aqua/propylene glycol…) + BigBuy + glam4u (perfumesclub INCI unreliable – ignored). No antiperspirant claim. Notes as SPH EDT (JPG UK, Lookfantastic, glam4u stick page, Parfumo). 2021. Men.")

# 9 Jimmy Choo Perfumed Body Lotion 150ml
item("3386460025546", "Jimmy Choo Perfumed Body Lotion 150ml", "Jimmy Choo", "Women", "25.49", 2,
     "Body Lotion", "150", "ml", *LOTION,
     ["Jimmy Choo", "Women", "Bath & Body", "Body Lotion", "Jimmy Choo Original", "Fruity Chypre", "Perfumed"],
     ("Jimmy Choo Perfumed Body Lotion 150ml – Women's Fruity Chypre",
      "Shop Jimmy Choo Perfumed Body Lotion 150ml for women. A moisturising lotion in the original scent of pear, orange, orchid and toffee. Free UK delivery."),
     "Glamorous and sweet – juicy pear and orange, an exotic tiger orchid and a warm toffee-patchouli glow.",
     "Jimmy Choo Perfumed Body Lotion 150ml is a women's body lotion scented with the original Jimmy Choo Eau de Parfum, the brand's debut fragrance from 2011. "
     "The scent opens bright and fruity with pear nectar and sweet Italian orange, "
     "blossoms into an exotic tiger orchid at its heart, "
     "and settles into a warm, sensual base of toffee and patchouli that gives this fruity chypre its glamorous depth. "
     "The moisturising formula softens skin while leaving a subtle, lingering trace of the fragrance.",
     [notes(("Top", "Pear Nectar, Sweet Italian Orange"), ("Heart", "Tiger Orchid"), ("Base", "Toffee, Patchouli")),
      ("How to Use", ul(["Smooth over clean, dry skin after a bath or shower, massaging until absorbed.",
                         "Apply before Jimmy Choo Eau de Parfum to layer the scent.",
                         "For external use only; avoid the eyes."]))],
     [("Brand", "Jimmy Choo"), ("Product Name", "Jimmy Choo (Original) Perfumed Body Lotion"), ("Product Type", "Perfumed body lotion"),
      ("Size", "150ml"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Fragrance Family", "Fruity · Chypre"), ("Best For", "Everyday body care and evenings out; all year round")],
     [("Signature glamour", "the sparkling-yet-sultry scent that launched Jimmy Choo fragrances."),
      ("Soft, scented skin", "a moisturising lotion that leaves a subtle, sensual fragrance on the skin."),
      ("Make your perfume last", "layer it under the Eau de Parfum for a richer, longer-lasting scent."),
      ("A chic little gift", "an elegant treat for anyone who loves the original Jimmy Choo.")],
     [("Which Jimmy Choo scent is this?", "It is the original Jimmy Choo fragrance from 2011 – the fruity chypre with pear, orange, tiger orchid and toffee."),
      ("Does it absorb quickly?", "It is a moisturising lotion that massages into the skin; customers generally find it absorbs quickly without feeling heavy."),
      ("Is the scent strong?", "It is softer than the perfume – a gentle trace of fragrance that is ideal on its own or under the Eau de Parfum.")],
     "done",
     "EAN 3386460025546 on The Perfume Shop ('Jimmy Choo Original Body Lotion 150ml', launch 2011) + Vitaltone pharmacy SKU. Name/150ml Escentual + Lookfantastic ('Perfumed Body Lotion'). Moisturising/lingering scent Escentual; quick absorbing TPS review summary. INCI Escentual only – no key-ingredient section (no featured actives). How to use generic. Notes: TPS + Interparfums (brand licensor) agree pear/orange/tiger orchid/toffee(caramel)/patchouli; 'Indonesian' origin left out. FAMILY: TPS oriental vs Interparfums, Escentual, Cosmetify fruity chypre – fruity chypre used. Women.")

# 10 Kenzo World Body Mist 100ml
item("3274872390096", "Kenzo World Body Mist 100ml", "Kenzo", "Women", "26.99", 5,
     "Body Mist", "100", "ml", *MIST, mmf(["Floral", "Fruity"], ["Floral", "Fruity", "Jasmine"]),
     ["Kenzo", "Women", "Bath & Body", "Body Mist", "Kenzo World", "Floral", "Peony"],
     ("Kenzo World Body Mist 100ml – Women's Floral Body Mist",
      "Shop Kenzo World Body Mist 100ml for women. A softer, refreshing mist of the playful floral with red fruits, peony, jasmine. Free UK delivery over £40."),
     "Playful and luminous – red fruits and peony over Egyptian jasmine and a clean, ambery Ambroxan glow.",
     "Kenzo World Body Mist 100ml is a women's body mist in the scent of Kenzo World, the 2016 floral created by Francis Kurkdjian. "
     "It opens with a burst of red fruits and fresh peony, "
     "blooms into a radiant heart of Egyptian jasmine, "
     "and settles on Ambroxan, a smooth woody-amber note that gives the flowers a modern, skin-like warmth. "
     "Here the scent comes in a softer, more refreshing form – a light mist to spritz all over after a shower and reapply through the day.",
     [notes(("Top", "Red Fruits, Peony"), ("Heart", "Egyptian Jasmine"), ("Base", "Ambroxan")),
      ("How to Use", ul(["Hold the bottle 15–20cm from the body and spritz over clean skin after a shower.",
                         "Reapply through the day whenever you want a refresh.",
                         "Avoid the eyes and broken or irritated skin."]))],
     [("Brand", "Kenzo"), ("Product Name", "Kenzo World Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity"),
      ("Best For", "Daytime, travel and the gym bag; spring and summer")],
     [("A lighter World", "the joyful Kenzo World floral in a softer, refreshing mist."),
      ("Spritz-and-go", "made to be sprayed generously and topped up whenever you like."),
      ("Fits your bag", "a 100ml bottle that is easy to carry to work or the gym."),
      ("A fun, stylish gift", "a playful present for anyone who loves Kenzo World or fresh florals.")],
     [("What does Kenzo World smell like?", "Bright and playful: juicy red fruits and fresh peony, a sunny jasmine heart and a clean, softly woody finish."),
      ("How is the mist different from the Eau de Parfum?", "The mist is lighter and more refreshing, so it is softer on the skin and ideal for reapplying during the day."),
      ("Who created Kenzo World?", "Kenzo World was created in 2016 by perfumer Francis Kurkdjian.")],
     "done",
     "EAN 3274872390096 on Superdrug ('Kenzo World Body Mist 100ml', mp-00111917) + Morele.net (body spray 100 ml). Name/100ml also Cosmetify. 'Light body mist… softer, more refreshing form', how to use (Superdrug). Alcohol not confirmed – no claim. Notes (EDP 2016, Kurkdjian): Parfumo, Parfumdreams, Morele, Harper's Bazaar SG, NST – red fruits/peony, Egyptian jasmine, Ambroxan agreed (peony top/heart varies); Cosmetify mist notes (pear, amberwood, musk) outlier – not used. Women.")

write_outputs()
