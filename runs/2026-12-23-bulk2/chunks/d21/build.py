import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
LA, LB = "Lalique", "Lamborghini"

# ---------------------------------------------------------------- 1 L'Amour Gift Set EDP 50ml + Body Lotion 150ml
frag(bc="7640171195193", vendor=LA, title="Lalique L'Amour Eau de Parfum 50ml Gift Set with Body Lotion", gender="Women", size="50", price="42.49", qty=1,
     pyr=[("Top", "Bergamot, Rosebud, Neroli"), ("Heart", "Tuberose, Gardenia, Jasmine"), ("Base", "Cedarwood, Sandalwood, Musks")],
     family="Floral · White Floral · Musky", best_for="Romantic evenings, dates and special occasions all year round – and Valentine's, birthday or Christmas gifting",
     hook="A tender, romantic white floral – sparkling bergamot and rosebud opening onto tuberose and gardenia, with a perfumed body lotion to match.",
     opening="The Lalique L'Amour Gift Set for women pairs a 50ml L'Amour Eau de Parfum natural spray with a 150ml perfumed body lotion in the same scent. "
             "The fragrance opens brightly with bergamot, fresh rosebud and a soft touch of neroli. "
             "Its heart is a creamy bouquet of white flowers – tuberose, gardenia and jasmine – that gives L'Amour its sensual, love-letter character. "
             "It settles on a smooth, skin-like base of cedarwood, sandalwood and musks. "
             "Smoothing the lotion on first lets you layer the scent for a softer, longer-lasting veil.",
     extra_blocks=[("What's Inside", ul(["Lalique L'Amour Eau de Parfum natural spray, 50ml",
                                         "Lalique L'Amour perfumed body lotion, 150ml"]))],
     love=[("A scent named for love", "a sensual white-floral bouquet that feels made for romantic moments."),
           ("Layer it", "the perfumed body lotion shares the fragrance, so your skin and scent work together."),
           ("Lalique elegance", "a house famous for crystal, with a fragrance that carries the same sense of refinement."),
           ("Gift-ready", "a two-piece set that is an easy, generous present for Valentine's Day or an anniversary.")],
     faqs=[("What is in the Lalique L'Amour Gift Set?", "A 50ml L'Amour Eau de Parfum spray and a 150ml L'Amour perfumed body lotion."),
           ("Is L'Amour a heavy floral?", "No. Its tuberose and gardenia heart is creamy and sensual, but the bergamot opening and soft musky woods keep it graceful rather than heady."),
           ("Should I apply the lotion before the perfume?", "Yes. Applying the body lotion to clean skin first, then spraying the eau de parfum on pulse points, helps the fragrance feel fuller and linger longer.")],
     note="Contents 50ml EDP + 150ml perfumed body lotion = Lalique UK (L'Amour Gift Set 2023, ref L22931 R) + So Avant Garde (1.7oz EDP + 5.07oz lotion) + Cosmetify (50ml EDP + 150ml lotion). "
          "Notes = Lalique UK + So Avant Garde (identical: bergamot, rosebud, neroli / tuberose, gardenia, jasmine / cedar, sandalwood, musks); Cosmetify agrees on bergamot, rosebud, neroli, cedar, sandalwood, musks. "
          "Floral = Lalique ('sensual Floral fragrance'). EAN 7640171195193 not found online (other stockfile EANs 7640171196435, 7640171199238 likely other set years) – contents taken from supplier name, which matches. "
          "No Safety Gate/recall notice found for this set. Women = supplier + sources.",
     seo_t="Lalique L'Amour Eau de Parfum 50ml Gift Set – Women's Floral",
     seo_d="Shop the Lalique L'Amour gift set for women: 50ml Eau de Parfum and 150ml body lotion. A romantic tuberose and gardenia floral. Free UK delivery over £40.",
     of=["Floral", "Musky"], fr=["Floral", "Jasmine"], pname="L'Amour Eau de Parfum Gift Set",
     volume="50ml / 1.7 fl oz Eau de Parfum + 150ml Body Lotion")

# ---------------------------------------------------------------- 2 Reve d'Infini EDP 100ml
frag(bc="7640111503156", vendor=LA, title="Lalique Rêve d'Infini Eau de Parfum 100ml", gender="Women", size="100", price="30.99", qty=1,
     pyr=[("Top", "Bergamot, Lychee, Freesia"), ("Heart", "Rose, Peach, Cedarwood"), ("Base", "Vanilla, Sandalwood, Musk")],
     family="Fruity · Floral · Woody", best_for="Daytime, brunches and evenings out – spring and summer especially, but easy all year",
     hook="A dreamy, luminous fruity floral – juicy lychee and peach wrapped around rose, resting on a creamy vanilla and sandalwood base.",
     opening="Lalique Rêve d'Infini Eau de Parfum 100ml is a radiant fruity-floral fragrance for women, created by perfumer Richard Ibanez and launched in 2016. "
             "It opens with sparkling bergamot, sweet lychee and airy freesia. "
             "The heart turns soft and velvety, with rose and ripe peach given gentle structure by cedarwood. "
             "It dries down on warm vanilla, sandalwood and musk. "
             "True to its name – 'a dream of infinity' – it feels light and floaty at first, then lingers as a soft, comforting glow on the skin.",
     love=[("Light but lasting", "a fresh, fruity opening that melts into a cosy vanilla-wood trail."),
           ("Effortlessly pretty", "rose and peach give it a feminine, optimistic feel that suits everyday wear."),
           ("Easy to love", "a soft, approachable style for anyone who prefers fruity florals to heavy perfumes."),
           ("A generous 100ml", "a large bottle of a Lalique favourite at a gift-friendly price.")],
     faqs=[("What kind of fragrance is Rêve d'Infini?", "A fruity floral with a woody, creamy finish – fresh and juicy with lychee and peach, softened by rose and rounded off with vanilla and sandalwood."),
           ("Who created Rêve d'Infini?", "It was composed by perfumer Richard Ibanez for Lalique and launched in 2016."),
           ("Is it suitable for the office?", "Yes. Its soft fruity-floral character is pleasant and not overpowering, making it a good choice for daytime and work.")],
     note="EAN 7640111503156 = Notino UK product images (Reve d'Infini EDP 100ml) + Tendance Parfums image files. 100ml EDP = Lalique UK + Notino + McGrocer + allbeauty listing. "
          "Notes = Notino (bergamot, lychee, freesia / rose, peach, cedar / vanilla, sandalwood, musk) + Lalique UK (bergamot / peach, rose absolute, cedarwood / musks, vanilla, sandalwood; lychee and freesia named in its text, not its pyramid) + Tendance Parfums (lychee top; freesia in heart). Tier placement of lychee/freesia from Notino. "
          "Jasmine (Lalique text + Tendance) left out of pyramid. Perfumer Richard Ibanez = Lalique + Tendance; 2016 = Tendance + NST Perfume (2016 article). Fruity floral = Notino + Tendance. No lilial in Notino INCI; no Safety Gate notice found. Women = supplier + Lalique women's category.",
     seo_t="Lalique Rêve d'Infini Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Lalique Rêve d'Infini 100ml Eau de Parfum for women. A luminous fruity floral with lychee, rose, peach and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Rose", "Vanilla", "Sandalwood"], pname="Rêve d'Infini Eau de Parfum")

# ---------------------------------------------------------------- 3 Classico EDT 75ml
frag(bc="0810876037259", vendor=LB, title="Lamborghini Classico Eau de Toilette 75ml", gender="Men", size="75", price="18.99", qty=1,
     pyr=[("Top", "Lemon, Cardamom, Passion Fruit"), ("Heart", "Lavender, Sage, Basil"), ("Base", "Tonka Bean, Benzoin, Woody Notes")],
     family="Aromatic · Spicy · Woody", best_for="Everyday wear, the office and weekends – spring and autumn especially",
     hook="A smart, aromatic classic – zesty lemon and cardamom over lavender, sage and basil, finished with warm tonka and benzoin.",
     opening="Lamborghini Classico Eau de Toilette 75ml is an aromatic fragrance for men from Tonino Lamborghini, first launched in 2013. "
             "It opens fresh and lively with lemon, a spicy lift of cardamom and a juicy hint of passion fruit. "
             "The heart is green and herbal, built around lavender, sage and basil for a clean, barbershop-style elegance. "
             "It dries down to a soft, warm base of tonka bean, benzoin and woods. "
             "As the name suggests, it is the 'classic' of the range – a timeless, easy-to-wear signature rather than a loud statement.",
     love=[("Timeless style", "a polished aromatic that feels at home with a suit or jeans."),
           ("Fresh to warm", "bright citrus and herbs at first, settling into a comforting tonka-benzoin warmth."),
           ("Everyday friendly", "an eau de toilette that is easy to wear at work and through the day."),
           ("Great-value gift", "a handy 75ml bottle from the Italian Lamborghini lifestyle house at a friendly price.")],
     faqs=[("What does Lamborghini Classico smell like?", "Clean and aromatic: lemon and cardamom up top, a lavender-sage-basil heart, and a softly sweet, woody tonka and benzoin finish."),
           ("Is Classico made by the car company?", "It is a Tonino Lamborghini fragrance – the lifestyle brand founded by Tonino Lamborghini, son of the car maker's founder Ferruccio – not Automobili Lamborghini."),
           ("Is it a good fragrance for the office?", "Yes. Its fresh, herbal character is smart and not overpowering, which makes it a reliable daytime and work scent.")],
     note="Notes = Nottier (lemon, cardamom, passionfruit / lavender, sage, basil / tonka, benzoin, woody notes) + FragranceNet (identical); FragranceX FAQ agrees on lemon, passion fruit, cedar/tonka; "
          "Perfume.com gives a different pyramid (bergamot, grapefruit / lavender, geranium / sandalwood, vetiver, musk) – majority used. 2013 = Nottier + FragranceNet + FragranceX. Aromatic = Nottier + FragranceX + Perfume.com. "
          "75ml EDT = De Online Drogist NL + Parfum-Centrum (Classico EDT 75ml). EAN 0810876037259 not found online (identity from supplier name). Tonino Lamborghini background = general brand fact, kept brief. No Safety Gate notice found for Classico "
          "(note: a 2025 EU alert concerns Tonino Lamborghini Acqua 75ml for BMHCA – not this product). Men = supplier + sources.",
     seo_t="Lamborghini Classico Eau de Toilette 75ml – Men's Aromatic",
     seo_d="Shop Lamborghini Classico 75ml Eau de Toilette for men. A smart aromatic scent with lemon, cardamom, lavender and tonka bean. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Woody"], fr=["Citrus", "Lavender", "Spicy"], pname="Classico Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Forza (Tecno, 2024) EDT 100ml
frag(bc="0810876039574", vendor=LB, title="Lamborghini Forza Eau de Toilette 100ml", gender="Men", size="100", price="28.49", qty=1,
     pyr=[("Top", "Bergamot, Coconut Water"), ("Heart", "Violet, Sage, Sandalwood"), ("Base", "Metallic Notes, Oakmoss, Patchouli, Vanilla, Smoky Notes")],
     family="Woody · Fresh · Leathery", best_for="Evenings out and weekends – autumn and winter especially",
     hook="A bold, modern woody scent – bright bergamot and coconut water meeting violet and sandalwood over a smoky, metallic base.",
     opening="Lamborghini Forza Eau de Toilette 100ml is a men's fragrance from the Tonino Lamborghini Tecno collection, introduced in 2024. "
             "It opens with fresh bergamot and an unusual, watery splash of coconut water. "
             "The heart brings powdery violet, herbal sage and creamy sandalwood. "
             "It dries down on a striking base of metallic and smoky notes with oakmoss, patchouli and a touch of vanilla. "
             "'Forza' means strength, and the scent delivers it through that dark, mineral-smoky dry-down, which gives a fresh start real backbone.",
     love=[("Strength in a bottle", "a smoky, metallic base that gives the fragrance a confident, powerful edge."),
           ("Unexpectedly fresh", "coconut water and bergamot keep the opening clean and modern."),
           ("Big 100ml size", "plenty to wear as an everyday signature."),
           ("For motoring fans", "a smart gift for anyone who loves the Lamborghini name.")],
     faqs=[("What does Lamborghini Forza smell like?", "Fresh and citrusy at first, then soft violet and sandalwood, finishing dark and smoky with metallic, mossy and vanilla notes."),
           ("Is this the same as the original 2008 Forza?", "No. This 100ml bottle belongs to the newer Tecno collection; the 2008 Forza was a different, spicier juniper-led composition."),
           ("Is it better for day or night?", "It works for both, but its smoky, metallic dry-down really shines on evenings out and in cooler weather.")],
     note="NEEDS REVIEW – identity: supplier says 'Forza EDT 100ml'. Two Forzas exist: 2008 (juniper, lemon leaves, pepper, sandalwood – FragranceX + Perfume.com; FragranceX lists only 50ml) and 2024 Tecno Forza 100ml (Parfumo forza-2024, Cosmetify 'Forza Tecno 100ml', Chemist Warehouse NZ 'Tecno Forza EDT 100ml'). "
          "Listed as the 2024 Tecno version because the EAN 0810876039574 sits in the same run as the other Tecno items (…039581 Passione, …039598 Audacia) and the 100ml size matches Tecno – EAN itself not found online; please check the box. "
          "Notes = Parfumo 2024 + Cosmetify (bergamot, coconut water / violet, sage, sandalwood / metallic, oakmoss, patchouli, vanilla, smoky); Spanish lemon only on Parfumo – left out. Woody/fresh/leather = Cosmetify tags. Men = supplier + Parfumo.",
     seo_t="Lamborghini Forza Eau de Toilette 100ml – Men's Woody",
     seo_d="Shop Lamborghini Forza 100ml Eau de Toilette for men. A bold woody scent with bergamot, coconut water, violet and smoky notes. Free UK delivery over £40.",
     of=["Woody", "Fresh", "Leather"], fr=["Woody", "Fresh", "Sandalwood"], pname="Forza Eau de Toilette (Tecno collection)",
     status="needs-review", **EDT)

# ---------------------------------------------------------------- 5 Tecno Audacia EDT 100ml (notes unconfirmed)
frag(bc="0810876039598", vendor=LB, title="Lamborghini Tecno Audacia Eau de Toilette 100ml", gender="Men", size="100", price="28.49", qty=1,
     pyr=[],
     family="Aromatic · Fresh", best_for="Daytime, work and weekends – all year round",
     hook="An energetic, modern men's eau de toilette from the Lamborghini Tecno collection, made for confident everyday wear.",
     opening="Lamborghini Tecno Audacia Eau de Toilette 100ml is a men's fragrance from the Tonino Lamborghini Tecno collection, launched in 2024 alongside Forza, Oriente and Passione. "
             "It is styled as a lively, wearable scent that opens bright and fresh before settling into a warmer, smoother finish on the skin. "
             "'Audacia' is Italian for audacity, and the fragrance is designed to match – a bold, self-assured scent for men who like to stand out without overdoing it. "
             "As an eau de toilette it is light enough to wear through the day and easy to reapply.",
     love=[("Bold by name", "a confident, upbeat character that lives up to 'Audacia'."),
           ("Easy all-day wear", "an eau de toilette that suits work, weekends and everything in between."),
           ("Generous 100ml", "a large bottle for daily use."),
           ("Part of a collection", "collect or gift it with the other Tecno scents – Forza, Oriente and Passione.")],
     faqs=[("What is the Lamborghini Tecno collection?", "A 2024 range of men's eaux de toilette from Tonino Lamborghini, made up of Audacia, Forza, Oriente and Passione, each with its own character."),
           ("Is Tecno Audacia an eau de toilette or eau de parfum?", "It is an eau de toilette, so it feels lighter and fresher than an eau de parfum and is ideal for daytime wear."),
           ("Is it a good gift?", "Yes – a 100ml bottle with the Lamborghini name makes an easy, good-value present for men who like fresh, energetic fragrances.")],
     note="NEEDS REVIEW – notes unconfirmed: only Cosmetify (Audacia Tecno EDT 100ml) gives a pyramid (grapefruit, mandarin / lavender, geranium / vanilla, amber, tonka, musk); Parfumo's 'Audacia' entry lists implausible/garbled notes; no second source agrees, so the pyramid is left out and the wording kept general. "
          "Tecno collection (Audacia, Forza, Oriente, Passione) = Parfumo collection page + Cosmetify + Chemist Warehouse NZ ('Lamborghini Tecno Audacia EDT 100ml'). 2024 = Parfumo. EAN 0810876039598 not found online. Family left general (aromatic/fresh) – check. Men = supplier + Cosmetify.",
     seo_t="Lamborghini Tecno Audacia Eau de Toilette 100ml – Men's",
     seo_d="Shop Lamborghini Tecno Audacia 100ml Eau de Toilette for men. A bold, energetic scent from the Tecno range for everyday wear. Free UK delivery over £40.",
     of=["Aromatic", "Fresh"], fr=["Fresh"], pname="Tecno Audacia Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 6 Tecno Oriente EDT 100ml (notes unconfirmed)
frag(bc="0810876039970", vendor=LB, title="Lamborghini Tecno Oriente Eau de Toilette 100ml", gender="Men", size="100", price="28.49", qty=1,
     pyr=[],
     family="Oriental · Woody", best_for="Evenings and cooler months – autumn and winter especially",
     hook="A warm, oriental-leaning men's eau de toilette from the Lamborghini Tecno collection, with a rich, woody character.",
     opening="Lamborghini Tecno Oriente Eau de Toilette 100ml is a men's fragrance from the Tonino Lamborghini Tecno collection. "
             "As its name suggests, it takes inspiration from the East: it is presented as a warm, oriental-woody scent that starts brighter and settles into a deeper, more enveloping finish. "
             "Its warm character suits evenings and cooler weather. "
             "As an eau de toilette, it keeps that warmth wearable rather than heavy.",
     love=[("Warmth with polish", "an oriental-woody mood that feels refined and grown-up."),
           ("Made for evenings", "a natural choice for dinners, nights out and winter days."),
           ("Generous 100ml", "a big bottle at a very friendly price."),
           ("Collect the set", "pair it with Tecno Forza, Audacia or Passione for a scent for every mood.")],
     faqs=[("What does 'Oriente' mean?", "It is Italian for 'the Orient' or 'the East', reflecting the fragrance's warm, oriental-woody style."),
           ("Which version is this?", "This is the men's Tecno Oriente eau de toilette in a 100ml spray bottle, part of Tonino Lamborghini's Tecno collection."),
           ("When is it best to wear?", "Its warm character makes it ideal for evenings and the colder months, though as an eau de toilette it is light enough for daytime too.")],
     note="NEEDS REVIEW – notes unconfirmed: only Cosmetify (Oriente Tecno EDT 100ml) gives notes (grapefruit top, amber heart, sandalwood base; tags citrus, woody, oriental, spicy); Parfumo's 'Oriente' entry (in its Tecno collection list) shows a 1997 women's floral-oriental with different notes – conflicting, so pyramid left out and wording kept general. "
          "Oriental/woody family = Cosmetify + Parfumo accords overlap. 100ml EDT = Cosmetify + Chemist Warehouse NZ ('Lamborghini Tecno Oriente EDT 100ml'). EAN 0810876039970 not found online. Men = supplier + Cosmetify (Parfumo says women – conflict, supplier gender kept).",
     seo_t="Lamborghini Tecno Oriente Eau de Toilette 100ml – Men's Oriental",
     seo_d="Shop Lamborghini Tecno Oriente 100ml Eau de Toilette for men. A warm oriental-woody scent from the Tecno range for evenings. Free UK delivery over £40.",
     of=["Oriental", "Woody"], fr=["Oriental", "Woody"], pname="Tecno Oriente Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 7 Tecno Passione EDT 100ml
frag(bc="0810876039581", vendor=LB, title="Lamborghini Tecno Passione Eau de Toilette 100ml", gender="Men", size="100", price="28.49", qty=1,
     pyr=[("Top", "Bergamot, Cardamom"), ("Heart", "Alcantara Accord, Lavender, Iris, Amber"), ("Base", "Leather, Vanilla")],
     family="Aromatic · Leather · Powdery", best_for="Evenings, dates and smart occasions – autumn and winter especially",
     hook="A sleek aromatic leather – bergamot and cardamom over lavender and iris, wrapped in a supple Alcantara accord and warm vanilla.",
     opening="Lamborghini Tecno Passione Eau de Toilette 100ml is a men's fragrance from the Tonino Lamborghini Tecno collection, launched in 2024. "
             "It opens with fresh bergamot and the warm spice of cardamom. "
             "The heart is built around an Alcantara accord – inspired by the soft suede-like material used in sports-car interiors – with lavender, powdery iris and amber. "
             "It dries down on smooth leather and vanilla. "
             "'Passione' means passion, and the scent expresses it through that sensual leather-and-vanilla trail beneath its aromatic freshness.",
     love=[("Inspired by the cockpit", "a soft Alcantara accord that nods to luxury car interiors."),
           ("Fresh meets sensual", "aromatic lavender and cardamom balanced by a warm leather-vanilla finish."),
           ("Dress it up", "polished enough for dinners, dates and evenings out."),
           ("A gift for car lovers", "a 100ml Lamborghini fragrance that makes an easy present.")],
     faqs=[("What is the Alcantara accord?", "A soft, suede-like leather note inspired by Alcantara, the luxurious material used in high-end car interiors."),
           ("Is Tecno Passione a heavy leather scent?", "No. The leather is smooth and softened by lavender, iris and vanilla, so it feels sleek rather than smoky or harsh."),
           ("How does it compare to the other Tecno fragrances?", "Passione pairs aromatic freshness with a smooth leather-vanilla base; Forza takes a darker, smokier route, while Audacia and Oriente each have their own character.")],
     note="Notes = Cosmetify (bergamot, cardamom / Alcantara accord, lavender, iris, amber / leather, vanilla) + Nottier (identical) + Parfumo (cardamom, bergamot / iris, amber, lavender, synthetic leather / leather, cashmere, vanilla). "
          "FragranceX gives a different, generic pyramid – not used. 2024 + men = Nottier + Parfumo. Aromatic/leather/powdery = Nottier. Alcantara-as-car-interior explanation = general knowledge of the material. "
          "100ml EDT = Cosmetify + Chemist Warehouse NZ. EAN 0810876039581 not found online. Men = supplier + sources.",
     seo_t="Lamborghini Tecno Passione Eau de Toilette 100ml – Men's Leather",
     seo_d="Shop Lamborghini Tecno Passione 100ml Eau de Toilette for men. An aromatic leather with bergamot, cardamom, iris and vanilla. Free UK delivery over £40.",
     of=["Aromatic", "Leather", "Powdery"], fr=["Lavender", "Vanilla", "Spicy"], pname="Tecno Passione Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d21")
