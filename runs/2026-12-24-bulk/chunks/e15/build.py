import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e15"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
PR, PP = "Paco Rabanne", "Paloma Picasso"

# ---------------------------------------------------------------- 1 Invictus Aftershave Lotion 100ml
item("Fragrances", "3349668515714", "Paco Rabanne Invictus Aftershave Lotion 100ml", PR, "Men", "44.49", 5,
     "Aftershave Lotion (Splash)", "100", "ml", "aftershave", GPC["fragrance"], {"product-form": ["Liquid"]}, [PR, "Men", "Aftershave"],
     ("Paco Rabanne Invictus Aftershave Lotion 100ml – Men's Fresh Woody",
      "Shop Paco Rabanne Invictus Aftershave Lotion 100ml for men. A refreshing splash-on aftershave with grapefruit, guaiac wood and salty ambergris."),
     "The sporty freshness of Invictus in a splash-on aftershave – zesty grapefruit and jasmine over guaiac wood and ambergris.",
     "Paco Rabanne Invictus Aftershave Lotion 100ml is a men's splash-on aftershave that carries the fresh, woody Invictus fragrance. "
     "Patted onto the face and neck after shaving, it refreshes and tones the skin, with soothing ingredients such as witch hazel, glycerin, allantoin and bisabolol to help calm the post-shave feeling. "
     "The scent opens with a bright burst of grapefruit, softens through a hint of jasmine and settles on guaiac wood, oakmoss, patchouli and salty ambergris – the clean, energetic contrast that made Invictus a modern classic. "
     "It is a simple way to start the day with the Invictus signature, on its own or layered under the eau de toilette.",
     [("Fragrance Notes", kd([("Key notes", "Grapefruit, Jasmine, Guaiac Wood, Oakmoss, Patchouli, Ambergris")])),
      ("Key Ingredients", kd([("Witch hazel leaf extract", "a classic toning ingredient in aftershaves"),
                              ("Glycerin", "helps keep skin feeling comfortable and moisturised"),
                              ("Allantoin and bisabolol", "skin-soothing ingredients for the post-shave routine")])),
      how("After shaving, pour a few drops into a cupped hand.",
          "Rub lightly between the palms and pat onto the face and neck.",
          "Avoid the eyes and any cuts; it may tingle on freshly shaved or sensitive skin.")],
     [("Brand", PR), ("Product Name", "Invictus Aftershave Lotion"), ("Product Type", "Splash-on aftershave lotion"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Fresh · Woody · Aquatic"),
      ("Best For", "Morning post-shave routine, gym days and everyday wear – all year round")],
     [("Post-shave refresh", "a light splash that tones and refreshes the skin straight after shaving."),
      ("Soothing touch", "witch hazel, allantoin and bisabolol help freshly shaved skin feel calmer."),
      ("The Invictus signature", "the same fresh, sporty grapefruit-and-woods character as the iconic fragrance."),
      ("Layer it up", "wear it under Invictus Eau de Toilette to build a fuller, longer scent trail.")],
     [("Is this an aftershave splash or a balm?", "It is a liquid aftershave lotion that you pat or splash onto the skin. If you prefer a creamier, gentler texture, Invictus also comes as an aftershave balm."),
      ("Does it smell the same as Invictus Eau de Toilette?", "It carries the Invictus fragrance – fresh grapefruit up top over a woody, ambergris base – in a lighter, post-shave format, so the scent is softer and shorter-lived than the eau de toilette."),
      ("Can I use it if I don't shave every day?", "Yes. Many men use it simply as a fresh morning splash on the face and neck; just avoid broken or irritated skin.")],
     "done",
     "EAN 3349668515714 = OnBuy UK (Invictus Aftershave Lotion 100ml, EAN shown). 100ml lotion = Escentual + Lookfantastic + Boots + OnBuy. "
     "Splash-on, toning, refreshes face/neck, how to use (few drops in cupped hand, pat on) + ingredients witch hazel, glycerin, allantoin, bisabolol = Escentual; soothing/calming = Lookfantastic; comfort/softness, aromatic woody = Boots. "
     "Key notes (no tiers, as sources tier them differently): grapefruit + guaiac wood = Escentual + LF + OnBuy; ambergris + patchouli = Escentual + OnBuy; jasmine + oakmoss = LF + OnBuy. "
     "Marine/bay leaf/mandarin (OnBuy only) left out. Invictus balm exists = Escentual. Filed like 1 Million Aftershave Lotion (23/12). Men = supplier + sources.",
     ptype=TYPE["Men"])

# ---------------------------------------------------------------- 2 Invictus Aqua EDT 100ml
frag(bc="3349668536504", vendor=PR, title="Paco Rabanne Invictus Aqua Eau de Toilette 100ml", gender="Men", size="100", price="52.99", qty=5,
     pyr=[("Key notes", "Grapefruit, Marine Accord, Violet Leaf, Ambergris")],
     family="Aquatic · Woody · Fresh", best_for="Daytime, sport and holidays – spring and summer especially",
     hook="Invictus taken into the ocean – a cool, salty aquatic with zesty grapefruit, wet violet leaf and a warm ambergris trail.",
     opening="Paco Rabanne Invictus Aqua Eau de Toilette 100ml is a fresh aquatic-woody fragrance for men and a marine twist on the original Invictus. "
             "It opens with a sharp, cooling splash of grapefruit and a sea-spray marine accord that gives the scent its wet, invigorating feel. "
             "Violet leaf adds a green, dewy freshness as it develops, while ambergris and warm woods give the dry-down a salty, sensual depth. "
             "The 'Aqua' in the name is delivered by that marine accord: it keeps the sporty Invictus energy but makes it cooler and more oceanic. "
             "As an eau de toilette, it feels light and easy to reapply through a hot day.",
     love=[("Ice-cool freshness", "a salty marine burst that feels instantly refreshing on warm days."),
           ("Invictus DNA, reimagined", "the winning grapefruit-and-ambergris contrast of Invictus, made wetter and breezier."),
           ("Sporty and easy", "light enough for the gym, the beach or a casual weekend."),
           ("Trophy bottle", "the famous Invictus trophy flacon, here in a cool aquatic finish – a great gift for an Invictus fan.")],
     faqs=[("How is Invictus Aqua different from the original Invictus?", "Aqua leans much more into the sea: its marine accord and violet leaf make it cooler, wetter and saltier, while the original Invictus is a brighter, more classic fresh-woody scent."),
           ("Is Invictus Aqua a summer fragrance?", "Yes – it is at its best in warm weather, on holiday and for daytime wear, though its ambergris base keeps it wearable on milder days all year."),
           ("Is it good for the gym or the office?", "Its clean, aquatic character is easy-going and inoffensive, so it suits sport, daytime and the office when applied lightly.")],
     status="needs-review",
     note="NEEDS REVIEW: Invictus Aqua exists as a 2016 limited edition and a 2018 version with different pyramids; EAN 3349668536504 not found on any page (the 2018 version uses 3349668562794 per Superdrug + Notino image), so this is probably the 2016 edition – please check the box. "
          "Only notes shared by both versions / ≥2 sources used, no tiers: grapefruit = Lookfantastic + Superdrug + JustMyLook + Notino + Parfumo; marine accord = LF + Superdrug + JustMyLook + Parfumo; violet leaf = LF + Superdrug + JustMyLook + Parfumo + Notino; ambergris = LF + Superdrug + JustMyLook + Notino + Parfumo. "
          "EDT 100ml = LF + Superdrug + JustMyLook. Aquatic woody = JustMyLook + Notino; marine-inspired = Superdrug + LF; trophy bottle = LF + JustMyLook. Men = supplier + sources.",
     seo_t="Paco Rabanne Invictus Aqua Eau de Toilette 100ml – Men's Aquatic",
     seo_d="Shop Paco Rabanne Invictus Aqua 100ml Eau de Toilette for men. A cool aquatic woody scent with grapefruit and ambergris. Free UK delivery over £40.",
     of=["Aquatic", "Woody", "Fresh"], fr=["Aquatic", "Citrus", "Fresh", "Woody"], pname="Invictus Aqua Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Invictus Victory EDP Extreme 50ml
frag(bc="3349668588749", vendor=PR, title="Paco Rabanne Invictus Victory Eau de Parfum Extreme 50ml", gender="Men", size="50", price="56.49", qty=5,
     pyr=[("Top", "Lemon, Pink Pepper"), ("Heart", "Incense, Lavender"), ("Base", "Amber, Tonka Bean")],
     family="Amber · Aromatic · Gourmand", best_for="Evenings, nights out and celebrations – autumn and winter especially",
     hook="Invictus turned up for the night – sparkling lemon and pink pepper, smoky incense and lavender, and a rich amber-tonka finish.",
     opening="Paco Rabanne Invictus Victory Eau de Parfum Extreme 50ml is an intense amber fragrance for men that pairs freshness with warm sensuality. "
             "It opens with a bright, peppery flash of lemon and pink pepper. "
             "The heart turns resinous and aromatic, with smoky incense wrapped around clean lavender. "
             "It dries down on amber and tonka bean, which give the scent its sweet, enveloping and slightly gourmand trail. "
             "The 'Extreme' shows in that depth: compared with the fresh original Invictus, Victory is darker, warmer and built to project in the evening.",
     love=[("Fresh meets sensual", "a zesty, peppery opening that melts into warm, resinous sweetness."),
           ("Made for the night", "the incense-and-amber depth comes alive at dinners, parties and nights out."),
           ("Black trophy bottle", "the Invictus trophy flacon in glossy black with a golden V – it looks the part on any shelf."),
           ("Easy-to-carry 50ml", "a smart size to try the intense side of Invictus or to give as a gift.")],
     faqs=[("Is Invictus Victory sweet?", "It has a warm, sweet trail from tonka bean and amber, but lemon, pink pepper and lavender keep it fresh and balanced rather than sugary."),
           ("How does Invictus Victory compare with Invictus Eau de Toilette?", "The original Invictus is a fresh, sporty aquatic-woody scent; Victory is an eau de parfum extreme with incense, amber and tonka, so it is richer, deeper and more suited to evenings."),
           ("When is the best time to wear it?", "It shines in cooler months and after dark – think dates, celebrations and winter evenings.")],
     note="EAN 3349668588749 not found on a retailer page, but it fits the series: our live 100ml Invictus Victory EDP Extreme carries 3349668588732; Superdrug now sells the Rabanne relaunch as 3349668683055. "
          "EDP Extreme 50ml = Lookfantastic (EU, 50/100/200ml) + Escentual + eBay DE title. Notes = Lookfantastic + Escentual (identical tiers: lemon, pink pepper / incense, lavender / amber, tonka bean; woody undertone LF only, vanilla Escentual description only + Superdrug – left out). "
          "Amber family = Escentual; fresh amber/gourmand = Escentual; freshness + sensuality = LF; black trophy bottle with gold V = Escentual + Superdrug + LF. Men = supplier + sources.",
     seo_t="Paco Rabanne Invictus Victory Eau de Parfum Extreme 50ml – Men's",
     seo_d="Shop Paco Rabanne Invictus Victory 50ml Eau de Parfum Extreme for men. An intense amber scent of lemon, incense and tonka. Free UK delivery over £40.",
     of=["Oriental", "Aromatic", "Gourmand"], fr=["Oriental", "Lavender", "Spicy"], pname="Invictus Victory Eau de Parfum Extreme",
     concl="Eau de Parfum Extreme")

# ---------------------------------------------------------------- 4 Olympéa Solar EDP Intense 50ml
frag(bc="3349668599448", vendor=PR, title="Paco Rabanne Olympéa Solar Eau de Parfum Intense 50ml", gender="Women", size="50", price="43.99", qty=1,
     pyr=[("Top", "Tangerine, Orange Blossom"), ("Heart", "Oakmoss, Tiare Flower"), ("Base", "Ylang-Ylang, Benzoin")],
     family="Floral · Amber · Citrus", best_for="Summer days, holidays and golden-hour evenings – spring and summer especially",
     hook="Olympéa bathed in sunshine – juicy tangerine and orange blossom, creamy tiare flower and a warm, glowing benzoin finish.",
     opening="Paco Rabanne Olympéa Solar Eau de Parfum Intense 50ml is a radiant, intense floral fragrance for women and a sun-soaked take on the Olympéa goddess. "
             "It opens with bright tangerine and orange blossom, sweet and sparkling like warm citrus peel. "
             "The heart brings creamy tiare flower set against a touch of oakmoss, giving the white florals a slightly earthy, sun-warmed feel. "
             "It dries down on ylang-ylang and resinous benzoin for a smooth, amber-floral glow on the skin. "
             "The 'Solar' is delivered by that luminous mix of citrus, white flowers and warm resin – the impression of skin after a day in the sun.",
     love=[("Bottled sunshine", "a luminous floral that feels like a summer holiday in a spritz."),
           ("Creamy white flowers", "tiare and ylang-ylang give it a soft, sensual, almost tropical warmth."),
           ("Intense yet radiant", "an eau de parfum intense that glows on the skin rather than overpowering it."),
           ("Sculpted sun bottle", "the Olympéa flacon with a laurel wreath and golden foliage moulded into the glass.")],
     faqs=[("How is Olympéa Solar different from the original Olympéa?", "The original is a salty, vanilla-led floral; Solar is brighter and sunnier, built around tangerine, orange blossom and tiare flower over a warm benzoin base."),
           ("Is Olympéa Solar an eau de parfum or an intense?", "It is an Eau de Parfum Intense, the richer concentration Rabanne uses for this Olympéa edition, so it has good depth for a sunny floral."),
           ("Is it only for summer?", "It is at its most beautiful in warm weather and on holiday, but the creamy benzoin base also makes it a lovely pick-me-up on grey days.")],
     note="EAN 3349668599448 not found on a retailer page, but fits the series: our live Olympéa Solar 80ml carries 3349668599417. "
          "Concentration = Eau de Parfum Intense per Lookfantastic + Sephora UK + Fragrance Direct/John Lewis/Well titles (supplier says EDP) – title uses 'Eau de Parfum Intense'; our 80ml listing is titled 'Eau de Parfum'. "
          "Notes = Lookfantastic (tiered: tangerine, orange blossom / oakmoss, tiare / ylang-ylang, benzoin) + Sephora UK (same six notes in the same three pairs, unlabelled). Floral = LF; amber floral = Sephora; "
          "laurel wreath + golden foliage moulded bottle = LF + Sephora. 50ml = LF + Sephora. Women = supplier + sources.",
     seo_t="Paco Rabanne Olympéa Solar Eau de Parfum Intense 50ml – Women's",
     seo_d="Shop Paco Rabanne Olympéa Solar 50ml Eau de Parfum Intense for women. A sunny floral with tangerine, tiare and benzoin. Free UK delivery over £40.",
     of=["Floral", "Citrus", "Oriental"], fr=["Floral", "Citrus", "Oriental"], pname="Olympéa Solar Eau de Parfum Intense",
     concl="Eau de Parfum Intense")

# ---------------------------------------------------------------- 5 Paloma Picasso EDP 100ml
frag(bc="3360370600192", vendor=PP, title="Paloma Picasso Eau de Parfum 100ml", gender="Women", size="100", price="32.99", qty=5,
     pyr=[("Top", "Bergamot, Neroli, Coriander, Angelica"), ("Heart", "Jasmine, Ylang-Ylang, Hyacinth"), ("Base", "Patchouli, Vetiver, Amber")],
     family="Chypre · Floral · Woody", best_for="Evenings, dinners and special occasions – autumn and winter especially",
     hook="A bold, glamorous chypre icon – spicy coriander and bergamot, a rich bouquet of jasmine and hyacinth, and a deep patchouli-vetiver finish.",
     opening="Paloma Picasso Eau de Parfum 100ml is the designer's signature women's fragrance, a powerful floral chypre first launched in 1984 and composed by perfumer Francis Bocris with Paloma Picasso herself. "
             "It opens with bergamot and neroli sharpened by fresh, spicy coriander and green angelica. "
             "The heart is lush and opulent, with jasmine, ylang-ylang and hyacinth giving a warm, almost honeyed floral richness. "
             "It dries down on earthy patchouli, smoky vetiver and amber – the classic chypre base that gives the scent its confident, sensual sillage. "
             "As an eau de parfum, it is rich and lasting, with the daring character the house is known for.",
     love=[("A true 1980s icon", "a daring, sophisticated chypre for women who love fragrances with personality."),
           ("Opulent and sensual", "spicy herbs, lush white flowers and dark woods create real depth and glamour."),
           ("Evening elegance", "made for dinners, the theatre and cold-weather nights when you want to be remembered."),
           ("A gift with history", "a thoughtful choice for anyone who loves classic, characterful perfumes from the golden age of chypres.")],
     faqs=[("What kind of fragrance is Paloma Picasso?", "It is a floral chypre: a bright, spicy citrus opening over jasmine, ylang-ylang and hyacinth, resting on a mossy, woody base of patchouli, vetiver and amber."),
           ("Is Paloma Picasso a strong perfume?", "Yes – it is a bold, full-bodied eau de parfum with noticeable projection, so one or two sprays are usually enough."),
           ("Is it suitable for everyday wear?", "It is best suited to evenings and cooler months; worn lightly, confident wearers also enjoy it as a dramatic daytime signature.")],
     note="EAN 3360370600192 = Carrefour UAE product code DJ3360370600192 (Paloma Picasso EDP 100ml) + Notino UK image file names for the EDP 100ml. EDP 100ml = Carrefour + Notino + Escentual (30/50/100ml). "
          "Sources give conflicting pyramids – majority used: bergamot + neroli = Escentual (description) + Carrefour; coriander + angelica = Notino + Carrefour; jasmine, ylang-ylang, hyacinth = Notino + Carrefour (+ Escentual); "
          "patchouli + vetiver = Notino + Escentual (+ Carrefour, mid/base); amber = Escentual + Carrefour. Rose, tobacco, oakmoss, civet single-source or tier-conflicting – left out. "
          "Chypre = Escentual + Notino + Carrefour; 1984 = Escentual + Notino; Francis Bocris = Escentual + Carrefour. Women = supplier + sources.",
     seo_t="Paloma Picasso Eau de Parfum 100ml – Women's Floral Chypre",
     seo_d="Shop Paloma Picasso 100ml Eau de Parfum for women. A bold floral chypre with bergamot, jasmine, hyacinth and vetiver. Free UK delivery over £40.",
     of=["Floral", "Woody", "Spicy"], fr=["Floral", "Jasmine", "Woody", "Spicy"], pname="Paloma Picasso Eau de Parfum")

# ---------------------------------------------------------------- 6 Paloma Picasso EDT 100ml
frag(bc="3360373054749", vendor=PP, title="Paloma Picasso Eau de Toilette 100ml", gender="Women", size="100", price="27.49", qty=3,
     pyr=[("Key notes", "Bergamot, Coriander, Jasmine, Rose, Ylang-Ylang, Patchouli, Sandalwood")],
     family="Chypre · Floral", best_for="Daytime elegance, the office and evenings out – autumn and spring especially",
     hook="The legendary Paloma Picasso chypre in a lighter touch – bright bergamot and coriander, a heart of jasmine and rose, and a warm patchouli-sandalwood base.",
     opening="Paloma Picasso Eau de Toilette 100ml is the lighter interpretation of the designer's 1984 women's signature, a sensual floral chypre with a vintage-inspired elegance. "
             "It opens with fresh bergamot and a spicy lift of coriander. "
             "Its floral heart blends jasmine, rose and ylang-ylang into a warm, feminine bouquet. "
             "Patchouli and sandalwood carry it into a smooth, woody dry-down that gives the scent its timeless, magnetic character. "
             "As an eau de toilette, it keeps the confidence of the original while feeling a little softer and easier to wear by day.",
     love=[("A softer classic", "all the personality of the famous chypre, in a lighter eau de toilette that is easy to wear more often."),
           ("Spicy, floral and warm", "coriander and citrus give it sparkle, jasmine and rose give it romance, woods give it depth."),
           ("Timeless glamour", "a scent with real vintage character for anyone tired of sugary modern perfumes."),
           ("Generous 100ml", "a full-size bottle for a fragrance you'll want to wear often – a lovely gift too.")],
     faqs=[("What is the difference between the Paloma Picasso Eau de Toilette and Eau de Parfum?", "Both share the same floral chypre character; the eau de toilette is a lighter concentration, so it feels softer and a little brighter, while the eau de parfum is richer and more lasting."),
           ("Does Paloma Picasso smell old-fashioned?", "It is a classic chypre from 1984, so it has a sophisticated, vintage-style character – spicy, floral and woody rather than sweet. Many people love it precisely for that timeless elegance."),
           ("Can I wear it to the office?", "Yes – the eau de toilette is gentle enough for daytime when applied lightly, while still feeling polished and distinctive.")],
     status="needs-review",
     note="NEEDS REVIEW: EDT pyramids conflict between sources, so only key notes (no tiers) are shown. "
          "EAN 3360373054749 = Kosmetyk.de (Paloma Picasso EDT for Women 100ml, EAN in URL) + eBay DE/UK catalogue titles (EDT 100ml) + Tata Cliq EDT 100ml listing. EDT 100ml = Kosmetyk + Parfumdreams + Escentual (50/100ml). "
          "Key notes: bergamot/citrus + coriander + jasmine + rose = Escentual + Parfumdreams; ylang-ylang + patchouli = Escentual + Kosmetyk; sandalwood = Escentual + Parfumdreams. Civet, cloves, honey, iris, vetiver, amber single-source for EDT – left out. "
          "Chypre floral = Escentual + Kosmetyk; 1984 + vintage-inspired = Escentual. Women = supplier + sources.",
     seo_t="Paloma Picasso Eau de Toilette 100ml – Women's Floral Chypre",
     seo_d="Shop Paloma Picasso 100ml Eau de Toilette for women. A classic floral chypre with bergamot, coriander, jasmine and rose. Free UK delivery over £40.",
     of=["Floral", "Spicy", "Woody"], fr=["Floral", "Jasmine", "Rose", "Sandalwood"], pname="Paloma Picasso Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Minotaure EDT 75ml
frag(bc="3360373007905", vendor=PP, title="Paloma Picasso Minotaure Eau de Toilette 75ml", gender="Men", size="75", price="28.99", qty=1,
     pyr=[("Top", "Bergamot, Tarragon, Coriander, Galbanum, Aldehydes, Fruity Notes"), ("Heart", "Geranium, Jasmine, Rose, Lily of the Valley"),
          ("Base", "Tonka Bean, Vanilla, Sandalwood, Musk, Amber, Cedar")],
     family="Amber · Oriental · Aromatic", best_for="Evenings, dinners and cooler days – autumn and winter especially",
     hook="A powerful, warm oriental for men – herbal tarragon and bergamot, a floral geranium heart and a rich tonka-vanilla-amber base.",
     opening="Paloma Picasso Minotaure Eau de Toilette 75ml is a men's amber-oriental fragrance launched in 1992, created by perfumer Michel Almairac and named after the mythical Minotaur. "
             "It opens with an aromatic, green burst of bergamot, tarragon, coriander and galbanum, lifted by aldehydes and a touch of fruit. "
             "The heart is surprisingly floral for a men's scent, with geranium, jasmine, rose and lily of the valley adding smoothness. "
             "It dries down on tonka bean, vanilla, amber, sandalwood, cedar and musk – a warm, spicy-sweet base that gives Minotaure the strength its name promises. "
             "As an eau de toilette, it gives this rich composition a little more air while keeping a warm, lasting trail.",
     love=[("A cult 90s classic", "a characterful men's oriental that still has a loyal following more than 30 years on."),
           ("Herbal and warm", "an unusual tarragon-and-galbanum opening that melts into creamy, ambery woods."),
           ("Grown-up character", "a confident, mature scent for dinners, evenings and cold weather."),
           ("Great value 75ml", "a full bottle of a true classic – an easy gift for a man who loves traditional fragrances.")],
     faqs=[("What does Minotaure smell like?", "It starts green and aromatic with bergamot and tarragon, turns softly floral with geranium and jasmine, and settles into a warm, sweet base of tonka, vanilla, amber and woods."),
           ("Is Minotaure a strong fragrance?", "It is a bold, warm oriental with good presence for an eau de toilette, so a couple of sprays are usually plenty."),
           ("Who is Minotaure best suited to?", "Men who enjoy classic, warm fragrances with a herbal twist – it suits confident wearers who like a scent with presence for evenings and cooler weather.")],
     note="EAN 3360373007905 = Carrefour UAE (Minotaure EDT 75ml, product codes 3360373007905 and DJ3360373007905) + Tendance Parfums image files (Minotaure EDT 75ml). EDT 75ml = Escentual + Tendance + Superdrug title + eBay UK/DE titles. "
          "Pyramid = Tendance Parfums + Escentual (identical; Escentual description also mentions lavender – left out). Oriental = Tendance; amber aromatic = Escentual. 1992 + Michel Almairac = Tendance + Escentual (perfumer); 1993 FiFi Award (Escentual only) left out. "
          "Men = supplier + sources.",
     seo_t="Paloma Picasso Minotaure Eau de Toilette 75ml – Men's Oriental",
     seo_d="Shop Paloma Picasso Minotaure 75ml Eau de Toilette for men. A warm amber oriental with tarragon, tonka and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Aromatic", "Spicy"], fr=["Oriental", "Spicy", "Vanilla", "Woody"], pname="Minotaure Eau de Toilette", **EDT)

write_outputs(OUT)
