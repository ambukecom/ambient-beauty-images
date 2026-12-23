import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
DG, EL, AV = "Dolce & Gabbana", "Elemis", "Aveda"
K_PYR = [("Top", "Blood Orange, Sicilian Lemon, Juniper Berry"), ("Heart", "Clary Sage, Geranium, Lavender, Chilli Pepper"),
         ("Base", "Cedarwood, Vetiver, Patchouli")]
K_NOTE = ("K EDT notes = Lookfantastic + Parfumo + D&G set page + John Lewis/Harrods/TPS + Notino, agreed only (blood orange, Sicilian lemon, juniper / clary sage, geranium, lavender, chilli / cedarwood, vetiver, patchouli); "
          "D&G set page has sandalwood instead of patchouli; lavender given as French/Provençal/lavandin. Woody aromatic = John Lewis + Lookfantastic (D&G 'woody aromatic spicy'). "
          "2019 = John Lewis + Parfumo + NST; perfumers Daphné Bugey + Nathalie Lorson = Parfumo + NST + D&G. Crown cap with gold pigments + lapis-blue dome = D&G + Lookfantastic. ")

# ---------------------------------------------------------------- 1 K EDP Intense 50ml
frag(bc="8057971187904", vendor=DG, title="Dolce & Gabbana K Eau de Parfum Intense 50ml", gender="Men", size="50", price="48.49", qty=5,
     pyr=[("Top", "Saffron"), ("Heart", "Fig"), ("Base", "Leather")],
     family="Woody · Leather · Spicy", best_for="Evenings, nights out and special occasions – autumn and winter especially",
     hook="A dark, magnetic leather fragrance – glowing saffron and ripe fig wrapped in a smooth, woody leather accord.",
     opening="Dolce & Gabbana K Eau de Parfum Intense 50ml is a deeper, more charismatic interpretation of K for men, launched in 2024 and composed by perfumer Daphné Bugey. "
             "It opens on warm, slightly spicy saffron that gives an instant sense of richness. "
             "Fig follows at the heart, adding a soft, milky-green sweetness that keeps the scent smooth rather than heavy. "
             "It settles on a leathery, woody base – and that is where the 'Intense' comes in: the leather is what gives this version its darker, denser and more lingering character than the original K. "
             "As an intense eau de parfum, it is made for a strong, lasting presence.",
     love=[("A darker side of K", "the same regal spirit as the original, reworked into something richer and more seductive."),
           ("Minimal but bold", "just three notes – saffron, fig and leather – each clear and confident."),
           ("Midnight-blue bottle", "K's crowned bottle, here in a midnight-blue gradient that echoes the colour of the juice."),
           ("A handsome gift", "a refined designer fragrance that feels special to give and to receive.")],
     faqs=[("What does K Eau de Parfum Intense smell like?", "Warm and confident: a glow of saffron spice, a smooth, gently sweet fig, then a soft, woody leather that lingers on the skin."),
           ("How is it different from the original K Eau de Parfum?", "The Intense is darker and more sensual. Where the original K is brighter and more aromatic, this version centres on saffron, fig and leather for a deeper, evening-ready scent."),
           ("Is the 50ml a good size to start with?", "Yes. The 50ml bottle is a good way to discover a richer scent like this, and it is a neat size for gifting.")],
     note="EAN 8057971187904 = The Perfume Shop (K EDP Intense 50ml) + D&G brand URL. Notes unanimous = TPS + Lookfantastic + Sephora UK + John Lewis (saffron / fig / leather; D&G 'leathery woody accord'). "
          "Woody leathery = D&G + LF. 2024 = John Lewis + Parfumo; perfumer Daphné Bugey = Sephora UK + John Lewis. Midnight-blue gradient bottle = D&G + TPS + LF + Sephora. TPS marks it discontinued. Men = supplier + sources.",
     seo_t="Dolce & Gabbana K Eau de Parfum Intense 50ml – Men's Woody Leather",
     seo_d="Shop Dolce & Gabbana K Eau de Parfum Intense 50ml for men. A rich, dark woody leather fragrance with saffron and fig. Free UK delivery over £40.",
     of=["Woody", "Leather", "Spicy"], fr=["Spicy", "Woody"], pname="K by Dolce&Gabbana Eau de Parfum Intense",
     concl="Eau de Parfum Intense")

# ---------------------------------------------------------------- 2 K EDT 100ml
frag(bc="3423473049456", vendor=DG, title="Dolce & Gabbana K Eau de Toilette 100ml", gender="Men", size="100", price="55.49", qty=5,
     pyr=K_PYR,
     family="Woody · Aromatic · Spicy", best_for="Daytime, work and weekends all year round – spring and summer especially",
     hook="A fresh, regal woody aromatic – juicy blood orange and juniper, a spark of chilli pepper and a clean vetiver base.",
     opening="Dolce & Gabbana K Eau de Toilette 100ml is the original K fragrance for men, launched in 2019 and created by perfumers Daphné Bugey and Nathalie Lorson. "
             "It opens with a bright, sunny burst of blood orange, Sicilian lemon and juniper berry that feels instantly energising. "
             "The heart turns aromatic and a little spicy, with clary sage, geranium and lavender lifted by a hint of chilli pepper. "
             "It dries down to a clean, woody base of cedarwood, vetiver and patchouli, giving the freshness a masculine, grounded finish. "
             "Light enough for every day, it is an easy signature scent.",
     love=[("Fresh with character", "citrus brightness balanced by a spicy, aromatic heart and dry woods."),
           ("Everyday versatility", "easy to wear to the office, at the weekend and on warm days."),
           ("The crowned bottle", "a geometric bottle topped with a gold-pigmented crown cap and a lapis-blue dome."),
           ("Generous 100ml", "plenty of the Eau de Toilette for daily wear.")],
     faqs=[("What does K by Dolce & Gabbana smell like?", "Like Mediterranean citrus with an edge: zesty blood orange and lemon, then herbs and a touch of chilli warmth, settling into clean, dry woods."),
           ("Is the Eau de Toilette lighter than the Eau de Parfum?", "Yes. The Eau de Toilette is the fresher, lighter take on K, ideal for daytime. The Eau de Parfum and EDP Intense are warmer and deeper."),
           ("Is it a good choice for summer?", "Yes. Its citrus opening and aromatic heart feel fresh in warm weather, while the woody base keeps it smart enough for the evening.")],
     note="EAN 3423473049456 = Proshop NO (K EDT 100ml) + Rakuten UPC (K EDT 3.3oz) + Notino UK image path; not labelled on any UK retailer (TPS uses other codes – likely older/alternative barcode). "
          + K_NOTE + "Men = supplier + sources.",
     seo_t="Dolce & Gabbana K Eau de Toilette 100ml – Men's Woody Aromatic",
     seo_d="Shop Dolce & Gabbana K Eau de Toilette 100ml for men. A fresh woody aromatic with blood orange, juniper, lavender and vetiver. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Spicy"], fr=["Citrus", "Woody", "Lavender", "Spicy"], pname="K by Dolce&Gabbana Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 K EDT Gift Set
frag(bc="8054754400595", vendor=DG, title="Dolce & Gabbana K Eau de Toilette 100ml Gift Set with Aftershave Balm and Shower Gel", gender="Men", size="100", price="63.49", qty=5,
     pyr=K_PYR,
     family="Woody · Aromatic · Spicy", best_for="Everyday wear all year round – and Christmas, birthday or Father's Day gifting",
     hook="The fresh, spicy K signature – blood orange, juniper and lavender over cedar and vetiver – as a complete three-piece grooming set.",
     opening="The Dolce & Gabbana K Eau de Toilette Gift Set for men brings together the 100ml K Eau de Toilette with a 50ml aftershave balm and a 50ml shower gel. "
             "The fragrance opens with zesty blood orange, Sicilian lemon and juniper berry, then moves into an aromatic heart of clary sage, geranium and lavender with a warm flicker of chilli pepper. "
             "It finishes on a dry, woody base of cedarwood, vetiver and patchouli. "
             "With the shower gel to start and the balm to finish, the same scent runs right through the grooming routine.",
     love=[("Three pieces, one scent", "fragrance, aftershave balm and shower gel that all match."),
           ("Ready to give", "presented in a red box with the DG logo – no wrapping stress."),
           ("Full-size fragrance", "the 100ml K Eau de Toilette, not a travel size."),
           ("An easy everyday scent", "fresh enough for work, polished enough for evenings.")],
     faqs=[("What is in the K Eau de Toilette Gift Set?", "A 100ml K by Dolce&Gabbana Eau de Toilette spray, a 50ml aftershave balm and a 50ml shower gel."),
           ("Is this the Eau de Toilette or the Eau de Parfum?", "It contains the K Eau de Toilette, the fresher original version. Dolce & Gabbana also makes separate Eau de Parfum gift sets."),
           ("Who is this set a good gift for?", "Anyone who likes a fresh, citrusy fragrance with a little spice – and it suits someone who enjoys a complete routine rather than just a bottle.")],
     note="EAN 8054754400595 = Jomashop (K 3pcs EDT set) + Dolce.pl + Shaws.ie, all 100ml EDT + 50ml aftershave balm + 50ml shower gel; contents also = D&G 'K EDT Gift Set' page (red box with DG logo). "
          "Not the EDP sets or the LF set with 10ml travel spray. " + K_NOTE + "Men = supplier + sources.",
     seo_t="Dolce & Gabbana K Eau de Toilette 100ml Gift Set – Men's",
     seo_d="Shop the Dolce & Gabbana K Gift Set for men: 100ml EDT, 50ml aftershave balm and 50ml shower gel. A fresh woody aromatic. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Spicy"], fr=["Citrus", "Woody", "Lavender", "Spicy"], pname="K by Dolce&Gabbana Eau de Toilette Gift Set",
     volume="100ml Eau de Toilette + 50ml Aftershave Balm + 50ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 4 K Parfum 100ml
frag(bc="8054754405095", vendor=DG, title="Dolce & Gabbana K Parfum 100ml", gender="Men", size="100", price="63.49", qty=5,
     pyr=[("Top", "Licorice"), ("Heart", "Fig"), ("Base", "Sandalwood")],
     family="Woody · Spicy", best_for="Evenings, dates and special occasions – autumn and winter especially",
     hook="A rich, sensual woody spicy scent – dark licorice and caramelised fig melting into creamy sandalwood.",
     opening="Dolce & Gabbana K Parfum 100ml is the most concentrated version of K for men, launched in 2025 and created by perfumer Daphné Bugey. "
             "It opens with licorice, dark, slightly sweet and spicy, giving it an unusual and memorable start. "
             "At the heart, caramelised fig adds a deep, gourmand-like warmth. "
             "It dries down on smooth, creamy sandalwood that holds the sweetness close to the skin. "
             "As a parfum, it is richer and more intimate than the Eau de Toilette or Eau de Parfum, with a lasting trail.",
     love=[("The richest K", "the parfum concentration – deeper and more enveloping than the other versions."),
           ("Unusual and addictive", "licorice and caramelised fig make it stand out from typical men's scents."),
           ("Evening confidence", "warm and sensual for dinners, dates and occasions."),
           ("Midnight-blue bottle", "midnight-blue glass with a burnished silver crown cap and lapis-blue dome.")],
     faqs=[("What does K Parfum smell like?", "Dark and warm: a hint of sweet, spicy licorice, then a rich caramelised fig, settling into smooth, creamy sandalwood."),
           ("Is K Parfum the same as K Eau de Parfum?", "No. K Parfum is a separate, more concentrated fragrance with its own composition, built around licorice, fig and sandalwood."),
           ("When is K Parfum best worn?", "Its warmth suits evenings and cooler months best, when a richer, more sensual scent feels right.")],
     note="SUPPLIER FORM CORRECTED: supplier says 'Eau de Parfum' but EAN 8054754405095 = Jomashop 'Men's K Parfum 3.4oz' + eBay + Notino UK K Parfum image path – listed as Parfum (the 2025 concentration); check the box. "
          "Notes = Sephora UK + Notino UK + Next + Sephora US agreed (licorice / fig (caramelised) / sandalwood); Harrods base 'leather' = outlier, left out. "
          "Woody spicy = Sephora UK + Next + Notino. 2025 = Glass Magazine + Scentadvice + D&G World; Daphné Bugey = Sephora UK + D&G World + Glass Mag. Bottle = Sephora UK + Next; 'pure perfume' = Harrods. Parfumo page corrupt – not used. Men = supplier + sources.",
     seo_t="Dolce & Gabbana K Parfum 100ml – Men's Woody Spicy Fragrance",
     seo_d="Shop Dolce & Gabbana K Parfum 100ml for men. A rich woody spicy fragrance with licorice, caramelised fig and creamy sandalwood. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy", "Sandalwood"], pname="K by Dolce&Gabbana Parfum",
     conc="Parfum", concl="Parfum", abbr="Pure Perfume")

# ---------------------------------------------------------------- 5 Light Blue Eau Intense Pour Homme 200ml
frag(bc="8057971181407", vendor=DG, title="Dolce & Gabbana Light Blue Eau Intense Pour Homme Eau de Parfum 200ml", gender="Men", size="200", price="85.49", qty=5,
     pyr=[("Top", "Mandarin, Grapefruit"), ("Heart", "Salty Aquatic Accord, Juniper"), ("Base", "Amber Wood, Musk")],
     family="Woody · Aquatic", best_for="Daytime, holidays and warm evenings – spring and summer especially",
     hook="A fresh, salty Mediterranean scent – icy grapefruit and mandarin, a sea-salt accord and warm amber woods.",
     opening="Dolce & Gabbana Light Blue Eau Intense Pour Homme Eau de Parfum 200ml is a deeper, longer-lasting version of Light Blue Pour Homme for men, launched in 2017 and created by Alberto Morillas. "
             "It opens with a cool, zesty rush of mandarin and grapefruit. "
             "A salty aquatic accord and juniper form the heart, evoking sea air on sun-warmed skin. "
             "It dries down on amber wood and musk, which give it more warmth and staying power than the original – that is the 'Eau Intense'. "
             "The large 200ml bottle makes it a generous everyday choice.",
     love=[("Summer in a bottle", "salty, citrusy freshness that recalls the Mediterranean coast."),
           ("More depth than the original", "amber woods and musk make it richer and longer-lasting."),
           ("Big 200ml size", "the largest bottle – great value for a daily signature scent."),
           ("Easy to wear", "fresh and clean for work, holidays and warm evenings.")],
     faqs=[("What does Light Blue Eau Intense Pour Homme smell like?", "Like a sea breeze on a hot day: chilled citrus, then a salty, aquatic freshness with juniper, finishing warm and woody with soft musk."),
           ("How is it different from Light Blue Pour Homme?", "Eau Intense is an eau de parfum, so it is warmer and longer-lasting than the original eau de toilette, with a saltier, woodier character."),
           ("Is it only for summer?", "It shines in warm weather, but its amber-wood base gives it enough depth to wear all year round.")],
     note="EAN 8057971181407 = Jomashop (Men's LB Eau Intense EDP 6.7oz/200ml) + eBay/US retailers; 200ml = Harrods + Lookfantastic + Fragrance Direct. "
          "Notes = Harrods + John Lewis + ScentAdvice + NST + Fragrance Direct, agreed only (mandarin, grapefruit / salty aquatic, juniper / amber wood, musk); pink pepper, rosemary, guaiac (Harrods + JL only, likely shared copy) left out; "
          "D&G site lists lemon/aquatic/clary sage – differs; one LF listing shows women's notes – ignored. Woody aquatic = John Lewis + D&G. 2017 + Alberto Morillas = NST + ScentAdvice. Men = supplier + sources.",
     seo_t="Dolce & Gabbana Light Blue Eau Intense Pour Homme EDP 200ml – Men's",
     seo_d="Shop Dolce & Gabbana Light Blue Eau Intense Pour Homme 200ml EDP for men. A fresh woody aquatic with grapefruit, salty sea notes, juniper and amber wood.",
     of=["Woody", "Aquatic", "Fresh"], fr=["Aquatic", "Citrus", "Fresh"], pname="Light Blue Eau Intense Pour Homme")

# ---------------------------------------------------------------- 6 Light Blue Pour Homme Summer Vibes 125ml
frag(bc="8057971183579", vendor=DG, title="Dolce & Gabbana Light Blue Pour Homme Summer Vibes Eau de Toilette 125ml", gender="Men", size="125", price="51.49", qty=1,
     pyr=[("Top", "Sicilian Lemon"), ("Heart", "Cypress"), ("Base", "Amber Wood")],
     family="Aromatic · Woody · Citrus", best_for="Sunny days, holidays and casual summer wear",
     hook="A sunny, carefree aromatic woody scent – sparkling Sicilian lemon, green cypress and warm amber wood.",
     opening="Dolce & Gabbana Light Blue Pour Homme Summer Vibes Eau de Toilette 125ml is a limited-edition summer take on Light Blue Pour Homme for men, created by Alberto Morillas and released in 2023. "
             "It opens with bright, juicy Sicilian lemon that feels instantly sunny. "
             "Aromatic cypress follows at the heart, adding a fresh, green, slightly resinous lift. "
             "It settles on warm amber wood for a smooth, sun-kissed finish. "
             "Light and easy, it is made for relaxed summer days.",
     love=[("Holiday mood", "a light, lemony freshness that feels like a Mediterranean summer."),
           ("Majolica bottle", "a soft-edged bottle wrapped in D&G's blue-and-white majolica print with a white cap."),
           ("Limited edition", "a seasonal release that is no longer widely available."),
           ("Simple and clean", "three clear notes that are easy to wear every day.")],
     faqs=[("What does Light Blue Pour Homme Summer Vibes smell like?", "Like a sunny day by the sea: zesty lemon first, then green, aromatic cypress, drying down to a warm, smooth woodiness."),
           ("Is it the same as the women's Light Blue Summer Vibes?", "No. This is the men's Pour Homme version, with its own lemon, cypress and amber-wood composition."),
           ("Is it a limited edition?", "Yes. Summer Vibes Pour Homme was a 2023 limited edition, and stock is limited.")],
     note="EAN 8057971183579 = Jomashop + Walmart Business (LB Pour Homme Summer Vibes EDT 4.2oz/125ml, men's) + Tendance Parfums image; 125ml = Lookfantastic + Sephora UK + Escentual. "
          "Notes unanimous = Harrods + John Lewis + Escentual + Parfumo + Tendance + LF (Sicilian lemon / cypress / amber wood). Aromatic woody = John Lewis + Tendance + LF. "
          "2023 + Alberto Morillas = Parfumo + Escentual; limited edition = JL + Harrods + Escentual + Parfumo. Majolica bottle = JL + Sephora UK + Escentual. D&G brand page now redirects – not used. Not the women's Summer Vibes (already listed). Men = supplier + sources.",
     seo_t="Dolce & Gabbana Light Blue Pour Homme Summer Vibes EDT 125ml – Men's",
     seo_d="Shop Dolce & Gabbana Light Blue Pour Homme Summer Vibes 125ml EDT for men. A limited-edition aromatic woody with Sicilian lemon and cypress.",
     of=["Aromatic", "Woody", "Citrus"], fr=["Citrus", "Woody", "Fresh"], pname="Light Blue Pour Homme Summer Vibes", **EDT)

# ---------------------------------------------------------------- 7 Elemis Superfood Day Cream 50ml
item("Skincare", "0641628401734", "Elemis Superfood Day Cream 50ml", EL, "Women", "39.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [EL, "Women", "Skincare", "Face Cream", "Moisturiser", "Superfood", "Day Cream", "Vegan", "Hydrating"],
     ("Elemis Superfood Day Cream 50ml – Lightweight Daily Moisturiser",
      "Shop Elemis Superfood Day Cream 50ml, a lightweight vegan moisturiser with broccoli seed oil, goji, matcha and ginger for soft, hydrated, glowing skin."),
     "A lightweight, nutrient-rich daily moisturiser that leaves skin soft, hydrated and glowing.",
     "Elemis Superfood Day Cream 50ml is a light, whipped daily moisturiser for women, suitable for all skin types. "
     "It sinks in quickly and is made for mornings, helping dull or dehydrated skin feel smoother, softer and more hydrated. "
     "The formula is powered by a superfood blend of broccoli seed oil, goji berry, matcha tea and ginger, with cucumber and chia seed oils and daikon radish seed extract, plus a prebiotic to support the skin. "
     "It has a fresh, herbaceous-green scent.",
     [keys(("Broccoli seed oil", "a nourishing plant oil at the heart of the superfood blend."),
           ("Goji berry", "part of the antioxidant-rich superfood complex."),
           ("Matcha tea and ginger", "energising botanicals to help skin look fresh."),
           ("Cucumber and chia seed oils", "help soften and condition the skin."),
           ("Prebiotic (alpha-glucan oligosaccharide)", "helps support the skin's natural balance.")),
      how("Use every morning after cleansing, toning and any serum.",
          "Warm a pea-sized amount between your fingertips.",
          "Smooth over the face, neck and décolletage using upward strokes.")],
     [("Brand", EL), ("Product Name", "Superfood Day Cream"), ("Product Type", "Lightweight daily moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; ideal for dull or dehydrated skin"),
      ("Key Ingredients", "Broccoli seed oil, goji, matcha, ginger, prebiotic"), ("Best For", "Daily morning hydration")],
     [("Light but nourishing", "a whipped texture that absorbs quickly without feeling greasy."),
      ("Superfood-powered", "broccoli, goji, matcha and ginger in one daily cream."),
      ("A brighter-looking start", "helps dull, tired skin look fresh and hydrated."),
      ("Vegan and cruelty-free", "a vegan formula, made without parabens.")],
     [("Is it suitable for all skin types?", "Yes. It is designed for all skin types and is especially good for skin that looks dull or feels dehydrated. It contains fragrance, so patch test first if your skin is very sensitive."),
      ("Can I wear it under make-up?", "Yes. Its lightweight texture sinks in quickly, making it a good base before make-up."),
      ("Does it contain SPF?", "No. It is a daily moisturiser without SPF, so follow with a sunscreen during the day.")],
     "done",
     "EAN 0641628401734 not found exactly online (Space NK shows 6416284017346 – likely same code mis-formatted); please check the box. Name/50ml = Boots + Escentual + Space NK. "
     "Lightweight cream = Boots + Escentual. Broccoli seed oil + goji = Boots + Escentual + Space NK; matcha + ginger, cucumber, chia, daikon = Boots + Space NK; prebiotic = Escentual + Space NK INCI. "
     "All skin types = Boots + Space NK + Escentual; dull/dehydrated = Space NK + Escentual. How to use = Boots + Escentual. Vegan, cruelty-free, paraben-free = Escentual + Space NK. Contains parfum (INCI on 3 sites). "
     "No SPF stated anywhere (no SPF in name/INCI). Herbaceous-green scent = Escentual only. Supplier gender Women kept – sources give no gender (owner may prefer Unisex).")

# ---------------------------------------------------------------- 8 Elemis Superfood Glow Cleansing Butter 90ml
item("Skincare", "0641628601233", "Elemis Superfood Glow Cleansing Butter 90ml", EL, "Unisex", "35.49", 5,
     "Cleansing Balm", "90", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Cream"]},
     [EL, "Unisex", "Skincare", "Face Cleanser", "Cleansing Balm", "Superfood", "Make-up Remover", "AHA", "Fragrance Free"],
     ("Elemis Superfood Glow Cleansing Butter 90ml – Butter-to-Milk Cleanser",
      "Shop Elemis Superfood Glow Cleansing Butter 90ml, a fragrance-free butter-to-milk cleanser with pumpkin enzymes and acerola for clean, glowing skin."),
     "A melting butter-to-milk cleanser that lifts make-up and grime while leaving skin soft and glowing.",
     "Elemis Superfood Glow Cleansing Butter 90ml is a unisex facial cleanser that melts from a rich butter into a light milk as you massage it in. "
     "It dissolves make-up, pollutants and the day's grime without leaving skin feeling stripped. "
     "Fermented pumpkin enzymes and acerola cherry, naturally rich in AHAs, help brighten for a glowing look, while omega-rich mango seed butter and chia seed oil nourish and hydrate. "
     "It can be used as a daily cleanser, a make-up remover or a quick mask. Also sold as Superfood AHA Glow Cleansing Butter.",
     [keys(("Fermented pumpkin enzymes", "naturally rich in AHAs to help brighten dull-looking skin."),
           ("Acerola cherry", "a natural source of AHAs for a fresh glow."),
           ("Mango seed butter", "omega-rich butter that nourishes and softens."),
           ("Chia seed oil", "helps keep skin hydrated and comfortable.")),
      how("As a cleanser: massage a coin-sized amount into dry skin, then rinse with warm water.",
          "As a make-up remover: apply to a cotton pad and sweep gently over the face and eyes.",
          "As a mask: apply a thin layer, leave for 10 minutes, then rinse.",
          "Use morning and evening.")],
     [("Brand", EL), ("Product Name", "Superfood Glow Cleansing Butter"), ("Product Type", "Butter-to-milk facial cleanser"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Pumpkin enzymes, acerola cherry, mango seed butter, chia seed oil"), ("Best For", "Daily cleansing and make-up removal")],
     [("Melts like a balm, rinses like a milk", "a comforting texture that turns milky and rinses clean."),
      ("Three ways to use", "cleanser, make-up remover and 10-minute mask in one pot."),
      ("Glow-boosting AHAs", "pumpkin enzymes and acerola help skin look brighter."),
      ("No added fragrance", "a fragrance-free formula.")],
     [("Does it remove eye make-up?", "Yes. Apply it to a cotton pad and sweep gently over the face and eyes. If it gets into the eyes, rinse with water."),
      ("Is it suitable for sensitive skin?", "It is fragrance-free, but it contains AHA-rich fruit ferments, so patch test first if your skin is sensitive."),
      ("Is it the same as Superfood AHA Glow Cleansing Butter?", "Yes, Elemis now sells this cleanser under the name Superfood AHA Glow Cleansing Butter, with the same key ingredients.")],
     "done",
     "EAN 0641628601233 = McGrocer (Superfood Glow Cleansing Butter 90ml). 'Glow' name 90ml = Superdrug + Escentual; current UK name 'Superfood AHA Glow Cleansing Butter' (Boots 90ml; Cult Beauty + LF say 90g) – same INCI (Cult Beauty vs Superdrug/Escentual) – check pack for ml vs g. "
     "Butter-to-milk = Superdrug + Escentual. Pumpkin enzymes, acerola (AHA), mango seed butter, chia seed oil = Boots + Cult Beauty + Superdrug + McGrocer. How to use (cleanser/remover/10-min mask) = Boots + Cult Beauty. "
     "Fragrance-free = Escentual + no parfum in INCI (Superdrug, Escentual, Cult Beauty, Boots). All skin types = Escentual only. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 / 10 Aveda Phomollient
PH_KEYS = keys(("Air-infused technology", "turns the liquid into a foam without aerosol or hydrocarbon propellants."),
               ("Glycerin", "helps keep hair feeling soft."),
               ("Styling polymers", "give a light-to-medium, flexible hold with shine and no build-up."))
PH_HOW = how("Do not shake.", "Pump 1–2 pumps into your hands (a little more for longer or thicker hair) and rub together.",
             "Work through damp hair, concentrating at the roots for lift.",
             "Blow-dry with a round brush for volume, or a paddle brush for a smoother finish. Do not rinse.")
PH_NOTE = ("Air-infused, propellant-free foam = aveda.co.uk + aveda.com; weightless volume, light-medium hold, shine without build-up = aveda.co.uk + aveda.com; fine to medium hair = aveda.co.uk + aveda.com + MECCA. "
           "How to use: don't shake (aveda.co.uk + aveda.com + MECCA), 1–2 pumps (aveda.co.uk; aveda.com 3–5). Vegan = aveda.co.uk + aveda.com/MECCA; cruelty-free = aveda.co.uk + aveda.com. Contains parfum (aveda.com INCI + aveda.co.uk + MECCA). "
           "Retailer claim 'organic honey, burdock, marshmallow root' NOT in current Aveda INCI – left out. Supplier gender Unisex kept.")

item("Haircare", "0018084807606", "Aveda Phomollient Styling Foam 200ml Refill", AV, "Unisex", "24.49", 5,
     "Hair Mousse", "200", "ml", "hair-mousse", GPC["hair-care"], {"suitable-for-hair-type": ["Fine"]},
     [AV, "Unisex", "Haircare", "Hair Mousse", "Styling Foam", "Phomollient", "Volume", "Fine Hair", "Refill", "Vegan"],
     ("Aveda Phomollient Styling Foam 200ml Refill – Volumising Foam",
      "Shop the Aveda Phomollient Styling Foam 200ml Refill, a vegan weightless volumising foam for fine to medium hair with a flexible, shine-enhancing hold."),
     "A weightless volumising foam refill that gives fine hair body, lift and shine without stiffness.",
     "Aveda Phomollient Styling Foam 200ml Refill is a unisex volumising styling foam for fine to medium hair. "
     "It adds weightless body and fullness with a light-to-medium hold, plus shine without build-up, so hair moves naturally rather than feeling stiff or sticky. "
     "Aveda's air-infused technology turns the liquid into a foam without aerosol or hydrocarbon propellants. "
     "This refill comes without a pump: simply transfer your existing Phomollient pump to keep styling.",
     [PH_KEYS, PH_HOW],
     [("Brand", AV), ("Product Name", "Phomollient Styling Foam Refill"), ("Product Type", "Volumising styling foam (mousse)"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine to medium hair"), ("Hold", "Light to medium"),
      ("Pump", "Not included – reuse the pump from your Phomollient bottle"), ("Best For", "Root lift and everyday volume")],
     [("Weightless volume", "body and fullness without a heavy, crunchy feel."),
      ("Shine without build-up", "a flexible finish that keeps hair soft and touchable."),
      ("Propellant-free foam", "air-infused technology instead of aerosol propellants."),
      ("Refill and reuse", "keep your pump and top up with the 200ml refill.")],
     [("Does the refill come with a pump?", "No. The refill has no pump: transfer the pump from your existing Phomollient bottle."),
      ("Will it make fine hair stiff or crunchy?", "No. It gives a light-to-medium, flexible hold, so fine hair gets lift and body while staying soft and moving naturally."),
      ("Should I shake it before use?", "No. Aveda advises not to shake the bottle – just pump the foam into your hands and apply to damp hair.")],
     "done",
     "EAN 0018084807606 = Hair Gallery Store (Phomollient Styling Foam Refill 200ml). Refill 200ml = aveda.com + MECCA + Oz Hair & Beauty + Adore Beauty; no pump included = aveda.com + Oz Hair & Beauty. "
     "Refill not on aveda.co.uk (UK lists 50/200ml only); refill packaging (bottle vs pouch) not stated. " + PH_NOTE)

item("Haircare", "0018084945520", "Aveda Phomollient Styling Foam 50ml", AV, "Unisex", "21.99", 5,
     "Hair Mousse", "50", "ml", "hair-mousse", GPC["hair-care"], {"suitable-for-hair-type": ["Fine"]},
     [AV, "Unisex", "Haircare", "Hair Mousse", "Styling Foam", "Phomollient", "Volume", "Fine Hair", "Travel Size", "Vegan"],
     ("Aveda Phomollient Styling Foam 50ml – Travel-Size Volumising Foam",
      "Shop Aveda Phomollient Styling Foam 50ml, a travel-size vegan volumising foam that gives fine to medium hair weightless body, lift and shine."),
     "A travel-size, weightless styling foam that lifts fine hair at the roots and adds body and shine.",
     "Aveda Phomollient Styling Foam 50ml is a unisex volumising foam for fine to medium hair, in a handy travel size. "
     "A few pumps worked through damp hair give weightless body and lift with a light-to-medium hold, and shine without build-up. "
     "Aveda's air-infused technology creates the foam without aerosol or hydrocarbon propellants, so the bottle is easy to pack. "
     "It is a good way to try Phomollient, or to keep your volume routine going while you are away.",
     [PH_KEYS, PH_HOW],
     [("Brand", AV), ("Product Name", "Phomollient Styling Foam"), ("Product Type", "Volumising styling foam (mousse)"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine to medium hair"), ("Hold", "Light to medium"),
      ("Best For", "Travel, gym bags and trying Phomollient")],
     [("Travel-ready", "a compact 50ml pump bottle that fits easily in a wash bag."),
      ("Lift at the roots", "weightless body for fine and medium hair."),
      ("Soft, flexible hold", "light-to-medium hold with shine and no build-up."),
      ("Vegan formula", "a vegan styling foam from a cruelty-free brand.")],
     [("Is the 50ml a travel size?", "Yes. It is Aveda's travel size of Phomollient – the same formula as the 200ml bottle."),
      ("Which hair types is it best for?", "It is designed for fine to medium hair that needs more body and lift."),
      ("Can I use it on dry hair?", "It is designed for damp hair: apply before blow-drying, focusing on the roots, for the best volume.")],
     "done",
     "EAN 0018084945520 = Harvey Nichols (Phomollient Styling Foam 50ml). 50ml = aveda.co.uk + John Lewis + Next; travel size = aveda.com. " + PH_NOTE)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["title"])
write_outputs()
