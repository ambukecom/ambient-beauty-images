import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 1 Ariana Grande Cloud Pink EDP 100ml
frag(bc="0810101502798", vendor="Ariana Grande", title="Ariana Grande Cloud Pink Eau de Parfum 100ml", gender="Women", size="100", price="59.49", qty=1,
     pyr=[("Top", "Pink Pineapple, Dragon Fruit, Berries"), ("Heart", "Vanilla Orchid, Coconut Water, Blush Ambrette"), ("Base", "Magenta Moss, Amber Woods, Praline, Musk")],
     family="Fruity · Floral · Gourmand", best_for="Daytime, weekends and nights out – spring and summer especially",
     hook="A playful, dreamy fruity floral – juicy pink pineapple and dragon fruit drifting into vanilla orchid and a soft praline finish.",
     opening="Ariana Grande Cloud Pink Eau de Parfum 100ml is a women's fragrance from the Cloud family, giving the familiar airy, sweet signature a brighter, fruitier and more colourful twist. "
             "It opens with a burst of pink pineapple, dragon fruit and berries that feels sparkling and fun. "
             "The heart turns creamy and floral with vanilla orchid, a fresh touch of coconut water and soft blush ambrette. "
             "It settles on magenta moss, amber woods, praline and musk, so the 'cloud' effect arrives in the dry down: a warm, fluffy, cosy trail rather than a heavy sweetness. "
             "As an eau de parfum, it is made to linger comfortably through the day.",
     love=[("Fun and feel-good", "the bright fruit opening is cheerful and uplifting, perfect for anyone who likes a happy, sweet scent."),
           ("A softer, fluffier finish", "praline, musk and amber woods melt into a cosy skin scent that stays easy to wear."),
           ("The pink cloud bottle", "the signature cloud-shaped flacon in pink looks lovely on a dressing table."),
           ("Generous 100ml", "the largest size, ideal for someone who reaches for it every day or as a standout gift.")],
     faqs=[("How is Cloud Pink different from the original Cloud?", "Cloud Pink is fruitier and more colourful, opening with pink pineapple, dragon fruit and berries before its creamy vanilla orchid heart, while keeping the soft, cosy Cloud dry down."),
           ("Is Cloud Pink very sweet?", "It is sweet and playful, but coconut water and ambrette keep the heart airy, and the moss and amber woods in the base stop it from feeling sugary."),
           ("Is it suitable as a gift for a teenager?", "Yes. Its fun, fruity character and pretty pink bottle make it a popular gift for teens and young adults, as well as anyone who loves the Cloud range.")],
     note="EAN 0810101502798 = Superdrug (Cloud Pink EDP 100ml, EAN on page). 100ml EDP = Superdrug + Sephora + Ulta (10/30/100ml). "
          "Pyramid = Superdrug + Ulta agree tier by tier (pink pineapple/dragon fruit/berries; vanilla orchid/coconut water/blush ambrette; magenta moss/amber woods/praline); "
          "musk = Ulta + NST Perfume. Sephora key notes (dragon fruit, vanilla orchid, amber woods) consistent. Parfumo's Cloud Pink pages show different pyramids (likely mixed-up entries) – not used. "
          "Fruity floral = Sephora (Fruity Florals) + Superdrug review summary; gourmand facet from praline/vanilla. Pink cloud bottle = product imagery of Sephora/Superdrug. Women = supplier + sources.",
     seo_t="Ariana Grande Cloud Pink Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Ariana Grande Cloud Pink 100ml Eau de Parfum for women. A fruity floral with dragon fruit, vanilla orchid and praline. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla"], pname="Cloud Pink")

# ---------------------------------------------------------------- 2 Asdaaf Sa'ud EDP 100ml (needs-review: notes unconfirmed)
frag(bc="6290360591575", vendor="Asdaaf", title="Asdaaf Sa'ud Eau de Parfum 100ml", gender="Unisex", size="100", price="26.99", qty=1,
     pyr=[], family="Oriental · Woody · Spicy", best_for="Evenings, special occasions and cooler months",
     hook="A warm, confident Arabian-style scent – spice, polished woods and a rich amber glow in one smooth eau de parfum.",
     opening="Asdaaf Sa'ud Eau de Parfum 100ml is a unisex oriental woody fragrance from Asdaaf, the house behind a wide range of Middle Eastern-inspired perfumes. "
             "It opens warm and spicy, with an inviting, slightly exotic character from the first spray. "
             "As it develops, it settles into a deeper woody heart, and the dry down is smooth and ambery, giving the scent its sense of richness and quiet luxury. "
             "As an eau de parfum, it is made for a lasting, noticeable presence without feeling overpowering.",
     love=[("Arabian-style elegance", "a classic oriental woody character that feels rich and refined, in the tradition of Middle Eastern perfumery."),
           ("Made for everyone", "a balanced unisex scent that suits anyone who loves warm, spicy and woody fragrances."),
           ("Great value", "a generous 100ml eau de parfum at an accessible price."),
           ("Evening-ready", "its warmth comes into its own on cooler days, dinners and special occasions.")],
     faqs=[("What kind of scent is Asdaaf Sa'ud?", "It is a warm oriental woody fragrance with a spicy side – think spice and polished woods settling into a smooth, ambery finish."),
           ("Who makes Asdaaf?", "Asdaaf is a fragrance house closely linked to Lattafa, which is why some retailers list this scent as Lattafa Asdaaf Sa'ud."),
           ("Is Sa'ud suitable for daytime?", "It can be worn by day with a light hand, but its warm, spicy character makes it especially well suited to evenings and the cooler months.")],
     note="NEEDS REVIEW: notes pyramid not confirmed – FragranceX (citrus & spice / flowers / woods, amber, musk), Perfume.com (saffron, nutmeg, cinnamon / rose, sandalwood, patchouli / amber, vanilla, oud) "
          "and FragranceNet (bergamot, lavender top) all disagree, so no notes listed and wording kept general. EAN 6290360591575 not found online (name/size match supplier only). "
          "Oriental woody = FragranceX + Perfume.com; woody/oriental/spicy = Cosmetify. 100ml EDP = FragranceX + Perfume.com + FragranceNet + Cosmetify. "
          "Unisex = supplier + FragranceX + Perfume.com + FragranceNet (Cosmetify lists it under men). Asdaaf/Lattafa link = FragranceX/Perfume.com/FragranceNet list it as 'Lattafa Asdaaf Sa'ud'.",
     seo_t="Asdaaf Sa'ud Eau de Parfum 100ml – Unisex Oriental Woody",
     seo_d="Shop Asdaaf Sa'ud 100ml Eau de Parfum, a unisex oriental woody fragrance with a warm, spicy opening and a smooth amber finish. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Woody", "Spicy"], pname="Sa'ud", status="needs-review")

# ---------------------------------------------------------------- 3 Azzaro Pour Homme EDT 200ml
frag(bc="3351500011469", vendor="Azzaro", title="Azzaro Pour Homme Eau de Toilette 200ml", gender="Men", size="200", price="47.99", qty=1,
     pyr=[("Top", "Lemon, Lavender, Basil, Anise"), ("Heart", "Geranium, Patchouli, Cardamom, Sandalwood, Vetiver"), ("Base", "Oakmoss, Leather, Amber, Musk")],
     family="Aromatic Fougère · Woody", best_for="Everyday wear, the office and evenings – all year round",
     hook="A legendary aromatic fougère – crisp lavender, basil and anise over warm patchouli, oakmoss and soft leather.",
     opening="Azzaro Pour Homme Eau de Toilette 200ml is the house's signature men's fragrance, a timeless classic first launched in 1978 and still one of the defining aromatic fougères. "
             "It opens fresh and herbal with lemon, lavender, basil and a distinctive touch of anise. "
             "The heart grows warmer and more textured with geranium, patchouli, cardamom, sandalwood and vetiver. "
             "It dries down on oakmoss, leather, amber and musk, giving the scent its sophisticated, masculine signature. "
             "As an eau de toilette, it has a lively, confident projection that is easy to wear every day.",
     love=[("A true icon", "a much-loved men's classic since 1978 that has never lost its polished, gentlemanly appeal."),
           ("Fresh yet warm", "a herbal, aromatic opening balanced by woods, leather and moss – easy from the office to the evening."),
           ("Big 200ml bottle", "the largest size, ideal for someone who wears Azzaro Pour Homme as their signature scent."),
           ("A safe-bet gift", "a recognisable, versatile fragrance that is a reliable choice for fathers, partners and friends.")],
     faqs=[("What is a fougère fragrance?", "Fougère is a classic fragrance family built around fresh aromatics such as lavender with mossy, woody depth. Azzaro Pour Homme is one of its best-known examples."),
           ("Is this the same scent as the 100ml?", "Yes. This is the original Azzaro Pour Homme Eau de Toilette, simply in the larger 200ml bottle for frequent wearers."),
           ("Is it a fragrance for older men?", "It has a classic, grown-up character, but its fresh herbal opening and versatile wear make it a timeless choice for men of any age who like a polished scent.")],
     note="EAN 3351500011469 = OnBuy (Azzaro Pour Homme 200ml EDT, EAN on page); also image filename on Tendance Parfums + Cosma. 200ml = OnBuy + Boots + Tendance Parfums. "
          "Note tiers differ between sources (Notino, Cosma, Tendance, OnBuy, Boots); listed each note in the tier ≥2 sources give it: top lemon (Notino, Cosma, OnBuy), lavender (Notino, Cosma; Boots/Tendance put it in heart), basil + anise (all); "
          "heart geranium (Cosma, OnBuy), patchouli (Notino, Tendance, OnBuy), cardamom + sandalwood (Notino, Tendance), vetiver (Notino, Cosma); base oakmoss + leather (Notino, Tendance), amber + musk (all). "
          "Aromatic fougère = Cosma + Tendance + Boots. 1978 = Notino + OnBuy. Stockfile also lists 3351500980086. Men = supplier + sources.",
     seo_t="Azzaro Pour Homme Eau de Toilette 200ml – Men's Aromatic Fougère",
     seo_d="Shop Azzaro Pour Homme 200ml Eau de Toilette for men. A classic aromatic fougère with lavender, basil, anise and oakmoss. Free UK delivery over £40.",
     of=["Fougere", "Aromatic", "Woody"], fr=["Lavender", "Woody", "Spicy"], pname="Azzaro Pour Homme", **EDT)

# ---------------------------------------------------------------- 4 Baldessarini EdC Concentrée 75ml
frag(bc="4011700902019", vendor="Baldessarini", title="Baldessarini Eau de Cologne Concentrée 75ml", gender="Men", size="75", price="35.99", qty=3,
     pyr=[("Top", "Mandarin, Bitter Orange, Mint"), ("Heart", "Patchouli, Clove, Cumin"), ("Base", "Sandalwood, Musk")],
     family="Woody · Oriental · Spicy", best_for="Office, smart-casual and evening wear – autumn and winter especially",
     hook="A self-assured, refined men's scent – zesty mandarin and mint giving way to spicy clove, cumin and creamy sandalwood.",
     opening="Baldessarini Eau de Cologne Concentrée 75ml is a men's woody oriental fragrance, a stronger, more concentrated interpretation of the brand's classic Eau de Cologne. "
             "It opens fresh and tangy with mandarin, bitter orange and cool mint. "
             "The heart warms up with patchouli, clove and cumin, adding a spicy, characterful depth. "
             "It dries down on smooth sandalwood and musk. The 'Concentrée' is what sets it apart: a richer formula than a standard cologne, so the fresh-to-spicy character lingers for longer on the skin.",
     love=[("Cologne, made stronger", "the fresh appeal of a classic cologne with a more concentrated formula for better staying power."),
           ("Spice with polish", "clove and cumin bring warmth and character while sandalwood keeps it smooth and grown-up."),
           ("Understated style", "a sleek, minimal bottle that matches the brand's refined menswear heritage."),
           ("An easy gift", "a versatile signature scent for the man who likes a confident, classic fragrance.")],
     faqs=[("What does 'Concentrée' mean?", "It is a more concentrated version of the Baldessarini Eau de Cologne, so it has a richer character and lasts longer than a standard eau de cologne."),
           ("Is it fresh or warm?", "Both: it starts bright and citrus-minty, then turns spicy and woody, finishing on warm sandalwood and musk."),
           ("When is the best time to wear it?", "It works well at the office and for smart occasions, and its spicy, woody dry down is especially pleasing in autumn and winter.")],
     note="EAN 4011700902019 = French Fragrance + Perfume Clearance Centre + Galaxus (all EdC Concentrée 75ml). Supplier name 'Eau de Cologne 75ml Spray Concentrate' = this Concentrée. "
          "Notes: top mandarin/tangerine + mint (French Fragrance, Perfume Clearance Centre, Ferwer), bitter orange (FF + PCC); heart patchouli (all), clove (FF, PCC, Galaxus), cumin (Ferwer, PCC, Galaxus); "
          "base sandalwood (all), musk (Ferwer + PCC). FF also lists cinnamon/cedar/amber, PCC tobacco/fir balsam (single-source, left out). Woody oriental = Galaxus; woody amber = PCC; woody aromatic = Ferwer. "
          "Stronger than classic EdC = Ferwer + PCC. Launch year (PCC: 2020) single-source, omitted. Stockfile also lists 4011700903283, 4011700903320. Men = supplier + sources.",
     seo_t="Baldessarini Eau de Cologne Concentrée 75ml – Men's Woody Oriental",
     seo_d="Shop Baldessarini Eau de Cologne Concentrée 75ml for men. A woody oriental scent with mandarin, mint, clove and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Spicy", "Citrus"], pname="Eau de Cologne Concentrée",
     conc="Eau De Cologne", concl="Eau de Cologne Concentrée", abbr="EDC")

# ---------------------------------------------------------------- 5 Baldessarini Uomo EDT 90ml
frag(bc="4011700911158", vendor="Baldessarini", title="Baldessarini Uomo Eau de Toilette 90ml", gender="Men", size="90", price="35.99", qty=1,
     pyr=[("Top", "Bergamot, Ginger, Black Pepper, Cardamom"), ("Heart", "Jasmine, Lily of the Valley, Iris"), ("Base", "Amber, Sandalwood, Tonka Bean")],
     family="Fougère · Woody · Spicy", best_for="Daytime, holidays and smart-casual wear – spring and summer especially",
     hook="A sunny Italian-inspired fougère – sparkling bergamot and ginger over soft iris, sandalwood and warm tonka.",
     opening="Baldessarini Uomo Eau de Toilette 90ml is a men's fougère with woody and spicy facets, inspired by the Amalfi Coast and the Italian 'la dolce vita' way of life. "
             "It opens fresh and zesty with bergamot, ginger, black pepper and cardamom, like a breezy coastal morning. "
             "The heart brings an elegant, subtly floral touch of jasmine, lily of the valley and iris. "
             "It dries down on amber, sandalwood and tonka bean, which give the 'Uomo' its warm, masculine finish. "
             "As an eau de toilette, it feels light and easy to wear, created by perfumer Maurus Bachmann.",
     love=[("La dolce vita in a bottle", "a relaxed, sunny Italian mood that suits holidays and warm days."),
           ("Fresh with a spicy edge", "ginger, pepper and cardamom give the citrus opening more character than a simple fresh scent."),
           ("Smooth, modern finish", "iris, sandalwood and tonka leave a soft, polished trail."),
           ("A generous 90ml", "the larger size for everyday wear, and a stylish gift for him.")],
     faqs=[("Is Baldessarini Uomo a fresh fragrance?", "Yes, it opens fresh and citrusy, but ginger, pepper and cardamom add spice, and it settles into a warm woody, ambery finish."),
           ("Who created Baldessarini Uomo?", "It was created by perfumer Maurus Bachmann and launched in 2023 as the male companion to Baldessarini Bella."),
           ("Is this the same as Uomo Mare?", "No. This is the original Uomo Eau de Toilette; Uomo Mare is a separate, later flanker in the range.")],
     note="EAN 4011700911158 = Superdrug/Qogita search results for Baldessarini Uomo 90ml EDT (search-snippet level only). 90ml EDT = Mäurer & Wirtz (brand owner) + Superdrug + Lyko. "
          "Pyramid = Mäurer & Wirtz + ScentVerdict agree exactly (bergamot, ginger, black pepper, cardamom / jasmine, lily of the valley, iris / amber, sandalwood, tonka). "
          "Fougère woody spicy, Amalfi Coast/dolce vita, companion to Bella, Oct 2023 = M&W; 2023 + Maurus Bachmann = M&W + ScentVerdict; spring/summer = ScentVerdict. "
          "Uomo Mare is a separate product (Notino, Parfumdreams). 50ml Uomo already in store (Unlisted) – other size, not duplicate. Stockfile also lists 4011700912148. Men = supplier + sources.",
     seo_t="Baldessarini Uomo Eau de Toilette 90ml – Men's Woody Spicy Fougère",
     seo_d="Shop Baldessarini Uomo 90ml Eau de Toilette for men. A fresh woody fougère with bergamot, ginger, iris and sandalwood. Free UK delivery over £40.",
     of=["Fougere", "Woody", "Spicy"], fr=["Citrus", "Spicy", "Woody"], pname="Uomo", **EDT)

# ---------------------------------------------------------------- 6 Boucheron EDT 100ml (women, 1988)
frag(bc="3386460036757", vendor="Boucheron", title="Boucheron Eau de Toilette 100ml", gender="Women", size="100", price="37.49", qty=5,
     pyr=[("Top", "Orange Blossom, Mandarin"), ("Heart", "Jasmine, Ylang-Ylang, Tuberose"), ("Base", "Amber, Vanilla")],
     family="Floral · Oriental · Spicy", best_for="Evenings, celebrations and elegant occasions – autumn and winter especially",
     hook="A golden, opulent floral classic – orange blossom and mandarin over a heady bouquet of jasmine, tuberose and warm vanilla.",
     opening="Boucheron Eau de Toilette 100ml is the jewellery house's signature women's fragrance, created in 1988 and still loved as a rich, elegant floral oriental. "
             "It opens with radiant orange blossom and juicy mandarin. "
             "The heart is a lavish white-floral bouquet of jasmine, ylang-ylang and tuberose, sensual and full-bodied. "
             "It dries down on warm amber and vanilla, leaving a golden, softly spicy trail. "
             "Even as an eau de toilette, it has a generous, glamorous presence that fits its jewellery-house heritage.",
     love=[("A jeweller's classic", "the signature scent of Paris jewellery house Boucheron, with timeless 1980s glamour."),
           ("The ring bottle", "the iconic flacon is shaped like a ring, a nod to the house's origins as a jeweller."),
           ("Rich and elegant", "white florals warmed by amber and vanilla make it ideal for evenings and special occasions."),
           ("A beautiful gift", "a sophisticated choice for anyone who loves classic, feminine perfumes.")],
     faqs=[("When was Boucheron Eau de Toilette launched?", "It was launched in 1988 by the Paris jewellery house Boucheron and remains a classic of its fragrance collection."),
           ("Is this the same as Boucheron Pour Homme?", "No. This is the women's Boucheron Eau de Toilette, a floral oriental; Boucheron Pour Homme is a separate men's fragrance."),
           ("Is it a heavy fragrance?", "It is rich and full-bodied thanks to its white florals, amber and vanilla, so one or two sprays are enough – it shines most in the evening and in cooler weather.")],
     note="EAN 3386460036757 = Carrefour UAE (Boucheron EDT for women 100ml, EAN in URL) + aio.lv (Boucheron Femme 100ml). 100ml women's EDT = Superdrug + Fattal + Carrefour. "
          "Notes: Parfumo full pyramid + Fattal Beauty agree on top orange blossom, mandarin / heart jasmine, ylang-ylang, tuberose / base amber, vanilla (only agreed notes listed; Parfumo has many more). "
          "1988 = Parfumo + Fattal. Floral spicy/oriental accords = Parfumo. Ring-shaped bottle = Fattal (single source). Women = supplier + sources.",
     seo_t="Boucheron Eau de Toilette 100ml – Women's Floral Oriental",
     seo_d="Shop Boucheron Eau de Toilette 100ml for women. A classic floral oriental with orange blossom, jasmine, tuberose and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Spicy"], fr=["Floral", "Jasmine", "Vanilla"], pname="Boucheron Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d03")
