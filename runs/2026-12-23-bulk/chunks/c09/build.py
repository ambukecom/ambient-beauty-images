import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c09"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
K = "Korres"

# ---------------------------------------------------------------- 1 Avgoustos
frag(bc="5203069117015", vendor=K, title="Korres Avgoustos Eau de Toilette 50ml", gender="Unisex", size="50", price="33.49", qty=5,
     pyr=[("Top", "Mandarin, Bergamot, Lavender"), ("Heart", "Fig, Lemon Leaf, Orange Blossom"), ("Base", "Ambergris, Musk, Cedarwood")],
     family="Fruity · Citrus · Woody", best_for="Warm days, holidays and relaxed summer evenings",
     hook="A sun-warmed Greek summer in a bottle – bright mandarin and lavender, ripe fig and a soft musky cedar finish.",
     opening="Korres Avgoustos Eau de Toilette 50ml is a unisex fragrance named after the Greek word for August and inspired, in Korres' words, by the first figs cut at the height of summer. "
             "It opens with a fresh lift of mandarin, bergamot and a herbal touch of lavender. "
             "The heart is where the fig comes through – juicy and green, framed by crisp lemon leaf and gentle orange blossom. "
             "It settles on a soft base of ambergris, musk and cedarwood that keeps the fruit close to the skin. "
             "As an eau de toilette it is light and easy to wear, and Korres makes it vegan and free of phthalates and nitro-musks.",
     love=[("A taste of August", "the green, milky fig at its heart captures that late-summer Mediterranean feeling without turning sweet."),
           ("Made to share", "fresh citrus and soft woods make it equally at home on him or her."),
           ("Conscious formula", "vegan and free of phthalates, nitro-musks and PCM, as stated by Korres."),
           ("Holiday-ready gift", "a 50ml size that is easy to slip into a summer bag or give to a fig lover.")],
     faqs=[("What does Korres Avgoustos smell like?", "Fresh and fruity: a citrus-and-lavender opening, then a green, juicy fig heart with lemon leaf, drying down to soft musk and cedar."),
           ("Is Avgoustos a sweet fig fragrance?", "Not really. The fig is green and leafy rather than jammy, balanced by citrus and a clean woody-musky base."),
           ("Can it be layered with other Korres products?", "Yes – Korres says its eaux de toilette can be worn alone or layered with its body care.")],
     note="Notes = korres.com (mandarin, lavender, bergamot / fig, lemon tree leaves, orange blossom / ambergris, musky, cedarwood) + Parfumo (identical tiers); Notino UK agrees but also lists orange blossom in top. "
          "Fig-of-August inspiration, vegan, free of PCM/phthalates/nitro-musks, layering = korres.com; light/sensual, citrus-fruity-woody category = Notino. 50ml EDT = korres.com + Notino + Mecca 50ml listing. "
          "EAN 5203069117015 not found online (no retailer shows it) – identity from supplier name. Launch 2022 on Parfumo only – left out. Unisex = supplier + Notino.",
     seo_t="Korres Avgoustos Eau de Toilette 50ml – Unisex Fruity Fig",
     seo_d="Shop Korres Avgoustos 50ml Eau de Toilette, a unisex fig fragrance with mandarin, lavender, lemon leaf and cedar. Free UK delivery over £40.",
     of=["Fruity", "Citrus", "Woody"], fr=["Fruity", "Citrus", "Woody"], pname="Avgoustos Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Black Pepper
frag(bc="5203069090639", vendor=K, title="Korres Black Pepper Eau de Toilette 50ml", gender="Unisex", size="50", price="33.49", qty=3,
     pyr=[("Top", "Lemon, Mandarin, Lime"), ("Heart", "Lavandin, Marine Notes, Black Pepper"), ("Base", "Cedar, Cashmere Wood, Amber Musk")],
     family="Woody · Citrus · Spicy", best_for="Daytime, the office and smart-casual evenings – spring through autumn",
     hook="A crisp, peppery citrus with a cool marine edge – zesty lemon and lime, black pepper and a warm cashmere-wood base.",
     opening="Korres Black Pepper Eau de Toilette 50ml is a multi-layered woody-citrus fragrance, listed here as unisex. "
             "It opens bright and sharp with lemon in the lead, backed by mandarin and lime. "
             "The heart is where the name shows: black pepper adds a dry, tingling spice, cooled by fresh marine notes and aromatic lavandin. "
             "It dries down to cedar, cashmere wood and amber musk, giving the spice a smooth, warm and slightly luxurious finish. "
             "As an eau de toilette it feels fresh and energising, with the woods keeping it grounded.",
     love=[("Spice without heaviness", "the pepper reads crisp and modern thanks to the citrus and marine lift around it."),
           ("Smooth woody dry-down", "cashmere wood and amber musk soften the finish for a comfortable, close trail."),
           ("Versatile everyday scent", "fresh enough for the office, interesting enough for an evening out."),
           ("Thoughtful formula", "Korres eaux de toilette are vegan and made without phthalates and nitro-musks.")],
     faqs=[("What does Korres Black Pepper smell like?", "Zesty and peppery: sharp lemon and lime first, then a dry black-pepper heart with a breezy marine touch, settling on soft woods and amber musk."),
           ("Is it a men's or a women's fragrance?", "Retailers often place it with men's fragrances, but its fresh citrus-woody character is easy for anyone to wear, so we list it as unisex."),
           ("Is it a strong spicy fragrance?", "No – the pepper is lively rather than hot, balanced by citrus, lavandin and marine notes, which keeps it fresh and wearable.")],
     note="Notes = korres.com + Lookfantastic UK + Notino UK (identical pyramid; Parfumo similar, adds musk). Woody/citrus/amber 'scent identity' = korres.com; woody = Lookfantastic; citrus-spicy = Notino. 50ml EDT = korres.com + LF + Notino. "
          "DOUBT: Notino's current images carry 5203069124310, not our 5203069090639 (likely older packaging/earlier batch of the same EDT – not confirmed); EAN 5203069090639 not found online. "
          "Gender: supplier Unisex kept; Notino and Parfumo market it for men.",
     seo_t="Korres Black Pepper Eau de Toilette 50ml – Unisex Woody Spicy",
     seo_d="Shop Korres Black Pepper 50ml Eau de Toilette, a unisex woody citrus with lemon, black pepper, marine notes and cashmere wood. Free UK delivery over £40.",
     of=["Woody", "Citrus", "Spicy"], fr=["Spicy", "Citrus", "Woody"], pname="Black Pepper Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 3 Black Sugar
frag(bc="5203069090592", vendor=K, title="Korres Black Sugar Eau de Toilette 50ml", gender="Unisex", size="50", price="33.49", qty=5,
     pyr=[("Top", "Oriental Lily, Caramel, Heliotrope"), ("Heart", "Rose, Black Sugar, Brazilian Rosewood"), ("Base", "Amber, Vanilla Bean, Tonka Bean")],
     family="Amber · Floral · Gourmand", best_for="Cosy evenings, date nights and colder months – autumn and winter",
     hook="An addictive, softly sweet amber floral – caramel and powdery heliotrope, dark black sugar and a warm vanilla-tonka base.",
     opening="Korres Black Sugar Eau de Toilette 50ml is a warm amber-floral fragrance, listed here as unisex. "
             "It opens with powdery lily and heliotrope wrapped in a rich ribbon of caramel. "
             "The heart delivers on the name: black sugar brings a dark, molasses-like sweetness, softened by rose and given a woody edge by Brazilian rosewood. "
             "The base of amber, vanilla bean and tonka bean melts it all into a cosy, sensual finish. "
             "As an eau de toilette it is sweet without being cloying, and lingers softly on the skin.",
     love=[("Grown-up sweetness", "caramel and black sugar are balanced by florals and rosewood, so it feels rich rather than sugary."),
           ("Made for cold days", "the amber-vanilla base gives a comforting warmth on winter evenings."),
           ("A Korres best seller", "one of the brand's most-loved eaux de toilette, vegan and phthalate-free."),
           ("Easy to gift", "a 50ml bottle that suits anyone with a sweet tooth for fragrance.")],
     faqs=[("What does Korres Black Sugar smell like?", "Sweet, warm and powdery: caramel and heliotrope over lily, a dark sugary heart with rose and rosewood, and a creamy amber-vanilla-tonka dry-down."),
           ("Is Black Sugar too sweet for everyday wear?", "It is a sweet fragrance, but the florals and woods keep it rounded. Many people save it for evenings and cooler weather, when it feels especially cosy."),
           ("Can men wear Black Sugar?", "Korres markets it mainly to women, but its amber-and-tonka warmth works on anyone who enjoys gourmand scents, so we list it as unisex.")],
     note="EAN 5203069090592 = Notino UK image filenames (Black Sugar EDT 50ml). Notes = korres.com + Lookfantastic UK (identical); Notino UK same notes with slightly different wording. "
          "Ambery/floral 'scent identity' = korres.com; oriental floral = Lookfantastic + Notino ('warm oriental floral'); colder days/evenings = Notino; best seller label = Korres GR/UK sites. "
          "Gourmand family is our reading of caramel/sugar/vanilla notes. Gender: supplier Unisex kept; korres.com and Notino title market it for women (Notino category says unisex).",
     seo_t="Korres Black Sugar Eau de Toilette 50ml – Unisex Amber Floral",
     seo_d="Shop Korres Black Sugar 50ml Eau de Toilette, a warm unisex amber floral with caramel, black sugar, rose, vanilla and tonka. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Gourmand"], fr=["Vanilla", "Floral", "Rose", "Oriental"], pname="Black Sugar Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Blue Sage
frag(bc="5203069090660", vendor=K, title="Korres Blue Sage Eau de Toilette 50ml", gender="Men", size="50", price="33.49", qty=1,
     pyr=[("Top", "Mint, Grapefruit, Lime"), ("Heart", "Fir Wood, Sage, Nutmeg"), ("Base", "Patchouli, Amber, Vetiver")],
     family="Fougère · Citrus · Woody", best_for="Daytime, work and active days – spring and summer especially",
     hook="A fresh, green aromatic for men – cool mint and zesty lime over sage and fir, with an earthy vetiver finish.",
     opening="Korres Blue Sage Eau de Toilette 50ml is a fresh, intense men's fougère with a subtle hint of sweetness. "
             "It opens cool and invigorating with mint, grapefruit and lime. "
             "Sage takes centre stage in the heart, its herbal, slightly camphorous freshness deepened by fir wood and a warm pinch of nutmeg. "
             "The dry-down of patchouli, amber and vetiver adds an earthy, gently sensual warmth beneath the greenery. "
             "As an eau de toilette it feels clean and energising – ideal for spritzing on through the day.",
     love=[("Herbal freshness", "sage and mint give it a crisp, green clarity that feels instantly revitalising."),
           ("Classic fougère, modern feel", "the aromatic structure gets a zesty update from grapefruit and lime."),
           ("Earthy warmth underneath", "vetiver, patchouli and amber keep the freshness from feeling thin."),
           ("Vegan formula", "made by Korres without phthalates and nitro-musks.")],
     faqs=[("What does Korres Blue Sage smell like?", "Cool and green: a minty citrus burst, a herbal sage and fir heart with a hint of nutmeg spice, and an earthy vetiver-patchouli base."),
           ("Is Blue Sage good for summer?", "Yes – its mint, lime and sage make it a refreshing choice for warm weather and daytime wear."),
           ("Is it a sweet fragrance?", "Only slightly. Korres describes a subtle sweetness, which comes through the amber and nutmeg, but the overall impression is fresh and aromatic.")],
     note="Notes: top + heart = korres.com + Liberty London (identical); base patchouli/amber/vetiver = korres.com + Mecca (patchouli, vetiver, dry amber); Liberty lists base vanilla/patchouli/musk with amber/vetiver as 'scent identity'. "
          "Parfumo lists an unrelated pyramid – ignored. Fougère/citrus/woody = korres.com; woody = Mecca. 'Fresh, intense with subtle sweetness', vegan, no phthalates/nitro-musks = korres.com. 50ml EDT = korres.com + Liberty + Mecca. "
          "EAN 5203069090660 not found online. Men = supplier.",
     seo_t="Korres Blue Sage Eau de Toilette 50ml – Men's Fresh Fougère",
     seo_d="Shop Korres Blue Sage 50ml Eau de Toilette for men, a fresh aromatic fougère with mint, lime, sage, fir and vetiver. Free UK delivery over £40.",
     of=["Fougere", "Aromatic", "Citrus"], fr=["Fresh", "Citrus", "Woody"], pname="Blue Sage Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Lefko
frag(bc="5203069123146", vendor=K, title="Korres Lefko Eau de Toilette 50ml", gender="Unisex", size="50", price="33.49", qty=5,
     pyr=[("Top", "Lily of the Valley"), ("Heart", "Rose, Peony"), ("Base", "Musk, White Sandalwood")],
     family="Floral · Musky · Clean", best_for="Everyday wear, warm weather and fresh, laid-back days",
     hook="A clean, sunlit white floral – dewy lily of the valley, soft rose and peony, and a musky white-sandalwood glow.",
     opening="Korres Lefko Eau de Toilette 50ml is a unisex clean floral whose name means 'white' in Greek, inspired by whitewashed Aegean houses by the sea, white roses in the sun and sheets blowing in the wind. "
             "It opens fresh and green with lily of the valley. "
             "Rose and peony bloom in the heart, soft and airy rather than heady. "
             "It dries down to musk and white sandalwood, with a powdery touch, for that just-washed, skin-close finish the name suggests. "
             "As an eau de toilette it is light and refreshing, perfect for easy daily wear.",
     love=[("The scent of clean linen", "musk and powdery sandalwood give it a comforting, freshly laundered feel."),
           ("Soft florals", "lily of the valley, rose and peony stay light and luminous, never cloying."),
           ("For everyone", "its clean character suits anyone who likes understated, fresh fragrances."),
           ("Conscious choice", "vegan and free of PCM, phthalates and nitro-musks, according to Korres.")],
     faqs=[("What does Korres Lefko smell like?", "Fresh and clean: green lily of the valley, a soft rose-and-peony heart and a musky, slightly powdery white-sandalwood finish."),
           ("What does 'Lefko' mean?", "Lefko is Greek for 'white' – the fragrance is inspired by whitewashed houses, white roses and sun-dried linen on the Aegean coast."),
           ("Is Lefko suitable for the office?", "Yes – it is a soft, clean floral that sits close to the skin, so it works well in shared spaces.")],
     note="Notes = korres.com (lily of the valley / rose, peony / musk, powder, white sandalwood) + Lookfantastic UK (same, without 'powder'). Floral family + 'refreshing floral' = Lookfantastic; Aegean whitewashed houses/white roses/sheets imagery, vegan, free of PCM/phthalates/nitro-musks = korres.com. "
          "'Lefko' = Greek for white (general language fact). 50ml EDT = korres.com + Lookfantastic. EAN 5203069123146 not found online. Unisex = supplier (Notino URL lists it as unisex).",
     seo_t="Korres Lefko Eau de Toilette 50ml – Unisex Clean Floral",
     seo_d="Shop Korres Lefko 50ml Eau de Toilette, a clean unisex floral with lily of the valley, rose, peony, musk and white sandalwood. Free UK delivery over £40.",
     of=["Floral", "Musky", "Fresh"], fr=["Floral", "Rose", "Sandalwood"], pname="Lefko Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Mountain Pepper 100ml
frag(bc="5203069127021", vendor=K, title="Korres Mountain Pepper Eau de Toilette 100ml", gender="Unisex", size="100", price="34.99", qty=5,
     pyr=[("Top", "Orange, Bergamot, Litsea Cubeba"), ("Heart", "Pepper, Rosemary"), ("Base", "Musk, Moss, Amber")],
     family="Woody · Aromatic · Fougère", best_for="Everyday wear, outdoor days and evenings – autumn and spring especially",
     hook="A robust aromatic wood with an uplifting twist – sparkling orange and litsea, peppery rosemary and a mossy amber base.",
     opening="Korres Mountain Pepper Eau de Toilette 100ml is a woody fougère, listed here as unisex, that Korres calls an ode to the beauty of contrasts. "
             "It opens with uplifting citrus – orange, bergamot and the lemony freshness of litsea cubeba. "
             "The heart brings the 'mountain pepper' character: a dry peppery spice paired with herbal rosemary, rugged yet refined. "
             "It finishes on musk, moss and amber, an earthy, warm base that gives the scent its robust, outdoorsy depth. "
             "The generous 100ml eau de toilette is easy to wear every day.",
     love=[("Rugged meets refined", "herbal spice and mossy woods balanced by bright citrus."),
           ("Large 100ml bottle", "a generous size for anyone who makes it their signature scent."),
           ("Grounded and fresh", "the moss and amber base gives depth without losing the uplifting opening."),
           ("Vegan formula", "made by Korres without phthalates and nitro-musks.")],
     faqs=[("What does Korres Mountain Pepper smell like?", "Fresh and aromatic at first with orange, bergamot and litsea, then peppery and herbal with rosemary, settling on a warm, mossy amber-musk base."),
           ("Is Mountain Pepper a men's fragrance?", "It is often shelved with men's fragrances, but retailers also describe it as for women and men, and its woody-aromatic style suits anyone – we list it as unisex."),
           ("Why choose the 100ml size?", "It offers more fragrance for regular wear than the 50ml and is ideal if you already know you love the scent.")],
     note="Notes: top orange/litsea cubeba/bergamot + base musk/moss/amber = uk.korres.com + Notino UK (identical); heart = uk.korres.com 'pepper, rosemary, rose' vs Notino 'sage, rosemary, pepper' – only agreed pepper + rosemary shown. "
          "Woody/fougère + 'ode to the beauty of contrasts', 'robust as its wood notes' = uk.korres.com; aromatic/ 'ruggedness and refinement' = Notino. 100ml EDT = uk.korres.com + Notino + Flannels + Mecca. "
          "EAN 5203069127021 not found online (Notino 50ml images show 5203069090646, a different size). Unisex = supplier + Notino breadcrumb/description.",
     seo_t="Korres Mountain Pepper Eau de Toilette 100ml – Unisex Woody",
     seo_d="Shop Korres Mountain Pepper 100ml Eau de Toilette, a unisex woody aromatic with orange, litsea, pepper, rosemary and moss. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fougere"], fr=["Woody", "Spicy", "Citrus"], pname="Mountain Pepper Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Sikinos
frag(bc="5203069120350", vendor=K, title="Korres Sikinos Eau de Toilette 50ml", gender="Unisex", size="50", price="33.49", qty=4,
     pyr=[("Top", "Watermelon, Freesia, Bamboo"), ("Heart", "Mimosa, Lotus Flower, Salty Notes"), ("Base", "Cedarwood, Sandalwood, Musk")],
     family="Floral · Aquatic · Woody", best_for="Summer mornings, beach holidays and light daytime wear",
     hook="A breezy summer-by-the-sea scent – juicy watermelon and freesia, salty lotus and mimosa, and soft sandalwood.",
     opening="Korres Sikinos Eau de Toilette 50ml is a unisex aquatic floral named after the small Cycladic island of Sikinos and designed to capture the softness of waking on a summer morning by the sea. "
             "It opens light and airy with watermelon, freesia and green bamboo. "
             "The heart turns floral and sea-kissed, with mimosa and lotus flower lifted by salty notes. "
             "It settles into a warm, woody base of cedarwood, sandalwood and musk. "
             "As an eau de toilette it is fresh, clean and delicate – an easy summer companion.",
     love=[("Island summer feeling", "salty notes and watermelon bring a fresh, sun-and-sea mood."),
           ("Clean and delicate", "a soft fragrance that feels like a fresh start to the day."),
           ("Shares beautifully", "light florals and woods make it a natural unisex choice."),
           ("Vegan and phthalate-free", "made by Korres without PCM, phthalates and nitro-musks.")],
     faqs=[("What does Korres Sikinos smell like?", "Fresh and watery at first with watermelon and freesia, then floral and slightly salty with lotus and mimosa, drying down to soft woods and musk."),
           ("Is Sikinos a good holiday fragrance?", "Yes – its light, sea-breeze character is made for warm days, and the 50ml bottle travels easily."),
           ("How long does it last?", "As a fresh eau de toilette it is light by nature; for more presence, layer it with Korres body care, as the brand suggests, or reapply during the day.")],
     note="EAN 5203069120350 = Notino UK image filenames (Sikinos EDT 50ml). Notes = korres.com + Notino UK (identical tiers); Parfumo lists a different short list (frankincense, patchouli, lotus) – ignored. "
          "Floral/aquatic/woody = Notino; 'summer softness upon waking', vegan, PCM/phthalate/nitro-musk free, layering = korres.com; 'summer morning by the sea' = Notino. Sikinos is a Cycladic island (general fact). Unisex = supplier + Notino.",
     seo_t="Korres Sikinos Eau de Toilette 50ml – Unisex Aquatic Floral",
     seo_d="Shop Korres Sikinos 50ml Eau de Toilette, a fresh unisex aquatic floral with watermelon, freesia, lotus, mimosa and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Aquatic", "Woody"], fr=["Aquatic", "Floral", "Fruity", "Sandalwood"], pname="Sikinos Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 8 Vetiver Root
frag(bc="5203069090653", vendor=K, title="Korres Vetiver Root Eau de Toilette 50ml", gender="Unisex", size="50", price="33.49", qty=5,
     pyr=[("Top", "Bergamot, Cardamom, Green Tea"), ("Heart", "Lavender, Cedarwood, Vetiver Root"), ("Base", "Tonka Bean, Amber")],
     family="Woody · Earthy · Aromatic", best_for="Autumn days, the office and relaxed evenings",
     hook="An earthy, crisp woody scent – bergamot and green tea, lavender and grounding vetiver root over a warm tonka-amber base.",
     opening="Korres Vetiver Root Eau de Toilette 50ml is an earthy woody fragrance, listed here as unisex, that Korres likens to damp soil and tree bark after autumn rain. "
             "It opens with bright bergamot, warm cardamom spice and a clean green-tea freshness. "
             "In the heart, vetiver root shows its true character – earthy, crisp and dry – alongside aromatic lavender and cedarwood. "
             "Tonka bean and amber round off the dry-down with a soft, sweet warmth. "
             "As an eau de toilette it is crisp and refined, easy to wear from day to evening.",
     love=[("True to its name", "vetiver root sits at the centre, earthy and woody rather than sweet."),
           ("After-the-rain mood", "an evocative, grounding scent with crisp green-tea freshness."),
           ("Warm finish", "tonka and amber soften the woods so it feels comforting on the skin."),
           ("Vegan formula", "made by Korres without phthalates and nitro-musks.")],
     faqs=[("What does Korres Vetiver Root smell like?", "Fresh and spicy at first with bergamot, cardamom and green tea, then earthy and woody with vetiver, lavender and cedar, finishing softly sweet with tonka and amber."),
           ("Is Vetiver Root a men's fragrance?", "It is often listed for men, but its earthy-aromatic style is genuinely unisex and it is widely described as suitable for both men and women."),
           ("When is it best to wear?", "Its earthy, rain-soaked character feels especially right in autumn, and it is polished enough for the office.")],
     note="EAN 5203069090653 = Notino UK image filenames (Vetiver Root EDT 50ml). Notes = korres.com + Notino UK (identical). Woody/earthy/amber + damp soil/tree bark after autumn rain = korres.com; aromatic = Notino. "
          "50ml EDT = korres.com + Notino + Liberty/Lookfantastic listings. Unisex = supplier + Notino description (Notino title says for men).",
     seo_t="Korres Vetiver Root Eau de Toilette 50ml – Unisex Woody Earthy",
     seo_d="Shop Korres Vetiver Root 50ml Eau de Toilette, an earthy unisex woody with bergamot, cardamom, green tea, vetiver and tonka. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Spicy"], fr=["Woody", "Lavender", "Spicy"], pname="Vetiver Root Eau de Toilette", **EDT)

write_outputs(OUT)
