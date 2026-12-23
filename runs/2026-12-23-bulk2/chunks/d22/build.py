import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d22"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

LC = "Louis Cardin"

# ---------------------------------------------------------------- 1 Lattafa Fire On Ice EDP 110ml
frag(bc="6290360598901", vendor="Lattafa", title="Lattafa Fire On Ice Eau de Parfum 110ml", gender="Unisex", size="110", price="34.49", qty=5,
     volume="110ml / 3.7 fl oz",
     pyr=[("Top", "Black Raspberry, Cinnamon, Cognac"), ("Heart", "Rose Petals, Caramel, Moss"), ("Base", "Oakwood, Myrrh, Cedarwood, Ambroxan")],
     family="Woody · Spicy · Gourmand", best_for="Evenings out and cosy nights in – autumn and winter especially",
     hook="A boozy, hot-and-cold contrast in a bottle – dark berries and cinnamon, a cool caramel-rose heart and a resinous woody trail.",
     opening="Lattafa Fire On Ice Eau de Parfum 110ml is a unisex fragrance built around the tension between warmth and chill. "
             "It opens with juicy black raspberry, a glow of cinnamon and a smooth, cognac-like boozy note. "
             "The heart turns cooler and softer, with rose petals and sweet caramel set against earthy moss. "
             "As it dries down, oakwood, myrrh, cedarwood and ambroxan build a warm, resinous base – the 'fire' of the name – while the frosted floral heart keeps it from feeling heavy. "
             "As an eau de parfum, it gives a full, noticeable trail that develops over the day or evening.",
     love=[("Hot meets cold", "the spicy, boozy warmth and the cooler rose-and-moss heart make it a scent people tend to ask about."),
           ("Shareable by design", "a true unisex composition that sits just as well on him as on her."),
           ("Generous 110ml", "a larger-than-usual bottle for anyone who reaches for it often in the colder months."),
           ("Great-value gift", "a characterful Lattafa fragrance for someone who loves sweet, woody scents.")],
     faqs=[("What does Fire On Ice smell like?", "Dark fruit and spice with a boozy edge at first, then a sweet caramel-rose heart, finishing warm and resinous with woods and myrrh."),
           ("Is it very sweet?", "It has a sweet streak from the caramel and berry, but the cinnamon, moss and woody myrrh base balance it, so it reads more spicy-woody than sugary."),
           ("When is Fire On Ice best worn?", "Its warm, resinous character suits autumn and winter evenings best, though a light application works for cooler days too.")],
     note="EAN 6290360598901 = Superdrug (Lattafa Fire On Ice 110ml EDP Spray, unisex). 110ml EDP unisex = Superdrug + Notino UK + Intense Oud + Emirates Oud. "
          "Notes = Intense Oud + Emirates Oud + PerfumeStars (identical: black raspberry, cinnamon, cognac / frozen rose petals, caramel, moss / oakwood, myrrh, cedarwood, ambroxan); Notino agrees in substance (blackberry, liquor; adds oakmoss). "
          "Superdrug lists bergamot/lemon/mandarin top (conflicts – majority used). Family spicy-woody = Notino; woody = Intense Oud; gourmand/oriental tags = PerfumeStars. No safety alert seen on any page. Unisex = supplier + sources.",
     seo_t="Lattafa Fire On Ice Eau de Parfum 110ml – Unisex Spicy Woody",
     seo_d="Shop Lattafa Fire On Ice 110ml Eau de Parfum, unisex. A boozy spicy-woody scent with raspberry, cinnamon, caramel and myrrh. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Gourmand"], fr=["Spicy", "Woody", "Fruity"], pname="Fire On Ice Eau de Parfum")

# ---------------------------------------------------------------- 2 Beautiful You EDP 100ml (no pyramid)
frag(bc="6299800205256", vendor=LC, title="Louis Cardin Beautiful You Eau de Parfum 100ml", gender="Women", size="100", price="25.49", qty=1,
     pyr=[], status="needs-review",
     family="Floral · Citrus · Woody", best_for="Everyday wear, from the office to evenings out – all year round",
     hook="A bright, easy-going feminine scent – fresh citrus and delicate florals settling onto a soft, warm base.",
     opening="Louis Cardin Beautiful You Eau de Parfum 100ml is a women's fragrance made for everyday confidence. "
             "It opens fresh and luminous with a citrus lift, then moves into a gentle floral heart. "
             "As it settles, a warm, slightly sweet and woody base gives it a comforting finish without becoming overpowering. "
             "As an eau de parfum, it is designed to carry you comfortably from morning into the evening.",
     love=[("Fresh but warm", "a balance of bright citrus and soft warmth that feels polished rather than loud."),
           ("Morning to evening", "easy to wear to work and just as fitting for a dinner later on."),
           ("Large 100ml bottle", "plenty of fragrance for daily use at a friendly price."),
           ("An easy present", "a pretty, wearable scent that suits most tastes in women's fragrance.")],
     faqs=[("What kind of scent is Beautiful You?", "A fresh, feminine floral with citrus brightness on top and a soft, warm, gently sweet woody finish."),
           ("Is Beautiful You the same as Louis Cardin Beautiful Me?", "No. Beautiful Me is a separate Louis Cardin fragrance; Beautiful You is its own composition in its own bottle."),
           ("Is it strong enough for evenings?", "It is an eau de parfum, so it has more presence than an eau de toilette, but its style stays light and fresh – reapply if you want more for a night out.")],
     note="NEEDS REVIEW: no top/heart/base pyramid found from any source – general wording only. EAN 6299800205256 = Superdrug (Beautiful You 100ml EDP Spray, women) + Qogita (GTIN, EDP for Women 100ml). "
          "Fresh citrus, delicate florals, warm base = Superdrug description; citrus, floral, woody, sweet = Cosmetify. Women = supplier + Superdrug + Qogita. No safety alert seen.",
     seo_t="Louis Cardin Beautiful You Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Louis Cardin Beautiful You 100ml Eau de Parfum for women. A fresh, feminine floral with bright citrus and a soft warm base. Free UK delivery over £40.",
     of=["Floral", "Citrus"], fr=["Floral", "Citrus"], pname="Beautiful You Eau de Parfum")

# ---------------------------------------------------------------- 3 Compassion 2 Irresistible EDP 90ml
frag(bc="6299800202064", vendor=LC, title="Louis Cardin Compassion 2 Irresistible Eau de Parfum 90ml", gender="Women", size="90", price="23.49", qty=1,
     pyr=[("Top", "Floral Notes, Patchouli"), ("Heart", "Fruity Notes"), ("Base", "Amber")],
     family="Fruity · Floral · Amber", best_for="Daytime wear and relaxed outings – spring and summer especially",
     hook="A playful, sweet feminine scent – soft florals and patchouli melting into a juicy fruity heart and a warm amber glow.",
     opening="Louis Cardin Compassion 2 Irresistible Eau de Parfum 90ml is a women's fragrance launched in 2017 as a sweeter follow-up in the Compassion line. "
             "It opens on floral notes grounded by a touch of patchouli. "
             "The heart turns fruity and sweet, giving the scent its cheerful, easy-to-like character – the 'irresistible' side of its name. "
             "It finishes on soft, warm amber that lingers close to the skin. "
             "As an eau de parfum, it gives the bright fruity heart a little extra staying power.",
     love=[("Sweet and sunny", "a fruity floral that feels light-hearted and fun for warmer days."),
           ("Warm amber finish", "the amber base keeps the sweetness soft and cosy rather than sharp."),
           ("Handy 90ml size", "a generous bottle in Louis Cardin's distinctive Compassion style."),
           ("Thoughtful little treat", "an affordable gift for someone who loves fruity, feminine scents.")],
     faqs=[("How is Compassion 2 Irresistible different from the original Compassion?", "It is a separate fragrance in the same line, with a sweeter, fruit-led heart and an amber finish."),
           ("Is it a heavy fragrance?", "No – its fruity floral style is bright and playful, with the amber adding a soft warmth rather than weight."),
           ("When should I wear it?", "It is suggested for spring and summer and for daytime, making it an easy choice for work, weekends and days out.")],
     note="EAN 6299800202064 = Superdrug (Compassion 2 Irresistible EDP 90ml Spray, women). Notes = Superdrug + TJ Hughes (floral notes, patchouli / fruity notes / amber); ScentVerdict agrees and adds cotton candy (left out). "
          "2017 = TJ Hughes + ScentVerdict. Spring/summer daytime = Superdrug + TJ Hughes. Women = supplier + sources. No safety alert seen.",
     seo_t="Louis Cardin Compassion 2 Irresistible Eau de Parfum 90ml – Women's",
     seo_d="Shop Louis Cardin Compassion 2 Irresistible 90ml Eau de Parfum for women. A sweet fruity floral with patchouli and warm amber. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral"], pname="Compassion 2 Irresistible Eau de Parfum")

# ---------------------------------------------------------------- 4 Emerald Exclusif EDP 100ml
frag(bc="6299800203351", vendor=LC, title="Louis Cardin Emerald Exclusif Eau de Parfum 100ml", gender="Unisex", size="100", price="31.49", qty=1,
     pyr=[("Top", "Apple, Orange, Elemi"), ("Heart", "Geranium, Lavender"), ("Base", "Dry Wood, Tonka Bean, Vanilla")],
     family="Citrus · Aromatic · Woody", best_for="Day and evening wear – spring, autumn and winter",
     hook="A crisp, aromatic unisex scent – green apple and orange, herbal lavender and geranium, and a smooth tonka-vanilla wood base.",
     opening="Louis Cardin Emerald Exclusif Eau de Parfum 100ml is a citrus aromatic fragrance for men and women, presented in a clear green bottle with a gold cap. "
             "It opens bright and fresh with apple and orange, sharpened by peppery-resinous elemi. "
             "The heart is aromatic, with lavender and geranium giving it a clean, herbal character. "
             "It dries down on dry woods softened by tonka bean and vanilla, adding a gentle sweetness that rounds off the freshness. "
             "As an eau de parfum, it keeps that balance of zest and warmth going well into the day.",
     love=[("Fresh with depth", "zesty fruit and herbs up front, with a smooth, gently sweet woody finish."),
           ("Made to share", "a unisex aromatic that works equally well for him and for her."),
           ("Jewel-like bottle", "the emerald-green glass and gold cap look striking on a dressing table."),
           ("Three-season wear", "fresh enough for spring, warm enough for autumn and winter.")],
     faqs=[("What does Emerald Exclusif smell like?", "Crisp apple and orange with a resinous edge, then clean lavender and geranium, settling into soft woods with tonka and vanilla."),
           ("Is Emerald Exclusif for men or women?", "Both – it is a unisex citrus aromatic fragrance."),
           ("Can it be worn in the evening?", "Yes. The fresh opening suits daytime, while the tonka-vanilla wood base gives it enough warmth for evenings.")],
     note="EAN 6299800203351 = McGrocer (Emerald Exclusif EDP 100ml, unisex). EDP 100ml unisex = Rackhams + McGrocer + Red Label Outlet title. "
          "Notes = McGrocer + Rackhams (identical: apple, orange, elemi / geranium, lavender / dry wood, tonka bean, vanilla). Parfumo lists only gardenia + musk (conflict, majority used). "
          "Citrus aromatic + seasons = McGrocer + Rackhams; green bottle gold top = Rackhams only. Unisex = supplier + sources. No safety alert seen.",
     seo_t="Louis Cardin Emerald Exclusif Eau de Parfum 100ml – Unisex Aromatic",
     seo_d="Shop Louis Cardin Emerald Exclusif 100ml Eau de Parfum, unisex. A citrus aromatic scent with apple, lavender, tonka and vanilla. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Woody"], fr=["Citrus", "Lavender", "Vanilla"], pname="Emerald Exclusif Eau de Parfum")

# ---------------------------------------------------------------- 5 Ferocious Rosse EDP 100ml (one pyramid source)
frag(bc="6299800200794", vendor=LC, title="Louis Cardin Ferocious Rosse Eau de Parfum 100ml", gender="Women", size="100", price="25.49", qty=1,
     pyr=[], status="needs-review",
     family="Floral · Citrus · Musky", best_for="Day and night wear – spring, autumn and winter",
     hook="A bold, refreshing floral for women – bright citrus over a rich bouquet, finished with soft woods and musk.",
     opening="Louis Cardin Ferocious Rosse Eau de Parfum 100ml is a confident women's fragrance for those who like a strong, refreshing floral. "
             "It opens with a lively citrus sparkle before a full floral heart takes over, giving the scent its bold, feminine character. "
             "It settles into a warm base of woods and musk that leaves a lasting, sensual trail. "
             "As an eau de parfum, it is made to be noticed from day into night.",
     love=[("Bold florals", "a fearless, full-bodied floral that lives up to the Ferocious name."),
           ("Fresh lift", "the citrus opening keeps it bright and refreshing rather than heavy."),
           ("Day-to-night wear", "suitable through the day and lasting into the evening."),
           ("A confident gift", "a lovely choice for someone who likes her perfume to make a statement.")],
     faqs=[("Is Ferocious Rosse the same as Louis Cardin Ferocious?", "No. Ferocious Rosse is its own version in the Ferocious line, with a strong, refreshing floral character."),
           ("What kind of scent is Ferocious Rosse?", "A bold floral for women, opening on bright citrus and drying down to soft woods and musk."),
           ("Which seasons suit it best?", "It is suggested for spring, autumn and winter, and it can be worn throughout the day and night.")],
     note="NEEDS REVIEW: full pyramid only on one source (Superdrug: bergamot, lemon, mandarin / jasmine, lily-of-the-valley, orris, rose / amber, cedarwood, musk) – not listed; general wording used. "
          "EAN 6299800200794 = Superdrug (Ferocious Rosse EDP 100ml Spray, women). Citrus, floral, woody, musk = Cosmetify (consistent with Superdrug). Strong refreshing floral, spring/fall/winter, day and night = Superdrug. "
          "Women = supplier + Superdrug + Cosmetify. No safety alert seen.",
     seo_t="Louis Cardin Ferocious Rosse Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Louis Cardin Ferocious Rosse 100ml Eau de Parfum for women. A bold, refreshing floral with citrus, soft woods and musk. Free UK delivery over £40.",
     of=["Floral", "Citrus", "Musky"], fr=["Floral", "Citrus"], pname="Ferocious Rosse Eau de Parfum")

# ---------------------------------------------------------------- 6 Illusion EDP 100ml (men)
frag(bc="9911100199918", vendor=LC, title="Louis Cardin Illusion Eau de Parfum 100ml", gender="Men", size="100", price="27.49", qty=1,
     pyr=[("Top", "Lemon, Orange, Bergamot, Apple, Peach, Plum, Pink Pepper, Green Notes"),
          ("Heart", "Rose, Jasmine, Lily-of-the-Valley, Magnolia, Freesia"),
          ("Base", "Cedarwood, White Musk, Ambergris")],
     family="Citrus · Aquatic · Floral", best_for="Day and evening wear – spring, autumn and winter",
     hook="A fresh, airy scent with a sparkling citrus-fruit opening, a clean floral heart and a smooth cedar and ambergris finish.",
     opening="Louis Cardin Illusion Eau de Parfum 100ml is a fresh fragrance for men, launched in 2018 and the original of the Illusion line that also includes Illusion Oud and Illusion Gold. "
             "It opens with a bright burst of lemon, orange and bergamot, rounded by apple, peach and plum and sparked with pink pepper and green notes. "
             "The heart is clean and floral, with rose, jasmine, lily-of-the-valley, magnolia and freesia adding a soft, airy feel. "
             "It dries down to cedarwood, white musk and ambergris for a smooth, slightly marine finish. "
             "As an eau de parfum, it keeps its freshness going from day into evening.",
     love=[("Clean and bright", "a citrus-fruit opening with an aquatic lightness that feels effortlessly fresh."),
           ("Soft floral twist", "a gentle floral heart gives it more polish than a typical sporty fresh scent."),
           ("Easy all-rounder", "smart enough for the office and relaxed enough for weekends."),
           ("Value 100ml bottle", "a full-size eau de parfum that makes a dependable everyday signature.")],
     faqs=[("How is Illusion different from Illusion Oud?", "Illusion is the fresh, citrus-aquatic original; Illusion Oud is a separate, darker woody fragrance in the same line."),
           ("Is Illusion a fresh or warm fragrance?", "Mainly fresh – bright citrus and fruit with an airy floral heart – with cedar, musk and ambergris adding a smooth, gently warm base."),
           ("Can women wear Illusion too?", "It is sold as a men's fragrance, but its clean citrus-floral character is soft enough that some women enjoy it as well.")],
     note="EAN 9911100199918 = Superdrug (Illusion EDP 100ml, Fragrance For Him). Notes = Superdrug + Rackhams (identical full pyramid); McGrocer gives a shorter matching subset. "
          "2018 = Superdrug + Rackhams + McGrocer. Citrus/aquatic = Rackhams tags; 'floral aqua' = Superdrug + McGrocer. Seasons = Superdrug + Rackhams + McGrocer. "
          "GENDER CONFLICT: Superdrug category + Rackhams ('Illusion Homme') = men, but Superdrug and McGrocer description text say 'for women' – supplier gender Men kept. No safety alert seen.",
     seo_t="Louis Cardin Illusion Eau de Parfum 100ml – Men's Citrus Aquatic",
     seo_d="Shop Louis Cardin Illusion 100ml Eau de Parfum for men. A fresh citrus aquatic with bergamot, apple, jasmine and ambergris. Free UK delivery over £40.",
     of=["Citrus", "Aquatic", "Floral"], fr=["Citrus", "Aquatic", "Fresh"], pname="Illusion Eau de Parfum")

# ---------------------------------------------------------------- 7 Kings of Fortune EDP 100ml
frag(bc="6299800200206", vendor=LC, title="Louis Cardin Kings of Fortune Eau de Parfum 100ml", gender="Men", size="100", price="30.49", qty=1,
     pyr=[("Top", "Lemon, Bergamot"), ("Heart", "Rose, Honey, Jasmine"), ("Base", "Cedarwood, Musk, Patchouli, Tonka Bean")],
     family="Oriental · Woody · Floral", best_for="Evenings and special occasions – autumn, winter and spring",
     hook="A rich, regal men's scent – zesty citrus giving way to honeyed rose and jasmine over cedar, patchouli and tonka.",
     opening="Louis Cardin Kings of Fortune Eau de Parfum 100ml is an oriental woody fragrance for men, launched in 2018. "
             "It opens with a crisp, zesty burst of lemon and bergamot. "
             "The heart is unexpectedly lush: rose and jasmine sweetened with golden honey, giving the scent its opulent, kingly feel. "
             "It dries down to cedarwood, musk, patchouli and tonka bean for a warm, smooth and lingering woody finish. "
             "As an eau de parfum, it has the depth to last well into the night.",
     love=[("Honeyed richness", "a warm, sweet floral heart that sets it apart from everyday citrus-woods."),
           ("Night-ready", "a long-wearing eau de parfum that carries through evenings out."),
           ("Grown-up and refined", "a classic, sophisticated character for confident wear."),
           ("Gift fit for a king", "a generous 100ml bottle that makes a great present for birthdays or Christmas.")],
     faqs=[("What does Kings of Fortune smell like?", "Bright lemon and bergamot first, then a honey-sweet rose and jasmine heart, finishing warm with cedar, patchouli, musk and tonka."),
           ("Is Kings of Fortune too floral for men?", "No – the rose and jasmine are wrapped in honey, woods and patchouli, so the overall effect is warm, oriental and masculine."),
           ("Which season is it best for?", "Its warmth suits autumn and winter best, and it is also suggested for spring evenings.")],
     note="EAN 6299800200206 = Welzo (GTIN, Kings of Fortune EDP 100ml, men's) + Oasis Fashion (SKU M6299800200206, Mens EDP 100ml). "
          "Notes = Rackhams + Oasis + Fragplace (identical: lemon, bergamot / rose, honey, jasmine / cedarwood, musk, patchouli, tonka). Anabis gives a different flat list (incense, oud, sandalwood…) and ScentVerdict a short one (spicy / amber, sandalwood) – majority used. "
          "Oriental woody = Rackhams + Oasis; 2018 = Fragplace only (kept as stated). Seasons/through the night = Rackhams + Oasis. Men = supplier + sources (Anabis lists both). No safety alert seen.",
     seo_t="Louis Cardin Kings of Fortune Eau de Parfum 100ml – Men's Oriental",
     seo_d="Shop Louis Cardin Kings of Fortune 100ml Eau de Parfum for men. An oriental woody scent with honey, rose, patchouli and tonka. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Floral"], fr=["Oriental", "Woody", "Rose"], pname="Kings of Fortune Eau de Parfum")

# ---------------------------------------------------------------- 8 Le Vert EDP 100ml
frag(bc="6299800203955", vendor=LC, title="Louis Cardin Le Vert Eau de Parfum 100ml", gender="Men", size="100", price="25.49", qty=1,
     pyr=[("Top", "Bergamot, Mandarin Orange"), ("Heart", "Rose, Jasmine"), ("Base", "Sandalwood, Patchouli, Musk")],
     family="Citrus · Woody · Floral", best_for="Everyday wear, day or night – spring and summer especially",
     hook="A clean, citrus-fresh men's scent – bergamot and mandarin over a smooth floral heart and a sandalwood-patchouli base.",
     opening="Louis Cardin Le Vert Eau de Parfum 100ml is a fresh, citrusy fragrance for men, launched in 2019. "
             "It opens bright and uplifting with bergamot and mandarin orange. "
             "A soft heart of rose and jasmine adds a refined, modern smoothness. "
             "It settles into a warm, woody base of sandalwood, patchouli and musk that gives the freshness a grounded, sophisticated finish. "
             "As an eau de parfum, it stays with you comfortably from day into night.",
     love=[("Crisp and clean", "a fresh citrus opening that feels instantly energising."),
           ("Smooth woody finish", "sandalwood and patchouli add warmth and polish to the dry-down."),
           ("Relaxed sophistication", "an easy, modern scent that fits office days and casual evenings alike."),
           ("Everyday signature", "a 100ml bottle that is ideal as a go-to daily fragrance.")],
     faqs=[("What does Le Vert smell like?", "Fresh bergamot and mandarin first, then a soft rose and jasmine heart, drying down to sandalwood, patchouli and musk."),
           ("Is Le Vert a green fragrance?", "Despite the name, its character is mainly citrus-fresh with a woody base rather than strongly green or leafy."),
           ("Is it suitable for daily wear?", "Yes – it is clean and relaxed enough for every day, and works for both daytime and evenings.")],
     note="EAN 6299800203955 not found on any retailer page – identity from name/size. EDP 100ml = TJ Hughes + Rackhams (Rackhams has no notes). "
          "Notes = TJ Hughes + ScentVerdict (identical: bergamot, mandarin / rose, jasmine / sandalwood, patchouli, musk). 2019 = TJ Hughes + ScentVerdict. Citrus = TJ Hughes; clean/fresh = ScentVerdict. "
          "Spring/summer suggestion is ours from the citrus style (TJ Hughes: day or night). Men = supplier + TJ Hughes + ScentVerdict. No safety alert seen.",
     seo_t="Louis Cardin Le Vert Eau de Parfum 100ml – Men's Citrus Woody",
     seo_d="Shop Louis Cardin Le Vert 100ml Eau de Parfum for men. A fresh citrus scent with bergamot, mandarin, jasmine and sandalwood. Free UK delivery over £40.",
     of=["Citrus", "Woody"], fr=["Citrus", "Sandalwood", "Fresh"], pname="Le Vert Eau de Parfum")

# ---------------------------------------------------------------- 9 Misa Magribi EDP 100ml (one pyramid source)
frag(bc="6299800203221", vendor=LC, title="Louis Cardin Misa Magribi Eau de Parfum 100ml", gender="Unisex", size="100", price="31.99", qty=1,
     pyr=[], status="needs-review",
     family="Oriental · Woody · Spicy", best_for="Evenings and nights out – autumn and winter especially",
     hook="A warm, distinctive oriental for everyone – spicy and woody, with a rich amber glow.",
     opening="Louis Cardin Misa Magribi Eau de Parfum 100ml is a unisex oriental fragrance with a warm, spicy and woody character. "
             "It is designed to frame a distinctive oriental trail, moving from a lively, spiced opening to a deeper, ambery dry-down. "
             "The result is an enveloping scent that feels at home on cooler days and evenings out. "
             "As an eau de parfum, it gives a rich presence that develops on the skin.",
     love=[("Classic oriental warmth", "spice, woods and amber in the rich style of Middle Eastern perfumery."),
           ("For everyone", "a true unisex fragrance to wear or share."),
           ("Day to night", "suits a daytime outing as well as a night out."),
           ("A warming gift", "a lovely choice for anyone who enjoys deep, ambery scents.")],
     faqs=[("What kind of fragrance is Misa Magribi?", "A warm oriental with spicy and woody facets and an amber-rich finish."),
           ("Is Misa Magribi unisex?", "Yes – it is sold as a unisex fragrance for both men and women."),
           ("When is it best to wear?", "Its warmth makes it ideal for cooler months and evenings, though it can also be worn in the day.")],
     note="NEEDS REVIEW: full pyramid only on one source (TJ Hughes: bergamot, cardamom / rose, orange blossom, aromatic accords / oud wood, amber, vanilla, musk; 2019; oriental woody) – not listed; general wording used. "
          "EAN 6299800203221 = Superdrug (Misa Magribi 100ml EDP Spray, Unisex Perfume; 'distinctive oriental', daytime or night out). Oriental = Superdrug + TJ Hughes; warm spicy woody amber = TJ Hughes. "
          "Unisex = supplier + Superdrug + TJ Hughes. No safety alert seen.",
     seo_t="Louis Cardin Misa Magribi Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Louis Cardin Misa Magribi 100ml Eau de Parfum, unisex. A warm oriental fragrance with spicy, woody and amber facets. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Spicy", "Woody"], pname="Misa Magribi Eau de Parfum")

# ---------------------------------------------------------------- 10 Mogul EDP 100ml
frag(bc="6299800203702", vendor=LC, title="Louis Cardin Mogul Eau de Parfum 100ml", gender="Men", size="100", price="32.99", qty=1,
     pyr=[("Top", "Labdanum"), ("Heart", "Patchouli"), ("Base", "Oud, Rose, Sandalwood")],
     family="Woody · Oriental · Floral", best_for="Evenings and special occasions – autumn and winter, also spring",
     hook="A deep, opulent men's scent – resinous labdanum and earthy patchouli over a rich base of oud, rose and sandalwood.",
     opening="Louis Cardin Mogul Eau de Parfum 100ml is a floral oriental fragrance for men, launched in 2018, with a character as grand as its name. "
             "It opens warm and resinous with labdanum, giving an amber-like richness from the first spray. "
             "Earthy patchouli forms the heart, deepening the scent. "
             "It settles on a luxurious base of oud, rose and sandalwood – the oud bringing smoky depth while rose softens it into a refined, regal trail. "
             "As an eau de parfum, it is made for a lasting, noticeable presence.",
     love=[("Opulent oud and rose", "the classic pairing of Middle Eastern perfumery, made smooth by sandalwood."),
           ("Warm from the first spray", "resinous labdanum gives instant depth instead of a fleeting citrus top."),
           ("Evening statement", "a rich, confident scent for dinners, events and special nights."),
           ("Impressive gift", "a full 100ml bottle for anyone who loves deep, woody fragrances.")],
     faqs=[("What does Mogul smell like?", "Rich and resinous: labdanum at the start, earthy patchouli in the middle and a smooth oud, rose and sandalwood finish."),
           ("Is Mogul a strong oud fragrance?", "Oud is part of the base, balanced by rose and sandalwood, so it comes across as warm and smooth rather than harsh."),
           ("Can it be worn in the daytime?", "It is best suited to cooler days and evenings, but a light application works for daytime too.")],
     note="EAN 6299800203702 not found on any retailer page – identity from name/size. EDP 100ml men = Rackhams + McGrocer + Red Label Outlet title. "
          "Notes = ScentVerdict (labdanum / patchouli / oud, rose, sandalwood) + McGrocer (labdanum, patchouli; base agarwood/oud, rose, sandalwood). Rackhams gives a different pyramid (citrus, geranium / rose, raspberry, saffron, cardamom / patchouli, agarwood, musk, leather) – majority used. "
          "Floral oriental = Rackhams + McGrocer; 2018 = Rackhams + McGrocer + ScentVerdict. Seasons (spring, fall, winter) = McGrocer. Men = supplier + sources. No safety alert seen.",
     seo_t="Louis Cardin Mogul Eau de Parfum 100ml – Men's Oud Oriental",
     seo_d="Shop Louis Cardin Mogul 100ml Eau de Parfum for men. A rich floral oriental with labdanum, patchouli, oud, rose and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Floral"], fr=["Woody", "Rose", "Sandalwood"], pname="Mogul Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
