import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
YV = "Yardley"
YCLAIM = "Yardley states it is made with 94% naturally derived ingredients, is cruelty free and suitable for vegans."

# ---------------------------------------------------------------- 1 Versace Eau Fraîche Extrême EDP 100ml
frag(bc="8011003890989", vendor="Versace", title="Versace Eau Fraîche Extrême Eau de Parfum 100ml", gender="Unisex", size="100", price="62.99", qty=5,
     pyr=[("Top", "Lemon, Orange Blossom, Geranium"), ("Heart", "Pink Pepper, Clary Sage, Lavender"), ("Base", "Cedarwood, Ambrox, Musk")],
     family="Aromatic · Fougère · Fresh", best_for="Daytime, the office and warm-weather evenings – spring and summer especially",
     hook="A crisp, modern aromatic fougère – sparkling lemon and orange blossom, a peppery lavender-sage heart and a clean cedar-ambrox trail.",
     opening="Versace Eau Fraîche Extrême Eau de Parfum 100ml is the deeper, longer-wearing eau de parfum take on the Eau Fraîche line, listed here as a unisex fragrance. "
             "It opens bright and zesty with lemon and orange blossom, edged with a green touch of geranium. "
             "Pink pepper then adds a lively spark to an aromatic heart of clary sage and lavender, giving the freshness a more grown-up, herbal backbone. "
             "The drydown settles on Virginia cedarwood, ambrox and musk – this is the 'Extrême': the airy freshness of the original is anchored by a warmer, more substantial woody-ambery base. "
             "As an eau de parfum, it gives a fuller, more lasting wear than an eau de toilette.",
     love=[("Freshness with depth", "the clean, citrus energy Eau Fraîche is known for, made richer and more enduring by woods and ambrox."),
           ("Easy all-day wear", "bright enough for the office, smooth enough to carry on into the evening."),
           ("Polished bottle", "a rectangular, high-shine glass flacon that looks sharp on any shelf."),
           ("Generous 100ml", "a large size for anyone who wants a dependable warm-weather signature.")],
     faqs=[("How is Eau Fraîche Extrême different from the original Eau Fraîche?", "The original is a light eau de toilette; Extrême is an eau de parfum with an aromatic sage-and-lavender heart and a cedarwood, ambrox and musk base, so it feels fuller and lasts longer."),
           ("Is it a fougère?", "Yes – retailers class it as an aromatic fougère, built on the classic citrus, lavender and woody structure but given a bright, modern twist."),
           ("Is it only for men?", "Versace presents the Eau Fraîche line in its men's range, but its fresh citrus-aromatic character is easy for anyone to wear; we list it as unisex.")],
     note="EAN 8011003890989 = glam4u.gr (Versace Man Eau Fraîche Extrême EDP 100ml) + eBay.de 100ml listing title. EDP 100ml = Sephora UK + Escentual + John Lewis. "
          "Notes = Sephora UK + Parfumo (lemon, orange blossom, geranium / pink pepper, clary sage, lavender / cedarwood, ambrox, musk); Escentual has same notes but puts pink pepper top and geranium heart – majority used. "
          "Aromatic fougère = Sephora UK + Escentual. Launch 2025 = Parfumo only (left out). Rectangular high-polish bottle = Escentual. "
          "GENDER: supplier says Unisex (kept), but Sephora/Escentual/Parfumo all sell it as men's and our existing 50ml (15486449647956) is tagged Men – please check gender.",
     seo_t="Versace Eau Fraîche Extrême Eau de Parfum 100ml – Unisex Aromatic",
     seo_d="Shop Versace Eau Fraîche Extrême 100ml Eau de Parfum. A fresh aromatic fougère with lemon, lavender, cedarwood and ambrox. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Fresh"], fr=["Citrus", "Lavender", "Woody"], pname="Eau Fraîche Extrême", status="needs-review")

# ---------------------------------------------------------------- 2 Versace L'Homme EDT 100ml
frag(bc="8018365140103", vendor="Versace", title="Versace L'Homme Eau de Toilette 100ml", gender="Men", size="100", price="31.49", qty=5,
     pyr=[("Top", "Basil, Bergamot, Lemon, Petitgrain, Green Notes"), ("Heart", "Carnation, Cinnamon, Rose, Jasmine, Patchouli, Sandalwood, Cedar"),
          ("Base", "Leather, Labdanum, Amber, Tonka Bean, Vanilla, Musk, Oakmoss")],
     family="Leather · Chypre · Spicy", best_for="Evenings, smart occasions and cooler days – autumn and winter especially",
     hook="A classic, confident Versace for men – green basil and bergamot over spicy carnation and cinnamon, resting on warm leather and amber.",
     opening="Versace L'Homme Eau de Toilette 100ml is one of the house's original men's fragrances, a 1980s classic with a bold, unmistakably Italian character. "
             "It opens with fresh green notes, basil, bergamot, lemon and petitgrain, crisp and slightly herbal. "
             "The heart turns warm and spicy, with carnation and cinnamon woven through rose, jasmine and a woody seam of patchouli, sandalwood and cedar. "
             "It dries down to a rich chypre-style base of leather, labdanum, amber, tonka, vanilla, musk and oakmoss – a deep, masculine finish that gives the name 'L'Homme' its meaning. "
             "As an eau de toilette, it wears comfortably while still leaving a distinctive trail.",
     love=[("A true vintage-style signature", "a heritage Versace composition for men who like a fragrance with presence and character."),
           ("Spice and leather", "the warmth of carnation and cinnamon over a leathery base makes it feel refined rather than sweet."),
           ("Great value classic", "a full 100ml of a designer scent with decades of loyal wearers."),
           ("Gift for the traditionalist", "ideal for someone who prefers rich, old-school masculinity to today's light freshies.")],
     faqs=[("Is Versace L'Homme the same as Versace Pour Homme?", "No. L'Homme is the classic 1980s spicy-leather composition; Versace Pour Homme is a separate, much fresher aromatic fragrance launched later."),
           ("What kind of man suits L'Homme?", "Anyone who enjoys warm, spicy and leathery scents with a traditional chypre feel – it reads mature, polished and confident."),
           ("Can I wear it in summer?", "Its green, citrus opening is bright, but the leather and amber base is rich, so it is at its best in the evening and in cooler months; apply lightly on warm days.")],
     note="EAN 8018365140103 = PerfumesClub UK (labelled EAN) + barcode in Notino UK and Tendance-parfums image file names. EDT 100ml men = Notino + PerfumesClub + Tendance + Harrods/Lookfantastic titles. "
          "Notes = Notino + PerfumesClub + Tendance (basil, bergamot, green notes, citrus/lemon; petitgrain = PerfumesClub + Tendance / carnation, cinnamon, patchouli, sandalwood, rose, cedar, jasmine (all 3) / "
          "leather, labdanum, amber, tonka, vanilla, musk (all 3), oakmoss = PerfumesClub + Tendance). Family: leather = Notino, woody chypre = Tendance, spicy = PerfumesClub – combined. "
          "1986 = Notino + PerfumesClub; written as '1980s classic' (other sources say 1984). Perfumer Roger Pellegrino = Tendance only (left out). Men = supplier + sources.",
     seo_t="Versace L'Homme Eau de Toilette 100ml – Men's Spicy Leather",
     seo_d="Shop Versace L'Homme 100ml Eau de Toilette for men. A classic spicy leather fragrance with basil, carnation, cinnamon and amber. Free UK delivery over £40.",
     of=["Leather", "Spicy", "Woody"], fr=["Spicy", "Woody", "Citrus"], pname="L'Homme", **EDT)

# ---------------------------------------------------------------- 3 Yardley Bluebell & Sweet Pea EDT 125ml
frag(bc="5056179301542", vendor=YV, title="Yardley Bluebell & Sweet Pea Eau de Toilette 125ml", gender="Women", size="125", price="20.49", qty=4,
     pyr=[("Top", "Citrus, Bergamot, Lemon, Cassis"), ("Heart", "Bluebell, Rose, Lily of the Valley, Sweet Pea"), ("Base", "Woody Notes, Vanilla, Musk")],
     family="Floral · Fruity · Fresh", best_for="Daytime, weekends and springtime outings – spring and summer especially",
     hook="A light, flirty fruity floral – zesty bergamot and cassis opening onto bluebell and sweet pea, softened by vanilla and musk.",
     opening="Yardley Bluebell & Sweet Pea Eau de Toilette 125ml is a fresh, feminine women's fragrance from Yardley's contemporary floral range. "
             "It opens with a bright burst of citrus, bergamot and lemon, made juicy by a touch of cassis. "
             "At its heart, bluebell and sweet pea bloom alongside rose and lily of the valley, giving that airy, garden-in-spring feel the name promises. "
             "It dries down to smooth woody notes, vanilla and musk, keeping the bouquet soft and gently warm on the skin. "
             "As an eau de toilette, it is light and easy to reapply through the day.",
     love=[("Spring in a bottle", "bluebell and sweet pea capture the feel of an English garden in bloom."),
           ("Light and uplifting", "a fresh fruity floral that never feels heavy, ideal for every day."),
           ("Kind credentials", "Yardley describes it as cruelty free and suitable for vegans."),
           ("Big 125ml bottle", "plenty to spritz freely – a lovely, affordable gift.")],
     faqs=[("What does bluebell smell like in a perfume?", "Here it comes across as fresh, green and dewy, sitting with sweet pea and lily of the valley for a delicate, springlike floral."),
           ("Is it a sweet fragrance?", "Only lightly: cassis adds fruitiness and vanilla a soft warmth, but citrus and florals keep it fresh rather than sugary."),
           ("How should I apply it?", "Yardley suggests spraying lightly onto pulse points in the morning and refreshing during the day with its matching body sprays.")],
     note="EAN 5056179301542 = Superdrug (Yardley London Bluebell EDT 125ml). EDT 125ml = Superdrug + Boots + Fragrance Direct. "
          "Notes = agreed by Boots + Fragrance Direct + Superdrug (citrus, bergamot, lemon, cassis / bluebell, rose, lily of the valley, sweet pea / woody notes, vanilla, musk); "
          "Boots also lists peach, pepper, sandalwood, cedarwood, amber; FD/Superdrug add jasmine, peony – left out. Fruity floral = Boots + FD. Cruelty free/vegan = Boots. Application tip = Boots + Superdrug. Women = supplier + sources.",
     seo_t="Yardley Bluebell & Sweet Pea Eau de Toilette 125ml – Women's Floral",
     seo_d="Shop Yardley Bluebell & Sweet Pea 125ml Eau de Toilette for women. A light fruity floral with cassis, bluebell and musk. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Fresh"], fr=["Floral", "Fruity", "Citrus"], pname="Bluebell & Sweet Pea", **EDT)

# ---------------------------------------------------------------- 4 Yardley English Daffodil EDT 125ml
frag(bc="5056179306325", vendor=YV, title="Yardley English Daffodil Eau de Toilette 125ml", gender="Women", size="125", price="18.99", qty=5,
     pyr=[("Top", "Grapefruit Blossom, Lemon Zest"), ("Heart", "Daffodil, Lily of the Valley, Jasmine"), ("Base", "Musk, Cedarwood, Amber")],
     family="Floral · Green · Woody", best_for="Sunny days, daytime and casual wear – spring and early summer especially",
     hook="A lively, sun-filled green floral – sparkling grapefruit blossom and lemon zest around a bright daffodil heart.",
     opening="Yardley English Daffodil Eau de Toilette 125ml is a cheerful women's fragrance that celebrates one of Britain's best-loved spring flowers. "
             "It opens vibrant and luminous with grapefruit blossom and lemon zest. "
             "The heart is green and floral: daffodil takes the lead, with lily of the valley and jasmine adding softness and a fresh, dewy lift. "
             "A clean base of musk, cedarwood and amber gives it a gentle woody warmth, so the brightness stays smooth rather than sharp. "
             "As an eau de toilette, it is a light, easy daytime scent.",
     love=[("Sunshine on the skin", "a bright, optimistic floral that feels like the first warm day of spring."),
           ("Green, not powdery", "grapefruit, lemon and daffodil keep it crisp and modern."),
           ("Naturally minded", YCLAIM),
           ("Thoughtful little gift", "a 125ml bottle that makes a lovely Mother's Day or spring birthday present.")],
     faqs=[("What does English Daffodil smell like?", "Fresh and sunny: zesty grapefruit and lemon first, then a green, dewy daffodil and lily of the valley heart over soft cedar, musk and amber."),
           ("Is it a strong fragrance?", "No – it is a light eau de toilette made for easy daytime wear, so you can spritz it generously and top up later."),
           ("Is it vegan?", "Yardley states that English Daffodil is suitable for vegans and cruelty free, and comes in an FSC-certified carton.")],
     note="EAN 5056179306325 = Superdrug (Daffodil EDT 125ml). EDT 125ml = yardleylondon.co.uk + Boots IE + Superdrug. "
          "Notes = yardleylondon.co.uk + Boots IE (identical pyramid). 'Lively sun-filled green, woody, floral' = Yardley + Boots. 94% naturally derived/vegan/cruelty free/FSC carton = Yardley site. Women = supplier + sources.",
     seo_t="Yardley English Daffodil Eau de Toilette 125ml – Women's Green Floral",
     seo_d="Shop Yardley English Daffodil 125ml Eau de Toilette for women. A sunny green floral with grapefruit, daffodil and cedar. Free UK delivery over £40.",
     of=["Floral", "Fresh", "Woody"], fr=["Floral", "Citrus", "Fresh"], pname="English Daffodil", **EDT)

# ---------------------------------------------------------------- 5 Yardley English Jasmine EDT 125ml
frag(bc="5056179305441", vendor=YV, title="Yardley English Jasmine Eau de Toilette 125ml", gender="Women", size="125", price="18.99", qty=5,
     pyr=[("Top", "Lemon, Mandarin"), ("Heart", "Jasmine, Tuberose"), ("Base", "Musk, Cedarwood")],
     family="White Floral · Citrus · Musky", best_for="Day-to-evening wear and warm summer nights – spring and summer especially",
     hook="An opulent white floral – sparkling lemon and mandarin giving way to heady jasmine and tuberose on soft musk.",
     opening="Yardley English Jasmine Eau de Toilette 125ml is a women's white floral fragrance with a sunny, sparkling start. "
             "It opens with lemon and mandarin, entwined with delicate touches of calamondin and frangipani. "
             "Jasmine then blossoms at the heart, richly paired with creamy tuberose for a lush, romantic floral character that truly lives up to the name. "
             "It settles into a clean, comforting base of musk and cedarwood that softens the florals as it wears. "
             "As an eau de toilette, it gives a light but luxurious floral veil.",
     love=[("Jasmine at its best", "a generous, heady white floral that feels far more indulgent than its price."),
           ("Bright, not heavy", "a citrus opening and musky base keep the richness fresh and wearable."),
           ("Vegan-friendly", YCLAIM),
           ("Romantic gift", "a pretty 125ml bottle for anyone who loves classic floral perfumes.")],
     faqs=[("Is English Jasmine a heavy white floral?", "It is rich at heart, with jasmine and tuberose, but the lemon and mandarin opening and soft musk base keep it airy enough for daytime."),
           ("What is calamondin?", "A small, tangy citrus fruit; here it adds a juicy, sparkling edge to the opening alongside lemon and mandarin."),
           ("How do I make it last longer?", "Spray lightly onto pulse points, ideally on moisturised skin, and refresh during the day – eau de toilette is designed to be reapplied.")],
     note="EAN 5056179305441 = Superdrug (Jasmine EDT 125ml). EDT 125ml = yardleylondon.co.uk + Boots + Superdrug. "
          "Notes = yardleylondon.co.uk + Boots (same wording, tiers not labelled: lemon, mandarin / jasmine, tuberose / musk, cedarwood; calamondin and frangipani described as 'delicate notes' – tier unclear, so only mentioned in the text). "
          "Opulent white floral = Yardley + Boots. Vegan = Yardley + Boots; 94% naturally derived/cruelty free = Yardley. Women = supplier + sources.",
     seo_t="Yardley English Jasmine Eau de Toilette 125ml – Women's White Floral",
     seo_d="Shop Yardley English Jasmine 125ml Eau de Toilette for women. An opulent white floral with mandarin, jasmine and tuberose. Free UK delivery over £40.",
     of=["Floral", "Citrus", "Musky"], fr=["Jasmine", "Floral", "Citrus"], pname="English Jasmine", **EDT)

# ---------------------------------------------------------------- 6 Yardley English Lavender EDT 125ml
frag(bc="5060322952208", vendor=YV, title="Yardley English Lavender Eau de Toilette 125ml", gender="Women", size="125", price="20.49", qty=5,
     pyr=[("Top", "Bergamot, Clary Sage"), ("Heart", "English Lavender, Eucalyptus, Geranium, Jasmine, Chamomile, Violet"), ("Base", "Woody Notes, Vanilla, Patchouli")],
     family="Aromatic · Floral · Fresh", best_for="Everyday wear, day into evening – all year round",
     hook="A modern take on a British icon – calming English lavender with bergamot, clary sage and a soft vanilla-wood finish.",
     opening="Yardley English Lavender Eau de Toilette 125ml is a women's fragrance that reworks the house's famous original English Lavender into a lighter, more contemporary scent. "
             "It opens fresh and aromatic with bergamot and clary sage. "
             "The heart is all about calming English lavender, rounded out with eucalyptus, geranium, jasmine, chamomile and violet for a soft, floral-herbal glow. "
             "It finishes on woods, vanilla and patchouli, adding a gentle warmth that lets the lavender linger. "
             "As an eau de toilette, it is light and elegant enough for both day and evening.",
     love=[("A heritage scent, refreshed", "Yardley's signature lavender made modern, fresh and wearable."),
           ("Calm and comforting", "soothing lavender and chamomile make it a lovely, relaxing everyday scent."),
           ("Day to evening", "light enough for the office, with a soft vanilla-wood base for later."),
           ("Big 125ml bottle", "a generous size and a classic gift for lavender lovers.")],
     faqs=[("Is this the Original English Lavender?", "No – this is Yardley's modern version, inspired by the original but lighter and fresher, with bergamot, clary sage and a vanilla-wood base."),
           ("Does it smell herbal or floral?", "Both: the lavender and clary sage give an aromatic, herbal freshness, while jasmine, violet and geranium soften it into a gentle floral."),
           ("Is it only for women?", "It is sold as a women's fragrance, but lavender is a classic unisex note, so anyone who loves a clean, calming scent can enjoy it.")],
     note="EAN 5060322952208 = Superdrug (mp-00163620, Floral Lavender EDT 125ml) + McGrocer UAE. EDT 125ml = Superdrug + Boots. "
          "Notes = Boots + Superdrug + McGrocer (bergamot, clary sage / English lavender, eucalyptus, geranium, jasmine, chamomile, violet / wood, vanilla, patchouli). "
          "NB Superdrug's features list and yardleylondon.co.uk 'Original English Lavender' page give the ORIGINAL pyramid (lavender leaves, neroli, clary sage / lavender oil, geranium / sandalwood, tonka) – this EAN is the modern version per Superdrug/McGrocer. "
          "'Modern version of original, day or evening' = Superdrug + McGrocer + Boots. Women = supplier + sources.",
     seo_t="Yardley English Lavender Eau de Toilette 125ml – Women's Aromatic",
     seo_d="Shop Yardley English Lavender 125ml Eau de Toilette for women. A modern, calming lavender with bergamot, clary sage and vanilla. Free UK delivery over £40.",
     of=["Aromatic", "Floral", "Fresh"], fr=["Lavender", "Floral", "Fresh"], pname="English Lavender", **EDT)

# ---------------------------------------------------------------- 7 Yardley Freesia & Bergamot EDT 125ml
frag(bc="5056179301658", vendor=YV, title="Yardley Freesia & Bergamot Eau de Toilette 125ml", gender="Women", size="125", price="19.99", qty=4,
     pyr=[("Top", "Bergamot, Lemon, Mandarin, Cypress"), ("Heart", "Freesia, Lily of the Valley, Ginger, Pepper"), ("Base", "Sandalwood, Musk, Amber")],
     family="Citrus · Floral · Spicy", best_for="Mornings, work and active days – spring and summer especially",
     hook="An energising citrus floral – zesty bergamot and mandarin, a freesia heart warmed by ginger, and a soft amber-musk finish.",
     opening="Yardley Freesia & Bergamot Eau de Toilette 125ml is a refreshing women's fragrance from Yardley's contemporary floral range. "
             "It opens with a zing of bergamot, lemon and mandarin, sharpened by green cypress. "
             "Freesia and lily of the valley form an airy floral heart, given an unexpected lift by warm ginger and a pinch of pepper. "
             "It dries down to sandalwood, musk and amber, a smooth, cosy base that keeps the citrus from fading too quickly. "
             "As an eau de toilette, it is a bright, uplifting everyday spritz.",
     love=[("Instant pick-me-up", "a burst of bergamot and citrus that feels wonderfully awake and fresh."),
           ("A twist of spice", "ginger and pepper give the floral heart a modern, characterful edge."),
           ("Cruelty free", "Yardley describes it as suitable for vegans, with a vegetable-derived alcohol base."),
           ("Easy everyday scent", "light enough for the office, school run or gym bag.")],
     faqs=[("Is Freesia & Bergamot more citrus or floral?", "It starts mostly citrus, with bergamot, lemon and mandarin, then becomes a soft freesia floral with a gentle spicy warmth."),
           ("Does the ginger make it spicy?", "Only subtly – ginger and pepper add a warm sparkle to the florals rather than heat."),
           ("Is it good for daytime?", "Yes, it is a light, energising eau de toilette that suits mornings, work and warm days especially well.")],
     note="EAN 5056179301658 = Superdrug (Bergamot EDT 125ml) + Notino UK image file name. EDT 125ml = Boots + Superdrug + Notino. "
          "Notes = agreed by Boots + Superdrug (bergamot, lemon, mandarin, cypress / freesia, lily of the valley (muguet), ginger, pepper / sandalwood, musk, amber); "
          "Boots also has lavender, olibanum; Superdrug peony – left out. Citrus floral, energising = Boots + Superdrug. Vegan/vegetable-derived alcohol = Boots. Women = supplier + sources.",
     seo_t="Yardley Freesia & Bergamot Eau de Toilette 125ml – Women's Citrus",
     seo_d="Shop Yardley Freesia & Bergamot 125ml Eau de Toilette for women. An energising citrus floral with freesia, ginger and musk. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Spicy"], fr=["Citrus", "Floral", "Spicy"], pname="Freesia & Bergamot", **EDT)

# ---------------------------------------------------------------- 8 Yardley Gardenia & Cassis EDT 125ml
frag(bc="5056179305335", vendor=YV, title="Yardley Gardenia & Cassis Eau de Toilette 125ml", gender="Women", size="125", price="18.99", qty=5,
     pyr=[("Top", "Cassis, Fruit Blossoms"), ("Heart", "Gardenia, Jasmine"), ("Base", "Sandalwood, Amber")],
     family="Fruity · White Floral · Woody", best_for="Everyday wear and relaxed evenings – all year round",
     hook="A fruity white floral with a cocooning finish – juicy cassis and fruit blossoms over creamy gardenia and warm sandalwood.",
     opening="Yardley Gardenia & Cassis Eau de Toilette 125ml is a women's fragrance from Yardley's Contemporary Classics range, pairing ripe berries with a lush white flower. "
             "It opens energising and bright with cassis and fruit blossoms. "
             "The heart is rich and creamy gardenia, with jasmine adding a soft, sunny glow. "
             "It settles into a woody, ambery base of sandalwood and amber, giving the caring, cocoon-like finish the brand describes. "
             "As an eau de toilette, it is fresh enough for every day, with a comforting warmth as it wears.",
     love=[("Fruit meets flower", "tangy blackcurrant brings a playful, modern twist to classic creamy gardenia."),
           ("Comforting drydown", "warm sandalwood and amber wrap the florals in a soft, cosy finish."),
           ("Feel-good choice", YCLAIM),
           ("Pretty, affordable gift", "a 125ml bottle that suits anyone who loves fruity florals.")],
     faqs=[("What does cassis smell like?", "Cassis is blackcurrant: juicy, slightly tart and berry-bright, which keeps the creamy gardenia from feeling too heavy."),
           ("Is it an eau de toilette or eau de parfum?", "It is an eau de toilette, as listed by Yardley and Superdrug, so it is light and easy to reapply."),
           ("When is it best worn?", "It is an easy everyday fragrance – fruity and fresh by day, with a warm, ambery base that also suits cosy evenings.")],
     note="EAN 5056179305335 = Superdrug (Berry Gardenia EDT 125ml). EDT 125ml = Yardley blog + Superdrug (Boots titles it Eau de Parfum – supplier/Yardley EDT kept). "
          "Notes = agreed by Yardley blog + Superdrug + Boots (cassis, fruit blossoms (Yardley: pear blossom) / gardenia, jasmine (Yardley + Superdrug) / sandalwood, amber (Yardley + Superdrug; Boots 'woody ambery')); "
          "Yardley's fuller pyramid (peach, mandarin, mojito, rose, clove, pear, patchouli) not confirmed elsewhere – left out. Fruity white floral, cocoon-like finish = Boots + Superdrug. 94% natural/vegan = Yardley + Boots. Women = supplier + sources.",
     seo_t="Yardley Gardenia & Cassis Eau de Toilette 125ml – Women's Fruity",
     seo_d="Shop Yardley Gardenia & Cassis 125ml Eau de Toilette for women. A fruity white floral with cassis, gardenia and amber. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Sandalwood"], pname="Gardenia & Cassis", **EDT)

# ---------------------------------------------------------------- 9 Yardley Gentleman Grandiose EDP 100ml
frag(bc="6297000442839", vendor=YV, title="Yardley Gentleman Grandiose Eau de Parfum 100ml", gender="Men", size="100", price="23.49", qty=4,
     pyr=[("Top", "Bergamot, Grapefruit, Apple, Pineapple"), ("Heart", "Caramel, Chocolate"), ("Base", "Amber, Sandalwood, Musk")],
     family="Gourmand · Fruity · Woody", best_for="Evenings, dates and nights out – autumn and winter especially",
     hook="A bold, indulgent men's scent – juicy apple, pineapple and bergamot melting into caramel and chocolate over warm amber and sandalwood.",
     opening="Yardley Gentleman Grandiose Eau de Parfum 100ml is a generous, sweet-leaning men's fragrance, more playful than the brand's traditional aromatic Gentleman scents. "
             "It opens fresh and fruity with bergamot, grapefruit, crisp apple and pineapple. "
             "The heart turns decadent, with caramel and chocolate bringing a rich gourmand warmth. "
             "It dries down to amber, sandalwood and musk – a smooth, woody-ambery base that gives the 'Grandiose' its confident, lasting presence. "
             "As an eau de parfum, it is made to be noticed.",
     love=[("Sweet with confidence", "a fruity-gourmand blend for men who like their fragrance to stand out."),
           ("Warm and inviting", "caramel, chocolate and amber make it ideal for cosy evenings and date nights."),
           ("Eau de parfum strength", "a fuller concentration for a lasting, generous trail."),
           ("Great-value gift", "a 100ml EDP that feels far more luxurious than its price.")],
     faqs=[("Is Grandiose like the other Yardley Gentleman fragrances?", "No – Classic and Legacy are more traditional and aromatic, while Grandiose is sweeter and fruitier, with a caramel-chocolate gourmand heart."),
           ("Is it suitable for the office?", "It is rich and sweet, so it shines most in the evening; for daytime, one or two sprays is plenty."),
           ("When is it best worn?", "Its warm gourmand character makes it a natural choice for autumn and winter evenings, dates and nights out.")],
     note="EAN 6297000442839 = Superdrug (Gentleman Grandiose EDP 100ml). EDP 100ml men = Superdrug + Lulu Hypermarket + ScentVerdict. "
          "Notes = Lulu + ScentVerdict (bergamot, grapefruit, apple, pineapple / caramel, chocolate / amber, musk, sandalwood); Superdrug confirms bergamot, amber, sandalwood. "
          "Cedarwood tier disagrees (Lulu heart, ScentVerdict base) – left out; Lulu's nuts, moss, vanilla, patchouli not confirmed – left out. Gourmand/fruity/woody + more indulgent than traditional Gentleman range = ScentVerdict; long-lasting = Superdrug + Lulu. Men = supplier + sources.",
     seo_t="Yardley Gentleman Grandiose Eau de Parfum 100ml – Men's Gourmand",
     seo_d="Shop Yardley Gentleman Grandiose 100ml Eau de Parfum for men. A bold fruity gourmand with bergamot, apple, caramel and amber. Free UK delivery over £40.",
     of=["Gourmand", "Fruity", "Woody"], fr=["Fruity", "Citrus", "Sandalwood"], pname="Gentleman Grandiose")

# ---------------------------------------------------------------- 10 Yardley Lilac & Pear EDT 125ml
frag(bc="5056179305274", vendor=YV, title="Yardley Lilac & Pear Eau de Toilette 125ml", gender="Women", size="125", price="18.99", qty=5,
     pyr=[("Top", "Pear Blossom, Citrus"), ("Heart", "Rose, Lilac, Freesia"), ("Base", "Cedarwood, Amber Musk")],
     family="Floral · Fruity · Fresh", best_for="Daytime, brunches and spring days – spring and summer especially",
     hook="A fresh, fruity floral – crunchy green pear blossom and citrus opening onto soft lilac, rose and freesia.",
     opening="Yardley Lilac & Pear Eau de Toilette 125ml is a women's fragrance from Yardley's Contemporary Classics range, blending gentle lilac with juicy pear. "
             "It opens crisp and green, with pear blossom and bright citrus giving a crunchy, just-picked freshness. "
             "The heart is softly romantic: lilac leads, with rose and freesia adding a light, petal-soft sweetness. "
             "It settles onto cedarwood and amber musk, a clean, smooth base that keeps it delicate and wearable. "
             "As an eau de toilette, it is a breezy, easy-going everyday scent.",
     love=[("Lilac done fresh", "juicy pear and citrus make this classic spring flower feel bright and modern."),
           ("Soft and pretty", "a gentle floral that never overwhelms – perfect for daytime."),
           ("Does some good", "Yardley donates 1.5% of net sales to cancer support charity Look Good Feel Better, and states it is vegan and cruelty free."),
           ("Lovely gift", "a generous 125ml bottle for anyone who loves light florals.")],
     faqs=[("What does Lilac & Pear smell like?", "Fresh and green to start, with crunchy pear blossom and citrus, then a soft lilac, rose and freesia bouquet on a clean cedar and amber-musk base."),
           ("Is it very sweet?", "No – the pear is fresh and green rather than sugary, and the florals stay light and airy."),
           ("Is it suitable for vegans?", "Yes, Yardley states it is suitable for vegans, cruelty free and made with 94% naturally derived ingredients.")],
     note="EAN 5056179305274 = Superdrug (Lilac and Pear EDT 125ml). EDT 125ml = yardleylondon.co.uk + Superdrug. "
          "Notes = yardleylondon.co.uk + Superdrug (pear blossom, citrus / rose, lilac, freesia / cedarwood, amber musk; tiers follow the wording, not labelled). Contemporary Classics range = Superdrug; "
          "94% natural/vegan/cruelty free + 1.5% to Look Good Feel Better = Yardley site. Superdrug shows it no longer available online. Women = supplier + sources.",
     seo_t="Yardley Lilac & Pear Eau de Toilette 125ml – Women's Fruity Floral",
     seo_d="Shop Yardley Lilac & Pear 125ml Eau de Toilette for women. A fresh fruity floral with pear blossom, lilac, rose and cedarwood. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Fresh"], fr=["Floral", "Fruity", "Fresh"], pname="Lilac & Pear", **EDT)

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c21")
