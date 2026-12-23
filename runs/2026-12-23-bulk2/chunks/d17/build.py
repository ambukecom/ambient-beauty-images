import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d17"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
IB = "Iceberg"

# ---------------------------------------------------------------- 1 Eau de Iceberg Jasmine EDT 100ml
frag(bc="8057714450111", vendor=IB, title="Iceberg Eau de Iceberg Jasmine Eau de Toilette 100ml", gender="Women", size="100", price="20.49", qty=1,
     pyr=[("Top", "Ginger, Red Berries"), ("Heart", "Rose, Violet, Water Jasmine"), ("Base", "Peach, Sandalwood, Musk")],
     family="Floral · Fresh · Fruity", best_for="Daytime, work and weekends – spring and summer especially",
     hook="A sheer, sunny floral for women – a spark of ginger and red berries opening onto watery jasmine and soft sandalwood.",
     opening="Iceberg Eau de Iceberg Jasmine Eau de Toilette 100ml is a light, fresh floral for women from the Eau de Iceberg collection, launched in 2012 and created by perfumer Nadège Le Garlantezec. "
             "It opens with a lively hint of ginger and the juicy sweetness of red berries. "
             "The heart is where the name comes to life: a dewy water jasmine, framed by rose and violet, gives the scent a clean, transparent floral glow rather than a heavy white-flower richness. "
             "It settles on a gentle base of peach, sandalwood and musk that keeps it soft and skin-close. "
             "As an eau de toilette, it is easy to spray generously and refresh through the day.",
     love=[("Jasmine made airy", "a watery, modern take on jasmine that feels bright and fresh instead of heady."),
           ("Effortless everyday scent", "light enough for the office, errands and warm-weather days."),
           ("Generous 100ml", "a large bottle at a friendly price, made for spraying freely."),
           ("Easy to gift", "a pretty, crowd-pleasing floral for anyone who loves clean, feminine scents.")],
     faqs=[("Is Eau de Iceberg Jasmine a strong, heady jasmine?", "No. The jasmine here is a 'water jasmine' paired with rose and violet, so it reads as fresh and transparent rather than heavy or indolic."),
           ("When is it best worn?", "It shines in spring and summer and during the day – at work, on weekends or whenever you want something light and clean."),
           ("What gives it its warmth?", "Peach, sandalwood and musk in the base add a soft, slightly fruity warmth that lingers close to the skin as the fresh opening fades.")],
     note="EAN 8057714450111 = Superdrug mp-00314602 (Eau De Iceberg Jasmin EDT 100ml for Her) + Glow Empire (lists 8057714450111 + 3605473203667); stockfile also lists 8057714450876. 100ml EDT women = Superdrug + Notino UK + Glow Empire. "
          "Notes = Superdrug + ScentAdvice (ginger, red berries / rose, violet, water jasmine / peach, sandalwood, musk); Glow Empire gives a different pyramid (bergamot, grapefruit / jasmine, violet / white musk, cedar) – majority used. "
          "2012 = Superdrug + ScentAdvice + FragranceX; perfumer N. Le Garlantezec = ScentAdvice only (kept as single-source credit – remove if unwanted). Fresh floral = Superdrug + FragranceX + Glow Empire. Women = supplier + sources.",
     seo_t="Iceberg Eau de Iceberg Jasmine Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Iceberg Eau de Iceberg Jasmine 100ml Eau de Toilette for women. A fresh floral with ginger, water jasmine and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Fresh", "Fruity"], fr=["Floral", "Jasmine", "Fresh", "Fruity"], pname="Eau de Iceberg Jasmine", **EDT)

# ---------------------------------------------------------------- 2 Effusion Man EDT 75ml
frag(bc="8002135146389", vendor=IB, title="Iceberg Effusion Man Eau de Toilette 75ml", gender="Men", size="75", price="20.49", qty=4,
     pyr=[("Top", "Black Pepper, Grapefruit, Lime, Anise, Apple"), ("Heart", "Freesia, Orange Blossom, Rose"), ("Base", "Licorice, Patchouli, Sandalwood, Cedar, Musk")],
     family="Aromatic · Spicy · Woody", best_for="Everyday wear, the office and casual evenings – all year round",
     hook="A crisp, quietly spicy men's scent – black pepper, lime and anise warming into licorice, patchouli and cedar.",
     opening="Iceberg Effusion Man Eau de Toilette 75ml is a fresh-yet-warm fragrance for men, first released by the Italian fashion house in 2001. "
             "It opens with a sharp, energising burst of black pepper, grapefruit and lime, given an unusual twist by aniseed and a crunchy green apple. "
             "A light floral heart of freesia, orange blossom and rose smooths the spice without making it sweet. "
             "The drydown is the most distinctive part: licorice blends with patchouli, sandalwood, cedar and musk for a soft, slightly powdery woody trail. "
             "As an eau de toilette, it gives a clean, moderate presence that suits daily wear.",
     love=[("Fresh with a twist", "citrus and pepper up front, with anise and licorice adding a character you don't find in every fresh scent."),
           ("Polished but relaxed", "versatile enough for work, weekends and casual dinners."),
           ("Handy 75ml bottle", "a practical everyday size that's easy to keep on the shelf or in a gym bag."),
           ("A great-value gift", "an affordable designer fragrance for someone who likes fresh, spicy scents.")],
     faqs=[("Does Effusion Man smell sweet because of the licorice?", "Not really. The licorice sits in the base with patchouli, cedar and musk, so it adds a soft, dark warmth rather than a candy sweetness."),
           ("Is it a fresh or a warm fragrance?", "Both. It starts fresh and peppery with citrus and apple, then becomes warmer and woodier as it dries down."),
           ("Is this the same as the newer Effusion For Him?", "No. This is the original Effusion Man from 2001. Iceberg's newer Effusion For Him has a different, citrus-and-lavender formula.")],
     note="Barcode 8002135146389 not found online (old Gilmar 800- prefix); identity from supplier name + 75ml EDT size. Effusion Man 75ml EDT men = Notino UK (ICE0004) + Galaxus CH (EAN 3605471700168) + Allbeauty title. "
          "Notes = majority of Notino UK, Galaxus CH and ScentVerdict (pepper, grapefruit, lime, anise, apple / freesia, orange blossom, rose / licorice, patchouli, sandalwood, cedar, musk); grapefruit + rose not on Notino. "
          "2001 = ScentVerdict + Moodnose. Oriental family = Notino; aromatic/spicy/woody wording from note list – family not confirmed by 2 sources. Scentia lists a newer 'Effusion For Him' (EAN 8057714450531) with different notes – not this product. Men = supplier + sources.",
     seo_t="Iceberg Effusion Man Eau de Toilette 75ml – Men's Spicy Woody",
     seo_d="Shop Iceberg Effusion Man 75ml Eau de Toilette for men. A fresh, spicy woody scent with black pepper, anise, licorice and cedar. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Woody"], fr=["Spicy", "Woody", "Citrus"], pname="Effusion Man", status="needs-review", **EDT)

# ---------------------------------------------------------------- 3 Effusion Woman EDT 75ml
frag(bc="3605471700199", vendor=IB, title="Iceberg Effusion Woman Eau de Toilette 75ml", gender="Women", size="75", price="20.49", qty=4,
     pyr=[("Top", "Grapefruit, Passion Fruit, Kiwi"), ("Heart", "Freesia, Rose, Violet, Nutmeg, Cardamom"), ("Base", "Sandalwood, Cedar, Vanilla, Musk")],
     family="Floral · Fruity · Woody", best_for="Daytime, holidays and relaxed outings – spring and summer especially",
     hook="A bright, juicy floral for women – passion fruit and kiwi over rose and violet, resting on creamy sandalwood and vanilla.",
     opening="Iceberg Effusion Woman Eau de Toilette 75ml is a fruity floral fragrance for women, the feminine partner to Effusion Man, introduced in 2001. "
             "It opens with a zesty, exotic splash of grapefruit, passion fruit and kiwi. "
             "The heart turns floral with freesia, rose and violet, warmed by a subtle sprinkle of nutmeg and cardamom that keeps it from feeling sugary. "
             "It dries down softly on sandalwood, cedar, vanilla and musk for a smooth, comforting finish. "
             "As an eau de toilette, it is light and easy to wear from morning onwards.",
     love=[("Sunny and fruity", "exotic fruit notes give it a cheerful, holiday-ready feel."),
           ("Spice in the heart", "a touch of nutmeg and cardamom adds interest to the rose and violet bouquet."),
           ("Soft, cosy finish", "sandalwood and vanilla leave a gentle, warm trail."),
           ("Easy present", "a 75ml designer fragrance at a gift-friendly price.")],
     faqs=[("Is Effusion Woman very sweet?", "It is fruity rather than sugary – grapefruit keeps the opening fresh, and the spices and woods balance the passion fruit and vanilla."),
           ("Is it suitable for daytime and work?", "Yes. As a light eau de toilette with a fresh fruity opening, it suits daytime, work and relaxed weekends, especially in warmer months."),
           ("Is this the same as Effusion Man?", "No. They are a pair: Effusion Man is a peppery, woody men's scent, while Effusion Woman is a fruity floral with a soft woody-vanilla base.")],
     note="Barcode 3605471700199 not found online; stockfile also lists 8057714450203 = Galaxus CH (Iceberg Effusion Woman EDT 75ml) and 8057714450913. 75ml EDT women = Galaxus + Perfumania + Maison des Fragrances. "
          "Notes = Perfumania + ScentAdvice agree on grapefruit, passion fruit, kiwi / rose, violet, nutmeg, cardamom / cedar, sandalwood, vanilla, musk; freesia = Perfumania + Galaxus (Galaxus also guaiac, nutmeg in base). "
          "Maison des Fragrances gives a different pyramid (bergamot, mandarin...) – not used. 2001 = ScentAdvice + ScentVerdict URL. Floral = Galaxus + Perfumania. Women = supplier + sources.",
     seo_t="Iceberg Effusion Woman Eau de Toilette 75ml – Women's Fruity Floral",
     seo_d="Shop Iceberg Effusion Woman 75ml Eau de Toilette for women. A fruity floral with passion fruit, kiwi, rose and soft sandalwood. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Rose", "Sandalwood"], pname="Effusion Woman", **EDT)

# ---------------------------------------------------------------- 4 Twice Gold EDT 125ml (supplier: Women; retailers: men)
frag(bc="8057714450777", vendor=IB, title="Iceberg Twice Gold Eau de Toilette 125ml", gender="Women", size="125", price="25.49", qty=5,
     pyr=[("Top", "Black Pepper, Leather"), ("Heart", "Benzoin, Guaiac Wood, Tonka Bean"), ("Base", "Amber, Vanilla, Woody Notes")],
     family="Leather · Woody · Amber", best_for="Evenings, dinners and parties – autumn and winter especially",
     hook="A warm, golden leather scent – black pepper and smooth leather melting into tonka, benzoin and vanilla amber.",
     opening="Iceberg Twice Gold Eau de Toilette 125ml is a rich leather-amber fragrance from Iceberg's Twice collection, marketed by Iceberg for men and equally suited to women who love bold, warm scents. "
             "It opens with black pepper and a soft, smoky leather accord. "
             "The heart deepens with resinous benzoin, smoky guaiac wood and creamy tonka bean. "
             "It dries down on amber, vanilla and woods, which is where the 'Gold' comes through: a glowing, sweet-warm finish that softens the leather. "
             "As an eau de toilette, it offers a confident trail that is still easy to wear.",
     love=[("Golden warmth", "vanilla, amber and tonka give the leather a soft, luminous glow."),
           ("Made for evenings", "a seductive, cosy scent for dinners, parties and colder nights."),
           ("Big 125ml bottle", "plenty to wear through the season."),
           ("Bold gift idea", "ideal for someone who prefers warm, leathery scents to light florals.")],
     faqs=[("Is Twice Gold a men's or women's fragrance?", "Iceberg and most retailers market Twice Gold for men. Its leather, amber and vanilla blend can be worn by anyone who likes warm, rich scents."),
           ("What does Twice Gold smell like?", "Peppery leather to start, then smooth resins and tonka, finishing with a sweet, warm vanilla-amber and woods."),
           ("Is it suitable for daytime?", "It is best in the evening or in cooler weather; a light spray works for daytime if you enjoy warmer fragrances.")],
     note="NEEDS REVIEW – GENDER: supplier lists Women (kept per rule), but EAN 8057714450777 appears on Notino UK 'Twice Gold eau de toilette for men' 125ml (ICE00897, image path), and Fragrance Direct + Makeup.uk also sell Twice Gold 125ml EDT for men; no women's Twice Gold found. Description says it is marketed for men. Please confirm gender (likely Men). "
          "Notes = Notino UK + Makeup.uk (black pepper, leather / benzoin, guaiac, tonka / amber, vanilla, woody notes); Fragrance Direct lists the same notes untiered. Leather = Notino; woody amber = Fragrance Direct; oriental/woody = Makeup.uk.",
     seo_t="Iceberg Twice Gold Eau de Toilette 125ml – Leather Amber",
     seo_d="Shop Iceberg Twice Gold 125ml Eau de Toilette, a warm leather amber scent with black pepper, tonka bean, benzoin and vanilla. Free UK delivery over £40.",
     of=["Leather", "Woody", "Oriental"], fr=["Woody", "Vanilla", "Spicy"], pname="Twice Gold", status="needs-review", **EDT)

# ---------------------------------------------------------------- 5 Twice Pour Homme EDT 125ml
TPH_PYR = [("Top", "Lemon, Mint, Marigold, Yuzu"), ("Heart", "Lavender, Jasmine, Geranium, Thyme, Cinnamon, Clove, Tarragon"),
           ("Base", "Vetiver, Sandalwood, Amber, Musk, Vanilla, Patchouli")]
frag(bc="8057714450265", vendor=IB, title="Iceberg Twice Pour Homme Eau de Toilette 125ml", gender="Men", size="125", price="21.49", qty=5,
     pyr=TPH_PYR,
     family="Aromatic · Fougère · Spicy", best_for="Everyday wear and the office – spring through autumn",
     hook="A classic aromatic fougère for men – zesty lemon, yuzu and mint over lavender and spice, with a warm vetiver base.",
     opening="Iceberg Twice Pour Homme Eau de Toilette 125ml is the men's half of Iceberg's Twice pairing, a much-loved aromatic fragrance first launched in 1995. "
             "It opens bright and herbal with lemon, yuzu, cool mint and marigold. "
             "The heart is a rich aromatic blend of lavender, geranium, thyme and tarragon, touched with jasmine and warmed by cinnamon and clove. "
             "It settles into a smooth base of vetiver, sandalwood, patchouli, amber, musk and vanilla that gives the freshness a soft, slightly powdery depth. "
             "As an eau de toilette, it gives a fresh, reliable presence for daily wear.",
     love=[("A 90s favourite", "a classic Iceberg fougère that has stayed popular for decades."),
           ("Fresh with depth", "citrus and herbs on top, with spice and woods that keep it interesting."),
           ("Large 125ml bottle", "excellent value for a signature everyday scent."),
           ("Reliable gift", "a safe, likeable choice for fathers, partners and friends.")],
     faqs=[("What type of fragrance is Twice Pour Homme?", "It is an aromatic fougère – fresh citrus and herbs, a lavender and spice heart, and a warm woody base."),
           ("Is it good for the office?", "Yes. Its clean, herbal freshness is polished and not overpowering, so it works well for work and everyday wear."),
           ("Is there a women's version?", "Yes. Twice Pour Homme was created to pair with Iceberg Twice for women, and the range now includes other editions such as Twice Rosa and Twice Nero.")],
     note="Barcode 8057714450265 not found online (stockfile also lists 8057714451262); Galaxus CH lists the same 125ml EDT under 8002135146327 (older code). 125ml EDT men = Galaxus + Makeup.uk + Notino + Fragrance Direct titles. "
          "Notes = Galaxus CH + Makeup.uk (lemon, mint, marigold, yuzu / lavender, jasmine, geranium, thyme, cinnamon, clove, tarragon / vetiver, sandalwood, amber, musk, vanilla, patchouli; Makeup.uk also laurel + nutmeg leaves, left out). "
          "1995 = Galaxus + Makeup.uk + Parfumo. Fougère = Makeup.uk + Cosmetify; aromatic/spicy = Galaxus + Parfumo tags. Men = supplier + sources.",
     seo_t="Iceberg Twice Pour Homme Eau de Toilette 125ml – Men's Fougère",
     seo_d="Shop Iceberg Twice Pour Homme 125ml Eau de Toilette for men. A classic aromatic fougère with lemon, mint, lavender and vetiver. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Spicy"], fr=["Citrus", "Lavender", "Spicy", "Woody"], pname="Twice Pour Homme", **EDT)

# ---------------------------------------------------------------- 6 Twice Pour Homme Gift Set (125ml EDT + 100ml Shower Gel)
frag(bc="8057714450425", vendor=IB, title="Iceberg Twice Pour Homme Eau de Toilette 125ml Gift Set with Shower Gel", gender="Men", size="125", price="24.49", qty=5,
     pyr=TPH_PYR,
     family="Aromatic · Fougère · Spicy", best_for="Everyday wear – and Christmas, birthday or Father's Day gifting",
     hook="A ready-to-give pairing of Iceberg's herbal-citrus fougère and a matching shower gel – lemon, lavender and vetiver from shower to spray.",
     opening="The Iceberg Twice Pour Homme Gift Set for men combines a full 125ml Twice Pour Homme Eau de Toilette with a 100ml shower gel. "
             "The fragrance, a fresh aromatic fougère from 1995, opens on lemon, yuzu and mint, moves into a herbal heart of lavender, thyme and tarragon with a little cinnamon and clove, and ends warm with vetiver, sandalwood and amber. "
             "Starting the day with the shower gel and finishing with a spritz of the eau de toilette layers the scent, so it feels more rounded on the skin.",
     extra_blocks=[("What's Inside", ul(["Iceberg Twice Pour Homme Eau de Toilette spray, 125ml",
                                         "Iceberg Twice Pour Homme shower gel, 100ml"]))],
     love=[("Shower-to-spray routine", "use the shower gel first and the eau de toilette after for a fuller, more lasting scent."),
           ("Full-size fragrance", "the set includes the large 125ml bottle, not a travel size."),
           ("Gift-ready", "a neat two-piece set that takes the guesswork out of buying for him.")],
     faqs=[("What is in the Twice Pour Homme Gift Set?", "A 125ml Twice Pour Homme Eau de Toilette spray and a 100ml shower gel."),
           ("Does the shower gel smell like the fragrance?", "It is part of the Twice Pour Homme set and is designed to go with the eau de toilette, so the two can be used together as a routine."),
           ("Who would enjoy this set?", "Men who like fresh, herbal and slightly spicy scents – it makes an easy gift for Christmas, birthdays or Father's Day.")],
     note="EAN 8057714450425 = Galaxus DE (Twice Pour Homme set: 125ml EDT + 100ml shower gel). Contents 125ml EDT + 100ml shower gel = Galaxus + Superdrug mp-00043441 (EAN 3605473171256, older) + Cosmetify. "
          "Notes as Twice Pour Homme EDT (Galaxus CH + Makeup.uk); Cosmetify set description confirms citrus/mint, lavender/thyme, sandalwood/vetiver. Shower gel scent match not stated explicitly – kept general. Men = supplier + sources.",
     seo_t="Iceberg Twice Pour Homme Eau de Toilette 125ml Gift Set – Men's",
     seo_d="Shop the Iceberg Twice Pour Homme gift set for men: 125ml Eau de Toilette and 100ml shower gel. A fresh aromatic fougère. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Spicy"], fr=["Citrus", "Lavender", "Spicy", "Woody"], pname="Twice Pour Homme Gift Set",
     volume="125ml / 4.2 fl oz Eau de Toilette + 100ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 7 Twice Rosa Gift Set (125ml EDT + 100ml Body Lotion)
frag(bc="8057714450395", vendor=IB, title="Iceberg Twice Rosa Eau de Toilette 125ml Gift Set with Body Lotion", gender="Women", size="125", price="28.99", qty=5,
     pyr=[("Top", "Pink Grapefruit, Red Currant"), ("Heart", "Carrot Seed, Jasmine"), ("Base", "Cedar, Ambrette")],
     family="Floral · Woody · Musky", best_for="Daytime, work and evenings out – and birthday or Christmas gifting",
     hook="A fresh, rosy-pink floral set – pink grapefruit and red currant over jasmine and cedar, with a matching body lotion.",
     opening="The Iceberg Twice Rosa Gift Set for women pairs a 125ml Twice Rosa Eau de Toilette with a 100ml body lotion. "
             "Twice Rosa, created in 2021 by perfumer Ilias Ermenidis, opens with sparkling pink grapefruit and tart red currant. "
             "Its heart combines jasmine with earthy, slightly powdery carrot seed, and it dries down on clean cedar and soft, musky ambrette. "
             "Smoothing on the lotion before spraying helps the fragrance sit softly on moisturised skin and linger a little longer.",
     extra_blocks=[("What's Inside", ul(["Iceberg Twice Rosa Eau de Toilette spray, 125ml",
                                         "Iceberg Twice Rosa body lotion, 100ml"]))],
     love=[("Layer for longer wear", "lotion first, then the eau de toilette, for a softer and more lasting veil."),
           ("Fresh but feminine", "juicy citrus and berries with a clean, musky woody finish that works from day to evening."),
           ("Full 125ml bottle", "a generous full-size fragrance plus a pampering lotion."),
           ("A pretty present", "an easy, affordable gift for birthdays, Christmas or Mother's Day.")],
     faqs=[("What is in the Twice Rosa Gift Set?", "A 125ml Twice Rosa Eau de Toilette spray and a 100ml body lotion."),
           ("Does Twice Rosa smell of roses?", "Rose is not among its listed notes. Twice Rosa is built around pink grapefruit and red currant on top, jasmine and carrot seed in the heart, and cedar with ambrette at the base."),
           ("How should I use the body lotion?", "Massage it into clean skin after showering, then spray the eau de toilette on pulse points to layer the scent.")],
     note="EAN 8057714450395 = Welzo (Twice Rosa 2-piece set, EDT 125ml + body lotion 100ml). Contents = Welzo + Cosmetify + MyPerfumeShop + FirstCry titles. "
          "Notes = The Beauty Store + ScentAdvice (+ ScentVerdict, Welzo partly): pink grapefruit, red currant / carrot seed, jasmine / cedar, ambrette; musk only Beauty Store + Welzo (ambrette is a musky note, so 'musky' family kept). MyPerfumeShop gives a different generic pyramid – not used. "
          "2021 + perfumer Ilias Ermenidis = Beauty Store + ScentAdvice + ScentVerdict. Woody floral musk = Beauty Store. Women = supplier + sources.",
     seo_t="Iceberg Twice Rosa Eau de Toilette 125ml Gift Set – Women's",
     seo_d="Shop the Iceberg Twice Rosa gift set for women: 125ml Eau de Toilette and 100ml body lotion. A fresh grapefruit and jasmine EDT. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Jasmine", "Citrus", "Fruity"], pname="Twice Rosa Gift Set",
     volume="125ml / 4.2 fl oz Eau de Toilette + 100ml Body Lotion", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
