import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e33"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
VS, VX, ZV = "Victoria's Secret", "Victorinox", "Zadig & Voltaire"

# ---------------------------------------------------------------- 1 VS Love Me EDP 50ml
frag(bc="0667554035218", vendor=VS, title="Victoria's Secret Love Me Eau de Parfum 50ml", gender="Women", size="50", price="35.99", qty=1,
     pyr=[("Key Notes", "Neroli, Narcissus, Sugared Amber")],
     family="Floral · Amber", best_for="Dates, evenings out and everyday romantic wear – all year round",
     hook="A soft, romantic floral – luminous neroli and narcissus wrapped in a glow of sugared amber.",
     opening="Victoria's Secret Love Me Eau de Parfum 50ml is a feminine floral fragrance for women, introduced by Victoria's Secret in 2015. "
             "It opens bright and sunny with neroli, the delicate orange-blossom note that gives the scent its fresh, luminous lift. "
             "Narcissus brings a soft, slightly green floral character that keeps it airy and graceful. "
             "Sugared amber then warms everything up, leaving a sweet, cosy trail on the skin – the tender, close warmth that the name promises. "
             "As an eau de parfum, it gives a fuller, richer wear than a body mist.",
     love=[("Romantic but easy", "a warm, sweet floral that feels special without being heavy, so it moves from day to night."),
           ("Sweet amber finish", "the sugared amber leaves a soft, inviting trail that lingers close to the skin."),
           ("Handbag-friendly 50ml", "a compact eau de parfum bottle that is easy to keep on the dressing table or take away."),
           ("A sweet gift", "a natural choice for Valentine's Day, anniversaries or anyone who loves Victoria's Secret scents.")],
     faqs=[("What does Love Me smell like?", "Bright and floral at first, with neroli and narcissus, then softly sweet and warm as the sugared amber comes through."),
           ("Is Love Me the same as Sexy Little Things Noir Love Me?", "No. This is the 2015 Love Me Eau de Parfum. Sexy Little Things Noir Love Me is an older, separate fragrance."),
           ("Is it sweet or fresh?", "A bit of both: the opening is fresh and floral, while the dry-down is warm and gently sweet thanks to the amber.")],
     note="Love Me EDP 50ml = Bargain Chemist NZ (VS Love Me EDP Spray 50ml) + Cosmetify (Love Me EDP 50ml) + eBay US titles (Love Me EDP 1.7oz). EAN 0667554035218 not shown on any page read (supplier EAN used). "
          "Notes neroli + narcissus + (sugared) amber = NST Perfume (2015 launch post) + FragranceX + Bargain Chemist; tiers not consistently given, so shown as Key Notes only. "
          "Vanilla (Bargain Chemist only) and Cosmetify's rose/raspberry/sandalwood (differs from all others) left out. 'French' narcissus origin word left out. Floral = FragranceX + NST; amber = notes. "
          "2015 = NST + FragranceX. Not SLT Noir Love Me = NST. Fragrance appears discontinued at VS (not on current VS site). Women = supplier + sources.",
     seo_t="Victoria's Secret Love Me Eau de Parfum 50ml – Women's Floral",
     seo_d="Shop Victoria's Secret Love Me 50ml Eau de Parfum for women. A romantic floral with neroli, narcissus and sugared amber. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Oriental"], pname="Love Me Eau de Parfum")

# ---------------------------------------------------------------- 2 VS Tease Rebel EDP 50ml
frag(bc="0667545855665", vendor=VS, title="Victoria's Secret Tease Rebel Eau de Parfum 50ml", gender="Women", size="50", price="38.99", qty=2,
     pyr=[("Top", "Violet Leaf"), ("Heart", "Wild Rose"), ("Base", "White Leather, Musk")],
     family="Floral · Leather · Musky", best_for="Nights out, weekends and making a statement – autumn and spring especially",
     hook="A bold, modern floral with an edge – green violet leaf and wild rose tied up in soft white leather.",
     opening="Victoria's Secret Tease Rebel Eau de Parfum 50ml is an edgy floral fragrance for women, launched in 2018 as part of the Tease collection. "
             "It opens with fresh, green violet leaf that gives the scent a crisp, urban feel. "
             "Wild rose blooms at the heart, bright and a little untamed rather than prim and powdery. "
             "The dry-down is where the rebel comes in: a signature white leather accord, sueded and softly musky, gives the flowers an attitude and a warm, skin-close finish. "
             "As an eau de parfum, it has a fuller, longer-lasting presence than the matching body mist.",
     love=[("Florals with attitude", "the white leather accord turns a classic rose into something cooler and more daring."),
           ("Soft, not harsh", "the leather is sueded and musky, so it feels smooth and wearable rather than heavy."),
           ("Part of the Tease family", "a bolder sister to the Tease line for anyone who likes a bit of edge."),
           ("Great for gifting", "a 50ml bottle that suits anyone who loves Victoria's Secret but wants something less sugary.")],
     faqs=[("What does Tease Rebel smell like?", "Fresh and green at first with violet leaf, then a bright wild rose, settling into a soft, musky white-leather finish."),
           ("Is Tease Rebel a leather fragrance?", "It is a floral first, but its signature white leather note gives the dry-down a smooth, suede-like warmth."),
           ("How is it different from the original Tease?", "Tease Rebel swaps the original's sweeter style for an edgier floral built around wild rose, violets and white leather.")],
     note="Tease Rebel EDP 50ml/1.7oz = FragranceX + NST Perfume (7/50/100ml EDP) + Perfume Girl. EAN 0667545855665 not shown on any page read (supplier EAN used). "
          "Notes: violet leaf top + white leather base = Perfume Girl + FragranceX; wild rose = Perfume Girl (heart) + FragranceX (top) + NST; musk = FragranceX + NST ('softly musky' leather). Wild rose placed in heart per Perfume Girl. "
          "Floral = Perfume Girl + NST + FragranceX. 2018 = Perfume Girl + FragranceX + NST. Parfumo page unusable (lists only carnation, 1941). Bottle not described (only Perfume Girl). Women = supplier + sources.",
     seo_t="Victoria's Secret Tease Rebel Eau de Parfum 50ml – Women's Floral",
     seo_d="Shop Victoria's Secret Tease Rebel 50ml Eau de Parfum for women. An edgy floral with violet leaf, wild rose and white leather. Free UK delivery over £40.",
     of=["Floral", "Leather", "Musky"], fr=["Floral", "Rose"], pname="Tease Rebel Eau de Parfum")

# ---------------------------------------------------------------- 3 Victorinox Swiss Army Wood EDT 100ml
frag(bc="7611160211767", vendor=VX, title="Victorinox Swiss Army Wood Eau de Toilette 100ml", gender="Men", size="100", price="26.99", qty=5,
     pyr=[("Top", "Lemon, Clary Sage"), ("Heart", "Swiss Walnut Wood Accord, Cedarwood"), ("Base", "Tree Moss, Benzoin")],
     family="Woody · Aromatic · Fresh", best_for="Daytime, weekends and outdoor escapes – spring and autumn especially",
     hook="A fresh, natural woody scent inspired by Swiss forests – zesty lemon and clary sage over walnut wood, cedar and moss.",
     opening="Victorinox Swiss Army Wood Eau de Toilette 100ml is a woody fragrance for men, inspired by Swiss forests and the idea of reconnecting with nature away from city life. "
             "It opens with fresh lemon and aromatic clary sage for a clean, bright start. "
             "The heart is built around a Swiss walnut wood accord with upcycled cedarwood and balsamic undertones – this is where the 'Wood' comes through, smooth and natural rather than smoky. "
             "It dries down on tree moss and benzoin resin for a soft, mossy and gently resinous finish. "
             "It was created by Givaudan perfumers Marypierre Julien and Yann Vasnier.",
     love=[("Like a walk in the woods", "a natural, grounded scent that brings the calm of the forest into everyday life."),
           ("Fresh and versatile", "citrus and sage keep it light enough for the office, weekends and travel."),
           ("Thoughtfully designed", "a square flacon with a silver-grey cap and a Victorinox-red base, in a box printed with walnut wood grain."),
           ("Vegan formula", "described by retailers as vegan and cruelty free.")],
     faqs=[("What does Victorinox Wood smell like?", "Fresh and natural: a burst of lemon and herbal sage, then smooth walnut wood and cedar, finishing with soft moss and warm resin."),
           ("Is it a heavy woody fragrance?", "No. It is an eau de toilette with a fresh citrus-herbal opening, so the woods feel clean and easy to wear by day."),
           ("Who created Victorinox Wood?", "It was composed by perfumers Marypierre Julien and Yann Vasnier of Givaudan.")],
     note="EAN 7611160211767 = Debenhams IE / Oasis (Victorinox Swiss Army Wood EDT 100ml, SKU M7611160211767). EDT 100ml = Debenhams + Victorinox press release. "
          "Notes = Victorinox press release + Debenhams (identical: lemon, clary sage / walnut wood accord, cedar / tree moss, benzoin). Perfumers + Swiss forest inspiration + bottle/box = Victorinox press release; bottle also Debenhams (silver lid). "
          "Woody (woody fruity) = Debenhams + Victorinox. Vegan/cruelty free = Debenhams only (kept as 'described by retailers'). Launch year 2024 = Debenhams only, left out. "
          "Title uses 'Victorinox Swiss Army' to match existing listings. Men = supplier + sources.",
     seo_t="Victorinox Swiss Army Wood Eau de Toilette 100ml – Men's Woody",
     seo_d="Shop Victorinox Swiss Army Wood 100ml Eau de Toilette for men. A fresh woody scent with lemon, clary sage, walnut and cedar. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fresh"], fr=["Woody", "Citrus", "Fresh"], pname="Swiss Army Wood Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Z&V This Is Her! Unchained EDP 50ml
frag(bc="3423222106768", vendor=ZV, title="Zadig & Voltaire This Is Her! Unchained Eau de Parfum 50ml", gender="Women", size="50", price="38.49", qty=5,
     pyr=[("Top", "Cherry, Mandarin, Pink Pepper"), ("Heart", "Chestnut, Neroli, Violet"), ("Base", "Sandalwood, Benzoin, Musk")],
     family="Floral · Musky · Fruity", best_for="Evenings, nights out and cosy days – autumn and winter especially",
     hook="A limited-edition musky floral – juicy cherry and pink pepper, a powdery violet and chestnut heart, and a soft sandalwood-musk finish.",
     opening="Zadig & Voltaire This Is Her! Unchained Eau de Parfum 50ml is a limited-edition women's fragrance from 2024, a flanker to the original This Is Her! built around the idea of self-liberation. "
             "It opens bright and fruity with cherry, mandarin and a spark of pink pepper. "
             "The heart turns softer and more intimate, with powdery violet, neroli and a gourmand touch of chestnut. "
             "It settles into a warm, smooth base of sandalwood, benzoin and musk, with a creamy, lipstick-like feel. "
             "As an eau de parfum, it wears with a close, sensual depth.",
     love=[("A limited edition", "a special edition of This Is Her! – one to grab while it is available."),
           ("Fruity meets powdery", "cherry and mandarin give it a playful start before the violet and musk turn it soft and intimate."),
           ("Statement bottle", "a clear flacon wrapped in metallic chains with a metallic pink cap, showing off the pink juice."),
           ("Lighter on the planet", "the bottle uses 15% recycled glass and is lighter than the previous 50ml bottle.")],
     faqs=[("What does This Is Her! Unchained smell like?", "Fruity and lively at first with cherry and pink pepper, then powdery violet and chestnut, finishing warm and musky with sandalwood and benzoin."),
           ("How is it different from the original This Is Her!?", "Unchained keeps the warm, sensual style of This Is Her! but adds a juicy cherry opening and a powdery violet heart for a softer, musky-floral character."),
           ("Is Unchained a limited edition?", "Yes. It was launched in 2024 as a limited edition of This Is Her!, so availability may be limited.")],
     note="EDP 50ml = McGrocer (This Is Her! Unchained EDP 50ml) + supplier; EAN 3423222106768 not shown on any page read (supplier EAN used). "
          "Notes = Parfumo + McGrocer (identical pyramid; McGrocer says tangerine = mandarin) + NST list (same notes, no tiers). Musky floral = NST + McGrocer. Limited edition + 2024 = Parfumo + NST + McGrocer (limited). "
          "Bottle (chains, pink cap, 15% recycled glass, lighter) = McGrocer only – kept as product description from brand copy. Lipstick-like base = McGrocer. Perfumer not confirmed. Women = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Her! Unchained Eau de Parfum 50ml – Women's",
     seo_d="Shop Zadig & Voltaire This Is Her! Unchained 50ml Eau de Parfum for women. A musky floral with cherry, violet and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Musky", "Fruity"], fr=["Floral", "Fruity", "Sandalwood"], pname="This Is Her! Unchained Eau de Parfum")

# ---------------------------------------------------------------- 5 Z&V This Is Her! Undressed EDP 50ml
frag(bc="3423222086626", vendor=ZV, title="Zadig & Voltaire This Is Her! Undressed Eau de Parfum 50ml", gender="Women", size="50", price="47.99", qty=4,
     pyr=[("Top", "Ginger, Orange Blossom"), ("Heart", "Ylang-Ylang, Salty Skin Accord"), ("Base", "Benzoin, Sandalwood, Musk")],
     family="Floral · Woody · Musky", best_for="Summer days, holidays and warm evenings – spring and summer especially",
     hook="A sunny, sensual floral that evokes sun-warmed salty skin – ginger and orange blossom over ylang-ylang, sandalwood and musk.",
     opening="Zadig & Voltaire This Is Her! Undressed Eau de Parfum 50ml is a sensual, sun-kissed women's fragrance, the counterpart to This Is Him! Undressed, created by perfumer Sidonie Lancesseur. "
             "It opens with a bright, slightly spicy burst of ginger and orange blossom. "
             "At the heart, creamy ylang-ylang meets a salty skin accord – this is the 'Undressed' idea, a scent that feels like bare skin warmed by the sun. "
             "It dries down on benzoin, sandalwood and musk for a soft, warm and intimate finish. "
             "The formula is vegan.",
     love=[("Skin, but better", "the salty skin accord gives it a natural, effortless sensuality."),
           ("Holiday in a bottle", "sunny ginger and orange blossom make it a favourite for warm days and summer evenings."),
           ("Fashion-house bottle", "a large white label like those on Zadig & Voltaire clothing, with the brand's wings etched into the glass."),
           ("Vegan formula", "a vegan eau de parfum.")],
     faqs=[("What does This Is Her! Undressed smell like?", "Bright and gently spicy at first, then creamy and floral with a salty, skin-like warmth, drying down to soft sandalwood and musk."),
           ("How is it different from the original This Is Her!?", "Undressed is lighter and sunnier: it trades the original's sweet, gourmand warmth for orange blossom, ylang-ylang and a salty skin accord."),
           ("Is there a men's version?", "Yes. It was designed as the partner to This Is Him! Undressed, so the two can be worn as a pair.")],
     note="EAN 3423222086626 = The Perfume Shop (This Is Her! Undressed EDP 50ml). EDP 50ml = TPS + Lookfantastic + Notino. "
          "Notes = TPS + Notino + Tendance-parfums (ginger, orange blossom / ylang-ylang, skin/salt accord / benzoin, sandalwood, musk); 'organic Nepal' origin words (TPS) left out. Parfumo page unusable (lists leather/oud, men). "
          "Floral = TPS + Notino; floral woody musky = Tendance; woody = Notino. Perfumer Sidonie Lancesseur = TPS + Tendance. Vegan = TPS + Notino + Tendance. Partner to Him Undressed = Notino. Bottle = TPS only. "
          "Launch year left out (TPS 2020 vs Notino 2023). Women = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Her! Undressed Eau de Parfum 50ml – Women's",
     seo_d="Shop Zadig & Voltaire This Is Her! Undressed 50ml Eau de Parfum for women. A sunny floral of ginger, ylang-ylang and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Sandalwood"], pname="This Is Her! Undressed Eau de Parfum")

# ---------------------------------------------------------------- 6 Z&V This Is Her! Vibes of Freedom Gift Set
frag(bc="3423222048532", vendor=ZV, title="Zadig & Voltaire This Is Her! Vibes of Freedom Eau de Parfum 50ml Gift Set with Body Lotion", gender="Women", size="50", price="42.49", qty=5,
     pyr=[("Top", "Pear, Peony"), ("Heart", "Rose, Jasmine"), ("Base", "Chestnut Cream")],
     family="Floral · Fruity · Woody", best_for="Sunny days, weekends and holidays – spring and summer, and an easy Christmas or birthday gift",
     hook="A sunny, upbeat fruity floral – crisp pear and peony, a rose and jasmine heart and a soft chestnut-cream finish – paired with matching body lotion.",
     opening="The Zadig & Voltaire This Is Her! Vibes of Freedom Gift Set for women pairs the 50ml Vibes of Freedom Eau de Parfum with a body lotion in the same scent. "
             "Created by perfumer Sidonie Lancesseur, the fragrance captures a feeling of freedom and positive energy. "
             "It opens fresh and sparkling with juicy pear and peony. "
             "The heart blooms with rose and jasmine, bright and feminine, before settling into a soft, sun-warmed base of chestnut cream – the signature gourmand touch of the This Is Her! family. "
             "Applying the lotion first gives the eau de parfum a smooth, scented base to sit on.",
     extra_blocks=[("What's Inside", ul(["Zadig & Voltaire This Is Her! Vibes of Freedom Eau de Parfum spray, 50ml",
                                         "Zadig & Voltaire This Is Her! Vibes of Freedom body lotion"]))],
     love=[("Layer the scent", "the body lotion and eau de parfum share the same fragrance, so the scent feels seamless from skin to spray."),
           ("Bright and positive", "fruity pear and fresh florals make it a cheerful everyday scent."),
           ("A softer This Is Her!", "keeps the family's chestnut-cream signature but feels lighter and sunnier."),
           ("Ready to give", "a two-piece set that makes a generous, easy present.")],
     faqs=[("What is in the This Is Her! Vibes of Freedom Gift Set?", "A 50ml This Is Her! Vibes of Freedom Eau de Parfum spray and a matching body lotion."),
           ("What does Vibes of Freedom smell like?", "Fresh and fruity at first with pear and peony, then a bright rose and jasmine heart, finishing soft and creamy with chestnut."),
           ("How is it different from the original This Is Her!?", "Vibes of Freedom is fresher and more floral, with pear, peony, rose and jasmine leading, while the original is a warmer, more gourmand scent.")],
     note="NEEDS REVIEW: body lotion size (50ml) and set barcode 3423222048532 are from the supplier only – no page read showed the EAN or the lotion size; please check the pack. "
          "Set (This Is Her! Vibes of Freedom EDP + body lotion, 50ml) = Cosmetify + Flannels search title (page failed to load). "
          "EDP notes = Tendance-parfums + Superdrug (EDP 50ml, EAN 3423222048297) (pear, peony / rose, jasmine / chestnut cream; Tendance 'whipped cream, chestnut'); origin words (Superdrug: India/Turkey) left out. "
          "Fruity floral = Superdrug + Tendance (woody floral musky); Cosmetify floral/woody/fresh/musk. Perfumer Sidonie Lancesseur = Tendance + Superdrug. Women = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Her! Vibes of Freedom EDP 50ml Gift Set",
     seo_d="Shop the Zadig & Voltaire This Is Her! Vibes of Freedom gift set: 50ml Eau de Parfum and body lotion. A fresh fruity floral. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Rose", "Jasmine"], pname="This Is Her! Vibes of Freedom Gift Set",
     volume="50ml / 1.7 fl oz Eau de Parfum + Body Lotion", status="needs-review")

# ---------------------------------------------------------------- 7 Z&V This Is Her! Zadig Dream EDP 100ml
frag(bc="3423222086527", vendor=ZV, title="Zadig & Voltaire This Is Her! Zadig Dream Eau de Parfum 100ml", gender="Women", size="100", price="55.49", qty=5,
     pyr=[("Top", "Grapefruit, Peach, Hazelnut"), ("Heart", "Chestnut Cream, Jasmine, Lily of the Valley"), ("Base", "Sandalwood, Benzoin, Musk")],
     family="Fruity · Floral · Woody", best_for="Daytime, weekends and travel – spring and summer especially",
     hook="A sparkling, dreamy fruity floral – zesty grapefruit and peach, a creamy chestnut and jasmine heart and a soft sandalwood-musk base.",
     opening="Zadig & Voltaire This Is Her! Zadig Dream Eau de Parfum 100ml is a fruity floral fragrance for women, launched in 2023 as a flanker to the original This Is Her! and created by perfumer Sidonie Lancesseur. "
             "Inspired by dreams of faraway horizons, it opens bright and sparkling with grapefruit zest and juicy peach, with a nutty touch of hazelnut. "
             "The heart is soft and creamy, with chestnut cream – the signature of the This Is Her! line – alongside jasmine and lily of the valley. "
             "It dries down on sandalwood, benzoin and musk for a smooth, warm finish. "
             "The large 100ml eau de parfum is made for everyday wear.",
     love=[("Fresh take on a signature", "keeps the creamy chestnut of This Is Her! but adds sparkling citrus and peach."),
           ("Artist-designed bottle", "the bottle and packaging were designed by artist Léo Dorfner."),
           ("Generous 100ml", "a large bottle for anyone who wears it as their go-to scent."),
           ("Easy to love", "a bright, youthful fruity floral that suits days out, holidays and weekends.")],
     faqs=[("What does Zadig Dream smell like?", "Sparkling and fruity at first with grapefruit and peach, then creamy chestnut and white flowers, finishing soft and warm with sandalwood and musk."),
           ("How is it different from the original This Is Her!?", "Zadig Dream is brighter and fruitier, with grapefruit and peach up top, while the original is a warmer, more gourmand scent."),
           ("Who created it?", "It was composed by perfumer Sidonie Lancesseur, with bottle and packaging artwork by Léo Dorfner.")],
     note="EDP = NST Perfume (2023 launch post, 30/50/100ml) + FragranceNet (3.4oz EDP) + Perfume.com (3.4oz) + McGrocer (50ml). EAN 3423222086527 not shown on any page read (supplier EAN used). "
          "Notes = FragranceNet + Perfume.com + McGrocer (identical pyramid) + NST (same notes, no hazelnut, no tiers). Parfumo lists a completely different set (coconut, mango, passion fruit, saffron, air accord) – outlier, not used. "
          "Fruity floral = NST + McGrocer (floral & fruity) + Perfume.com (fruity fresh). Perfumer Sidonie Lancesseur + Léo Dorfner design = NST + McGrocer. 2023 = NST + FragranceNet + Parfumo. "
          "McGrocer calls it limited edition (not stated elsewhere – left out). Women = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Her! Zadig Dream Eau de Parfum 100ml",
     seo_d="Shop Zadig & Voltaire This Is Her! Zadig Dream 100ml Eau de Parfum for women. A fruity floral of grapefruit, peach and chestnut. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Jasmine", "Sandalwood"], pname="This Is Her! Zadig Dream Eau de Parfum")

# ---------------------------------------------------------------- 8 Z&V This Is Him! Gift Set
frag(bc="3423222086596", vendor=ZV, title="Zadig & Voltaire This Is Him! Eau de Toilette 50ml Gift Set with Shower Gel", gender="Men", size="50", price="37.49", qty=5,
     pyr=[("Top", "Grapefruit"), ("Heart", "Vanilla"), ("Base", "Sandalwood")],
     family="Woody · Oriental · Spicy", best_for="Evenings, nights out and everyday confidence – autumn and winter, and festive gifting",
     hook="A rock-inspired woody scent – sparkling grapefruit, warm vanilla and smooth sandalwood – paired with a matching shower gel.",
     opening="The Zadig & Voltaire This Is Him! Gift Set for men pairs a 50ml This Is Him! Eau de Toilette spray with a 50ml shower gel in the same scent. "
             "Created by perfumer Nathalie Lorson as the counterpart to This Is Her!, the fragrance is inspired by rock, art and Parisian attitude. "
             "It opens with fresh, zesty grapefruit with a spicy edge. "
             "Vanilla then brings warmth and an addictive, slightly sweet depth, before the scent settles on a smooth sandalwood base that leaves a confident trail. "
             "Starting with the shower gel lets the fragrance build from the first step of the routine.",
     extra_blocks=[("What's Inside", ul(["Zadig & Voltaire This Is Him! Eau de Toilette spray, 50ml",
                                         "Zadig & Voltaire This Is Him! shower gel, 50ml"]))],
     love=[("Scent from shower to spray", "the shower gel and eau de toilette share the same fragrance for a consistent, longer-feeling scent."),
           ("Warm but fresh", "grapefruit keeps the vanilla and sandalwood lively rather than heavy."),
           ("Iconic black-and-white design", "the minimalist This Is Him! bottle reflects the brand's rock-and-Paris style."),
           ("Gift-ready", "a two-piece set that makes an easy present for birthdays or Christmas.")],
     faqs=[("What is in the This Is Him! Gift Set?", "A 50ml This Is Him! Eau de Toilette spray and a 50ml This Is Him! shower gel."),
           ("What does This Is Him! smell like?", "Fresh grapefruit first, then warm vanilla, finishing on a smooth, woody sandalwood base – a woody-oriental scent with a spicy edge."),
           ("Does it pair with a women's fragrance?", "Yes. This Is Him! was created as the counterpart to This Is Her!, so the two make a natural couple's pairing.")],
     note="Set contents 50ml EDT + 50ml shower gel = The Perfume Shop IE (gift set, code 1300782) + Cosmetify + Zalando DE. Barcodes 3423222086596 / 3423222106805 (stockfile) not shown on any page read (supplier EAN used). "
          "Notes = TPS (EDT + gift set) + Lookfantastic (grapefruit / vanilla / sandalwood); black pepper and incense (TPS only) left out of the list (kept as 'spicy edge'). "
          "Woody oriental = TPS; woody spicy = Lookfantastic. Perfumer Nathalie Lorson + counterpart to This Is Her! + black-and-white bottle = TPS; rock/art/Paris inspiration = TPS + LF. Men = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Him! Eau de Toilette 50ml Gift Set – Men's",
     seo_d="Shop the Zadig & Voltaire This Is Him! gift set for men: 50ml Eau de Toilette and 50ml shower gel. A woody scent with vanilla. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Vanilla", "Sandalwood"], pname="This Is Him! Eau de Toilette Gift Set",
     volume="50ml / 1.7 fl oz Eau de Toilette + 50ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 9 Z&V This Is Him! Undressed EDT 100ml
frag(bc="3423222086688", vendor=ZV, title="Zadig & Voltaire This Is Him! Undressed Eau de Toilette 100ml", gender="Men", size="100", price="44.49", qty=5,
     pyr=[("Top", "Grapefruit, Pink Pepper, Orange Blossom"), ("Heart", "Salty Accord, Musk, Ambroxan"), ("Base", "Sandalwood, Cedar, Moss")],
     family="Woody · Spicy · Musky", best_for="Summer days, holidays and relaxed evenings – spring and summer especially",
     hook="A fresh, sensual woody scent of sun-warmed salty skin – grapefruit and pink pepper over musk, sandalwood and cedar.",
     opening="Zadig & Voltaire This Is Him! Undressed Eau de Toilette 100ml is a sensual, skin-like fragrance for men, created by perfumer Nathalie Lorson as the partner to This Is Her! Undressed. "
             "It opens fresh and spicy with grapefruit, pink pepper and a touch of orange blossom. "
             "The heart is where the 'Undressed' idea comes alive: a salty accord with musk and ambroxan that feels like bare skin after a day in the sun. "
             "It dries down on sandalwood, cedar and moss for a clean, woody finish. "
             "The formula is vegan.",
     love=[("Effortlessly sensual", "the salty skin accord gives it a natural, close-to-the-body appeal."),
           ("Fresh and spicy", "grapefruit and pink pepper keep it bright for warm days."),
           ("Fashion-house bottle", "a large white label like those on Zadig & Voltaire clothing, with the brand's wings etched into the glass."),
           ("Big 100ml bottle", "plenty for everyday wear through summer and beyond.")],
     faqs=[("What does This Is Him! Undressed smell like?", "Fresh grapefruit and pink pepper first, then a salty, musky skin accord, finishing on clean sandalwood, cedar and moss."),
           ("How is it different from the original This Is Him!?", "Undressed is fresher and more skin-like, built around a salty musky accord, while the original is a warmer vanilla-and-sandalwood woody scent."),
           ("Is it vegan?", "Yes, retailers describe the formula as vegan.")],
     note="EDT 100ml = Tendance-parfums (50/100ml) + supplier; TPS lists 50ml only (EAN 3423222086664 = 50ml, so 3423222086688 fits 100ml but was not shown on any page read). "
          "Notes = The Perfume Shop + Tendance-parfums (grapefruit, pink pepper, orange blossom / salt(y) accord, musk, ambrox(an) / sandalwood, cedar, moss); grapefruit top per TPS + Tendance description; 'Virginia' origin word left out. "
          "Woody spicy = TPS; spicy fresh sensual = Tendance. Perfumer Nathalie Lorson + vegan = TPS + Tendance. Partner to Her Undressed = TPS + Notino (Her page). Bottle = TPS. Launch 2020 = TPS only, left out. Men = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Him! Undressed Eau de Toilette 100ml – Men's",
     seo_d="Shop Zadig & Voltaire This Is Him! Undressed 100ml Eau de Toilette for men. A salty woody scent with pink pepper and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Musky"], fr=["Woody", "Spicy", "Sandalwood"], pname="This Is Him! Undressed Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 Z&V This Is Him! Vibes of Freedom EDT 100ml
frag(bc="3423222048358", vendor=ZV, title="Zadig & Voltaire This Is Him! Vibes of Freedom Eau de Toilette 100ml", gender="Men", size="100", price="36.49", qty=5,
     pyr=[("Top", "Lavender, Mandarin"), ("Heart", "Cardamom, Incense"), ("Base", "Cedarwood, Patchouli")],
     family="Woody · Fougère · Aromatic", best_for="Daytime, weekends and outdoor adventures – spring and summer especially",
     hook="An energetic woody fougère – aromatic lavender and zesty mandarin, warm cardamom and incense, and a strong cedar-patchouli trail.",
     opening="Zadig & Voltaire This Is Him! Vibes of Freedom Eau de Toilette 100ml is a woody, energetic fragrance for men, created by perfumer Nathalie Lorson around a feeling of freedom and positive energy. "
             "It opens with a bright, aromatic burst of lavender and effervescent mandarin. "
             "Spicy cardamom and incense give the heart warmth and depth. "
             "It settles on cedarwood and patchouli for a confident, woody trail. "
             "As an eau de toilette, it feels fresh and easy to wear through the day.",
     love=[("A breath of fresh air", "lavender and mandarin give it a bright, uplifting start."),
           ("Warm spice underneath", "cardamom and incense add depth so it is never just a simple fresh scent."),
           ("Large 100ml bottle", "a generous size for an everyday signature."),
           ("Great gift for him", "an easy, crowd-pleasing woody fougère for anyone who likes fresh, aromatic scents.")],
     faqs=[("What does This Is Him! Vibes of Freedom smell like?", "Aromatic and fresh at first with lavender and mandarin, then spicy cardamom and incense, finishing on woody cedar and patchouli."),
           ("How is it different from the original This Is Him!?", "Vibes of Freedom is a fresher, aromatic woody fougère, while the original is a warmer woody-oriental built on vanilla and sandalwood."),
           ("Is there a women's version?", "Yes. This Is Her! Vibes of Freedom is the women's counterpart, a fruity floral eau de parfum.")],
     note="EDT 100ml = Lyko (Vibes of Freedom EDT 100ml) + Cosma Parfumeries (image file named 3423222048358 – EAN match likely) + supplier; Sephora FR shows 50ml. "
          "Notes = Lyko + Cosma + Sephora FR (identical: lavender, mandarin / cardamom, incense / cedar, patchouli). Woody fougère = Lyko + Cosma; woody energetic = Sephora. "
          "Perfumer Nathalie Lorson = Cosma + Sephora FR. Lyko marks it discontinued. Launch year not confirmed. Men = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Him! Vibes of Freedom EDT 100ml – Men's",
     seo_d="Shop Zadig & Voltaire This Is Him! Vibes of Freedom 100ml Eau de Toilette for men. A woody fougère with lavender and cedar. Free UK delivery over £40.",
     of=["Woody", "Fougere", "Aromatic"], fr=["Woody", "Lavender", "Spicy"], pname="This Is Him! Vibes of Freedom Eau de Toilette", **EDT)

if __name__ == "__main__":
    for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
    write_outputs(OUT)
