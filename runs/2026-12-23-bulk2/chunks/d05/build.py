import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d05"

def frag(cat=None, **k):
    k["note"] = k["note"] + AW
    FS(**k)
    if cat:
        P[-1]["cat"] = TAXON[cat]

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
TF = dict(conc="Treatment Fragrance", concl="Treatment Fragrance", abbr="body fragrance spray")
CL, CU = "Clarins", "Cuba"

# ---------------------------------------------------------------- 1 Clarins Eau Extraordinaire 100ml
frag(cat="body-mist", bc="3666057026164", vendor=CL, title="Clarins Eau Extraordinaire Treatment Fragrance 100ml", gender="Unisex", size="100", price="40.99", qty=1,
     pyr=[("Key Notes", "Citrus, Red Ginger, Jasmine, Patchouli")],
     family="Citrus · Floral · Spicy", best_for="Any time of day as a mood-lifting spritz – especially bright spring and summer days",
     hook="A mood-boosting body fragrance that cares for skin as it scents it – a citrus twist, zingy red ginger, jasmine and earthy patchouli.",
     opening="Clarins Eau Extraordinaire Treatment Fragrance 100ml is a unisex body spray from Clarins' treatment fragrance collection, which blends plant extracts and aromatic essential oils with skincare. "
             "It opens bright and zesty with citrus, lifted by the warm spark of red ginger. "
             "Jasmine brings a soft floral heart, while patchouli adds an earthy depth that keeps the scent from feeling sharp. "
             "As a treatment fragrance it is lighter than a perfume: the sheer spray moisturises, softens and refreshes the skin, and the scent lasts longer when layered over the matching Eau Extraordinaire Revitalising Silky Body Cream. "
             "Clarins says the formula is about 95% ingredients of natural origin, including acerola seed extract and leaf of life (kalanchoe) extract.",
     love=[("Fragrance plus skincare", "a light veil of scent that also moisturises, softens and soothes the skin."),
           ("An instant pick-me-up", "a zesty, invigorating spritz for mornings, after the gym or whenever you need a lift."),
           ("Spray it freely", "the sheer formula is made to be applied generously, at any time of day."),
           ("Easy to share", "a fresh, uplifting scent anyone in the house can wear.")],
     faqs=[("What is a treatment fragrance?", "It is Clarins' blend of fragrance and skincare: a light body spray with plant extracts that perfumes the skin while helping to moisturise and refresh it. It is softer and sheerer than an eau de parfum."),
           ("How can I make the scent last longer?", "Clarins recommends spraying it over Eau Extraordinaire Revitalising Silky Body Cream – layering the two helps the scent last for hours."),
           ("Can I use it all over the body?", "Yes. It is designed to be sprayed liberally on the body at any time of day; avoid the eyes and broken or irritated skin.")],
     note="Clarins UK site + John Lewis: treatment fragrance, 100ml, notes jasmine, patchouli, red ginger, citrus twist (Sephora UK adds rose + cedarwood – left out). Brand publishes no top/heart/base tiers, so shown as Key Notes. "
          "Moisturises/softens/soothes, invigorates, ~95% natural origin = Clarins + JL + Sephora; acerola + leaf of life/kalanchoe = Clarins + Sephora. Layering with Silky Body Cream = Clarins + JL. Citrus family = JL. "
          "EAN 3666057026164 not shown on any page read. Supplier form 'Eau de Parfum' – it is not an EDP but a treatment fragrance body spray, so listed as Treatment Fragrance (taxonomy body mist). "
          "Supplier gender Unisex kept (JL files it under women's).",
     seo_t="Clarins Eau Extraordinaire Treatment Fragrance 100ml – Unisex Citrus",
     seo_d="Shop Clarins Eau Extraordinaire Treatment Fragrance 100ml, a unisex body spray with citrus, red ginger, jasmine and patchouli. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Spicy"], fr=["Citrus", "Floral", "Jasmine"], pname="Eau Extraordinaire Treatment Fragrance", **TF)

# ---------------------------------------------------------------- 2 Clarins Eau Ressourçante 100ml
frag(cat="body-mist", bc="3666057025907", vendor=CL, title="Clarins Eau Ressourçante Treatment Fragrance 100ml", gender="Women", size="100", price="39.99", qty=1,
     pyr=[("Top", "Basil"), ("Heart", "Clary Sage, Iris"), ("Base", "Benzoin, Cedarwood")],
     family="Woody · Aromatic · Floral", best_for="Unwinding after a long day, evenings at home and the weekend – all year round",
     hook="A calming, dry woody-floral treatment fragrance – herbal basil and sage, soft iris and a warm benzoin finish.",
     opening="Clarins Eau Ressourçante Treatment Fragrance 100ml is a relaxing body spray for women and the soothing sister to Clarins' Eau Dynamisante. "
             "It opens green and herbal with basil, then settles into a quiet heart of clary sage and iris, the only floral touch in the blend. "
             "Benzoin and cedarwood give it a soft, dry, woody finish that feels light and airy rather than heavy. "
             "The name means 'restorative', and the scent delivers on it: Clarins designed it to help body and mind relax and ease the feeling of stress, ideal after a long day or week. "
             "As a treatment fragrance it is sheerer than a perfume and also leaves skin soft, with plant extracts including teasel (Dipsacus sylvestris), fig fruit and black locust (robinia) flower.",
     love=[("A moment of calm", "a soft, herbal scent made for winding down, whether after work or before bed."),
           ("Skin feels cared for", "plant extracts help keep the skin soft and comfortable while it scents."),
           ("Light, airy and dry", "woody-herbal rather than sweet, so it never feels cloying."),
           ("A thoughtful gift", "a kind present for someone who needs to slow down and relax.")],
     faqs=[("How should I apply Eau Ressourçante for the calming effect?", "Spray into your hands, rub your palms together and breathe in deeply a few times, then spray onto pulse points or clothes. You can also mist it over your usual fragrance."),
           ("How is it different from Eau Dynamisante?", "Eau Dynamisante is an energising citrus scent, while Eau Ressourçante is its relaxing counterpart: dry, woody and herbal with basil, sage and iris."),
           ("Is it strong?", "No. It is a light treatment fragrance, softer than an eau de toilette, so you can reapply it whenever you want a calming moment.")],
     note="Clarins UK site (relaxing, soothing, eases stress symptoms, 100ml) + Boots (pyramid basil, cardamom / clary sage, iris / benzoin; sister to Eau Dynamisante; 93% natural; all skin types; Dipsacus, fig, robinia; how to use) "
          "+ Escentual (iris, basil, benzoin, sage, cedarwood; dry woody-floral; teasel, robinia, fig) + Adore Beauty (basil, iris, cedarwood, sarsaparilla; fresh/woody). "
          "Notes shown = those ≥2 sources agree on; tiers from Boots (cedarwood placed in base, cardamom/sarsaparilla left out). Natural % left out (93% Boots only). EAN 3666057025907 seen in Escentual image file names. "
          "Supplier name 'Rebalancing Fragrance' (Adore AU name); current UK name 'Treatment Fragrance'. Supplier form 'Body Spray' → taxonomy body mist. Supplier gender Women kept (Escentual calls it unisex).",
     seo_t="Clarins Eau Ressourçante Treatment Fragrance 100ml – Women's Woody",
     seo_d="Shop Clarins Eau Ressourçante Treatment Fragrance 100ml for women. A calming woody-floral body spray with basil, sage and iris. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Floral"], fr=["Woody", "Floral", "Fresh"], pname="Eau Ressourçante Treatment Fragrance", **TF)

# ---------------------------------------------------------------- 3 Cuba Authentic Citrus EDT 100ml
frag(bc="5425039222820", vendor=CU, title="Cuba Authentic Citrus Eau de Toilette 100ml", gender="Men", size="100", price="17.99", qty=1,
     pyr=[("Top", "Apple, Lemon, Pepper"), ("Heart", "Cinnamon, Iris, Lavender, Sage, Patchouli"), ("Base", "Amber, Musk, Vanilla")],
     family="Spicy · Aromatic · Citrus", best_for="Daytime and casual wear, the office and weekends – spring and autumn especially",
     hook="A zesty yet warm men's scent – crisp apple and lemon, a spiced lavender heart and a soft amber-vanilla finish.",
     opening="Cuba Authentic Citrus Eau de Toilette 100ml is an affordable men's fragrance from the Cuba Authentic line. "
             "It opens with juicy apple and sharp lemon, given a little bite by pepper – this bright, fruity start is where the 'Citrus' name comes from. "
             "The heart turns aromatic and warmer, with cinnamon, lavender and sage alongside powdery iris and earthy patchouli. "
             "It dries down to amber, musk and vanilla, leaving a smooth, slightly sweet trail. "
             "As an eau de toilette, it feels light and easy to reapply through the day.",
     love=[("Fresh start, warm finish", "citrus and apple up top, then spice and amber so it does not fade into nothing."),
           ("Everyday easy", "a versatile scent for work, the gym bag or a night out with friends."),
           ("Big bottle, small price", "a generous 100ml at a budget-friendly price."),
           ("Stocking-filler friendly", "an easy, low-risk gift for anyone who likes fresh, spicy colognes.")],
     faqs=[("Is Cuba Authentic Citrus purely a citrus scent?", "No. It opens with lemon and apple, but the heart adds cinnamon, lavender and sage, and the base is warm amber, musk and vanilla, so it is more of a fresh-spicy fragrance."),
           ("Is it suitable for daytime?", "Yes. The bright opening and light eau de toilette strength make it well suited to daytime and casual wear."),
           ("Will it suit cooler weather too?", "Yes. Although it opens fresh, the cinnamon, patchouli and amber-vanilla base give it enough warmth for autumn days as well.")],
     note="Notes = Parfumo + Makeup.uk (identical pyramid: apple, lemon, pepper, tonka / cinnamon, iris, lavender, patchouli, sage / amber(gris), musk, vanilla); tonka (oddly in top) and marine notes (Parfumo only) left out. "
          "TJ Hughes gives a different pyramid (lemon, mandarin, bergamot / lavender, green apple, cardamom / sandalwood, white musk, amber) – overlap lemon, apple, lavender, amber, musk. "
          "Spicy family = Makeup.uk; EDT 100ml men = Makeup.uk + TJ Hughes + Parfumo (men). EAN 5425039222820 not shown on pages read. Supplier name had 'For Men' – removed from title. Men = supplier + sources.",
     seo_t="Cuba Authentic Citrus Eau de Toilette 100ml – Men's Spicy Citrus",
     seo_d="Shop Cuba Authentic Citrus 100ml Eau de Toilette for men. A fresh, spicy scent with apple, lemon, lavender, amber and vanilla. Free UK delivery over £40.",
     of=["Spicy", "Aromatic", "Citrus"], fr=["Citrus", "Spicy", "Lavender", "Vanilla"], pname="Authentic Citrus Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Cuba Authentic Crystal EDP 100ml
frag(bc="5425039222837", vendor=CU, title="Cuba Authentic Crystal Eau de Parfum 100ml", gender="Women", size="100", price="17.99", qty=1,
     pyr=[("Top", "Saffron, Jasmine"), ("Heart", "Amber"), ("Base", "Cedarwood, Fir")],
     family="Floral · Spicy · Woody", best_for="Evenings and dressing up – autumn and winter especially",
     hook="A warm, glowing floral – jasmine kissed with saffron, a resinous amber heart and a woody cedar-and-fir base.",
     opening="Cuba Authentic Crystal Eau de Parfum 100ml is a women's fragrance from the Cuba Authentic collection with a rich, floral-spicy character. "
             "It opens with white jasmine warmed by a golden thread of saffron. "
             "The heart is built on amber, giving the scent a balsamic, resinous glow, before it settles on cedarwood and fir for a dry, woody, slightly evergreen finish. "
             "As an eau de parfum, it has more depth and staying power than an eau de toilette.",
     love=[("Spice meets flowers", "saffron gives the jasmine a luxurious, warm edge."),
           ("Cosy woody finish", "cedar and fir keep the base grounded and a little unexpected."),
           ("Made for cooler evenings", "a warm, resinous scent that suits nights out and the festive season."),
           ("Affordable indulgence", "a full 100ml eau de parfum at a friendly price.")],
     faqs=[("What does Cuba Authentic Crystal smell like?", "Warm and floral: jasmine with a saffron spice at first, then a smooth amber heart and a dry, woody base of cedar and fir."),
           ("Is it a light or rich fragrance?", "It leans rich. The amber and woods make it warmer and deeper than a fresh floral, so it suits evenings and cooler weather best."),
           ("Is it a good gift?", "Yes – it is an inexpensive 100ml eau de parfum, ideal as a stocking filler or small present for someone who likes warm florals.")],
     note="Notes = Makeup.ie + Ferwer (identical: saffron, jasmine / amber / cedar, fir). Parfumo lists different, untiered notes (lotus, musk, pink guava, red currant, tuberose, woody notes, orris) – not used. "
          "Floral-spicy = Ferwer; flower = Makeup.ie. EDP 100ml women = Ferwer + Makeup.ie + Parfumo (women). Release year 2000 (Makeup.ie only) left out. EAN 5425039222837 not shown on pages read. Women = supplier + sources.",
     seo_t="Cuba Authentic Crystal Eau de Parfum 100ml – Women's Floral Spicy",
     seo_d="Shop Cuba Authentic Crystal 100ml Eau de Parfum for women. A warm floral-spicy scent with saffron, jasmine, amber and cedarwood. Free UK delivery over £40.",
     of=["Floral", "Spicy", "Woody"], fr=["Jasmine", "Floral", "Spicy", "Woody"], pname="Authentic Crystal Eau de Parfum")

# ---------------------------------------------------------------- 5 Cuba Authentic Dark EDT 100ml
frag(bc="5425039222028", vendor=CU, title="Cuba Authentic Dark Eau de Toilette 100ml", gender="Men", size="100", price="17.99", qty=1,
     pyr=[("Top", "Pear, Pink Pepper, Bergamot, Lemon"), ("Heart", "Spices, Galbanum, White Woods, Cedar, Kephalis"), ("Base", "Guaiac Wood, Olibanum, Cashmeran, Musk")],
     family="Aromatic · Spicy · Woody", best_for="Evenings and nights out – autumn and winter especially",
     hook="A smoky, spicy men's scent – juicy pear and pink pepper over dark woods, incense and cashmeran.",
     opening="Cuba Authentic Dark Eau de Toilette 100ml is a bold aromatic-spicy fragrance for men. "
             "It opens with pear, bergamot and lemon, sharpened by pink pepper. "
             "The heart turns spicier and greener, with galbanum, white woods, cedar and ambery-woody kephalis. "
             "The 'Dark' in the name comes through in the drydown: guaiac wood, olibanum (frankincense), cashmeran and musk give it a smoky, resinous, shadowy depth. "
             "As an eau de toilette, it is easy to wear yet has a noticeable woody presence.",
     love=[("Smoky and moody", "incense and guaiac wood give it a darker character than most budget scents."),
           ("Bright first impression", "pear, citrus and pink pepper keep the opening lively."),
           ("Night-out ready", "a natural pick for evenings, dates and colder months."),
           ("Great value", "a 100ml eau de toilette that is easy on the wallet.")],
     faqs=[("What makes Cuba Authentic Dark 'dark'?", "Its base: guaiac wood, olibanum (incense) and cashmeran create a smoky, resinous, woody finish that feels deeper and moodier than a fresh cologne."),
           ("When should I wear it?", "It is best in the evening and in autumn and winter, when its spicy, smoky woods really come alive."),
           ("Is it too heavy for the office?", "Applied lightly – one or two sprays – the eau de toilette strength keeps it wearable for daytime too.")],
     note="EAN 5425039222028 = Galaxus CH (Cuba Authentic Dark EDT 100ml, aromatic-spicy, men; Galaxus notes amber/oud look generic – not used). "
          "Pyramid = Ferwer + TJ Hughes (identical). Aromatic spicy = Ferwer + TJ Hughes + Galaxus; spicy-woody = Ferwer. Evening/autumn-winter = TJ Hughes. Launch 2022 (TJ Hughes only) left out. "
          "Supplier name typo 'Toilett' corrected. Men = supplier + sources.",
     seo_t="Cuba Authentic Dark Eau de Toilette 100ml – Men's Aromatic Spicy",
     seo_d="Shop Cuba Authentic Dark 100ml Eau de Toilette for men. A smoky aromatic-spicy scent with pear, pink pepper, incense and guaiac. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Woody"], fr=["Spicy", "Woody"], pname="Authentic Dark Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Cuba Authentic Happy EDP 100ml
frag(bc="5425039222066", vendor=CU, title="Cuba Authentic Happy Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Bergamot, Orange Blossom"), ("Heart", "Jasmine, Tuberose"), ("Base", "Vanilla, Cedarwood, Musk")],
     family="Floral · Citrus · Vanilla", best_for="Everyday wear, brunches and daytime outings – spring and summer especially",
     hook="A cheerful, sunny white floral – sparkling bergamot and orange blossom, creamy tuberose and a soft vanilla base.",
     opening="Cuba Authentic Happy Eau de Parfum 100ml is a bright, feel-good women's fragrance from the Cuba Authentic range. "
             "It opens with sparkling bergamot and orange blossom, a fresh citrus-floral lift that sets the upbeat mood the name promises. "
             "A creamy white-floral heart of jasmine and tuberose follows, rich but never heavy. "
             "It dries down on vanilla, cedarwood and musk, leaving a soft, sweet and comforting trail. "
             "As an eau de parfum, it has good presence for its price.",
     love=[("A mood in a bottle", "a sunny citrus-floral that lives up to its name."),
           ("Creamy white flowers", "jasmine and tuberose give it a soft, feminine richness."),
           ("Sweet, gentle finish", "vanilla and musk make the drydown cosy and easy to wear."),
           ("Budget-friendly 100ml", "a big bottle to spray freely every day.")],
     faqs=[("What does Cuba Authentic Happy smell like?", "Fresh and sweet: citrusy bergamot and orange blossom first, then creamy jasmine and tuberose, settling into a soft vanilla, cedar and musk base."),
           ("Is it suitable for everyday wear?", "Yes. Its bright, cheerful character makes it an easy daytime scent for work, weekends and warmer weather."),
           ("Is it very sweet?", "It is softly sweet rather than sugary – the vanilla is balanced by citrus up top and cedarwood in the base.")],
     note="Pyramid = Makeup.uk + Ferwer (identical: bergamot, orange blossom / jasmine, tuberose / vanilla, cedar, (white) musk). Floral = Makeup.uk; citrus-white floral with vanilla-woody-musky base = Ferwer. "
          "EDP 100ml women = both + Flannels/TJ Hughes titles. Launch year not confirmed by 2 sources. EAN 5425039222066 not shown on pages read. Women = supplier + sources.",
     seo_t="Cuba Authentic Happy Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Cuba Authentic Happy 100ml Eau de Parfum for women. A cheerful white floral with bergamot, orange blossom and vanilla. Free UK delivery over £40.",
     of=["Floral", "Citrus"], fr=["Floral", "Jasmine", "Citrus", "Vanilla"], pname="Authentic Happy Eau de Parfum")

# ---------------------------------------------------------------- 7 Cuba Authentic Mystic EDP 100ml
frag(bc="5425039222059", vendor=CU, title="Cuba Authentic Mystic Eau de Parfum 100ml", gender="Women", size="100", price="17.99", qty=1,
     pyr=[("Top", "Pear, Bergamot"), ("Heart", "Tuberose, Jasmine, Orange Blossom"), ("Base", "Vanilla, Patchouli, Vetiver")],
     family="Floral · Fruity · Woody", best_for="Day-to-evening wear, dinners and dates – autumn and winter especially",
     hook="An alluring floral with an earthy twist – juicy pear, a white-flower heart and a warm base of vanilla, patchouli and vetiver.",
     opening="Cuba Authentic Mystic Eau de Parfum 100ml is a women's fragrance from the Cuba Authentic line that pairs soft florals with an earthy depth. "
             "It opens with juicy pear and bright bergamot. "
             "The heart is a lush bouquet of tuberose, jasmine and orange blossom. "
             "The 'Mystic' side appears in the base, where vanilla meets earthy patchouli and smoky vetiver, giving the flowers a more mysterious, grounded finish. "
             "As an eau de parfum, it moves easily from day into evening.",
     love=[("Florals with depth", "patchouli and vetiver give the white flowers an intriguing, earthy edge."),
           ("Fruity opening", "pear and bergamot make the first spray fresh and inviting."),
           ("Day to night", "soft enough for daytime, warm enough for evenings out."),
           ("An easy gift", "an affordable 100ml eau de parfum for anyone who likes warm florals.")],
     faqs=[("What does Cuba Authentic Mystic smell like?", "Fruity-floral and warm: pear and bergamot first, a heart of tuberose, jasmine and orange blossom, and a vanilla-patchouli-vetiver base."),
           ("How is it different from Cuba Authentic Happy?", "Both share a white-floral heart, but Mystic adds a pear opening and an earthier patchouli-vetiver base, while Happy is brighter and citrusy with a cedar-musk finish."),
           ("Can I wear it in the evening?", "Yes. The warm, earthy base makes it a good choice for evenings, dinners and cooler weather.")],
     note="Pyramid = Makeup.ie + Ferwer (identical: pear, bergamot / tuberose, jasmine, orange blossom / vanilla, patchouli, vetiver). Flower + woody = Makeup.ie; floral, fruity opening, vanilla-earthy base = Ferwer. "
          "EDP 100ml women = Ferwer + Flannels/TJ Hughes titles. Launch year conflicts (2021 Makeup.ie vs 2022 Ferwer) – left out. EAN 5425039222059 not shown on pages read. "
          "Supplier name typo 'Perfum' corrected. Happy comparison from the two products' sourced pyramids. Women = supplier + sources.",
     seo_t="Cuba Authentic Mystic Eau de Parfum 100ml – Women's Floral Woody",
     seo_d="Shop Cuba Authentic Mystic 100ml Eau de Parfum for women. A fruity floral with pear, tuberose, jasmine, vanilla and patchouli. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Jasmine", "Fruity", "Vanilla"], pname="Authentic Mystic Eau de Parfum")

# ---------------------------------------------------------------- 8 Cuba Beauty EDP 100ml
frag(bc="5425039222684", vendor=CU, title="Cuba Beauty Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Pear, Bergamot"), ("Heart", "Vetiver"), ("Base", "Praline, Vanilla")],
     family="Oriental · Gourmand · Vanilla", best_for="Cosy evenings, dates and winter days – autumn and winter especially",
     hook="A fresh-meets-sweet gourmand – crisp pear and bergamot over a delicious base of praline and vanilla.",
     opening="Cuba Beauty Eau de Parfum 100ml (Beauty For Women) is an oriental-gourmand women's fragrance from Cuba. "
             "It opens fresh with juicy pear and bergamot. "
             "A touch of vetiver at the heart adds a dry, slightly earthy contrast. "
             "It settles into a sweet, edible base of praline and vanilla that gives the scent its warm, comforting character. "
             "As an eau de parfum, it has good depth for an everyday price.",
     love=[("Dessert-like sweetness", "praline and vanilla give it a cosy, gourmand glow."),
           ("Not too sugary", "fresh pear and bergamot plus dry vetiver keep it balanced."),
           ("Cold-weather favourite", "a warm scent that feels at home in autumn and winter."),
           ("Big bottle, small price", "a generous 100ml eau de parfum to wear every day.")],
     faqs=[("What does Cuba Beauty smell like?", "Fresh then sweet: pear and bergamot at first, a hint of dry vetiver, then a warm, gourmand finish of praline and vanilla."),
           ("Is it a gourmand fragrance?", "Yes. Its praline and vanilla base puts it in the oriental-gourmand family, though the fruity opening keeps it light at first."),
           ("Is this the same as Cuba Beauty For Women?", "Yes – retailers list it as Cuba Beauty For Women Eau de Parfum; this is the 100ml spray.")],
     note="Pyramid = Makeup.ie + Ferwer (identical: pear, bergamot / vetiver / praline, vanilla). Oriental-gourmand / Eastern, vanilla = Makeup.ie; fresh and sweet = Ferwer. "
          "Retailers call it 'Beauty For Women' EDP 100ml (Makeup.ie + Ferwer; Ferwer also lists 35ml). EAN 5425039222684 not shown on pages read. Women = supplier + sources.",
     seo_t="Cuba Beauty Eau de Parfum 100ml – Women's Oriental Gourmand",
     seo_d="Shop Cuba Beauty 100ml Eau de Parfum for women. A sweet oriental gourmand with pear, bergamot, vetiver, praline and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand"], fr=["Vanilla", "Fruity", "Oriental"], pname="Beauty Eau de Parfum")

# ---------------------------------------------------------------- 9 Cuba Black EDT 100ml
frag(bc="5425017732402", vendor=CU, title="Cuba Black Eau de Toilette 100ml", gender="Men", size="100", price="16.99", qty=1,
     pyr=[("Top", "Bergamot"), ("Heart", "Jasmine"), ("Base", "Woody Notes")],
     family="Woody · Citrus", best_for="Everyday wear, the office and evenings out – all year round",
     hook="A classic, easy-going woody scent for men – juicy bergamot, a gentle touch of jasmine and warm woods.",
     opening="Cuba Black Eau de Toilette 100ml is a men's fragrance from Cuba with a clean, woody character. "
             "It opens with refreshing, juicy bergamot. "
             "A gentle hint of jasmine softens the heart, before warm woody notes take over in the drydown for a smooth, masculine finish. "
             "As an eau de toilette, it is light and versatile enough to wear every day.",
     love=[("Simple and versatile", "a no-fuss woody scent that works from the office to the weekend."),
           ("Fresh but warm", "citrus up top and woods underneath for a balanced feel."),
           ("Smooth, not sharp", "the soft jasmine heart rounds off the citrus so it never feels harsh."),
           ("Value classic", "a 100ml eau de toilette at a pocket-friendly price.")],
     faqs=[("What does Cuba Black smell like?", "Fresh and woody: a juicy bergamot opening, a soft jasmine heart and a warm, woody base."),
           ("Is it suitable for everyday wear?", "Yes. It is an easy, versatile eau de toilette that suits daily wear in any season."),
           ("Is Cuba Black a strong fragrance?", "It is an eau de toilette, so it is moderate rather than heavy – reapply during the day if you want more presence.")],
     note="EAN 5425017732402 = aio.lv (Cuba Black EDT 100ml, men). Notes: Notino UK (bergamot, citrus fruit, wood, jasmine; woody; 100ml EDT men) + Makeup.ie Cuba Black (bergamot, lavender / jasmine, vetiver / woody notes; woody). "
          "Only agreed notes shown (bergamot, jasmine, woody notes; lavender/vetiver/citrus left out); tiers from Makeup.ie. Woody = Notino + Makeup.ie. "
          "Bottle not described (not confirmed). Men = supplier + sources.",
     seo_t="Cuba Black Eau de Toilette 100ml – Men's Woody",
     seo_d="Shop Cuba Black 100ml Eau de Toilette for men. A fresh, versatile woody fragrance with bergamot, jasmine and warm woods. Free UK delivery over £40.",
     of=["Woody", "Citrus"], fr=["Woody", "Citrus", "Jasmine"], pname="Black Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 Cuba Blossom EDP 100ml
frag(bc="5425039222189", vendor=CU, title="Cuba Blossom Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Orange, Green Notes"), ("Heart", "Jasmine Sambac, Honeysuckle, Tuberose"), ("Base", "Orris Root, Vanilla, Sandalwood")],
     family="Floral · White Floral · Powdery", best_for="Daytime, weddings and garden parties – spring and summer especially",
     hook="A garden in full bloom – bright orange and green notes, a lush white-floral heart and a creamy orris-vanilla finish.",
     opening="Cuba Blossom Eau de Parfum 100ml is a white-floral women's fragrance launched by Cuba in 2021. "
             "It opens crisp and fresh with orange and green notes, like stepping into a garden in the morning. "
             "The heart blossoms – just as the name promises – into jasmine sambac, honeysuckle and tuberose. "
             "It dries down on powdery orris root, vanilla and sandalwood, leaving a creamy sweetness that lingers on the skin. "
             "As an eau de parfum, it has a lovely, lasting softness.",
     love=[("A true white floral", "jasmine sambac, honeysuckle and tuberose make the bouquet lush and romantic."),
           ("Fresh, green opening", "orange and green notes keep it bright rather than heavy."),
           ("Creamy, powdery drydown", "orris, vanilla and sandalwood give a soft, elegant finish."),
           ("Perfect spring gift", "an affordable 100ml eau de parfum for flower lovers.")],
     faqs=[("What does Cuba Blossom smell like?", "Fresh and floral: orange and green notes first, a lush heart of jasmine sambac, honeysuckle and tuberose, then a creamy, powdery base of orris, vanilla and sandalwood."),
           ("Is it a heavy floral?", "No. The green, citrusy opening keeps it fresh, so although the white florals are rich, it suits daytime and warmer months well."),
           ("When was Cuba Blossom launched?", "Cuba released Blossom in 2021.")],
     note="Pyramid = Flannels + TJ Hughes + Ferwer (identical: orange, green notes / jasmine sambac, honeysuckle, tuberose / orris root, vanilla, sandalwood). Makeup.uk and FragranceX give different pyramids – not used. "
          "Floral/white floral = Flannels + TJ Hughes + Ferwer; powdery, creamy = Ferwer. 2021 = Flannels ('Blossom Floral 2021') + TJ Hughes. EDP 100ml women = all. EAN 5425039222189 not shown on pages read. Women = supplier + sources.",
     seo_t="Cuba Blossom Eau de Parfum 100ml – Women's White Floral",
     seo_d="Shop Cuba Blossom 100ml Eau de Parfum for women. A fresh white floral with orange, jasmine sambac, tuberose and creamy vanilla. Free UK delivery over £40.",
     of=["Floral", "Powdery"], fr=["Floral", "Jasmine", "Vanilla", "Sandalwood"], pname="Blossom Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
