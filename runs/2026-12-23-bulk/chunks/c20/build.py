import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
SF, VX = "Salvatore Ferragamo", "Victorinox"

# ---------------------------------------------------------------- 1 Rayhaan Crimson EDP 100ml
frag(bc="6297001571057", vendor="Rayhaan", title="Rayhaan Crimson Eau de Parfum 100ml", gender="Men", size="100", price="35.49", qty=1,
     pyr=[("Top", "Cinnamon, Cardamom, Pink Pepper"), ("Heart", "Patchouli"), ("Base", "Benzoin, Vanilla, Tonka Bean")],
     family="Amber · Spicy · Gourmand", best_for="Evenings, nights out and special occasions – autumn and winter especially",
     hook="A warm, glowing spice scent – cinnamon and cardamom over earthy patchouli and a creamy vanilla-tonka trail.",
     opening="Rayhaan Crimson Eau de Parfum 100ml is a rich, spicy men's fragrance with a sweet, resinous heart. "
             "It opens boldly with cinnamon, cardamom and a bright crack of pink pepper. "
             "As it settles, patchouli brings an earthy, slightly dark depth that keeps the spice grounded. "
             "The dry-down turns smooth and cosy with benzoin, vanilla and tonka bean, leaving a creamy, gently resinous warmth – the deep, fireside colour its name suggests. "
             "As an eau de parfum, it is made for a confident presence that carries well into the evening.",
     love=[("Spice with a soft centre", "the fiery cinnamon-and-pepper opening melts into a comforting vanilla sweetness rather than staying sharp."),
           ("Built for cold weather", "its warm, enveloping character comes into its own on chilly evenings and winter nights."),
           ("Evening confidence", "a scent with real presence for dinners, dates and occasions when you want to be noticed."),
           ("Great value", "a full 100ml eau de parfum with the depth of far pricier spicy-amber fragrances.")],
     faqs=[("Is Rayhaan Crimson sweet or spicy?", "Both. It starts noticeably spicy with cinnamon, cardamom and pink pepper, then becomes sweeter and creamier as the vanilla, tonka and benzoin come through."),
           ("Is it suitable for daytime wear?", "It can be worn by day in cooler months with a light hand, but its warm, rich style suits evenings and colder weather best."),
           ("Could a woman wear Crimson?", "It is sold as a men's fragrance, but warm spice-and-vanilla scents like this are often enjoyed by anyone who likes cosy, amber fragrances.")],
     note="Barcode 6297001571057 from supplier stockfile (not found indexed online). EDP 100ml = Justmylook + Notino UK + Intense Oud. "
          "Notes = Justmylook + Notino UK + Intense Oud (cinnamon, cardamom, pink pepper / patchouli / benzoin, vanilla, tonka); heliotropin in heart only on Justmylook – left out. "
          "Oriental spicy = Notino; amber gourmand = Intense Oud; cold weather/evening = Notino + Intense Oud. Men = supplier + Notino + Justmylook (Intense Oud/Friday Charm say unisex).",
     seo_t="Rayhaan Crimson Eau de Parfum 100ml – Men's Spicy Amber",
     seo_d="Shop Rayhaan Crimson 100ml Eau de Parfum for men. A warm spicy amber with cinnamon, cardamom, patchouli and vanilla. Free UK delivery over £40.",
     of=["Spicy", "Oriental", "Gourmand"], fr=["Spicy", "Vanilla", "Oriental"], pname="Crimson Eau de Parfum")

# ---------------------------------------------------------------- 2 Rochas Audace EDP 90ml
frag(bc="3386460153867", vendor="Rochas", title="Rochas Audace Eau de Parfum 90ml", gender="Women", size="90", price="55.49", qty=4,
     pyr=[("Top", "Raspberry, Mandarin, Pink Pepper"), ("Heart", "Tuberose, Orange Blossom, Rose"), ("Base", "Tonka Bean, Sandalwood, Musk")],
     family="Amber · Floral · Gourmand", best_for="Evenings, celebrations and statement moments – autumn and winter especially",
     hook="A daring floral gourmand – juicy raspberry and pink pepper, a lush tuberose heart and a creamy tonka-sandalwood finish.",
     opening="Rochas Audace Eau de Parfum 90ml is a bold women's fragrance launched by Rochas in 2025, built as an ambery floral gourmand. "
             "It opens with ripe raspberry and mandarin, given a lively edge by pink pepper. "
             "The heart is a generous white-floral bouquet of tuberose and orange blossom, rounded by rose. "
             "It dries down on tonka bean, creamy sandalwood and musk, giving a soft, sweet and enveloping trail. "
             "True to its name – 'audace' means daring in French – it pairs an unapologetic tuberose with gourmand warmth for a confident, modern femininity.",
     love=[("Unapologetically bold", "a statement tuberose that is meant to be noticed, softened by sweet tonka and sandalwood."),
           ("Fruity sparkle", "raspberry and pink pepper give the opening a playful, modern energy."),
           ("A recent Rochas launch", "a 2025 fragrance that brings a new, confident signature to the house."),
           ("Generous 90ml", "the larger size of the eau de parfum, ideal for a scent you plan to wear often.")],
     faqs=[("What does Rochas Audace smell like?", "Sweet, floral and warm: juicy red fruit with a peppery spark, a rich tuberose and orange-blossom heart, and a creamy tonka and sandalwood base."),
           ("Is Audace a heavy fragrance?", "It is a full-bodied eau de parfum with white flowers and gourmand notes, so it has presence; one or two sprays is usually enough, especially in warm weather."),
           ("Is there more than one version of Audace?", "Yes. This is the original Audace Eau de Parfum; Rochas has also released Audace Le Parfum, which is a separate fragrance.")],
     note="EAN 3386460153867 = Galaxus CH (Audace EDP 90ml) + Proshop NL (Audace EDP 90ml, EAN 3386460153867). (Tendance-parfums image filenames show this number on its 60ml photos – Galaxus + Proshop both say 90ml, used.) "
          "Notes = Tendance-parfums + Proshop + NST (raspberry, mandarin, pink pepper / tuberose, orange blossom, rose / tonka, sandalwood, musk). "
          "Ambery floral gourmand = Tendance + Proshop + NST. 2025 = Tendance + NST. Le Parfum version = Tendance + Sephora FR listing. Perfumer and bottle not confirmed by 2 sources – left out. Women = supplier + sources.",
     seo_t="Rochas Audace Eau de Parfum 90ml – Women's Floral Gourmand",
     seo_d="Shop Rochas Audace 90ml Eau de Parfum for women. A daring floral gourmand with raspberry, tuberose, orange blossom and tonka. Free UK delivery over £40.",
     of=["Floral", "Gourmand", "Oriental"], fr=["Floral", "Fruity", "Rose"], pname="Audace Eau de Parfum")

# ---------------------------------------------------------------- 3 Ferragamo Incanto EDP 100ml
frag(bc="8032529110542", vendor=SF, title="Salvatore Ferragamo Incanto Eau de Parfum 100ml", gender="Women", size="100", price="26.49", qty=5,
     pyr=[("Top", "Plum, Peach"), ("Heart", "Peony, Jasmine, Red Lily"), ("Base", "Sandalwood, Amber, White Musk")],
     family="Floral · Fruity", best_for="Daytime, work and special occasions – all year round",
     hook="A graceful fruity floral – velvety plum and peach, a bouquet of peony and red lily, and a soft amber-musk finish.",
     opening="Salvatore Ferragamo Incanto Eau de Parfum 100ml is a sensual fruity-floral fragrance for women from the Italian fashion house's Incanto line. "
             "It opens with soft, ripe plum and juicy peach. "
             "The heart unfolds into a bouquet of peony, jasmine and red lily, feminine and gently powdery. "
             "It settles on sandalwood, amber and white musk, leaving a smooth, warm finish that stays close and elegant. "
             "As an eau de parfum, it gives this enchanting floral more richness and staying power than the lighter Incanto eaux de toilette.",
     love=[("Italian elegance", "a polished Ferragamo floral that feels feminine and refined rather than sugary."),
           ("Fruit and flowers in balance", "plum and peach add softness to the floral heart without overpowering it."),
           ("Easy to wear", "smooth enough for the office yet special enough for an evening out."),
           ("Excellent value", "a full 100ml designer eau de parfum at an accessible price – a lovely gift.")],
     faqs=[("How is Incanto Eau de Parfum different from Incanto Charms or Bloom?", "They are separate fragrances in the same family. This is the original Incanto for women in eau de parfum, a fruity floral with plum, peony and amber; Charms and Bloom are lighter eau de toilette variations with their own notes."),
           ("Is Incanto a sweet perfume?", "It is softly fruity rather than sweet – the plum and peach are balanced by peony, jasmine and a calm amber-musk base."),
           ("When is it best worn?", "It is versatile enough for every day, and its warm base makes it suit cooler months and evenings as well as spring days.")],
     note="EAN 8032529110542 = Carrefour UAE (Incanto EDP 100ml women, EAN in product URL) + supplier; stockfile also lists 8056860217739. EDP 100ml = Carrefour + Perfumania + Ferwer. "
          "Notes = Carrefour (highlights) + Perfumania (plum, peach / peony, jasmine, red lily / sandalwood, amber, white musk); Ferwer and Carrefour spec table give slightly different pyramids (pepper/iris) – majority used. "
          "Fruity floral = Carrefour + Perfumania. Launch year and perfumer not confirmed – left out. Women = supplier + sources.",
     seo_t="Salvatore Ferragamo Incanto Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Salvatore Ferragamo Incanto 100ml Eau de Parfum for women. A fruity floral with plum, peach, peony and amber. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Jasmine", "Sandalwood"], pname="Incanto Eau de Parfum")

# ---------------------------------------------------------------- 4 Incanto Pour Homme Blue EDT 100ml
frag(bc="8034097959554", vendor=SF, title="Salvatore Ferragamo Incanto Pour Homme Blue Eau de Toilette 100ml", gender="Men", size="100", price="25.49", qty=5,
     pyr=[("Top", "Aldehydes, Bergamot, Tarragon, Artemisia, Coriander, Pepper"), ("Heart", "Jasmine, Rose, Carnation, Cinnamon"),
          ("Base", "Leather, Amber, Tonka Bean, Patchouli, Oakmoss, Cedar, Musk")],
     family="Aromatic · Spicy · Fresh", best_for="Daytime, the office and relaxed evenings – spring and summer especially",
     hook="A crisp, aromatic men's scent – sparkling bergamot and herbs, a spiced floral heart and a mossy leather base.",
     opening="Salvatore Ferragamo Incanto Pour Homme Blue Eau de Toilette 100ml is an aromatic, spicy men's fragrance released in 2011 as part of the Incanto men's line. "
             "It opens bright and clean with aldehydes and bergamot, sharpened by tarragon, artemisia, coriander and pepper. "
             "The heart brings a warmer twist of jasmine, rose and carnation lifted by cinnamon. "
             "It dries down on leather, amber, tonka bean, patchouli, oakmoss and cedar, giving a classic, slightly mossy depth beneath the freshness – the 'Blue' is in its clean, airy character. "
             "As an eau de toilette, it is light enough to wear every day.",
     love=[("Fresh with substance", "the crisp, herbal opening is backed by a warm leather and moss base, so it never feels thin."),
           ("Office-friendly", "clean and polished enough for work, but with enough character for after hours."),
           ("Classic Italian style", "a refined Ferragamo signature with a traditional aromatic-spicy structure."),
           ("A smart gift", "a full 100ml designer eau de toilette at a very reasonable price.")],
     faqs=[("Is Incanto Pour Homme Blue the same as Incanto Pour Homme?", "No. Blue is a separate fragrance in the Incanto men's line, with its own bright, herbal and aldehydic opening and a mossy leather base."),
           ("Is it an aquatic fragrance?", "It reads fresh and clean, but it is more aromatic and spicy than purely aquatic, with herbs, spice and a mossy, leathery base."),
           ("Is this still available?", "It is an older Ferragamo release that is becoming harder to find, so this is a good chance to pick up a full 100ml bottle while stock lasts.")],
     note="EAN 8034097959554 = Glow Empire UK (Incanto Pour Homme Blue EDT 100ml) + supplier; stockfile also lists 8056860217746. EDT 100ml = Glow Empire + Ferwer + Perfumebox (3.4oz). "
          "Notes = Ferwer + Perfumebox + ScentAdvice (aldehydes, bergamot, tarragon, artemisia/wormwood, coriander, pepper / jasmine, rose, carnation, cinnamon / leather, amber, tonka, patchouli, oakmoss, cedar, musk); "
          "Glow Empire gives a different short pyramid (lime, bitter orange, marine) – majority used; green notes/cumin/caraway/vanilla trimmed. Aromatic-spicy = Ferwer; fresh = Parfumo + Glow Empire. "
          "2011 = ScentAdvice + Ferwer. Parfumo says probably discontinued. Men = supplier + sources.",
     seo_t="Salvatore Ferragamo Incanto Pour Homme Blue Eau de Toilette 100ml",
     seo_d="Shop Salvatore Ferragamo Incanto Pour Homme Blue 100ml Eau de Toilette for men. Aromatic and spicy with bergamot, tarragon, rose and leather.",
     of=["Aromatic", "Spicy", "Fresh"], fr=["Fresh", "Spicy", "Citrus"], pname="Incanto Pour Homme Blue Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Victorinox First Snow EDT 100ml
frag(bc="7611160127662", vendor=VX, title="Victorinox First Snow Eau de Toilette 100ml", gender="Women", size="100", price="26.99", qty=5,
     pyr=[("Top", "White Tea, Eucalyptus"), ("Heart", "Orange Blossom, Vanilla"), ("Base", "White Musk, Tonka Bean")],
     family="Floral · Fresh · Musky", best_for="Everyday wear and cosy winter days – autumn and winter especially",
     hook="A soft, cocooning winter scent – cool white tea and eucalyptus melting into orange blossom, vanilla and creamy musk.",
     opening="Victorinox First Snow Eau de Toilette 100ml is a women's fragrance from the Swiss brand's Signature Collection, created by perfumer Ane Ayo of Firmenich. "
             "Inspired by the first snowfall over a Swiss landscape, it opens with an icy freshness of sparkling white tea and eucalyptus. "
             "The heart warms gently with orange blossom and vanilla, like sunlight on fresh snow. "
             "It settles on creamy white musk and tonka bean for a soft, clean, skin-close finish. "
             "As an eau de toilette, it is light and easy to wear every day.",
     love=[("Cool meets cosy", "a crisp, wintry opening that turns soft and warm on the skin."),
           ("Clean and comforting", "creamy musk and vanilla give it a gentle, wrapped-up-in-cashmere feel."),
           ("Swiss made and vegan", "crafted in Switzerland with a vegan formula, as the brand states."),
           ("Winter-ready gift", "a thoughtful seasonal present for anyone who loves soft, clean fragrances.")],
     faqs=[("What does First Snow smell like?", "Fresh and cool at first, with white tea and eucalyptus, then softly floral and creamy with orange blossom, vanilla, musk and tonka."),
           ("Is it only for winter?", "It was inspired by snowfall and feels especially right in cold months, but its clean, gentle character means it can be worn all year."),
           ("What does the bottle look like?", "Victorinox describes a round glass flacon with a milky, translucent juice and a base coloured in Victorinox red.")],
     note="EAN 7611160127662 = Galaxus CH (Victorinox First Snow EDT 100ml) + supplier. EDT 100ml = Victorinox press release + Galaxus. "
          "Notes = Victorinox press release + Galaxus (white tea, eucalyptus / orange blossom, vanilla / white musk, tonka). Perfumer Ane Ayo (Firmenich) = Victorinox + Galaxus. "
          "Floral green = Galaxus; 'cocooning', icy freshness with warm undertones, vegan, Swiss made, bottle = Victorinox press release. Title uses the official brand name (Victorinox First Snow). Women = supplier + sources.",
     seo_t="Victorinox First Snow Eau de Toilette 100ml – Women's Fresh Floral",
     seo_d="Shop Victorinox First Snow 100ml Eau de Toilette for women. A soft winter scent with white tea, orange blossom and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fresh", "Musky"], fr=["Floral", "Fresh", "Vanilla"], pname="First Snow Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Victorinox Forget Me Not EDT 100ml
frag(bc="7630042401324", vendor=VX, title="Victorinox Forget Me Not Eau de Toilette 100ml", gender="Women", size="100", price="26.99", qty=5,
     pyr=[("Top", "Bergamot, Pink Pepper"), ("Heart", "Forget-Me-Not Accord"), ("Base", "Cedarwood, Angelica Seed")],
     family="Floral · Fresh · Woody", best_for="Daytime, work and spring outings – spring and summer especially",
     hook="A delicate, fresh floral – bright bergamot and pink pepper around a forget-me-not accord, resting on clean cedarwood.",
     opening="Victorinox Forget Me Not Eau de Toilette 100ml is a fresh floral women's fragrance from Victorinox's Signature Collection, inspired by the wildflowers of Swiss nature. "
             "It opens with sparkling bergamot and a light, peppery lift of pink pepper. "
             "At its heart is a forget-me-not accord, an airy, petal-soft floral that gives the scent its name and its gentle, natural charm. "
             "It dries down on cedarwood and angelica seed, adding a clean, slightly herbal woodiness. "
             "As an eau de toilette, it is light, fresh and easy to reapply.",
     love=[("Natural, understated beauty", "a soft, uncomplicated floral that feels effortless and fresh."),
           ("A little spark", "pink pepper keeps the bright bergamot opening lively rather than sweet."),
           ("Clean woody finish", "cedarwood and angelica seed leave a crisp, grounded trail."),
           ("Made in Switzerland", "a vegan formula crafted in Switzerland, as the brand states.")],
     faqs=[("What is a forget-me-not accord?", "Forget-me-not flowers can't be distilled into perfume oil, so perfumers recreate their impression as an 'accord' – here a light, airy floral note at the heart of the scent."),
           ("Is Forget Me Not a strong fragrance?", "No. It is a fresh, delicate eau de toilette, ideal if you prefer a soft scent that doesn't overwhelm."),
           ("Who would enjoy this fragrance?", "Anyone who likes clean, natural-feeling florals with a fresh citrus opening and a light woody finish, especially for daytime wear.")],
     note="EAN 7630042401324 = Galaxus CH (Victorinox Forget Me Not EDT 100ml) + supplier. EDT 100ml = Galaxus + Perfumer & Flavorist. "
          "Notes = Victorinox site (bergamot / forget me not accord / cedarwood; description adds pink pepper and angelica seed) + Perfumer & Flavorist (bergamot, pink pepper, forget me not accord, hibiscus seed, cedarwood, angelica seeds) + Galaxus (bergamot, accord, cedarwood); hibiscus seed only in P&F – left out. "
          "Fresh floral = Victorinox + Galaxus; citrus/woody = Galaxus. Vegan, made in Switzerland = Victorinox + P&F. 2021 launch = P&F only – left out. Perfumers (Dora Baghriche, Julien Plos) only on Victorinox – left out. Women = supplier + sources.",
     seo_t="Victorinox Forget Me Not Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Victorinox Forget Me Not 100ml Eau de Toilette for women. A delicate fresh floral with bergamot, pink pepper and cedarwood. Free UK delivery over £40.",
     of=["Floral", "Fresh", "Woody"], fr=["Floral", "Fresh", "Citrus", "Woody"], pname="Forget Me Not Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Swiss Army For Her Apricot Rose EDT 100ml
frag(bc="7611160236654", vendor=VX, title="Victorinox Swiss Army For Her Apricot Rose Eau de Toilette 100ml", gender="Women", size="100", price="26.99", qty=5,
     pyr=[("Top", "Grapefruit Accord, Clary Sage"), ("Heart", "Garden Rose Accord, Apricot Accord"), ("Base", "Wild Raspberry, Musk")],
     family="Floral · Fruity", best_for="Sunny days, weekends and summer occasions – spring and summer especially",
     hook="A joyful, sunlit fruity floral – zesty grapefruit and clary sage, a garden rose softened by apricot, and a raspberry-musk finish.",
     opening="Victorinox Swiss Army For Her Apricot Rose Eau de Toilette 100ml is a romantic, uplifting women's fragrance inspired by sunny days on a Swiss lakeshore. "
             "It opens with a bright grapefruit accord, given an herbal freshness by clary sage. "
             "The heart pairs a Victorinox garden rose accord with juicy apricot, so the rose feels soft, warm and sun-ripened rather than formal – exactly as the name promises. "
             "It dries down on wild raspberry and musk for a gently sweet, cheerful trail. "
             "As an eau de toilette, it is light enough for all-day wear.",
     love=[("Bottled happiness", "a bright, positive scent designed to evoke carefree summer days."),
           ("Rose with a twist", "apricot and raspberry give the rose a fresh, fruity, modern feel."),
           ("Light and easy", "a breezy eau de toilette that suits warm weather and daytime plans."),
           ("Vegan and Swiss made", "cruelty-free and vegan, made in Switzerland, as the brand states.")],
     faqs=[("What does Apricot Rose smell like?", "Fresh and fruity-floral: zesty grapefruit and herbal sage first, then a soft rose with ripe apricot, finishing on sweet raspberry and musk."),
           ("Is the rose old-fashioned?", "Not at all. The apricot, grapefruit and raspberry keep it bright and youthful, so it feels more like a sunny garden than a classic powdery rose."),
           ("Is it part of a collection?", "Yes. It belongs to the Swiss Army For Her line, alongside Ginger Lily, each with its own character.")],
     note="EAN 7611160236654 = supplier; Jashanmal SKU 761116023665 (same digits without check digit) for Victorinox For Her Apricot Rose EDT 100ml. EDT 100ml = Jashanmal + Rackhams + Wilko title. "
          "Notes = Victorinox site + Jashanmal + Rackhams (identical: grapefruit accord, clary sage / garden rose accord, apricot accord / wild raspberry, musk). "
          "Fruity floral = Victorinox + Jashanmal + Rackhams. Lakeshore/sparkling positivity, vegan, cruelty-free, Swiss made = Victorinox site. Swiss Army For Her line incl. Ginger Lily = Victorinox site URLs (V0001298/V0001299). Women = supplier + sources.",
     seo_t="Victorinox Swiss Army For Her Apricot Rose Eau de Toilette 100ml",
     seo_d="Shop Victorinox Swiss Army For Her Apricot Rose 100ml Eau de Toilette. A joyful fruity floral with grapefruit, rose, apricot and wild raspberry.",
     of=["Floral", "Fruity"], fr=["Floral", "Rose", "Fruity", "Citrus"], pname="Swiss Army For Her Apricot Rose Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 8 Swiss Army For Her Ginger Lily EDT 100ml
frag(bc="7611160236647", vendor=VX, title="Victorinox Swiss Army For Her Ginger Lily Eau de Toilette 100ml", gender="Women", size="100", price="26.99", qty=5,
     pyr=[("Top", "Ginger, Geranium"), ("Heart", "Lily of the Valley Accord, Dog Rose"), ("Base", "Soft Woods, Musk")],
     family="Floral · Spicy · Woody", best_for="Daytime, work and active days – all year round",
     hook="An energising floral with spark – spicy ginger and green geranium, dewy lily of the valley and a soft woody-musk base.",
     opening="Victorinox Swiss Army For Her Ginger Lily Eau de Toilette 100ml is a lively, elegant women's fragrance described by the brand as a scent of energy and class. "
             "It opens with a warm, zesty burst of ginger essence, freshened by green geranium. "
             "The heart brings a dewy lily of the valley accord with delicate dog rose blossom, and this pairing is the Ginger Lily of its name – the brightness of spice meeting a fresh, airy white floral. "
             "It settles on soft woods and musk for a smooth, sensual finish. "
             "As an eau de toilette, it feels fresh and is easy to wear from morning onwards.",
     love=[("Instant energy", "the spicy ginger opening is bright and invigorating – a real morning pick-me-up."),
           ("Fresh and floral", "dewy lily of the valley keeps the scent clean and graceful."),
           ("Soft, sensual finish", "woods and musk leave a smooth trail that never feels heavy."),
           ("Thoughtfully made", "vegan, cruelty-free and made in Switzerland, as the brand states.")],
     faqs=[("What does Ginger Lily smell like?", "Fresh and lively: warm, zesty ginger with green geranium, a dewy lily-of-the-valley heart, and a soft woody, musky base."),
           ("Is the ginger very spicy?", "It gives a warm, sparkling lift at the start rather than a hot spice, and soon softens into the floral heart."),
           ("How does it compare with Apricot Rose?", "Both are in the Swiss Army For Her line. Ginger Lily is the more energising, spicy-fresh floral, while Apricot Rose is softer and fruitier.")],
     note="EAN 7611160236647 = Galaxus CH (Victorinox Ginger Lily EDT 100ml, GTIN) + supplier. EDT 100ml = Galaxus + Fragrancenet/Nearstore titles (3.4oz). "
          "Notes = Victorinox site + Perfect Hair CH (ginger essence, geranium / lily of the valley accord, dog rose/rosehip blossom / soft woods, musk). "
          "Family: Galaxus 'oriental', Perfect Hair woody/floral/fresh – used floral, spicy, woody (general). 'Energy and class', vegan, cruelty-free, Swiss made = Victorinox site. Women = supplier + sources.",
     seo_t="Victorinox Swiss Army For Her Ginger Lily Eau de Toilette 100ml",
     seo_d="Shop Victorinox Swiss Army For Her Ginger Lily 100ml Eau de Toilette for women. An energising floral with ginger, lily of the valley and musk.",
     of=["Floral", "Spicy", "Woody"], fr=["Floral", "Spicy", "Fresh"], pname="Swiss Army For Her Ginger Lily Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 9 Victorinox Morning Dew EDT 100ml
frag(bc="7611160127655", vendor=VX, title="Victorinox Morning Dew Eau de Toilette 100ml", gender="Women", size="100", price="26.99", qty=5,
     pyr=[("Top", "Lemon, Bergamot, Mandarin"), ("Heart", "White Violet, Edelweiss Accord"), ("Base", "Musk, Amber, Cedarwood")],
     family="Fresh · Aquatic · Floral", best_for="Mornings, daytime and active outdoor days – spring and summer especially",
     hook="A dewy, early-morning fresh scent – sheer lemon, bergamot and mandarin, white violet and edelweiss, and an airy musk finish.",
     opening="Victorinox Morning Dew Eau de Toilette 100ml is a fresh, aquatic women's fragrance inspired by an early summer morning in Swiss nature – dew on the grass and clean mountain air. "
             "It opens with a sheer, sparkling blend of lemon, bergamot and mandarin. "
             "The heart is softly floral, with white violet and an edelweiss accord evoking alpine flowers. "
             "It settles on musk, soft amber and cedarwood for a light, clean warmth on the skin. "
             "As an eau de toilette, it is bright and refreshing – made for spritzing in the morning.",
     love=[("A fresh start", "a crisp, optimistic scent that feels like stepping out into the morning air."),
           ("Alpine character", "the edelweiss accord gives a distinctly Swiss, natural touch."),
           ("Light and clean", "a sheer, uncomplicated fragrance that suits active, outdoor days."),
           ("Soft blue bottle", "a round glass flacon in soft light blue, as Victorinox describes it.")],
     faqs=[("What does Morning Dew smell like?", "Clean, bright and airy: a sheer citrus opening, a soft heart of white violet and edelweiss, and a light musky, woody finish."),
           ("Is it a good everyday fragrance?", "Yes. Its fresh, easy character makes it ideal for work, the gym bag or weekends outdoors."),
           ("What is an edelweiss accord?", "Edelweiss is a Swiss alpine flower that isn't used directly in perfumery, so its impression is recreated as an accord to give the scent a fresh mountain-flower feel.")],
     note="Barcode 7611160127655 from supplier stockfile – not found indexed online (Galaxus lists an older Morning Dew under 7630042401010); it sits next to First Snow (7611160127662, confirmed) in the Victorinox 76111601276xx range. Size/EDT = Victorinox press release + Galaxus x2. "
          "Notes = Victorinox press release + Victorinox product page + Galaxus x2 (lemon, bergamot, mandarin / white violet, edelweiss / musk; amber + cedarwood = press release + Galaxus 13788051). Aquatic accord/pink pepper in only one source – left out. "
          "Fresh aquatic = Victorinox; floral woody musk = Galaxus. Light blue round bottle = Victorinox press release. Women = supplier + Galaxus.",
     seo_t="Victorinox Morning Dew Eau de Toilette 100ml – Women's Fresh Aquatic",
     seo_d="Shop Victorinox Morning Dew 100ml Eau de Toilette for women. A fresh, dewy scent with lemon, bergamot, white violet and musk. Free UK delivery over £40.",
     of=["Fresh", "Aquatic", "Floral"], fr=["Fresh", "Aquatic", "Citrus", "Floral"], pname="Morning Dew Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 Victorinox Quartz EDT 100ml
frag(bc="7611160245779", vendor=VX, title="Victorinox Quartz Eau de Toilette 100ml", gender="Men", size="100", price="26.99", qty=5,
     pyr=[("Top", "Clary Sage"), ("Heart", "Swiss Quartzite Accord, Fir Balsam"), ("Base", "Smoky Labdanum")],
     family="Aromatic · Woody · Fresh", best_for="Daytime, outdoor weekends and the office – all year round",
     hook="A cool, mineral men's scent – fresh sage, an ozonic quartz accord and resinous fir over smoky labdanum.",
     opening="Victorinox Quartz Eau de Toilette 100ml is a lively, refreshing men's fragrance from Victorinox's Signature Collection, created by perfumer Nathalie Lorson of Firmenich. "
             "It opens with fresh, aromatic clary sage. "
             "The heart is built around a Swiss quartzite accord – a cool, mineral and ozonic note that brings the name to life, like crisp air over alpine rock – warmed by resinous fir balsam. "
             "It dries down on smoky labdanum, adding depth and a gently rugged edge. "
             "As an eau de toilette, it is fresh and easy to wear every day.",
     love=[("Something different", "a mineral, stone-like freshness that stands apart from typical citrus or aquatic scents."),
           ("Fresh with depth", "fir balsam and smoky labdanum give the cool opening a warm, resinous backbone."),
           ("Striking design", "a square flacon with a silver-grey cap and a Victorinox-red base, as the brand describes it."),
           ("Thoughtfully made", "a vegan, cruelty-free formula, according to Victorinox.")],
     faqs=[("What does Quartz smell like?", "Crisp and mineral: herbal sage first, then a cool, ozonic stone-like accord with resinous fir, settling into a soft, smoky warmth."),
           ("Is Quartz a fresh or a woody fragrance?", "A bit of both – it feels fresh and airy at first, while the fir balsam and labdanum give it a woody-resinous depth as it wears."),
           ("Is it suitable for the office?", "Yes. Its clean, refreshing character is understated enough for work while still being distinctive.")],
     note="EAN 7611160245779 = Galaxus CH (Victorinox Signature Collection Quartz EDT 100ml) + aio.lv (Victorinox Quartz For Him EDT 100ml). "
          "Notes = Victorinox press release + Galaxus (clary/fresh sage, Swiss quartzite ozonic accord, fir balsam/pine-spruce resin, smoky labdanum); elemi and crystal moss only in press release – left out. "
          "Perfumer Nathalie Lorson (Firmenich), bottle, vegan/cruelty-free = Victorinox press release only (brand source). Family not stated by sources – general aromatic/woody/fresh from notes. "
          "Parfumo 'Quartz 2011' is a different older product – ignored. Men = supplier + Galaxus + aio.lv.",
     seo_t="Victorinox Quartz Eau de Toilette 100ml – Men's Aromatic Woody",
     seo_d="Shop Victorinox Quartz 100ml Eau de Toilette for men. A cool mineral scent with clary sage, fir balsam and smoky labdanum. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Fresh"], fr=["Fresh", "Woody"], pname="Quartz Eau de Toilette", **EDT)

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c20")
