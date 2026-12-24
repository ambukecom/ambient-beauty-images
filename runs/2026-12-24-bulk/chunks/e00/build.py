import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MB = "Mont Blanc"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Explorer Platinum gift set
frag(bc="3386460139182", vendor=MB, title="Mont Blanc Explorer Platinum Eau de Parfum 100ml Gift Set with 100ml Shower Gel and 7.5ml Eau de Parfum",
     gender="Men", size="100", price="56.99", qty=1,
     pyr=[("Top", "Violet Leaf"), ("Heart", "Clary Sage"), ("Base", "Cedarwood")],
     family="Woody · Amber · Aromatic", best_for="Everyday wear, the office and travel – all year round, and a ready-made gift",
     hook="A crisp, clean woody fragrance – green violet leaf and aromatic clary sage over a cool cedarwood base – boxed with a matching shower gel and a travel spray.",
     opening="The Mont Blanc Explorer Platinum Gift Set for men brings together a 100ml Explorer Platinum Eau de Parfum, a 100ml Explorer Platinum shower gel and a 7.5ml Eau de Parfum travel spray. "
             "The fragrance opens on green, slightly crystalline violet leaf, which gives it a cool, metallic freshness that suits the 'Platinum' name. "
             "Aromatic clary sage forms the heart, adding a herbal, refined edge. "
             "It settles on cedarwood for a clean, dry woody-amber finish. "
             "Starting with the shower gel and finishing with the spray lets the scent build in light layers through the day.",
     extra_blocks=[("What's Inside", ul(["Mont Blanc Explorer Platinum Eau de Parfum spray, 100ml",
                                         "Mont Blanc Explorer Platinum shower gel, 100ml",
                                         "Mont Blanc Explorer Platinum Eau de Parfum travel spray, 7.5ml"]))],
     love=[("Three pieces, one scent", "wash with the shower gel, then spray – the same fresh woody signature from shower to evening."),
           ("Travel spray included", "the 7.5ml spray slips into a jacket pocket or wash bag for top-ups on the go."),
           ("Cool and understated", "a clean, modern woody fragrance that is easy to wear to work and at weekends."),
           ("Gift-ready", "a full-size 100ml eau de parfum in a presentation box, ideal for birthdays, Christmas or Father's Day.")],
     faqs=[("What is in the Explorer Platinum gift set?", "A 100ml Explorer Platinum Eau de Parfum spray, a 100ml Explorer Platinum shower gel and a 7.5ml Eau de Parfum travel spray."),
           ("Is this the same as the original Explorer?", "No. Explorer Platinum is a separate fragrance in the Explorer line, built around green violet leaf, clary sage and cedarwood, with its own cooler, crisper character."),
           ("Is the 7.5ml spray the same fragrance as the large bottle?", "Yes. The travel spray contains the same Explorer Platinum Eau de Parfum, so you can carry it with you and keep the full bottle at home.")],
     note="Contents (100ml EDP + 100ml shower gel + 7.5ml EDP) = supplier name + Notino UK (Explorer Platinum gift set, code MBL02316) + Cosma Parfumeries (100ml + 7.5ml + 100ml shower gel); Tendance lists a version with two 7.5ml sprays (other edition). "
          "EAN 3386460139182 not found on a retailer page (stockfile lists 5 EANs for this item, probably yearly editions) – identity from supplier name + contents. "
          "Notes = Cosma + Tendance-parfums (violet leaf / clary sage / cedar; Tendance says 'Alaskan' cedar – origin word left out). Woody amber = Cosma + Tendance; aromatic woody = Notino. "
          "Launch year/perfumer not confirmed – left out. Men = supplier + sources. Not a duplicate of existing 'Explorer Platinum EDP 100ml Gift Set with 30ml EDP' (different contents/EAN).",
     seo_t="Mont Blanc Explorer Platinum Eau de Parfum 100ml Gift Set – Men's",
     seo_d="Shop the Mont Blanc Explorer Platinum gift set for men: 100ml Eau de Parfum, 100ml shower gel and 7.5ml travel spray. Fresh woody amber scent.",
     of=["Woody", "Aromatic"], fr=["Woody", "Fresh"], pname="Explorer Platinum Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz Eau de Parfum + 100ml Shower Gel + 7.5ml Eau de Parfum")

# ---------------------------------------------------------------- 2 Explorer Ultra Blue gift set
frag(bc="3386460130585", vendor=MB, title="Mont Blanc Explorer Ultra Blue Eau de Parfum 60ml Gift Set with 100ml Shower Gel",
     gender="Men", size="60", price="63.99", qty=5,
     pyr=[("Top", "Bergamot, Pink Pepper"), ("Heart", "Marine Accord, Amber"), ("Base", "Patchouli, Woody Notes")],
     family="Aromatic · Citrus · Aquatic", best_for="Daytime, summer holidays and casual weekends – spring and summer especially",
     hook="A bright, ocean-fresh fragrance – sparkling bergamot and pink pepper, a breezy marine heart and a patchouli-wood trail – paired with a matching shower gel.",
     opening="The Mont Blanc Explorer Ultra Blue Gift Set for men pairs a 60ml Explorer Ultra Blue Eau de Parfum spray with a 100ml Explorer Ultra Blue shower gel. "
             "The fragrance opens with sunny bergamot and a lively spark of pink pepper. "
             "A marine accord and amber form the heart, and this is where the 'Ultra Blue' comes through – a fresh, open-water feel warmed by a soft amber glow. "
             "It dries down on patchouli and woods, which give the freshness depth and keep it from fading into a simple splash. "
             "Using the shower gel first lays down a light base of the same scent.",
     extra_blocks=[("What's Inside", ul(["Mont Blanc Explorer Ultra Blue Eau de Parfum spray, 60ml",
                                         "Mont Blanc Explorer Ultra Blue shower gel, 100ml"]))],
     love=[("Holiday in a bottle", "a fresh, salty-citrus mood that feels made for sunshine and time outdoors."),
           ("Freshness with depth", "patchouli and woods add a grown-up base beneath the bright, airy opening."),
           ("Matching shower gel", "start the day with the same Ultra Blue scent for a seamless, layered finish."),
           ("Easy to give", "a practical 60ml size and a coordinated set that suits almost anyone who likes fresh scents.")],
     faqs=[("What is in the Explorer Ultra Blue gift set?", "A 60ml Explorer Ultra Blue Eau de Parfum spray and a 100ml Explorer Ultra Blue shower gel."),
           ("What does Explorer Ultra Blue smell like?", "Fresh and luminous: citrusy bergamot and pink pepper first, then a cool marine heart with a touch of amber, settling into patchouli and woods."),
           ("Is Ultra Blue a good summer fragrance?", "Yes. Its marine-citrus character really shines in warm weather and on holiday, though the woody base also makes it easy to wear year round.")],
     note="Contents (60ml EDP + 100ml shower gel) = supplier name + Selfridges (Explorer Ultra Blue EDP gift set: 60ml EDP + 100ml shower gel) + MyPerfumeShop AU (EDP shower set 60ml + 100ml). "
          "EAN 3386460130585 not found on a retailer page – identity from name/contents. Notes = agreed tiers of Selfridges (bergamot, pink pepper / marine accord, grey amber / patchouli, woods) + Tendance-parfums EDP page (bergamot, pepper / marine notes, amber / woody notes, patchouli, leather); "
          "origin words (Italian/Sicilian/Indonesian) and leather (one source) left out; MyPerfumeShop gives a different pyramid. Aromatic citrus = Tendance; 'fresh' = MyPerfumeShop; aquatic from marine accord (2 sources). Men = supplier + sources.",
     seo_t="Mont Blanc Explorer Ultra Blue Eau de Parfum 60ml Gift Set – Men's",
     seo_d="Shop the Mont Blanc Explorer Ultra Blue gift set for men: 60ml Eau de Parfum and 100ml shower gel. A fresh marine-citrus scent with bergamot.",
     of=["Aromatic", "Citrus", "Aquatic"], fr=["Citrus", "Aquatic", "Woody"], pname="Explorer Ultra Blue Eau de Parfum Gift Set",
     volume="60ml / 2 fl oz Eau de Parfum + 100ml Shower Gel")

# ---------------------------------------------------------------- 3 Legend EDT 100ml + deodorant stick
frag(bc="3386460089364", vendor=MB, title="Mont Blanc Legend Eau de Toilette 100ml Gift Set with 75g Deodorant Stick",
     gender="Men", size="100", price="48.49", qty=5,
     pyr=[("Top", "Bergamot, Lavender, Pineapple Leaf, Verbena"), ("Heart", "Oakmoss, Geranium, Coumarin, Apple, Rose"), ("Base", "Sandalwood, Tonka Bean")],
     family="Aromatic · Fougère", best_for="Everyday wear, the office and evenings out – all year round",
     hook="A classic modern fougère – fresh bergamot and lavender, a fruity-floral heart of apple and rose, and a smooth sandalwood-tonka finish – with a matching deodorant stick.",
     opening="The Mont Blanc Legend Gift Set for men pairs a 100ml Legend Eau de Toilette spray with a 75g Legend deodorant stick. "
             "The fragrance opens bright and aromatic with bergamot, lavender, pineapple leaf and verbena. "
             "Its heart combines oakmoss, geranium and coumarin with crisp apple and rose, giving the traditional fougère structure a fresh, slightly fruity twist. "
             "It dries down on sandalwood and tonka bean for a smooth, softly warm finish. "
             "The deodorant stick carries the same scent, so the two work together from morning onwards.",
     extra_blocks=[("What's Inside", ul(["Mont Blanc Legend Eau de Toilette spray, 100ml",
                                         "Mont Blanc Legend deodorant stick, 75g"]))],
     love=[("A modern classic", "Legend is one of Mont Blanc's best-known men's fragrances – clean, confident and versatile."),
           ("Scent that matches", "the deodorant stick shares the Legend fragrance, so your daily routine and your spray stay in tune."),
           ("Full-size bottle", "a generous 100ml eau de toilette, not a miniature."),
           ("Simple, useful gift", "two everyday essentials in one box – an easy win for birthdays, Christmas or Father's Day.")],
     faqs=[("What is in the Mont Blanc Legend deodorant gift set?", "A 100ml Legend Eau de Toilette spray and a 75g Legend deodorant stick."),
           ("What is a fougère fragrance?", "Fougère is a classic men's fragrance family built around lavender, coumarin and oakmoss. Legend gives it a fresher, modern feel with bergamot, pineapple leaf and apple."),
           ("Is Legend suitable for the office?", "Yes. As an eau de toilette with a clean, aromatic character, it is polished without being overpowering, so it works well for work and everyday wear.")],
     note="EAN 3386460089364 = Paco Perfumerias UK (Legend EDT 100ml spray gift set: EDT 100ml + 75g deodorant stick; page metadata also shows 3386460097703). Contents = supplier name + Paco. "
          "Some other Legend sets add a 7.5ml travel spray (Tendance-parfums variant) – not this EAN per Paco. "
          "Notes = Paco + Mighty Ape NZ (identical pyramid; 'exotic' verbena, Pomarose/evernyl names left out); Tendance lists the same main notes but puts oakmoss in base. "
          "Aromatic fougère = Paco + Tendance; fresh fougère = Mighty Ape. Launch year/perfumer left out. Men = supplier + sources. "
          "Not a duplicate of existing 'Legend EDT 100ml Gift Set with 100ml Shower Gel and 7.5ml EDT' (different contents).",
     seo_t="Mont Blanc Legend Eau de Toilette 100ml Gift Set – Men's Fougère",
     seo_d="Shop the Mont Blanc Legend gift set for men: 100ml Eau de Toilette and 75g deodorant stick. A fresh aromatic fougère with lavender and apple.",
     of=["Fougere", "Aromatic"], fr=["Lavender", "Fresh", "Woody"], pname="Legend Eau de Toilette Gift Set",
     volume="100ml / 3.4 fl oz Eau de Toilette + 75g Deodorant Stick", **EDT)

# ---------------------------------------------------------------- 4 Legend Spirit 50ml + shower gel
frag(bc="3386460084895", vendor=MB, title="Mont Blanc Legend Spirit Eau de Toilette 50ml Gift Set with 100ml Shower Gel",
     gender="Men", size="50", price="42.49", qty=5,
     pyr=[("Top", "Pink Pepper, Grapefruit, Bergamot"), ("Heart", "Lavender, Cardamom, Aquatic Accord"), ("Base", "White Woods, Oakmoss, White Musk")],
     family="Fresh · Aromatic · Woody", best_for="Daytime, sport and warm-weather wear – spring and summer especially",
     hook="An airy, clean fragrance – zesty grapefruit and pink pepper, a cool aquatic-lavender heart and soft white musk – with a matching shower gel.",
     opening="The Mont Blanc Legend Spirit Gift Set for men pairs a 50ml Legend Spirit Eau de Toilette spray with a 100ml Legend Spirit shower gel. "
             "The fragrance opens with a sparkling mix of pink pepper, grapefruit and bergamot. "
             "Lavender and cardamom meet a cool aquatic accord in the heart, giving it a light, breezy, freshly-showered feel. "
             "It settles on white woods, oakmoss and white musk, a clean and soft finish that stays fresh rather than heavy. "
             "It is the lighter, brighter side of the Legend family.",
     extra_blocks=[("What's Inside", ul(["Mont Blanc Legend Spirit Eau de Toilette spray, 50ml",
                                         "Mont Blanc Legend Spirit shower gel, 100ml"]))],
     love=[("Clean and airy", "a fresh, aquatic take on Legend that feels effortless on warm days."),
           ("Shower-to-spray routine", "the matching shower gel sets up the scent before you spray."),
           ("Handy 50ml size", "a compact bottle that is easy to carry, travel with or keep in a gym bag."),
           ("Crowd-pleasing gift", "fresh, light and easy to like – a safe choice when you are buying for someone else.")],
     faqs=[("What is in the Legend Spirit gift set?", "A 50ml Legend Spirit Eau de Toilette spray and a 100ml Legend Spirit shower gel."),
           ("How is Legend Spirit different from Legend?", "Legend is a classic aromatic fougère, while Legend Spirit is lighter and more aquatic, with grapefruit, pink pepper and a clean white-musk finish."),
           ("When is the best time to wear Legend Spirit?", "It suits daytime, the gym, holidays and warm weather best, when its fresh, airy character can really shine.")],
     note="Contents (50ml EDT + 100ml shower gel) = supplier name + MyPerfumeShop AU (Legend Spirit EDT & shower gel set 50ml + 100ml) + Cosmetify (Legend Spirit EDT 50ml gift set with shower gel). "
          "EAN 3386460084895 not found on a retailer page – identity from name/contents. Notes = montblanc.com (Legend Spirit EDT 50ml MB115366) + Cosmetify (same top/heart; base adds sandalwood, cedar, cashmere) + MyPerfumeShop (no cardamom; blonde woods). "
          "Fresh, woody, aromatic = montblanc.com; Cosmetify tags citrus/woody/spicy/aqua. Launch year left out. Men = supplier + sources.",
     seo_t="Mont Blanc Legend Spirit Eau de Toilette 50ml Gift Set – Men's Fresh",
     seo_d="Shop the Mont Blanc Legend Spirit gift set for men: 50ml Eau de Toilette and 100ml shower gel. A fresh aquatic scent with grapefruit and musk.",
     of=["Fresh", "Aromatic", "Woody"], fr=["Fresh", "Citrus", "Lavender", "Aquatic"], pname="Legend Spirit Eau de Toilette Gift Set",
     volume="50ml / 1.7 fl oz Eau de Toilette + 100ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 5 Patchouli Ink EDP 125ml
frag(bc="3386460143288", vendor=MB, title="Mont Blanc Patchouli Ink Eau de Parfum 125ml",
     gender="Men", size="125", price="65.99", qty=5,
     pyr=[("Top", "Bergamot"), ("Heart", "Ink Accord"), ("Base", "Patchouli, Musk, Vanilla")],
     family="Woody · Earthy", best_for="Evenings, creative workdays and cooler months – autumn and winter especially",
     hook="A smoky, earthy patchouli fragrance inspired by writing with a fountain pen – bright bergamot, an inky accord and soft musk and vanilla.",
     opening="Mont Blanc Patchouli Ink Eau de Parfum 125ml is a men's fragrance from the Montblanc Collection, created around the house's heritage of fine writing instruments. "
             "It opens with a fresh touch of bergamot before an ink accord takes over, evoking the dark, slightly mineral feel of fresh ink on paper. "
             "Patchouli is the star, as the name promises: smoky and earthy, it gives the scent its depth and character. "
             "Soft musk and a hint of vanilla round off the dry-down, smoothing the patchouli so it feels refined rather than rough. "
             "As an eau de parfum, it has a rich, lasting presence.",
     love=[("Patchouli, made elegant", "earthy patchouli softened with musk and vanilla for a polished, modern feel."),
           ("A story in a scent", "inspired by the ritual of writing with a Mont Blanc fountain pen."),
           ("Generous 125ml", "a large bottle for those who make it a signature scent."),
           ("Distinctive gift", "an unusual, characterful fragrance for someone who loves rich, woody scents.")],
     faqs=[("What does Patchouli Ink smell like?", "Earthy and smoky: a short burst of bergamot, then an inky, slightly dark accord, settling into patchouli softened with musk and vanilla."),
           ("What is the 'ink accord'?", "It is a perfumer's accord designed to suggest the scent of fountain-pen ink – dark and slightly mineral – a nod to Mont Blanc's writing heritage."),
           ("Is Patchouli Ink too heavy for daytime?", "It is a rich eau de parfum best suited to evenings and cooler weather, but a light application works well for daytime too.")],
     note="EAN 3386460143288 = Harvey Nichols (Montblanc Collection Patchouli Ink EDP 125ml, UPC 3386460143288). EDP 125ml = Harvey Nichols + montblanc.com UK (MB133457) + The Perfume Shop. "
          "Notes: main note patchouli, secondary ink accord, bergamot, musk; description adds musk and vanilla = montblanc.com; tiers top bergamot / heart ink accord / base patchouli = The Perfume Shop; smoky earthy patchouli with musk and vanilla = Harvey Nichols + TPS. "
          "Musk and vanilla placed in base by me (not tiered by a source) – check. Family not named by sources: 'Woody · Earthy' from patchouli-led description. Fountain-pen inspiration = HN + TPS. "
          "Launch 2024 = TPS only – left out. Brand sells it under 'Montblanc Collection' (no gender on brand site); Men = supplier + TPS (Men's Fragrance).",
     seo_t="Mont Blanc Patchouli Ink Eau de Parfum 125ml – Men's Woody",
     seo_d="Shop Mont Blanc Patchouli Ink 125ml Eau de Parfum for men. A smoky, earthy patchouli with bergamot, ink accord, musk and vanilla. Free UK delivery.",
     of=["Woody"], fr=["Woody", "Vanilla"], pname="Patchouli Ink Eau de Parfum")

# ---------------------------------------------------------------- 6 Starwalker EDT 75ml
frag(bc="3386460028462", vendor=MB, title="Mont Blanc Starwalker Eau de Toilette 75ml",
     gender="Men", size="75", price="31.49", qty=1,
     pyr=[("Top", "Bamboo, Bergamot, Mandarin"), ("Heart", "White Musk, Sandalwood, Cedar"), ("Base", "Ginger, Nutmeg, Amber")],
     family="Woody · Spicy", best_for="Everyday wear and the office, with a warm edge for evenings – autumn and spring especially",
     hook="A smooth, modern woody-spicy fragrance – green bamboo and citrus, creamy sandalwood and musk, and a warm ginger-amber finish.",
     opening="Mont Blanc Starwalker Eau de Toilette 75ml is a woody-spicy fragrance for men by perfumer Michel Almairac. "
             "It opens with a fresh, green lift of bamboo alongside bergamot and mandarin. "
             "The heart turns soft and woody, with white musk, sandalwood and cedar giving it a clean, smooth feel. "
             "It dries down to ginger, nutmeg and amber, which add a gentle warmth and spice to the finish. "
             "As an eau de toilette, it is light enough to wear every day.",
     love=[("Fresh meets warm", "green citrus up top and a spicy amber finish make it easy to wear from morning to evening."),
           ("Smooth and refined", "sandalwood and musk give it a polished, quietly confident character."),
           ("Striking bottle", "a geometric flacon carrying Mont Blanc's signature emblem."),
           ("Great-value classic", "an established Mont Blanc scent at an accessible price – ideal as a gift.")],
     faqs=[("What does Starwalker smell like?", "Fresh and green at first with bamboo and citrus, then smooth and woody with sandalwood and musk, finishing with a soft, spicy warmth of ginger and amber."),
           ("Who created Starwalker?", "Mont Blanc Starwalker was composed by perfumer Michel Almairac."),
           ("Is Starwalker still made?", "Some retailers list Starwalker as discontinued, so stock can be limited – it is a good one to pick up while it is available.")],
     note="EAN 3386460028462 = Carrefour UAE (product ID 3386460028462, Starwalker EDT 75ml) + Tendance-parfums image file name. EDT 75ml = Carrefour + Tendance + Caretobeauty + Cosma. "
          "Notes = Tendance + Caretobeauty (identical; fir resin on Caretobeauty only – left out). Woody spicy = Tendance + Caretobeauty. Perfumer Michel Almairac = Tendance + Caretobeauty. "
          "Geometric bottle with emblem = Caretobeauty only (general wording). 2005 = Caretobeauty only – left out. Caretobeauty and Tendance show it discontinued/unavailable. "
          "Supplier name says 'Homme' – brand title is just Starwalker. Men = supplier + sources.",
     seo_t="Mont Blanc Starwalker Eau de Toilette 75ml – Men's Woody Spicy",
     seo_d="Shop Mont Blanc Starwalker 75ml Eau de Toilette for men. A smooth woody spicy fragrance with bamboo, bergamot, sandalwood and amber. Free UK delivery.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy", "Citrus", "Sandalwood"], pname="Starwalker Eau de Toilette", **EDT)

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e00")
