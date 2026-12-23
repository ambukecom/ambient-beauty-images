import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDC = dict(conc="Eau De Cologne", concl="Eau de Cologne", abbr="EDC")
PC, PO = "Pierre Cardin", "Police"

# ---------------------------------------------------------------- 1 Pierre Cardin Eau de Cologne 80ml
frag(bc="0603531175065", vendor=PC, title="Pierre Cardin Eau de Cologne 80ml", gender="Men", size="80", price="20.49", qty=2,
     pyr=[("Top", "Orange, Bergamot, Lemon, Basil, Lavender"), ("Heart", "Sandalwood, Leather, Carnation, Geranium, Patchouli"),
          ("Base", "Oakmoss, Benzoin, Vanilla, Amber, Tonka Bean")],
     family="Aromatic · Spicy · Woody", best_for="Daytime, the office and everyday wear – spring and summer especially",
     hook="A classic, gentlemanly cologne from 1972 – bright citrus and lavender over a warm heart of sandalwood and leather.",
     opening="Pierre Cardin Eau de Cologne 80ml is the house's signature men's fragrance, an aromatic, spicy classic first introduced in 1972. "
             "It opens briskly with orange, bergamot and lemon, given a herbal edge by basil and lavender. "
             "As it settles, sandalwood and leather come forward with carnation, geranium and patchouli, adding a warm, slightly spicy character. "
             "The drydown is smooth and mellow, with oakmoss, benzoin, vanilla, amber and a touch of tonka bean. "
             "As an eau de cologne, it is light and refreshing, made to be splashed on and reapplied through the day.",
     love=[("A true vintage original", "a men's cologne with more than fifty years of history and an unmistakably classic, barbershop-style character."),
           ("Fresh but not thin", "the citrus-herbal opening is lifted and clean, while the leather and woods underneath give it substance."),
           ("Easy everyday wear", "a light eau de cologne concentration that works well for the office and warmer days."),
           ("A nostalgic gift", "a thoughtful present for someone who remembers it from the first time round, or who loves traditional colognes.")],
     faqs=[("What does Pierre Cardin Eau de Cologne smell like?", "Clean and classic: zesty citrus and aromatic lavender first, then a warmer, slightly spicy blend of sandalwood and leather, finishing soft and ambery."),
           ("How long does an eau de cologne last?", "Eau de cologne is the lightest concentration, so it gives a fresh, close-to-the-skin wear and is designed to be reapplied during the day – many people enjoy that refresh."),
           ("Is this the same as Pierre Cardin Pour Homme?", "No. This is the original 1972 Pierre Cardin Eau de Cologne (sometimes sold as Pour Monsieur). Pierre Cardin Pour Homme is a different, later fragrance.")],
     note="EAN 0603531175065 = Galaxus CH (Pierre Cardin Eau de Cologne 80ml, men's, 1972); stockfile also lists 0810103654815. 80ml EDC = Galaxus + Fragrance Direct + TJ Hughes + Fragranza. "
          "Notes = TJ Hughes + Fragranza description copy (same pyramid, possibly shared copy); top tier also = Galaxus (lemon, bergamot, orange, lavender, basil). "
          "Fragrance Direct gives a different pyramid (bergamot, clove, cumin / amber, cedar, oak / sandalwood, moss, vetiver) – overlaps on bergamot, sandalwood, amber, moss; majority used. "
          "Fragranza's structured note list and FragranceX describe the 2007 Pour Homme (different product) – ignored. Aromatic + spicy = TJ Hughes + Fragranza; woody added from sandalwood/oakmoss base. "
          "1972 = Galaxus + Fragrance Direct + TJ Hughes. Title drops the doubled brand from the supplier name. Men = supplier + sources.",
     seo_t="Pierre Cardin Eau de Cologne 80ml – Men's Aromatic Spicy",
     seo_d="Shop Pierre Cardin Eau de Cologne 80ml for men. A classic 1972 aromatic, spicy cologne with zesty citrus, lavender, warm sandalwood and leather.",
     of=["Aromatic", "Spicy", "Woody"], fr=["Citrus", "Lavender", "Sandalwood", "Spicy"], pname="Pierre Cardin Eau de Cologne", **EDC)

# ---------------------------------------------------------------- 2 Police Hot Pink EDT 100ml
frag(bc="0679602581103", vendor=PO, title="Police Hot Pink Eau de Toilette 100ml", gender="Women", size="100", price="20.49", qty=5,
     pyr=[("Heart", "Caramel, Osmanthus, Ylang-Ylang"), ("Base", "Vanilla, Musk")],
     family="Floral · Gourmand · Oriental", best_for="Day-to-night wear, parties and weekends – autumn and winter especially",
     hook="A playful, sweet floral – golden caramel and osmanthus wrapped around ylang-ylang, with a soft vanilla-musk finish.",
     opening="Police Hot Pink Eau de Toilette 100ml is a fun, feminine women's fragrance that pairs a floral bouquet with a sweet, dessert-like warmth. "
             "It opens with light, citrusy-floral touches before the heart takes over: creamy caramel, delicate osmanthus and lush ylang-ylang. "
             "As it dries down, the scent turns warmer and more enveloping, settling into vanilla and musk with a soft oriental glow. "
             "True to its name, it feels bright, flirty and confident rather than heavy. "
             "As an eau de toilette, it is easy to wear from day into evening.",
     love=[("Sweet without being sugary", "caramel and vanilla give it a cosy, gourmand edge, balanced by the florals."),
           ("Flirty and fun", "a cheerful, youthful character that matches the bold Hot Pink name."),
           ("Day or night", "light enough for daytime, warm enough for an evening out."),
           ("Great-value gift", "a generous 100ml bottle that makes an easy present for anyone who loves sweet florals.")],
     faqs=[("What does Police Hot Pink smell like?", "Sweet and floral: a light citrusy-floral opening that melts into caramel, osmanthus and ylang-ylang, then dries down to soft vanilla and musk."),
           ("Is Hot Pink a gourmand fragrance?", "It leans that way. The caramel and vanilla give it a sweet, edible warmth, but the osmanthus and ylang-ylang keep it firmly floral."),
           ("Who would enjoy Police Hot Pink?", "Anyone who likes playful, sweet floral scents – it is a fun choice for younger wearers and for parties and nights out.")],
     note="EAN 0679602581103 = The Perfume Shop (Hot Pink EDT Spray 100ml). EDT 100ml = TPS + Studio + Sports Direct + Debenhams titles. "
          "Heart (caramel, osmanthus, ylang-ylang) = TPS + Studio; base vanilla + musk = TPS (vanilla, tonka, white musk) + Studio (vanilla main note, 'oriental and musky' drydown). "
          "Top tier left out: only TPS names it (mandarin, bergamot, freesia); Studio just 'citrusy floral touches'. FragranceX gives a completely different pyramid (lemon, prickly pear… cedar) – likely wrong data, ignored. "
          "Floral = TPS + Studio; oriental drydown = TPS + Studio; gourmand inferred from caramel/vanilla. Launch 2023 only on TPS – left out. Women = supplier + sources.",
     seo_t="Police Hot Pink Eau de Toilette 100ml – Women's Sweet Floral",
     seo_d="Shop Police Hot Pink 100ml Eau de Toilette for women. A playful sweet floral with caramel, osmanthus, ylang-ylang and vanilla. Free UK delivery over £40.",
     of=["Floral", "Gourmand", "Oriental"], fr=["Floral", "Vanilla"], pname="Hot Pink Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Police Miss Bouquet EDT 100ml
frag(bc="0679602501101", vendor=PO, title="Police Miss Bouquet Eau de Toilette 100ml", gender="Women", size="100", price="19.99", qty=5,
     pyr=[("Top", "Bergamot, Orange"), ("Heart", "Rose, Jasmine"), ("Base", "Musk, Vanilla, Patchouli")],
     family="Floral · Fruity", best_for="Everyday wear, daytime and casual outings – spring and summer especially",
     hook="A cheerful fruity floral – sparkling bergamot and orange, a bouquet of rose and jasmine, and a soft vanilla-musk base.",
     opening="Police Miss Bouquet Eau de Toilette 100ml is a light, feminine fruity-floral fragrance for women. "
             "It opens with a fresh, juicy burst of bergamot and orange. "
             "The heart is the bouquet the name promises – rose and jasmine bloom together for a romantic, petal-soft feel. "
             "It settles on a warm base of musk, vanilla and patchouli that keeps the flowers smooth and gives the scent a gentle depth. "
             "As an eau de toilette, it is easy to spritz on whenever you want a lift.",
     love=[("A true bouquet", "rose and jasmine sit at the centre, giving it a classic, feminine floral heart."),
           ("Bright and easy", "a sunny citrus opening makes it a cheerful everyday scent."),
           ("Soft, cosy finish", "vanilla and musk round it off so it never feels sharp."),
           ("Simple to give", "a friendly, crowd-pleasing floral that suits all ages – a safe choice for gifting.")],
     faqs=[("What does Police Miss Bouquet smell like?", "Fresh and pretty: zesty orange and bergamot first, then a floral heart of rose and jasmine, finishing on soft musk, vanilla and a hint of patchouli."),
           ("Is it suitable for everyday wear?", "Yes. It is a light eau de toilette with a gentle fruity-floral character, ideal for daytime, work and casual plans."),
           ("Is there a matching body product?", "Police also make a Miss Bouquet deodorant spray, so you can pair the two for a consistent scent through the day.")],
     note="EAN 0679602501101 not confirmed on an opened page (no EAN shown by sources); identity from name + size. EDT 100ml = FragranceX + PromoFarma + Tata CLiQ + Notino titles. "
          "Notes = FragranceX + PromoFarma agree: bergamot, orange / rose, jasmine / musk, vanilla, patchouli (FragranceX also blueberry top, cyclamen heart – left out). "
          "Floral fruity = FragranceX; PromoFarma says 'fruity aquatic chypre' – Floral · Fruity used. Matching Police Miss Bouquet Deodorant Spray 200ml exists in our store. Women = supplier + sources.",
     seo_t="Police Miss Bouquet Eau de Toilette 100ml – Women's Fruity Floral",
     seo_d="Shop Police Miss Bouquet 100ml Eau de Toilette for women. A cheerful fruity floral with orange, bergamot, rose, jasmine and soft vanilla musk.",
     of=["Floral", "Fruity"], fr=["Floral", "Rose", "Jasmine", "Citrus"], pname="Miss Bouquet Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Police Passion Woman EDT 100ml
frag(bc="0679602461108", vendor=PO, title="Police Passion Woman Eau de Toilette 100ml", gender="Women", size="100", price="20.49", qty=5,
     pyr=[("Top", "Orange, Bergamot, Blackcurrant"), ("Heart", "Freesia, Lotus Flower, Hawthorn, Sunflower"),
          ("Base", "Sandalwood, Cedarwood, Musk, Vanilla, Caramel, Tonka Bean")],
     family="Floral · Fruity · Woody", best_for="Day or night – dates, evenings out and everyday wear all year round",
     hook="A sensual fruity floral – juicy blackcurrant and orange, a soft lotus and freesia heart, and a warm caramel-sandalwood base.",
     opening="Police Passion Woman Eau de Toilette 100ml is a feminine, sensual fruity-floral fragrance for women. "
             "It opens with a fresh, citrus-bright accord of orange, bergamot and blackcurrant. "
             "The heart is delicate and airy, built on white freesia, lotus flower, wild hawthorn and sunflower. "
             "The base is where the passion comes through: sandalwood and cedarwood are warmed with musk, vanilla, caramel and tonka bean for a soft, lingering sensuality. "
             "As an eau de toilette, it is light enough for daytime yet warm enough for the evening.",
     love=[("Fresh to sensual", "a bright fruity start that deepens into a warm, inviting skin scent."),
           ("Romantic character", "soft flowers and creamy woods make it a natural choice for date nights."),
           ("Wear it anywhere", "an easy eau de toilette for the office, weekends or evenings out."),
           ("Affordable gift", "a generous 100ml bottle that feels special without overspending.")],
     faqs=[("What does Police Passion Woman smell like?", "Fruity and floral with a warm heart: citrus and blackcurrant first, then lotus, freesia and hawthorn, drying down to sandalwood, vanilla and caramel."),
           ("Is Police Passion Woman a sweet fragrance?", "It is gently sweet. Caramel, vanilla and tonka add warmth in the base, but the fresh citrus and airy florals keep it balanced rather than sugary."),
           ("When is the best time to wear it?", "It works day or night: the fresh top suits daytime, while the warm vanilla-caramel base makes it a lovely choice for evenings and dates.")],
     note="EAN 0679602461108 = The Perfume Shop (Passion Woman EDT Spray 100ml). EDT 100ml = TPS + Sports Direct + Nasty Gal + allbeauty titles. "
          "Notes = TPS + Sports Direct + makeup.uk (orange, bergamot, blackcurrant / freesia, lotus, hawthorn / sandalwood, cedarwood, musk, vanilla, caramel); sunflower = Sports Direct + makeup.uk; tonka = TPS + makeup.uk; green apple (TPS only) left out. "
          "Floral fruity = TPS + Sports Direct + makeup.uk; woody added for sandalwood/cedar base. Launch year conflicts (TPS 2023 vs makeup.uk 2010) – left out. "
          "Women = supplier + sources.",
     seo_t="Police Passion Woman Eau de Toilette 100ml – Women's Fruity Floral",
     seo_d="Shop Police Passion Woman 100ml Eau de Toilette for women. A sensual fruity floral with blackcurrant, lotus, freesia, sandalwood and caramel.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Sandalwood", "Vanilla"], pname="Passion Woman Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Police To Be Sweet Girl EDP 75ml
frag(bc="0679602181105", vendor=PO, title="Police To Be Sweet Girl Eau de Parfum 75ml", gender="Women", size="75", price="25.49", qty=3,
     pyr=[("Top", "Orange, Bergamot, Blackcurrant"), ("Heart", "Caramel, Jasmine, Cyclamen"), ("Base", "Cashmere Wood, Patchouli")],
     family="Fruity · Floral · Oriental", best_for="Evenings, nights out and cosy days – autumn and winter especially",
     hook="A sweet, fruity floral with a gourmand twist – juicy blackcurrant and orange, toffee-like caramel and jasmine, on a cashmere wood base.",
     opening="Police To Be Sweet Girl Eau de Parfum 75ml is a playful fruity-floral fragrance for women from the Police To Be collection. "
             "It opens with a fresh, juicy blend of orange, bergamot and blackcurrant. "
             "The heart is where the name earns itself: a sweet, toffee-like caramel accord swirled with jasmine and cyclamen. "
             "It dries down on soft cashmere wood and patchouli, giving the sweetness a warm, smooth depth. "
             "As an eau de parfum, it has more richness and staying power than a lighter eau de toilette.",
     love=[("Sweet with substance", "the caramel heart is grounded by cashmere wood and patchouli, so it feels warm rather than childish."),
           ("Juicy opening", "blackcurrant and orange give a bright, fruity first impression."),
           ("Made for evenings", "the richer eau de parfum concentration suits nights out and cooler months."),
           ("Easy-to-carry 75ml", "a handy size for anyone who wants to try a sweeter signature scent.")],
     faqs=[("What does Police To Be Sweet Girl smell like?", "Fruity and sweet: orange, bergamot and blackcurrant first, a caramel-and-jasmine heart, then a soft woody finish of cashmere wood and patchouli."),
           ("Is this the eau de parfum or the eau de toilette?", "This is the eau de parfum in the 75ml size, which gives a richer, longer-lasting wear than an eau de toilette."),
           ("Is it the same scent as the 125ml To Be Sweet Girl?", "Yes, it is the same To Be Sweet Girl fragrance, here in a smaller 75ml bottle.")],
     note="EAN 0679602181105 = aio.lv (To Be Sweet Girl EDP 75ml) + Qogita (GTIN 0679602181105, EDP 75ml) + e-catalog. Supplier form said 'Eau de Toilette' but supplier name, EAN sources, BigBuy and PromoFarma say EDP 75ml – EDP used. "
          "Notes = aio.lv + FragranceNet (orange, bergamot, blackcurrant / caramel-toffee, jasmine, cyclamen / cashmere wood, patchouli; ambroxan/Orcanox left out). "
          "Fruity floral = FragranceNet + aio.lv; oriental = aio.lv. Launch year (2020, FragranceNet only) left out. "
          "Our store already has the 125ml EDP (different size, barcode 0679602181112). Women = supplier + sources.",
     seo_t="Police To Be Sweet Girl Eau de Parfum 75ml – Women's Fruity Floral",
     seo_d="Shop Police To Be Sweet Girl 75ml Eau de Parfum for women. A sweet fruity floral with juicy blackcurrant, caramel, jasmine and cashmere wood.",
     of=["Fruity", "Floral", "Oriental"], fr=["Fruity", "Floral", "Jasmine"], pname="To Be Sweet Girl Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c19")
