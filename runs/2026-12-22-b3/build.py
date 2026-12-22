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

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
BU, BV, CK, CH, CL, EL, AV = "Burberry", "Bvlgari", "Calvin Klein", "Carolina Herrera", "Clinique", "Elemis", "Aveda"

# ---------------------------------------------------------------- 1 Burberry Touch for Men EDT 50ml
frag(bc="3614227748729", vendor=BU, title="Burberry Touch for Men Eau de Toilette 50ml", gender="Men", size="50", price="28.49", qty=5,
     pyr=[("Top", "Artemisia, Violet Leaf, Mandarin Leaf"), ("Heart", "Cedarwood, White Pepper, Nutmeg"), ("Base", "Tonka Bean, Vetiver, White Musk")],
     family="Woody · Floral · Musky", best_for="Everyday wear, the office and relaxed evenings, all year round",
     hook="A soft, understated woody scent where green violet leaf and white pepper settle into a warm skin of tonka and musk.",
     opening="Burberry Touch for Men Eau de Toilette 50ml is a woody floral musk fragrance for men, launched in 2000. "
             "It opens green and slightly bitter, with artemisia, violet leaf and mandarin leaf giving a fresh, leafy lift. "
             "The heart turns quietly spicy as white pepper and nutmeg warm a core of dry cedarwood. "
             "It dries down close to the skin, with creamy tonka bean, earthy vetiver and clean white musk leaving a gentle, comforting trail. "
             "As the name suggests, it is a fragrance made to be noticed up close rather than across a room.",
     love=[("Effortlessly wearable", "soft and refined, it suits almost any setting without ever feeling loud."),
           ("A modern classic", "a long-standing favourite in the Burberry line-up since 2000."),
           ("Warm, skin-like drydown", "tonka and white musk leave a comforting, intimate finish."),
           ("A handy 50ml size", "easy to keep on the desk, in the gym bag or to give as a gift.")],
     faqs=[("What does Burberry Touch for Men smell like?", "Fresh and green at first, with violet leaf and mandarin leaf, then gently peppery and woody, finishing soft and warm with tonka bean and musk – clean and close to the skin rather than sweet or loud."),
           ("Is it suitable for the office?", "Yes. It is subtle and polished, so it works well for daily wear at work and for smart-casual occasions."),
           ("Is this the same as Burberry Touch for women?", "No. Touch for Men is a separate eau de toilette with a woody, peppery character; the women's Touch is a different, floral eau de parfum.")],
     note="EAN 3614227748729 = WatchMaxx (Touch For Men EDT 1.7oz) + Shure Cosmetics UK (Touch Mens 50ml EDT) (+ Notino UK image path). Supplier name 'Burberry Touch EDT 50ml' – titled 'Touch for Men' as the EAN and existing 100ml listing. "
          "Notes = The Perfume Shop + Notino + Shure + allbeauty + Scentgrail (Osmoz heart only cedar + nutmeg; WatchMaxx oakmoss / ScentAdvice davana single-source – not used). "
          "Woody floral musk = Osmoz + Scentgrail + WatchMaxx; 2000 = TPS + Notino + Osmoz + Scentgrail. Perfumer (review sites only) left out. Men = supplier + all sources.",
     seo_t="Burberry Touch for Men Eau de Toilette 50ml – Men's Woody Fragrance",
     seo_d="Shop Burberry Touch for Men 50ml Eau de Toilette: a soft woody musk with violet leaf, white pepper, tonka and vetiver. Free UK delivery over £40.",
     of=["Woody", "Floral", "Musky"], fr=["Woody", "Floral", "Spicy"], pname="Touch for Men", **EDT)

# ---------------------------------------------------------------- 2 Bvlgari Man Glacial Essence EDP 100ml
frag(bc="0783320411946", vendor=BV, title="Bvlgari Man Glacial Essence Eau de Parfum 100ml", gender="Men", size="100", price="74.99", qty=5,
     pyr=[("Top", "Juniper Berry, Ginger, Geranium"), ("Heart", "Sandalwood, Orris, Artemisia"), ("Base", "Cedarwood, Clearwood Accord, Musk")],
     family="Woody · Fougère · Aromatic", best_for="Daytime and smart occasions, crisp winter days and spring",
     hook="A crisp, icy woody fragrance where juniper and ginger give way to smooth sandalwood, orris and clean cedar.",
     opening="Bvlgari Man Glacial Essence Eau de Parfum 100ml is a woody fougère fragrance for men, created by perfumer Alberto Morillas and launched in 2020. "
             "True to its name, it opens with a cold, invigorating rush of juniper berry and ginger, sharpened by green geranium, like fresh air on a frosty morning. "
             "The heart softens into creamy sandalwood and powdery orris, given an aromatic edge by artemisia. "
             "In the drydown, cedarwood, a clearwood accord and musk leave a clean, transparent woody trail. "
             "As an eau de parfum it carries well through the day while staying fresh and refined.",
     love=[("Freshness with depth", "the cool opening is balanced by creamy woods, so it never feels thin."),
           ("A master perfumer's work", "composed by Alberto Morillas for the Bvlgari Man collection."),
           ("Polished and versatile", "smart enough for the office, easy enough for weekends."),
           ("An icy-blue bottle", "pale blue glass with silver detailing that suits the scent's glacial theme.")],
     faqs=[("How does Glacial Essence smell 'glacial'?", "Its opening of juniper berry and ginger feels cold, bright and bracing, and the clean cedar and musk base keeps that crisp, airy feeling going as it dries down."),
           ("Is it a good fragrance for winter?", "Yes. Its frosty freshness feels right on cold, clear days, and the sandalwood and orris give it enough warmth for the cooler months – it also works well in spring."),
           ("How is it different from other Bvlgari Man fragrances?", "Glacial Essence is the coolest, most aromatic member of the family, built around icy juniper and woods, while others such as Rain Essence focus on soft, musky freshness.")],
     note="EAN 0783320411946 = Superdrug (Bvlgari Man Glacial Essence EDP 100ml) + Harvey Nichols (Glacial Essence EDP Man 100ml). "
          "Notes = Harrods + Escentual (identical tiers; origins 'Australian'/'Alaska' left out); The Week similar (sandalwood/orris in base); Parfumo entry wrong – not used. "
          "Woody fougère = Harvey Nichols + Perfumer & Flavorist; Alberto Morillas = Harrods + Escentual + John Lewis + P&F; 2020 = John Lewis + P&F; icy blue glass with silver = Escentual product page + Escentual blog. Men = supplier + all sources.",
     seo_t="Bvlgari Man Glacial Essence Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Bvlgari Man Glacial Essence 100ml Eau de Parfum for men: an icy woody fougère of juniper, ginger, sandalwood and orris. Free UK delivery over £40.",
     of=["Woody", "Fougere", "Aromatic"], fr=["Woody", "Fresh", "Sandalwood"], pname="Man Glacial Essence")

# ---------------------------------------------------------------- 3 Bvlgari Man Rain Essence EDP 100ml
frag(bc="0783320419461", vendor=BV, title="Bvlgari Man Rain Essence Eau de Parfum 100ml", gender="Men", size="100", price="65.99", qty=4,
     pyr=[("Top", "Green Tea, Orange"), ("Heart", "White Lotus, Musk"), ("Base", "Amber, Guaiac Wood")],
     family="Fresh · Woody · Musky", best_for="Daytime, the office and warm-weather days, spring and summer",
     hook="A clean, airy freshness of green tea and orange that softens into white lotus, musk and smooth guaiac wood.",
     opening="Bvlgari Man Rain Essence Eau de Parfum 100ml is a fresh woody musk fragrance for men, created by Alberto Morillas and launched in 2023. "
             "It opens with a cool splash of green tea brightened by juicy orange, capturing the clean feeling of air after rainfall. "
             "At the heart, delicate white lotus is wrapped in soft musk, giving the scent a watery, almost weightless quality. "
             "It dries down to a gentle base of amber and guaiac wood that adds quiet warmth without losing its freshness. "
             "As an eau de parfum it wears smoothly through the day.",
     love=[("Clean, rain-fresh feel", "green tea and lotus give a calm, freshly washed impression."),
           ("Soft and easy to wear", "musk and guaiac wood keep it smooth rather than sharp or sporty."),
           ("Perfect for warmer days", "light enough for summer, polished enough for work."),
           ("A sculpted, refillable bottle", "a clear flacon with brushed silver tones that can be refilled with the Bvlgari refill.")],
     faqs=[("How does Rain Essence capture the idea of rain?", "Green tea and white lotus create a cool, watery freshness reminiscent of air after a shower, while soft musk keeps the effect clean and gentle."),
           ("When is the best time to wear it?", "It shines on warm spring and summer days and in the office, where its fresh, understated character feels effortless."),
           ("Is it a good gift for someone who likes fresh scents?", "Yes. It is an easy, crowd-pleasing fresh fragrance, and the sleek Bvlgari bottle makes it a smart present.")],
     note="EAN 0783320419461 = Jomashop (Rain Essence EDP 3.4oz) + Superbuys AU (Man Rain Essence 100ml EDP). "
          "Notes = Dillard's + John Lewis + Escentual + Superbuys (all agree; 'crystal' musks / 'mineral' amber simplified); Bvlgari site gives an untiered list. "
          "Fresh woody musk = Bvlgari site + Dillard's + John Lewis; Alberto Morillas = Escentual + Superbuys; 2023 = John Lewis + Superbuys. "
          "Bottle (transparent, brushed silver, refillable) = Bvlgari site only – kept short. Men = supplier + all sources.",
     seo_t="Bvlgari Man Rain Essence Eau de Parfum 100ml – Men's Fresh Woody",
     seo_d="Shop Bvlgari Man Rain Essence 100ml Eau de Parfum for men: fresh woody musk with green tea, white lotus, amber and guaiac wood. Free UK delivery over £40.",
     of=["Fresh", "Woody", "Musky"], fr=["Fresh", "Woody", "Floral"], pname="Man Rain Essence")

# ---------------------------------------------------------------- 4 Calvin Klein Obsession for Men EDT 200ml
frag(bc="0088300106752", vendor=CK, title="Calvin Klein Obsession for Men Eau de Toilette 200ml", gender="Men", size="200", price="34.99", qty=5,
     pyr=[("Top", "Bergamot, Mandarin, Lavender, Cinnamon"), ("Heart", "Nutmeg, Myrrh, Sage"), ("Base", "Amber, Sandalwood, Vetiver")],
     family="Oriental · Spicy · Woody", best_for="Evenings, nights out and the cooler months",
     hook="A bold, warm spicy oriental where cinnamon and lavender meet resinous myrrh and a rich amber-sandalwood base.",
     opening="Calvin Klein Obsession for Men Eau de Toilette 200ml is a spicy oriental woody fragrance for men, created by perfumer Bob Slattery and launched in 1986. "
             "It opens with bright citrus from bergamot and mandarin, quickly warmed by aromatic lavender and a hit of cinnamon. "
             "The heart is deep and spicy, as nutmeg and sage meet the smoky, resinous warmth of myrrh. "
             "It dries down to a sensual base of amber, sandalwood and vetiver that gives the fragrance its famously intense, lingering character. "
             "This generous 200ml bottle means you will not run out of a classic any time soon.",
     love=[("A genuine icon", "one of the defining men's fragrances of the 1980s and still a favourite today."),
           ("Warm and magnetic", "spices, myrrh and amber create a rich, confident aura."),
           ("Made for the evening", "a natural choice for dates, nights out and winter occasions."),
           ("Great value size", "the 200ml bottle is ideal for regular wearers.")],
     faqs=[("What does Calvin Klein Obsession for Men smell like?", "Warm and spicy: a citrus and lavender opening with cinnamon, a deep heart of nutmeg and myrrh, and a rich, ambery base of sandalwood and vetiver."),
           ("Is Obsession for Men a winter fragrance?", "It is at its best in autumn and winter and on evenings out, when its warm spices and amber feel cosy and inviting."),
           ("Is it still worth buying a classic from 1986?", "Many people love it precisely because it is a classic: its spicy oriental style feels rich and distinctive, and the large 200ml bottle makes it great value.")],
     note="EAN 0088300106752 = The Perfume Shop (Obsession For Men EDT 200ml) + Smartech.ee (Obsession for Men EDT 200ml). "
          "Notes (pyramids differ a lot – short agreed version) = Superdrug + Notino + Fragplace + Just My Look; Just My Look + TPS put lavender in the heart; extra Notino/Fragplace notes (coriander, lime, jasmine, carnation, musk, patchouli, vanilla) left out. "
          "Spicy oriental woody = Notino + Superdrug + Perfume Shrine; 1986 = Notino + Perfume Shrine + Fragplace + ScentAdvice (TPS '2002' wrong); Bob Slattery = Notino + Perfume Shrine + Fragplace + ScentAdvice. "
          "Supplier name 'Obsession EDT 200ml' – titled 'for Men' as the EAN. Men = supplier + all sources.",
     seo_t="Calvin Klein Obsession for Men Eau de Toilette 200ml – Men's Oriental",
     seo_d="Shop Calvin Klein Obsession for Men 200ml Eau de Toilette: a warm spicy oriental of cinnamon, lavender, myrrh and amber. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Woody"], fr=["Oriental", "Spicy", "Lavender"], pname="Obsession for Men", **EDT)

# ---------------------------------------------------------------- 5 Carolina Herrera 212 Sexy EDP 100ml (women)
frag(bc="8411061088173", vendor=CH, title="Carolina Herrera 212 Sexy Eau de Parfum 100ml", gender="Women", size="100", price="56.49", qty=5,
     pyr=[("Top", "Pink Pepper, Mandarin, Bergamot"), ("Heart", "Gardenia, Cotton Candy, Geranium"), ("Base", "Sandalwood, Vanilla, Musk, Caramel")],
     family="Oriental · Floral · Gourmand", best_for="Date nights, parties and evenings out, autumn and winter",
     hook="A sweet, sensual floral where pink pepper and gardenia melt into cotton candy, vanilla and creamy sandalwood.",
     opening="Carolina Herrera 212 Sexy Eau de Parfum 100ml is an oriental floral fragrance for women, launched in 2004. "
             "It opens with a playful sparkle of pink pepper, mandarin and bergamot. "
             "The heart is soft and flirtatious, pairing creamy gardenia and geranium with a sugary cotton candy accord. "
             "It dries down to a warm, enveloping base of sandalwood, vanilla, caramel and musk. "
             "The 'Sexy' in the name comes through in that skin-warm, gourmand drydown – sweet, close and alluring rather than innocent.",
     love=[("Sweet but sophisticated", "cotton candy and vanilla are balanced by spicy pink pepper and creamy florals."),
           ("A natural evening scent", "warm and alluring for date nights and celebrations."),
           ("A much-loved classic", "a signature in the 212 family for two decades."),
           ("A gift with personality", "an easy choice for anyone who loves warm, sweet fragrances.")],
     faqs=[("What does 212 Sexy smell like?", "Like warm, sugared skin: a peppery citrus opening, a soft heart of gardenia and cotton candy, then a creamy finish of vanilla, caramel, sandalwood and musk."),
           ("Is 212 Sexy too sweet for daytime?", "It is sweet and warm, so it shines most in the evening and in cooler weather; a light application works for daytime if you love gourmand scents."),
           ("Is this the women's or the men's 212 Sexy?", "This is the women's 212 Sexy Eau de Parfum. 212 Sexy Men is a separate eau de toilette.")],
     note="EAN 8411061088173 = World of Cosmetics UK (212 Sexy EDP 100ml, For Her) + Vitaltone UK (SKU, Women) (+ pharmacygreek search result). Other EANs exist for 212 Sexy EDP 100ml (8411061545904, 8411061865439). "
          "Notes = brand site (mandarin, pink pepper / gardenia, cotton candy / sandalwood, vanilla) + Fragrantica + FragranceX + Kaufland (bergamot, geranium, musk, caramel); rose/violet/patchouli Fragrantica only – not used. "
          "Oriental floral = Fragrantica + FragranceX (brand 'ambery gourmand floral'); 2004 = Fragrantica + Basenotes + Perfume Intelligence. Perfumer conflicts (Mateu/Morillas) – left out; bottle design left out (brand page FAQ inconsistent). Women = supplier + all sources.",
     seo_t="Carolina Herrera 212 Sexy Eau de Parfum 100ml – Women's Oriental",
     seo_d="Shop Carolina Herrera 212 Sexy 100ml Eau de Parfum for women: a sweet oriental floral of gardenia, cotton candy and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Gourmand"], fr=["Floral", "Vanilla", "Sandalwood"], pname="212 Sexy")

# ---------------------------------------------------------------- 6 Carolina Herrera CH Men Sport EDT 100ml
frag(bc="8411061746196", vendor=CH, title="Carolina Herrera CH Men Sport Eau de Toilette 100ml", gender="Men", size="100", price="48.99", qty=5,
     pyr=[("Top", "Grapefruit, Bergamot, Sage"), ("Heart", "Juniper, Sichuan Pepper, Sea Notes"), ("Base", "Sandalwood, Vetiver, Oakmoss")],
     family="Aromatic · Fresh · Woody", best_for="Daytime, the gym bag and active weekends, spring and summer",
     hook="An energetic aromatic freshness of grapefruit and sage, lifted by sea notes and grounded in vetiver and oakmoss.",
     opening="Carolina Herrera CH Men Sport Eau de Toilette 100ml is a fresh aromatic fragrance for men, launched in 2012. "
             "It opens with zesty grapefruit and bergamot, sharpened by herbal sage. "
             "The heart brings a cool, tingling energy, with juniper and Sichuan pepper set against airy sea notes. "
             "The drydown is clean and masculine, as sandalwood, vetiver and oakmoss add a dry, woody depth. "
             "Sporty in spirit but smart enough for everyday wear, it is an easy eau de toilette for an active lifestyle.",
     love=[("Fresh, active energy", "citrus, sage and sea notes give it an invigorating lift."),
           ("A grown-up sporty scent", "the vetiver and oakmoss base keeps it refined rather than generic."),
           ("Ideal for warm days", "a light, easy choice for spring, summer and weekends."),
           ("A distinctive bottle", "a square bottle wrapped in red fabric with a white stripe and the CH logo.")],
     faqs=[("What does CH Men Sport smell like?", "Bright and invigorating: grapefruit and sage first, then a cool mix of juniper, Sichuan pepper and sea notes, settling into clean sandalwood, vetiver and oakmoss."),
           ("Is it only for the gym?", "Not at all. It has a sporty, fresh character, but its woody base makes it just as good for the office and casual weekends."),
           ("Would it make a good gift?", "Yes. It is an easy, versatile fresh scent for men who like citrus and aromatic fragrances, and its red fabric-wrapped bottle stands out when unwrapped.")],
     note="EAN 8411061746196 = Galaxus CH (CH Sport EDT 100ml, 'CH Men Sport') + Nandansons (CH Sport 3.4 EDT for Men) (+ Carrefour UAE product id). "
          "Notes = Fragrantica + Carrefour + NST (+ FragranceX, Osmoz partly); perfume.com lists different notes – not used. "
          "Family: Fragrantica aromatic spicy / Osmoz woody aromatic / FragranceX aromatic aquatic – written as fresh aromatic. 2012 = Fragrantica + Osmoz + Carrefour + NST. "
          "Bottle red fabric + white stripe + CH logo = Osmoz + Fragrantica. Perfumer not published. Men = supplier + all sources.",
     seo_t="Carolina Herrera CH Men Sport Eau de Toilette 100ml – Men's Aromatic",
     seo_d="Shop Carolina Herrera CH Men Sport 100ml Eau de Toilette: a fresh aromatic scent of grapefruit, sage, sea notes and vetiver. Free UK delivery over £40.",
     of=["Aromatic", "Fresh", "Woody"], fr=["Citrus", "Spicy", "Aquatic"], pname="CH Men Sport", **EDT)

# ---------------------------------------------------------------- 7 Clinique Moisture Surge 100H 50ml
item("Skincare", "0192333066935", "Clinique Moisture Surge 100H Auto-Replenishing Hydrator 50ml",
     CL, "Unisex", "31.49", 2, "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [CL, "Unisex", "Skincare", "Moisturiser", "Moisture Surge", "Gel-Cream", "Hyaluronic Acid", "Fragrance Free", "All Skin Types"],
     ("Clinique Moisture Surge 100H Auto-Replenishing Hydrator 50ml",
      "Shop Clinique Moisture Surge 100H Auto-Replenishing Hydrator 50ml: an oil-free gel-cream with aloe bioferment and hyaluronic acid for lasting hydration."),
     "A refreshing, oil-free gel-cream that sinks in within seconds and keeps skin feeling plump and hydrated.",
     "Clinique Moisture Surge 100H Auto-Replenishing Hydrator 50ml is an oil-free gel-cream moisturiser for all skin types, suitable for everyone. "
     "Its lightweight texture absorbs quickly and delivers soothing hydration, while Clinique's Auto-Replenishing Technology, with activated aloe water and caffeine, helps skin create its own internal source of water to keep rehydrating itself – hydration that lasts up to 100 hours. "
     "Aloe bioferment helps skin hold on to moisture, hyaluronic acid builds a moisture reservoir and vitamins C and E help protect against daily dehydrators. "
     "It is fragrance free, oil free and free from drying alcohol, and it is dermatologist and allergy tested.",
     [keys(("Aloe bioferment", "concentrated, fermented aloe that helps skin retain moisture."),
           ("Hyaluronic acid", "a moisture-binding ingredient that helps create a moisture reservoir."),
           ("Activated aloe water and caffeine", "the Auto-Replenishing Technology that helps skin keep rehydrating itself."),
           ("Vitamins C and E", "help provide protection against everyday dehydrators.")),
      how("Use morning and night on clean skin.",
          "Smooth over face and neck; the gel-cream absorbs in seconds.",
          "For a dewy glow, pat a little over makeup as a highlighter.",
          "As a 5-minute mask, apply generously, leave on for five minutes, then tissue off the excess.")],
     [("Brand", CL), ("Product Name", "Moisture Surge 100H Auto-Replenishing Hydrator"), ("Product Type", "Oil-free gel-cream moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Formula", "Fragrance free, oil free, no drying alcohol; dermatologist and allergy tested"), ("Best For", "Daily hydration, morning and night, all year round")],
     [("Thirsty skin, sorted", "a refreshing gel-cream that leaves skin feeling plump and comfortable."),
      ("Light as air", "absorbs in seconds with no greasy finish, so it layers easily under makeup."),
      ("Three ways to use", "as a daily moisturiser, a dewy highlighter or a quick hydrating mask."),
      ("Kind to sensitive skin", "fragrance free and allergy tested, in true Clinique style.")],
     [("Is Moisture Surge 100H suitable for oily skin?", "Yes. It is an oil-free gel-cream made for all skin types, so it hydrates oily and combination skin without feeling heavy."),
      ("Can I wear it under makeup?", "Yes. It absorbs quickly and leaves skin smooth and hydrated, making it a good base; you can even tap a little over makeup for a dewy glow."),
      ("Is it suitable for sensitive skin?", "It is fragrance free, oil free, free from drying alcohol and allergy tested, which makes it a popular choice for sensitive skin.")],
     "done",
     "EAN 0192333066935 = Kruidvat NL only (Moisture Surge 100H 50ml) – weak; 50ml size = clinique.co.uk + Boots + Lookfantastic + M&S. "
     "Oil-free gel-cream = Clinique UK + Boots + Lookfantastic + M&S; ingredients/roles = Clinique UK + Boots; activated aloe water + caffeine = Next + Ulta; internal water source = M&S + Next; "
     "'lasts 100 hours' = M&S + Ulta (Clinique UK says only 'long lasting'); how to use = Clinique UK + Boots + Ulta; fragrance/oil/drying-alcohol free = Clinique UK + Boots; derm + allergy tested = Boots + Lookfantastic + Ulta. "
     "Consumer-test % figures left out (panel sizes conflict). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Elemis Dynamic Resurfacing Facial Wash 200ml
item("Skincare", "0641628401789", "Elemis Dynamic Resurfacing Facial Wash 200ml",
     EL, "Unisex", "37.99", 5, "Cleansing Lotion", "200", "ml", "face-cleanser", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [EL, "Unisex", "Skincare", "Cleanser", "Dynamic Resurfacing", "Enzyme Exfoliation", "Gel Cleanser", "Smoothing"],
     ("Elemis Dynamic Resurfacing Facial Wash 200ml – Enzyme Gel Cleanser",
      "Shop Elemis Dynamic Resurfacing Facial Wash 200ml: an enzyme gel cleanser with babassu and white truffle for smoother, more refined-looking skin."),
     "A creamy gel cleanser with a triple-enzyme blend that gently resurfaces for smoother, brighter-looking skin.",
     "Elemis Dynamic Resurfacing Facial Wash 200ml is a resurfacing gel cleanser, suitable for everyone, that gently exfoliates as it cleans for a smoother, more refined complexion. "
     "Its patented Tri-Enzyme Technology helps break up dead cells on the skin's surface without compromising the moisture barrier, so skin feels deeply clean but never stripped. "
     "The creamy gel turns into a light lather with water, while babassu helps condition and cocos poria (white truffle) is known to soothe and hydrate. "
     "It has a fresh, fruity-floral aroma and works beautifully as the second step of a double cleanse.",
     [keys(("Tri-Enzyme Technology", "helps break up dead surface cells for gentle, daily resurfacing."),
           ("Babassu", "helps condition the skin."),
           ("Cocos poria (white truffle)", "known to soothe and hydrate the skin.")),
      how("Use morning and evening.",
          "Mix one to two pumps with a little warm water in your palms.",
          "Massage over the face, neck and décolletage, avoiding the eye area, then rinse well.",
          "Use an SPF during the day when using resurfacing products.")],
     [("Brand", EL), ("Product Name", "Dynamic Resurfacing Facial Wash"), ("Product Type", "Enzyme exfoliating gel cleanser"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Unisex"), ("Texture", "Creamy gel that turns into a light lather"),
      ("Scent", "Fresh fruity-floral (contains fragrance)"), ("Best For", "Daily cleansing and gentle exfoliation, morning and night")],
     [("Exfoliation without scrubbing", "enzymes do the work, so there are no gritty particles."),
      ("Smoother, brighter-looking skin", "regular use helps reveal a more refined, even texture."),
      ("Comfortable clean", "cleanses thoroughly while respecting the skin's moisture barrier."),
      ("Perfect double-cleanse partner", "an ideal second step after a cleansing balm.")],
     [("How does an enzyme cleanser exfoliate?", "Instead of scrubbing particles, its Tri-Enzyme Technology helps loosen and break up dead cells on the skin's surface, so they rinse away as you cleanse."),
      ("Can I use it every day?", "Yes. It is designed for daily use morning and evening; as with any resurfacing product, wear an SPF during the day."),
      ("Does it contain fragrance?", "Yes. It has a fresh fruity-floral aroma and contains fragrance, so anyone avoiding fragrance may prefer an unscented cleanser.")],
     "done",
     "EAN 0641628401789 = Superdrug marketplace (Elemis Dynamic Resurfacing Facial Wash 200ml) + Very (EAN 641628401789, 200ml). "
     "Resurfacing gel cleanser + Tri-Enzyme Technology = elemis.com/uk + Very + Lookfantastic; creamy gel to light lather + babassu + white truffle 'soothe and hydrate' = elemis.com/uk (+ Very babassu); "
     "how to use = elemis.com/uk + Lookfantastic/Very (AM/PM, SPF); contains fragrance = elemis.com/uk + Lookfantastic + Elemis AU; fruity-floral aroma = elemis.com/uk only. "
     "Moringa, consumer-test % figures, skin type ('all skin types' Very only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Aveda Heat Relief 100ml
item("Haircare", "0018084004395", "Aveda Heat Relief Thermal Protector & Conditioning Mist 100ml",
     AV, "Unisex", "29.49", 5, "Hair Mist", "100", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [AV, "Unisex", "Haircare", "Heat Protection", "Heat Relief", "Hair Mist", "Vegan", "Detangling"],
     ("Aveda Heat Relief Thermal Protector & Conditioning Mist 100ml",
      "Shop Aveda Heat Relief Thermal Protector & Conditioning Mist 100ml: a vegan heat protection spray with certified organic jojoba and sunflower oils."),
     "A lightweight conditioning mist that protects hair from heat styling and helps it detangle with ease.",
     "Aveda Heat Relief Thermal Protector & Conditioning Mist 100ml is a 97% naturally derived thermal dry spray for all hair types, suitable for everyone. "
     "Misted onto dry hair before using heated tools, it protects against thermal damage up to 450°F (around 230°C), so it is ideal for restyling between washes. "
     "Certified organic jojoba and sunflower oils help condition and detangle, leaving hair soft and easier to style. "
     "It carries Aveda's Shampure aroma of certified organic lavender, orange, petitgrain and ylang ylang, and it is 100% vegan.",
     [keys(("Certified organic jojoba oil", "helps condition and detangle hair."),
           ("Certified organic sunflower oil", "helps condition and soften hair."),
           ("Shampure aroma", "a calming blend of lavender, orange, petitgrain and ylang ylang.")),
      how("Shake well.",
          "Spray lightly onto dry hair from 15–20cm (6–8 inches) away, focusing on mid-lengths and ends.",
          "Heat style as desired with straighteners, tongs or a hairdryer.",
          "Avoid spraying into the eyes.")],
     [("Brand", AV), ("Product Name", "Heat Relief Thermal Protector & Conditioning Mist"), ("Product Type", "Heat protection spray for dry hair"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types"),
      ("Formula", "97% naturally derived; 100% vegan; free from parabens, sulfates, mineral oil and petrolatum"), ("Best For", "Restyling dry hair with heated tools")],
     [("Styling with peace of mind", "helps protect hair from heat up to 450°F."),
      ("Softer, easier styling", "organic jojoba and sunflower oils condition and help detangle."),
      ("Made for second-day hair", "a dry spray, so you can refresh your style without rewashing."),
      ("Aveda's signature aroma", "the calming Shampure blend of lavender and ylang ylang.")],
     [("Can I use it on dry hair?", "Yes, that is what it is made for. It is a dry thermal spray, so you can mist it on dry hair before restyling with straighteners or tongs."),
      ("How much heat does it protect against?", "Aveda states it protects hair from heat up to 450°F (around 230°C) during styling."),
      ("Is it silicone free?", "No. It is 97% naturally derived and vegan, but the formula does contain dimethicone, a silicone, alongside its organic plant oils.")],
     "done",
     "EAN 0018084004395 = Harvey Nichols (Heat Relief 100ml) + Target US (UPC 018084004395, 3.4oz). "
     "97% naturally derived thermal dry spray, heat up to 450 = aveda.co.uk + Harvey Nichols + Sephora UK (unit not stated on UK pages; written as °F per US copy, ~230°C added). "
     "Jojoba + sunflower = aveda.co.uk + Next + Lookfantastic; conditions/detangles = aveda.co.uk + Next + Lookfantastic; how to use = aveda.co.uk + Harvey Nichols + Sephora; "
     "Shampure aroma = aveda.co.uk + Harvey Nichols + Sephora; vegan = aveda.co.uk + Sephora UK; free-from list = brand only; contains dimethicone = brand + Sephora INCI. "
     "Taxonomy Hair Sprays (heat protection spray). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Aveda Invati Ultra Advanced Thickening Foam 45ml
item("Haircare", "0018084062432", "Aveda Invati Ultra Advanced Thickening Foam 45ml",
     AV, "Unisex", "17.99", 5, "Hair Mousse", "45", "ml", "hair-mousse", GPC["hair-care"], {},
     [AV, "Unisex", "Haircare", "Hair Mousse", "Invati Ultra Advanced", "Thickening", "Thinning Hair", "Vegan", "Travel Size"],
     ("Aveda Invati Ultra Advanced Thickening Foam 45ml – Thinning Hair",
      "Shop Aveda Invati Ultra Advanced Thickening Foam 45ml: a vegan styling foam with amla and rice protein for fuller-looking, thicker-feeling hair."),
     "A lightweight liquid-to-foam styler that instantly thickens the look of thinning hair with a soft, flexible hold.",
     "Aveda Invati Ultra Advanced Thickening Foam 45ml is a styling foam for thinning hair, suitable for everyone, and the final styling step of the Invati Ultra Advanced system. "
     "Applied to damp hair before blow-drying, it coats each strand to instantly thicken the look of hair by up to 11%, for fuller, voluminous-looking hair that lasts all day. "
     "Amla, turmeric, ginger root and ginseng extracts with rice protein help boost thickness, while the formula reduces frizz, adds shine and helps protect hair from blow-drying – all with a flexible, touchable hold and no build-up. "
     "It carries Aveda's Pure-Fume aroma of lavender, clary sage, sandalwood and vanilla, and this 45ml size is handy for travel.",
     [keys(("Amla and rice protein", "coat each strand to help hair look and feel thicker."),
           ("Turmeric, ginger root and ginseng", "botanical extracts in the Invati Ultra Advanced formula."),
           ("Pure-Fume aroma", "a soothing blend of lavender, clary sage, sandalwood and vanilla.")),
      how("Do not shake the bottle.",
          "Pump three to five times into your hands and emulsify.",
          "Distribute evenly through damp hair from roots to ends.",
          "Blow dry and style; for extra lift, apply to a brush and glide it through before drying.")],
     [("Brand", AV), ("Product Name", "Invati Ultra Advanced Thickening Foam"), ("Product Type", "Liquid-to-foam thickening styler"),
      ("Volume", "45ml / 1.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Thinning and fragile hair, including colour-treated"),
      ("Formula", "Vegan; flexible, touchable hold"), ("Best For", "Everyday volume and blow-dry styling, at home or on the go")],
     [("Instantly fuller-looking hair", "thickens the look of hair by up to 11%."),
      ("Soft, flexible hold", "volume that moves naturally, without stiffness or build-up."),
      ("Smoother finish", "helps reduce frizz and adds shine as you blow-dry."),
      ("Travel-friendly size", "a 45ml bottle to try the formula or keep in your bag.")],
     [("Will it make my hair feel stiff or sticky?", "No. It gives a flexible, touchable hold and is designed to add volume without build-up."),
      ("Can I use it on colour-treated hair?", "Yes. Aveda states that it is suitable for thinning hair types, including colour-treated and chemically processed hair."),
      ("Do I need the rest of the Invati Ultra Advanced system?", "No, the foam works on its own to thicken the look of hair, but it is designed as the final styling step of the Invati Ultra Advanced system if you want the full routine.")],
     "done",
     "EAN 0018084062432 = Pure Beauty Spa AU (Thickening Foam 45ml) + PerfectHair.ch (art. 18084062432, 45ml); Next ingredients PDF same barcode but its page says 40ml – 45ml kept (aveda.co.uk sizes 150ml/45ml). "
     "Liquid-to-foam for thinning hair, final step of system = aveda.co.uk + Next; up to 11% = aveda.co.uk + Sephora UK; all-day fullness = brand + Next + Sephora; flexible hold no build-up = brand + Sephora + ASOS; "
     "frizz/shine = brand + Sephora (+ ASOS frizz); protects from blow-drying = brand + Sephora + Next; ingredients = brand + Sephora + Next PDF; how to use = brand + Sephora + ASOS; vegan = brand + Sephora; "
     "Pure-Fume aroma = brand + Sephora + ASOS. Colour-treated suitability = brand only. 77% breakage claim (full system) left out. New taxonomy Hair Mousses & Foams hb-3-10-10-3. Supplier gender Unisex kept.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-22-b3")
