import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e02"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

M = "Montale"

# ---------------------------------------------------------------- 1 Oudmazing 100ml
frag(bc="3760260450386", vendor=M, title="Montale Oudmazing Eau de Parfum 100ml", gender="Unisex", size="100", price="78.99", qty=1,
     pyr=[("Top", "Oud, Orange, Bergamot, Pear, Fig, Saffron"), ("Heart", "Iris, Jasmine, Patchouli"),
          ("Base", "Leather, Vanilla, Grape, Guaiac Wood, White Musk")],
     family="Oriental · Woody · Fruity", best_for="Evenings, nights out and special occasions – autumn and winter especially",
     hook="A bold, fruit-kissed oud – juicy pear and fig wrapped in smoky agarwood, iris and a soft leather-vanilla trail.",
     opening="Montale Oudmazing Eau de Parfum 100ml is a unisex oriental oud from the Paris niche house, made for anyone who loves a fragrance with real presence. "
             "It opens on a surprising contrast: bright orange, bergamot and a touch of saffron sit alongside ripe pear and fig, while oud is there from the very first spray. "
             "As it settles, iris and jasmine bring a smooth, slightly powdery floral side, grounded by earthy patchouli. "
             "The drydown is warm and enveloping – leather, vanilla, grape and guaiac wood melting into white musk. "
             "The oud of the name is never hidden: it runs through the whole composition, softened by fruit at the start and by vanilla and musk at the end, so it reads deep and smoky rather than harsh. "
             "As an eau de parfum, it is rich and long-wearing with a noticeable trail.",
     love=[("Oud with a fruity twist", "pear and fig make the agarwood feel juicy and modern instead of dark and austere."),
           ("Big, confident trail", "a generous niche-style projection that suits evenings and colder weather."),
           ("Shareable by design", "a unisex composition that sits equally well on any skin."),
           ("Generous 100ml", "the larger size of this Montale oud, ideal if it becomes your signature.")],
     faqs=[("Is Oudmazing a heavy oud?", "It is rich, but the fruity opening and the vanilla-musk base keep it rounded and wearable. Those new to oud often find it easier than a pure, smoky oud."),
           ("How does Oudmazing compare with the 50ml?", "It is the same eau de parfum; the 100ml simply offers a better amount for anyone who plans to wear it often."),
           ("When is the best time to wear it?", "It shines in the evening and in autumn and winter, when its leathery, warm depth has room to develop.")],
     note="Notes = montaleparfums.com (Oudmazing page: orange, bergamot, pear, fig, saffron, oud / orris, jasmine, patchouli leaves / leather, vanilla, grape, guaiacwood, white musk) + Notino UK MNT2187 (same minus saffron/guaiac) + Parfumdreams 95774 (same incl. saffron/guaiac in detailed list). "
          "Oriental = Montale breadcrumb + Parfumdreams; woody = Notino + Parfumdreams (woody-fruity). EDP 100ml = Montale + Notino + Parfumdreams + TJ Hughes title. Unisex = supplier + Notino + Parfumo. "
          "No EAN match found online for 3760260450386. Parfumo shows a different, sparse note list (ignored). Another size (50ml) already exists as draft 16162882650452 – not a duplicate.",
     seo_t="Montale Oudmazing Eau de Parfum 100ml – Unisex Oriental Oud",
     seo_d="Shop Montale Oudmazing 100ml Eau de Parfum, unisex. A smoky oriental oud with pear, fig, iris, leather and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Fruity", "Leather"], fr=["Woody", "Fruity", "Vanilla", "Oriental"], pname="Oudmazing Eau de Parfum")

# ---------------------------------------------------------------- 2 Rose Night 100ml
frag(bc="3760260451550", vendor=M, title="Montale Rose Night Eau de Parfum 100ml", gender="Unisex", size="100", price="75.49", qty=1,
     pyr=[("Top", "Rose"), ("Heart", "Rose"), ("Base", "Patchouli, Amber, White Musk")],
     family="Floral · Amber", best_for="Romantic evenings, dinners and date nights – autumn and winter especially",
     hook="A dark, velvety after-hours rose – lush petals deepened by earthy patchouli, warm amber and soft white musk.",
     opening="Montale Rose Night Eau de Parfum 100ml is a unisex rose fragrance that turns the classic flower into something richer and more nocturnal. "
             "It opens with fresh, green-tinged rose, then the heart blooms into a full, opulent rose that becomes the centre of the scent. "
             "Patchouli gives it an earthy shadow, and the drydown settles on warm amber and white musk for a smooth, sensual skin finish. "
             "That is how the 'Night' comes through: rather than a light, dewy daytime rose, this is a deeper, darker rose built for after dark. "
             "As an eau de parfum, it wears with lasting warmth and a lingering trail.",
     love=[("A rose with depth", "patchouli and amber give the flower a rich, grown-up character instead of a soapy freshness."),
           ("Made for evenings", "warm, sensual and romantic – a natural choice for dinners and date nights."),
           ("Not just for women", "a unisex rose that suits anyone who enjoys a bold floral."),
           ("A memorable gift", "a 100ml niche fragrance for the true rose lover.")],
     faqs=[("Is Rose Night a fresh or a dark rose?", "Darker and warmer. It starts with a fresh rose lift, but patchouli, amber and musk quickly take it into a deep, evening-ready direction."),
           ("Can men wear Rose Night?", "Yes. It is a unisex fragrance, and the earthy patchouli base gives the rose a more balanced, shareable feel."),
           ("Is it suitable for the office?", "It is quite rich, so one light spray works best for daytime; it really comes into its own in the evening.")],
     note="Notes: Montale site (top rose leaves / heart rose, patchouli / base amber, white musk), Notino UK MNT1646 (top rose petals / heart rose / base patchouli, amber, white musk), Parfumdreams 95779 (top rose / heart rose / base amber, musk, patchouli) – majority tiers used; patchouli tier differs on the Montale site. "
          "Origin word 'Bulgarian' (Notino/Parfumdreams) left out. Floral = Montale + Parfumdreams; amber/oriental floral = Notino. EDP 100ml = Montale + Notino + Parfumdreams. Unisex = supplier + Notino + Parfumo. "
          "EAN 3760260451550 = web search hit on encapturestore.com 'Montale Rose Night EDP U 100 ml' (page not opened). Parfumo pyramid looked unrelated (ignored).",
     seo_t="Montale Rose Night Eau de Parfum 100ml – Unisex Floral Amber",
     seo_d="Shop Montale Rose Night 100ml Eau de Parfum, unisex. A dark, romantic rose fragrance with patchouli, amber and white musk. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Musky"], fr=["Rose", "Floral", "Oriental"], pname="Rose Night Eau de Parfum")

# ---------------------------------------------------------------- 3 Soleil de Capri 100ml
frag(bc="3760260453332", vendor=M, title="Montale Soleil de Capri Eau de Parfum 100ml", gender="Unisex", size="100", price="68.49", qty=1,
     pyr=[("Top", "Grapefruit, Citrus Fruits, Kumquat"), ("Heart", "White Flowers"), ("Base", "Musk, Spices")],
     family="Citrus · Fruity · Floral", best_for="Daytime, holidays and warm weather – spring and summer especially",
     hook="A sun-drenched Mediterranean citrus – sparkling grapefruit and kumquat over white flowers and a softly spiced musk.",
     opening="Montale Soleil de Capri Eau de Parfum 100ml is a bright, unisex citrus fragrance inspired by the Italian island of Capri. "
             "It bursts open with zesty grapefruit, mixed citrus fruits and tangy kumquat, giving an instant feeling of sunshine and energy. "
             "A light heart of white flowers keeps it fresh and luminous rather than sharp. "
             "It settles on a clean musk warmed by a gentle touch of spice, so the brightness lingers softly on the skin. "
             "The 'Soleil' of the name is captured in that sunny, juicy opening – a Mediterranean holiday mood in a bottle. "
             "As an eau de parfum, it has more staying power than a typical summer cologne.",
     love=[("Holiday in a spray", "a zesty, uplifting citrus that brings a Mediterranean feel to any day."),
           ("Fresh but lasting", "an eau de parfum strength citrus, so the sunshine does not vanish after an hour."),
           ("Effortlessly unisex", "clean, bright and easy for anyone to wear."),
           ("Perfect warm-weather signature", "a generous 100ml for daily spritzing through spring and summer.")],
     faqs=[("What does Soleil de Capri smell like?", "Like a sunny Italian morning: juicy grapefruit and kumquat first, then soft white flowers and a clean, lightly spiced musk."),
           ("Is it only for summer?", "It is at its best in warm weather, but its bright, clean character also lifts grey days and works well for the office all year."),
           ("Is it a typical heavy Montale fragrance?", "No. Montale is known for rich ouds and ambers, but Soleil de Capri is one of the house's lighter, fresher scents.")],
     note="Notes: Notino UK MNT1522 (grapefruit, citrus fruit, kumquat / white flowers / musk, spices) + FragranceX 518258 (grapefruit, citruses, kumquat / jasmine / white musk, spices) + Parfumdreams 95803 (citrus fruit, grapefruit, kumquat, pear / blossoms, peach, spices / amber, cedar, musk) + Montale site description (citrus, kumquat, white flowers, musk, Mediterranean spices). "
          "Montale site's structured list differs (lemon, lime, apple, pear / jasmine, violet, cinnamon, peach / amber, cedarwood, musk) – the agreed notes were used; doubt noted. Citrus/fruity/floral = Notino + FragranceX + Parfumdreams + Montale (Fruity). "
          "EDP 100ml = Montale + Notino + Parfumdreams. Unisex = supplier + Notino + Parfumdreams (FragranceX lists women). 2007 only on FragranceX – left out. "
          "EAN 3760260453332 = web search hit only (no page confirmed). Montale site shows it temporarily unavailable.",
     seo_t="Montale Soleil de Capri Eau de Parfum 100ml – Unisex Citrus",
     seo_d="Shop Montale Soleil de Capri 100ml Eau de Parfum, unisex. A sunny citrus with grapefruit, kumquat, white flowers and musk. Free UK delivery over £40.",
     of=["Citrus", "Fruity", "Floral"], fr=["Citrus", "Fruity", "Floral", "Fresh"], pname="Soleil de Capri Eau de Parfum")

# ---------------------------------------------------------------- 4 Sweet Oriental Dream 100ml
frag(bc="3760260453424", vendor=M, title="Montale Sweet Oriental Dream Eau de Parfum 100ml", gender="Unisex", size="100", price="69.99", qty=1,
     pyr=[("Heart", "Honey"), ("Base", "Vanilla")],
     family="Oriental · Gourmand · Floral", best_for="Cosy evenings, gifting and cold days – autumn and winter especially",
     hook="A sweet, sumptuous oriental treat – rose and almond drizzled with honey and settled on a creamy vanilla base.",
     opening="Montale Sweet Oriental Dream Eau de Parfum 100ml is a unisex gourmand-oriental that feels like a box of rose-scented sweets from a Middle Eastern bazaar. "
             "Rose and almond come together early on, giving it a soft, nutty floral sweetness. "
             "Golden honey then deepens the heart, making the scent rich and syrupy. "
             "It dries down on smooth vanilla, warm and comforting on the skin. "
             "The 'Sweet Oriental' in the name is exactly what it delivers: a dessert-like, powdery sweetness with the warmth of a classic oriental. "
             "As an eau de parfum, it lasts well and leaves a cosy, sugared trail.",
     love=[("Pure indulgence", "a rose-and-honey sweetness that is comforting rather than cloying."),
           ("Cosy and enveloping", "the creamy vanilla drydown makes it a favourite for cold-weather days and evenings."),
           ("A unisex gourmand", "sweet without being girly, so it suits anyone with a sweet tooth."),
           ("Great for gifting", "a crowd-pleasing niche fragrance in a generous 100ml bottle.")],
     faqs=[("Does Sweet Oriental Dream smell like Turkish delight?", "Many people describe it that way: the blend of rose, almond, honey and vanilla gives it a soft, confection-like sweetness."),
           ("Is it too sweet for men?", "It is sweet, but it is designed as a unisex fragrance and its warm oriental character wears well on anyone who enjoys gourmand scents."),
           ("How much should I apply?", "Two or three sprays are plenty – it is a rich eau de parfum, so a light hand keeps the sweetness balanced.")],
     note="Notes rose, almond, honey, vanilla = Notino UK MNT1873 (unsorted) + Parfumo (top rose / heart almond, honey / base vanilla) + Parfumdreams 95806 (top almond / heart honey, rose absolue / base vanilla). "
          "Top/heart placement of rose and almond disagrees, so only agreed tiers shown in Fragrance Notes (heart honey, base vanilla); rose and almond described in text. Perfume.com lists an unrelated pyramid (bergamot, oud, sandalwood…) – ignored. "
          "Turkish delight (lokum) = Parfumdreams marketing text; phrased as 'many people describe it'. Oriental = Notino + Parfumdreams + Parfumo; gourmand = Parfumo + Parfumdreams. "
          "EDP 100ml = Parfumdreams + Notino (100ml listed, unavailable). Unisex = supplier + Notino + Parfumo + Parfumdreams. EAN 3760260453424 = web search hit encapturestore.com 'Montale Sweet Oriental Dream EDP U 100 ml'.",
     seo_t="Montale Sweet Oriental Dream Eau de Parfum 100ml – Unisex",
     seo_d="Shop Montale Sweet Oriental Dream 100ml Eau de Parfum, unisex. A sweet oriental gourmand of rose, almond, honey and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand", "Floral"], fr=["Vanilla", "Rose", "Oriental"], pname="Sweet Oriental Dream Eau de Parfum")

# ---------------------------------------------------------------- 5 Vanilla Extasy 100ml
frag(bc="3760260453509", vendor=M, title="Montale Vanilla Extasy Eau de Parfum 100ml", gender="Women", size="100", price="73.99", qty=1,
     pyr=[("Top", "Bergamot, Peach, Apricot"), ("Heart", "Lavender, Jasmine, Ylang-Ylang"), ("Base", "Sandalwood, Vanilla, Benzoin, Amber, Musk")],
     family="Gourmand · Fruity · Floral", best_for="Evenings, cosy weekends and gifting – autumn and winter especially",
     hook="A creamy, sun-ripened vanilla – juicy apricot and peach over ylang-ylang and jasmine, resting on sandalwood and benzoin.",
     opening="Montale Vanilla Extasy Eau de Parfum 100ml is a warm, enveloping gourmand fragrance for women, built around a rich, creamy vanilla. "
             "It opens with a soft, fruity glow of apricot and peach, brightened by bergamot. "
             "The heart turns floral and smooth with jasmine and ylang-ylang, while a hint of lavender keeps it from becoming too sugary. "
             "It dries down on vanilla, sandalwood, benzoin, amber and musk. "
             "The 'Vanilla' of the name is the star of that drydown – warm, resinous and milky – while the fruit and flowers give the 'Extasy': a lush, almost sun-warmed sweetness. "
             "As an eau de parfum, it is lasting and leaves a soft, sensual trail.",
     love=[("Vanilla with a fruity glow", "apricot and peach make the vanilla feel juicy and radiant rather than plain."),
           ("Soft and sensual", "creamy woods and resins give it a cosy, skin-close warmth."),
           ("Evening to weekend", "rich enough for nights out but comforting enough for lazy weekends."),
           ("A lovely present", "a generous 100ml for anyone who adores vanilla fragrances.")],
     faqs=[("Is Vanilla Extasy a simple vanilla?", "No. Vanilla leads the drydown, but apricot, peach, jasmine and ylang-ylang give it a fruity-floral richness that sets it apart from a single-note vanilla."),
           ("Is it very sweet?", "It is sweet and creamy, but lavender, sandalwood and benzoin add balance, so it feels warm and polished rather than sugary."),
           ("Is it good for daytime?", "A light application works for the day, though its warm, enveloping character is at its best in the evening and cooler months.")],
     note="Notes = montaleparfums.com Vanilla Extasy page (bergamot, peach, apricot / lavender, jasmine, ylang-ylang / sandalwood, vanilla, benzoin, amber, musk) + Parfumdreams 992015 (identical pyramid) + Notino UK MNT1479 (apricot, vanilla, ylang-ylang, benzoin, jasmine, sandalwood – unsorted). "
          "Gourmand = Montale + Parfumdreams; oriental vanilla = Notino. EDP 100ml = Montale + Notino + Parfumdreams. Women = supplier + Notino (some retailers market it as unisex). "
          "EAN 3760260453509 – no page confirmed online.",
     seo_t="Montale Vanilla Extasy Eau de Parfum 100ml – Women's Gourmand",
     seo_d="Shop Montale Vanilla Extasy 100ml Eau de Parfum for women. A creamy gourmand vanilla with apricot, ylang-ylang and sandalwood. Free UK delivery over £40.",
     of=["Gourmand", "Fruity", "Floral"], fr=["Vanilla", "Fruity", "Sandalwood", "Jasmine"], pname="Vanilla Extasy Eau de Parfum")

# ---------------------------------------------------------------- 6 Wild Pears 100ml
frag(bc="3760260453745", vendor=M, title="Montale Wild Pears Eau de Parfum 100ml", gender="Unisex", size="100", price="63.49", qty=1,
     pyr=[("Top", "Pear, Bergamot"), ("Heart", "Lily of the Valley, Carnation"), ("Base", "Sandalwood, Vanilla, Musk")],
     family="Fruity · Floral · Sweet", best_for="Daytime, work and relaxed weekends – spring and summer especially",
     hook="A juicy, dew-fresh pear fragrance – crisp pear and bergamot, airy lily of the valley and a soft vanilla-sandalwood finish.",
     opening="Montale Wild Pears Eau de Parfum 100ml is a unisex fruity fragrance that captures the freshness of pear picked at dawn. "
             "It opens juicy and crisp, with ripe pear lifted by sparkling bergamot. "
             "The heart turns delicately floral with lily of the valley and a slightly spicy touch of carnation. "
             "It settles on creamy sandalwood, vanilla and musk for a soft, smooth finish. "
             "The 'Wild Pears' of the name is clear from the first spray: the pear stays bright and natural rather than candy-sweet, carried through to a gentle, warm base. "
             "As an eau de parfum, it lasts comfortably through the day.",
     love=[("Crisp, natural pear", "a fresh, juicy fruit note that feels clean rather than sugary."),
           ("Light enough for every day", "an easy, cheerful scent for work, weekends and warmer weather."),
           ("Smooth finish", "sandalwood and vanilla give the fruit a soft, comforting landing."),
           ("Unisex and versatile", "fresh and uplifting for anyone, making it an easy gift.")],
     faqs=[("What does Wild Pears smell like?", "Fresh and juicy: crisp pear and bergamot first, a light floral heart of lily of the valley and carnation, then a soft, creamy sandalwood-vanilla finish."),
           ("Is it a sweet fragrance?", "It is gently sweet from the pear and vanilla, but the bergamot and florals keep it fresh and light."),
           ("Is Wild Pears an oud fragrance?", "No. Some retailers file it under Montale's oud range, but it is a fruity floral with a creamy sandalwood base and no oud in its listed notes.")],
     note="Notes = Notino UK MNT1527 (bergamot, pear / carnation, lily of the valley / musk, sandalwood, vanilla) + Parfumdreams 992019 structured list (pear, bergamot / lily of the valley, carnation / sandalwood, vanilla, musk) + Montale site long description (bergamot, lily of the valley, carnation, sandalwood, vanilla, white musk). "
          "Montale site's structured list differs (lemon, orange, pear / rose, jasmine, patchouli leaves / vanilla, white musk) – majority used; doubt noted. 'Pear plucked at dawn' = Montale site. Fruity = Montale + Notino + Parfumdreams; sweet = Parfumdreams. "
          "EDP 100ml = Montale + Notino + Parfumdreams. Unisex = supplier + Notino. EAN 3760260453745 = eprice.it 'Montale Wild Pears EDP Spray 3.3 Oz' (search result). Parfumdreams files it under 'Oud' category – FAQ explains.",
     seo_t="Montale Wild Pears Eau de Parfum 100ml – Unisex Fruity Floral",
     seo_d="Shop Montale Wild Pears 100ml Eau de Parfum, unisex. A juicy fruity floral with pear, bergamot, lily of the valley and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Musky"], fr=["Fruity", "Floral", "Sandalwood", "Vanilla"], pname="Wild Pears Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
