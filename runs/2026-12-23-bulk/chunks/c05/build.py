import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c05"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
GO, GL = "Gulf Orchid", "Guy Laroche"
GO_EAN = "EAN not found online (no retailer shows Gulf Orchid EANs); prefix 629036216/629110701 matches other Gulf Orchid barcodes already in the store. "

# ---------------------------------------------------------------- 1 Royal Rose
frag(bc="6290362164975", vendor=GO, title="Gulf Orchid Royal Rose Eau de Parfum 100ml", gender="Women", size="100", price="28.49", qty=1,
     pyr=[("Top", "Pear, Peach, Mandarin"), ("Heart", "Rose, Peony, Violet"), ("Base", "Musk, Vanilla, Caramel")],
     family="Floral · Fruity · Gourmand", best_for="Daytime, brunches and romantic evenings – spring and summer especially",
     hook="A graceful, modern rose – juicy pear and peach giving way to a blooming rose and peony heart over soft caramel and musk.",
     opening="Gulf Orchid Royal Rose Eau de Parfum 100ml is a feminine floral fragrance for women that puts the rose centre stage with a bright, contemporary twist. "
             "It opens with a sparkle of pear, peach and mandarin, fresh and fruity rather than sharp. "
             "As it settles, the rose rises through the heart, partnered by peony and violet for a petal-soft, slightly powdery bouquet – this is the 'royal' rose of the name: full, polished and unmistakably the star. "
             "The dry-down turns warm and velvety with musk, vanilla and a touch of caramel, giving the flowers a sweet, comforting glow. "
             "As an eau de parfum, it is made to stay with you through the day.",
     love=[("A rose with a modern lift", "fruity pear and peach keep the classic rose feeling fresh and youthful, never old-fashioned."),
           ("Soft, sweet finish", "caramel, vanilla and musk wrap the florals in a cosy warmth that lingers on skin and clothes."),
           ("Easy to wear", "feminine and polished enough for work, yet romantic enough for an evening out."),
           ("A lovely gift", "a generous 100ml bottle for anyone who adores rose-led perfumes.")],
     faqs=[("Is Royal Rose a heavy rose scent?", "No. The fruity opening and soft peony and violet keep it light and airy at first; the warmth only comes through gently in the caramel-musk dry-down."),
           ("Is it the same as Gulf Orchid Rare Rose?", "No. Royal Rose is a separate fragrance in the Gulf Orchid range, with a fruity pear-and-peach opening and a sweet caramel-vanilla base."),
           ("When is the best time to wear it?", "It is most at home in the daytime and warmer months, but the sweet, musky base also makes it a cosy choice for evenings.")],
     note=GO_EAN + "EDP 100ml women = Justmylook (Female) + Cosmetify (women's EDP 100ml) + ScentVerdict (feminine). "
          "Notes = Justmylook + ScentVerdict (identical pyramid pear, peach, mandarin / rose, peony, violet / musk, vanilla, caramel); Cosmetify gives only floral/woody/musk tags. "
          "Floral/fruity = Justmylook tags; gourmand = ScentVerdict ('fruity rose musk gourmand') + Justmylook ('warm gourmand notes'). Not Gulf Orchid Rare Rose (different product). Launch year/perfumer not found. Women = supplier + sources.",
     seo_t="Gulf Orchid Royal Rose Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Gulf Orchid Royal Rose 100ml Eau de Parfum for women. A fruity rose floral with pear, peony and caramel musk. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Gourmand"], fr=["Rose", "Floral", "Fruity", "Vanilla"], pname="Royal Rose Eau de Parfum")

# ---------------------------------------------------------------- 2 Sweet Cherry Kiss
frag(bc="6290362162933", vendor=GO, title="Gulf Orchid Sweet Cherry Kiss Eau de Parfum 100ml", gender="Unisex", size="100", price="28.49", qty=1,
     pyr=[("Top", "Cherry, Raspberry, Bergamot"), ("Heart", "Heliotrope, Rose, Vetiver"), ("Base", "Tonka Bean, Vanilla, Musk, Sandalwood")],
     family="Fruity · Gourmand · Powdery", best_for="Casual days, dates and nights out – autumn and winter especially",
     hook="A playful, flirty cherry scent – juicy cherry and raspberry, a powdery heliotrope heart and a creamy tonka-vanilla finish.",
     opening="Gulf Orchid Sweet Cherry Kiss Eau de Parfum 100ml is a sweet, fruity unisex fragrance that lives up to its name with a glossy, lip-smacking cherry at its heart. "
             "It bursts open with ripe cherry and raspberry, kept bright by a twist of bergamot. "
             "The heart softens into powdery heliotrope and rose, with a hint of earthy vetiver to stop the sweetness becoming sugary. "
             "It dries down to a smooth, creamy base of tonka bean, vanilla, musk and sandalwood that clings softly to the skin. "
             "As an eau de parfum, it leaves a sweet, comforting trail.",
     love=[("Cherry, done properly", "a juicy, dessert-like cherry that feels fun and bold rather than synthetic."),
           ("Creamy and cosy", "tonka and vanilla give the fruit a soft, almond-like warmth in the dry-down."),
           ("Made for sharing", "a unisex gourmand that anyone with a sweet tooth can wear."),
           ("Big bottle, small price", "a 100ml eau de parfum that makes an easy, cheerful gift.")],
     faqs=[("Does Sweet Cherry Kiss smell like real cherries?", "It opens with a juicy, sweet cherry and raspberry accord – more cherry sweets than sour fruit – before softening into powdery florals and creamy vanilla."),
           ("Is it too sweet to wear every day?", "It is a sweet scent, but bergamot and a touch of vetiver keep it balanced, so many people enjoy it as a fun everyday fragrance."),
           ("Can men wear it?", "Yes. It is a unisex fragrance, and its creamy tonka, musk and sandalwood base suits anyone who loves gourmand scents.")],
     note=GO_EAN + "EDP 100ml = Justmylook + FilledWithBarakah + dxbperfume UK. Notes = Justmylook + FilledWithBarakah + dxbperfume (identical pyramid). "
          "Fruity = dxbperfume + JML tags; powdery/oriental = JML tags; gourmand style from tonka/vanilla base (descriptive). Supplier name says 'Eau de Perfume' – title uses Eau de Parfum. "
          "Gender: supplier + Justmylook say unisex (Triple Traders title says women) – supplier Unisex kept. Not 'Sweet Heaven Cherry' (different product). Launch year/perfumer not found.",
     seo_t="Gulf Orchid Sweet Cherry Kiss Eau de Parfum 100ml – Unisex Fruity",
     seo_d="Shop Gulf Orchid Sweet Cherry Kiss 100ml Eau de Parfum, unisex. A juicy cherry gourmand with raspberry, tonka and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Gourmand", "Powdery"], fr=["Fruity", "Vanilla", "Floral"], pname="Sweet Cherry Kiss Eau de Parfum")

# ---------------------------------------------------------------- 3 Sweet Heaven 100ml
frag(bc="6291107019741", vendor=GO, title="Gulf Orchid Sweet Heaven Eau de Parfum 100ml", gender="Unisex", size="100", price="30.49", qty=1,
     pyr=[("Top", "Cocoa, Hazelnut, Orange"), ("Heart", "Amber, Cashmere, Myrrh"), ("Base", "Musk, Sandalwood, Tonka, Vanilla")],
     family="Gourmand · Woody · Oriental", best_for="Cosy evenings, weekends and winter days – autumn and winter especially",
     hook="A rich, indulgent gourmand – chocolatey cocoa and toasted hazelnut over warm amber, myrrh and creamy vanilla.",
     opening="Gulf Orchid Sweet Heaven Eau de Parfum 100ml is a warm, sweet unisex fragrance made for anyone who loves dessert-inspired scents. "
             "It opens with cocoa and hazelnut, lifted by a little zest of orange, like a chocolate-orange treat. "
             "The heart turns ambery and soft with cashmere and a resinous touch of myrrh, adding depth beneath the sweetness. "
             "It settles on musk, sandalwood, tonka and vanilla for a smooth, creamy and comforting trail. "
             "As an eau de parfum, it gives the gourmand accord real presence on the skin.",
     love=[("Pure comfort", "cocoa, hazelnut and vanilla create a cosy, edible warmth that feels like a treat."),
           ("Sweet with depth", "amber, myrrh and sandalwood give the sweetness a grown-up, woody backbone."),
           ("Perfect for colder months", "a rich scent that comes alive on chilly days and evenings in."),
           ("Generous 100ml bottle", "plenty of the core Sweet Heaven scent for everyday wear or gifting.")],
     faqs=[("What does Sweet Heaven smell like?", "Like chocolate and hazelnut with a twist of orange, settling into a warm, creamy blend of amber, vanilla and sandalwood."),
           ("How is it different from Sweet Heaven Extreme or Sweet Heaven Ice?", "Those are separate fragrances in the same family. This is the core Sweet Heaven scent, built around cocoa, hazelnut and a creamy amber-vanilla base."),
           ("Is it suitable for men?", "Yes. It is a unisex scent, and its woody, ambery base makes it just as easy for men to wear as for women.")],
     note=GO_EAN + "Store already has Sweet Heaven 20ml + Extreme/Ice/Tobacco variants (different products/sizes, not duplicates); Extreme 100ml = 6291107019758, so 6291107019741 fits. "
          "EDP 100ml = Gulf Orchid brand shop + Justmylook + FilledWithBarakah. Notes = brand shop + Justmylook + FilledWithBarakah (identical pyramid). "
          "Woody sweet = brand shop + FWB; oriental/woody = Justmylook; gourmand = Justmylook ('creamy gourmand'). Parfumo lists a 2008 'Sweet Heaven' with a different floral pyramid – appears to be an older, different product; ignored. "
          "Unisex = supplier + Justmylook.",
     seo_t="Gulf Orchid Sweet Heaven Eau de Parfum 100ml – Unisex Gourmand",
     seo_d="Shop Gulf Orchid Sweet Heaven 100ml Eau de Parfum, unisex. A rich gourmand with cocoa, hazelnut, amber and vanilla. Free UK delivery over £40.",
     of=["Gourmand", "Woody", "Oriental"], fr=["Vanilla", "Sandalwood", "Woody"], pname="Sweet Heaven Eau de Parfum")

# ---------------------------------------------------------------- 4 Vanille Cream
frag(bc="6290362164722", vendor=GO, title="Gulf Orchid Vanille Cream Eau de Parfum 100ml", gender="Unisex", size="100", price="36.49", qty=1,
     pyr=[("Top", "Creamy Notes"), ("Heart", "Vanilla"), ("Base", "Oriental Notes")],
     family="Gourmand · Oriental", best_for="Cosy days, evenings in and cooler weather – autumn and winter especially",
     hook="A soft, whipped vanilla scent – creamy and sweet up top, with a warm oriental base that lingers like a hug.",
     opening="Gulf Orchid Vanille Cream Eau de Parfum 100ml is a comforting unisex gourmand built almost entirely around vanilla. "
             "It opens with a light, whipped creaminess, like fresh cream folded into dessert. "
             "The heart is pure vanilla, sweet and smooth, delivering exactly what the name promises without fussy extras. "
             "A warm oriental base then rounds it off, adding depth and a soft, lingering warmth to the vanilla. "
             "As an eau de parfum, it wraps the skin in a cosy cloud.",
     love=[("Vanilla lovers' dream", "a simple, focused scent where creamy vanilla is the star from start to finish."),
           ("Soft and comforting", "a gentle, skin-close sweetness that feels relaxing rather than loud."),
           ("Unisex and easy", "a warm vanilla that anyone can wear, alone or layered under other scents."),
           ("Cosy-season favourite", "ideal for cold days, nights in and festive gifting.")],
     faqs=[("Is Vanille Cream a simple vanilla scent?", "Yes, in the best way. It focuses on creamy, sweet vanilla, with a warm oriental base giving it depth rather than adding lots of other notes."),
           ("Can I layer it with other fragrances?", "Its straightforward creamy vanilla character makes it a natural layering scent – try it under fruity, floral or woody fragrances to add warmth."),
           ("Is it suitable for summer?", "It is at its best in cooler weather, but a light spritz works well on summer evenings if you love sweet, creamy scents.")],
     note=GO_EAN + "EDP 100ml unisex = Justmylook + Notino UK (code GFF00026, 100ml only). Notes = Justmylook + Notino (identical: creamy notes / vanilla / oriental notes). "
          "Gourmand = Notino + JML ('gourmand EDP'); oriental = JML. Season wording based on Notino ('cooler days, cosy evenings'). Unisex = supplier + both sources.",
     seo_t="Gulf Orchid Vanille Cream Eau de Parfum 100ml – Unisex Gourmand",
     seo_d="Shop Gulf Orchid Vanille Cream 100ml Eau de Parfum, unisex. A soft, creamy vanilla gourmand with a warm oriental base. Free UK delivery over £40.",
     of=["Gourmand", "Oriental"], fr=["Vanilla"], pname="Vanille Cream Eau de Parfum")

# ---------------------------------------------------------------- 5 Drakkar Bleu EDP 100ml
frag(bc="3614274309072", vendor=GL, title="Guy Laroche Drakkar Bleu Eau de Parfum 100ml", gender="Men", size="100", price="24.99", qty=5,
     pyr=[("Top", "Bergamot, Green Apple, Mint"), ("Heart", "Lavandin, Rosemary, Clary Sage"), ("Base", "Patchouli, Fir Balsam, Moss")],
     family="Aromatic · Fougère · Fresh", best_for="Everyday wear, the office and weekends – spring and summer especially",
     hook="An icy, ocean-inspired fougère – crisp green apple, bergamot and mint over herbal lavandin and a mossy patchouli base.",
     opening="Guy Laroche Drakkar Bleu Eau de Parfum 100ml is a modern aromatic fougère for men, a fresh new chapter for the Drakkar line inspired by the power of the sea. "
             "It opens cool and energetic with bergamot, a crunchy green apple accord and mint. "
             "The heart turns herbal and classic with lavandin, rosemary and clary sage – the aromatic signature that runs through the Drakkar family. "
             "It dries down on patchouli, fir balsam and moss for a woody, slightly mineral finish. "
             "As an eau de parfum, it is designed for a confident, long-lasting freshness.",
     love=[("Fresh take on a legend", "the herbal DNA of Drakkar reworked into a bright, icy, sea-inspired scent."),
           ("Clean and versatile", "crisp enough for the gym or office, polished enough for a night out."),
           ("Striking blue bottle", "a reimagined Drakkar bottle in clear glass showing off the deep blue juice."),
           ("Great value gift", "a 100ml eau de parfum from a famous name, ideal for birthdays or Father's Day.")],
     faqs=[("How is Drakkar Bleu different from Drakkar Noir?", "Drakkar Noir is a darker, spicier, woodier classic. Drakkar Bleu keeps the aromatic lavender-and-herb core but adds green apple, mint and a cool, oceanic freshness."),
           ("What does Drakkar Bleu smell like?", "Fresh and cool at first, with apple, citrus and mint, then herbal lavender and sage, finishing on a mossy, woody base."),
           ("Is it a good everyday fragrance?", "Yes. Its fresh, clean character makes it an easy daily scent, especially in warmer weather.")],
     note="EAN 3614274309072 = Tendance-parfums (EAN in product image filenames, Drakkar Bleu EDP 100ml) – no other page shows it as text. EDP 100ml men = The Perfume Shop + Notino UK + Justmylook + Tendance. "
          "Notes = The Perfume Shop + Justmylook + Notino (bergamot, green apple, mint / lavandin, rosemary, clary sage / patchouli, fir balsam, moss); Tendance lists violet leaf in heart. "
          "Aromatic fougère = TPS ('icy aromatic fougère') + Notino + JML + Tendance. Sea inspiration + clear glass bottle with deep blue liquid = TPS + JML (+ Tendance deep blue). "
          "Launch year left out (TPS 2024 vs Notino/Tendance 2025). Men = supplier + sources.",
     seo_t="Guy Laroche Drakkar Bleu Eau de Parfum 100ml – Men's Fougère",
     seo_d="Shop Guy Laroche Drakkar Bleu 100ml Eau de Parfum for men. An icy aromatic fougère with green apple, mint and lavandin. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Fresh"], fr=["Fresh", "Lavender", "Woody"], pname="Drakkar Bleu Eau de Parfum")

DN_PYR = [("Top", "Lavender, Rosemary, Basil, Lemon Verbena, Bergamot, Lemon"), ("Heart", "Juniper, Coriander, Carnation, Cinnamon, Jasmine"),
          ("Base", "Oakmoss, Fir Balsam, Patchouli, Leather, Vetiver, Cedar")]
DN_NOTE = ("Notes = majority of Escentual (description) + Tendance-parfums + The Perfume Shop + Wikipedia (lavender, rosemary, basil, lemon verbena, bergamot, lemon / juniper, coriander, carnation, cinnamon, jasmine / "
           "oakmoss, fir balsam, patchouli, leather, vetiver, cedar); Escentual's short 'product details' list and Wikipedia are shorter (cardamom/geranium in Wiki only, left out). "
           "Aromatic fougère = Wikipedia + Escentual + Tendance. 1982 = Wikipedia + TPS. Perfumer Pierre Wargnye = Wikipedia + Escentual + Tendance. Bottle not described (only Wikipedia mentions black bottle). Men = supplier + sources.")

# ---------------------------------------------------------------- 6 Drakkar Noir EDT 100ml
frag(bc="3360372009436", vendor=GL, title="Guy Laroche Drakkar Noir Eau de Toilette 100ml", gender="Men", size="100", price="23.99", qty=5,
     pyr=DN_PYR, family="Aromatic · Fougère · Woody", best_for="Evenings, nights out and smart occasions – autumn and winter especially",
     hook="The iconic aromatic fougère of the 1980s – lavender and rosemary over spicy juniper and a dark oakmoss and leather base.",
     opening="Guy Laroche Drakkar Noir Eau de Toilette 100ml is the legendary men's fragrance launched in 1982 and created by perfumer Pierre Wargnye. "
             "It opens with a bold, herbaceous rush of lavender, rosemary and basil, sharpened by lemon verbena, bergamot and lemon. "
             "The heart turns spicy and aromatic with juniper, coriander, carnation and cinnamon, softened by a touch of jasmine. "
             "It dries down to the dark, woody base the 'Noir' promises: oakmoss, fir balsam, patchouli, leather, vetiver and cedar for a deep, masculine trail. "
             "As an eau de toilette, it is powerful yet easy to wear from day into night.",
     love=[("A true icon", "one of the defining men's fragrances of its era, still instantly recognisable today."),
           ("Bold and masculine", "herbs, spice and dark woods give it a confident, unapologetic character."),
           ("Day-to-night versatility", "fresh and aromatic at first, deeper and warmer as the evening goes on."),
           ("Nostalgic gift", "perfect for anyone who wore Drakkar Noir years ago – or wants to discover a classic.")],
     faqs=[("Is this the original Drakkar Noir?", "Yes. This is the classic Drakkar Noir Eau de Toilette, the aromatic fougère first launched by Guy Laroche in 1982."),
           ("What does Drakkar Noir smell like?", "Herbal and fresh up top with lavender, rosemary and citrus, then spicy juniper and coriander, finishing dark and woody with oakmoss, leather and cedar."),
           ("Is Drakkar Noir too strong for the office?", "It is a bold scent, so one or two sprays is plenty for the office; save a more generous application for evenings out.")],
     note="EAN 3360372009436 = The Perfume Shop (Drakkar Noir EDT 100ml, 74750EDTJU) + Tendance-parfums (100ml image EAN) + glam4u.gr / Qogita search results. " + DN_NOTE,
     seo_t="Guy Laroche Drakkar Noir Eau de Toilette 100ml – Men's Fougère",
     seo_d="Shop Guy Laroche Drakkar Noir 100ml Eau de Toilette for men. The iconic aromatic fougère with lavender, juniper and oakmoss. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Woody"], fr=["Lavender", "Woody", "Spicy"], pname="Drakkar Noir Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Drakkar Noir EDT 200ml
frag(bc="3360372017332", vendor=GL, title="Guy Laroche Drakkar Noir Eau de Toilette 200ml", gender="Men", size="200", price="30.99", qty=5,
     pyr=DN_PYR, family="Aromatic · Fougère · Spicy", best_for="Daily signature wear and evenings out – all year round, especially the cooler months",
     hook="A supersized bottle of a 1980s legend – herbal lavender and basil, spiced juniper and carnation, and a smoky leather-oakmoss dry-down.",
     opening="Guy Laroche Drakkar Noir Eau de Toilette 200ml is the large-format edition of the classic men's aromatic fougère, first introduced in 1982 by perfumer Pierre Wargnye. "
             "The first spray is crisp and green: lavender, rosemary and basil cut through with zesty lemon verbena, bergamot and lemon. "
             "Warmth builds in the heart as juniper, coriander, cinnamon and carnation add a spicy edge, with a soft glimmer of jasmine. "
             "The base is where the 'Noir' lives – a smoky, shadowy blend of leather, oakmoss, fir balsam, patchouli, vetiver and cedar. "
             "With 200ml of eau de toilette, there is plenty to wear it as an everyday signature.",
     love=[("Best value size", "the 200ml bottle is ideal if Drakkar Noir is your everyday signature scent."),
           ("Timeless character", "an aromatic, spicy and woody profile that has stayed popular for over four decades."),
           ("Confident trail", "the leather and oakmoss base leaves a distinctive, masculine impression."),
           ("Generous gift", "a big bottle of a classic, perfect for a loyal Drakkar Noir fan.")],
     faqs=[("Is the 200ml the same fragrance as the 100ml?", "Yes. It is the same Drakkar Noir Eau de Toilette, simply in a larger bottle that works out better value for regular wearers."),
           ("How long does a 200ml bottle last?", "It depends on how often you wear it, but for most people a 200ml bottle lasts many months of daily use."),
           ("Does Drakkar Noir suit younger men?", "Yes. Its herbal freshness and dark, woody base feel classic rather than dated, and many younger wearers enjoy its bold, retro-masculine style.")],
     note="EAN 3360372017332 = Tendance-parfums (200ml image EAN) + search results for Superdrug (Drakkar Noir Men 200ml EDT Spray), Proshop, OnBuy, Sharaf DG. 200ml = Escentual + Tendance + Superdrug. " + DN_NOTE,
     seo_t="Guy Laroche Drakkar Noir Eau de Toilette 200ml – Men's Fougère",
     seo_d="Shop Guy Laroche Drakkar Noir 200ml Eau de Toilette for men. A classic aromatic fougère with lavender, spice and leather. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Spicy"], fr=["Lavender", "Spicy", "Woody"], pname="Drakkar Noir Eau de Toilette", volume="200ml / 6.8 fl oz", **EDT)

# ---------------------------------------------------------------- 8 Fidji EDT 100ml
frag(bc="3360372009641", vendor=GL, title="Guy Laroche Fidji Eau de Toilette 100ml", gender="Women", size="100", price="26.99", qty=5,
     pyr=[("Top", "Galbanum, Hyacinth, Iris, Bergamot, Lemon"), ("Heart", "Rose, Jasmine, Ylang-Ylang, Violet"), ("Base", "Sandalwood, Vetiver, Patchouli, Musk, Amber")],
     family="Floral · Green · Woody", best_for="Daytime, holidays and summer occasions – spring and summer especially",
     hook="A sunlit classic floral – green galbanum and hyacinth, a heart of rose and jasmine, and a soft sandalwood and musk finish.",
     opening="Guy Laroche Fidji Eau de Toilette 100ml is the house's celebrated floral fragrance for women, first launched in 1966 and inspired by the dream of a South Pacific island escape. "
             "It opens green and airy with galbanum and hyacinth, with powdery iris and a bright lift of bergamot and lemon. "
             "The heart is a lush bouquet of rose, jasmine, ylang-ylang and violet, feminine and gently exotic. "
             "It settles on sandalwood, vetiver, patchouli, musk and amber for a soft, woody warmth that keeps the florals grounded. "
             "As an eau de toilette, it feels light, fresh and easy to wear in the sunshine.",
     love=[("A vintage icon", "a floral classic with nearly six decades of history and old-Hollywood glamour."),
           ("Holiday in a bottle", "green, sunny florals that evoke a tropical island escape."),
           ("Light and refreshing", "an eau de toilette made for warm days and effortless daytime wear."),
           ("Elegant gift", "a timeless choice for anyone who loves classic, feminine florals.")],
     faqs=[("What does Fidji smell like?", "Green and floral: fresh galbanum, hyacinth and citrus first, then a soft bouquet of rose, jasmine and ylang-ylang, drying down to warm woods and musk."),
           ("Is Fidji an old-fashioned perfume?", "It is a heritage fragrance from 1966, but its green, sunny florals feel elegant and fresh rather than heavy – a classic with a light touch."),
           ("Is this the eau de toilette or the eau de parfum?", "This is the Fidji Eau de Toilette in a 100ml spray, the lighter, everyday version of the fragrance.")],
     note="EAN 3360372009641 = Qogita (GTIN 3360372009641, Fidji EDT Spray 100ml); The Perfume Shop 50ml EDT = 3360372009627 (same series). EDT 100ml = Justmylook + Fragrance Direct + Escentual. "
          "Notes = majority of Justmylook + Fragrance Direct + The Perfume Shop (long description) + Escentual (galbanum, hyacinth, iris, bergamot, lemon / rose, jasmine, ylang-ylang, violet / sandalwood, vetiver, patchouli, musk, amber); "
          "TPS short list differs (galbanum, ylang top; tuberose heart); tuberose (top in JML + FD), aldehydes/cloves (JML only), angelica/neroli (Escentual only) left out. "
          "Floral = TPS + JML + Escentual; woody = JML tags; green = galbanum/hyacinth (descriptive); chypre (Escentual only) not used. 1966 = TPS; 'nearly 60 years' = Escentual. South Pacific inspiration = JML; tropical escape/vintage glamour = Escentual. "
          "Perfumer (Josephine Catapano, Escentual only) left out. Women = supplier + sources.",
     seo_t="Guy Laroche Fidji Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Guy Laroche Fidji 100ml Eau de Toilette for women. A classic green floral with galbanum, hyacinth, rose and jasmine. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Jasmine", "Sandalwood"], pname="Fidji Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
