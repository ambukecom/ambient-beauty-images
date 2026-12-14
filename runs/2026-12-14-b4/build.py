import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
BH, BOJ, AC, BB, BIO = "Beverly Hills Polo Club", "Beauty of Joseon", "American Crew", "Bobbi Brown", "Biotherm"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
SPORT1 = [("Top", "Rose de Mai, Rosemary, Pimento"), ("Heart", "Jasmine, Orris, Neroli"),
          ("Base", "Cedar, Sandalwood, Vetiver, Patchouli")]

# ---------------------------------------------------------------- 1 BHPC Sport 1 EDT 100ml (men)
FS("6291107168203", BH, "Beverly Hills Polo Club Sport 1 Eau de Toilette 100ml", "Men", "100", "23.49", 5,
   SPORT1, "Woody · Floral · Aromatic", "Daytime, work and weekends; spring and summer",
   "A brisk, herbal-woody scent for men – rosemary and pimento up front, with sandalwood and vetiver underneath.",
   "Beverly Hills Polo Club Sport 1 Eau de Toilette 100ml is a men's fragrance from the Sport line of the Beverly Hills Polo Club collection. "
   "True to the 'Sport' name, it opens with energy rather than sweetness: aromatic rosemary and a peppery flick of pimento give a clean, wide-awake start, softened by a touch of rose. "
   "The heart turns smoother and more polished, as jasmine, powdery orris and bright neroli add a refined floral layer. "
   "It dries down to a grounded base of cedar, creamy sandalwood, earthy vetiver and patchouli, leaving a relaxed woody trail.",
   [("Fresh, not flashy", "a herbal, woody scent that feels clean and capable rather than loud – easy to wear every day."),
    ("Day-to-evening polish", "the floral heart and sandalwood base give it enough depth to carry on after work."),
    ("Great value", "a full 100ml Eau de Toilette at a price that makes it an easy everyday bottle or gym-bag spare."),
    ("Simple gift", "a well-known name in a smart sporty bottle, ideal for birthdays, stocking fillers or a teenager's first fragrance.")],
   [("What does Beverly Hills Polo Club Sport 1 smell like?", "Clean and energising at first – rosemary and a peppery spice – then smoother and slightly floral, before settling into warm, earthy woods."),
    ("Is it a light or strong fragrance?", "It is an Eau de Toilette, so it is lighter than an Eau de Parfum: fresh enough for daytime and the office, with a moderate woody trail. Reapply later in the day if you want more."),
    ("Is it good for warm weather?", "Yes. The herbal, aromatic opening works well in spring and summer and after the gym, while the woody base keeps it wearable all year.")],
   "", "Beverly Hills Polo Club Sport 1 Eau de Toilette 100ml – Men's Woody",
   "Shop Beverly Hills Polo Club Sport 1 100ml Eau de Toilette for men. A fresh woody aromatic scent with rosemary, pimento, jasmine and sandalwood.",
   ["Woody", "Floral", "Aromatic"], ["Woody", "Floral", "Sandalwood"], "Sport 1", status="needs-review", **EDT)
P[-1]["note"] = ("Notes by tier: Nahdi (Sport 1 EDT for Men 100ml) + Desertcart LK (Sport No.1 EDT for Men 100ml) agree "
    "(top rose de mai, rosemary, pimento / heart jasmine, orris, neroli / base cedar, sandalwood, vetiver, patchouli). "
    "Family: Nahdi 'Woody Floral Musk', Desertcart 'herbal-floral-woody', Cosmetify 'floral, woody, fresh and spicy' → Woody · Floral · Aromatic. Men = supplier + all retailers. "
    "NEEDS REVIEW: EAN 6291107168203 appears on Dr Max RO in the image of a 3-piece 'Sport No.1' set (EDT 50ml + deo spray + roll-on) with different notes – please check the box/barcode is the 100ml EDT." + AW)

# ---------------------------------------------------------------- 2 BHPC Sport 1 gift set
FS("6291107166537", BH, "Beverly Hills Polo Club Sport 1 Eau de Toilette 100ml Gift Set with 175ml Deodorant", "Men", "100", "25.99", 5,
   SPORT1, "Woody · Floral · Aromatic", "Birthdays, Christmas and Father's Day gifting; everyday wear",
   "A ready-to-give men's set – the herbal-woody Sport 1 Eau de Toilette with a matching body spray deodorant.",
   "The Beverly Hills Polo Club Sport 1 Gift Set pairs a 100ml Eau de Toilette for men with a 175ml Sport 1 deodorant spray, presented in a gift box. "
   "The scent opens fresh and energetic, with aromatic rosemary and peppery pimento brightened by a touch of rose. "
   "Jasmine, powdery orris and neroli then bring a smoother, more polished heart. "
   "It settles into a warm, woody base of cedar, sandalwood, vetiver and patchouli, and using the deodorant alongside the fragrance keeps the same clean, sporty character going through the day.",
   [("Two-step routine", "spray the deodorant after the shower, then the Eau de Toilette – the same scent, layered for a fuller finish."),
    ("Gift-ready", "boxed and ready to wrap, so it is an easy present for a dad, partner, brother or teenager."),
    ("Fresh everyday scent", "herbal and woody rather than heavy, so it suits school, work, the gym and weekends."),
    ("Great value", "a full-size 100ml fragrance plus a large deodorant for less than many single bottles.")],
   [("What is in the Beverly Hills Polo Club Sport 1 Gift Set?", "A 100ml Sport 1 Eau de Toilette spray and a 175ml Sport 1 deodorant spray, in a gift box."),
    ("Who is this gift set good for?", "It suits men and older teens who like a clean, sporty everyday scent – a practical, good-value present for birthdays, Christmas or Father's Day."),
    ("What does Sport 1 smell like?", "Fresh and herbal to start, with rosemary and a peppery spice, then lightly floral, before drying down to warm, earthy woods.")],
   "", "Beverly Hills Polo Club Sport 1 EDT 100ml Gift Set – Men's Gift",
   "Shop the Beverly Hills Polo Club Sport 1 Gift Set for men: 100ml Eau de Toilette plus 175ml deodorant spray. Fresh, woody and ready to gift.",
   ["Woody", "Floral", "Aromatic"], ["Woody", "Floral", "Sandalwood"], "Sport 1 Gift Set", **EDT,
   volume="100ml EDT + 175ml deodorant spray",
   extra_blocks=[("What's Inside", ul(["Beverly Hills Polo Club Sport 1 Eau de Toilette 100ml", "Beverly Hills Polo Club Sport 1 Deodorant Spray 175ml"]))])
P[-1]["form"] = "Eau de Toilette Gift Set"
P[-1]["note"] = ("Contents 100ml EDT + 175ml deodorant spray, gift box: Cosmetify ('Sport 1 Gift Set 100ml EDT + 175ml Deodorant Spray') + supplier name; Tira 'No.1 Sport EDT & Deodorant Gift Set (2Pcs)' confirms 2 pieces. "
    "Notes = Sport 1 EDT (Nahdi + Desertcart agree). Men = supplier + Cosmetify ('fresh masculine scent'). Set EAN 6291107166537 not found online. "
    "Dr Max RO sells a different 3-piece Sport No.1 set (EDT 50ml) – not this one." + AW)

# ---------------------------------------------------------------- 3 BHPC Sport 1 Pour Femme EDP 100ml
FS("6291107162713", BH, "Beverly Hills Polo Club Sport 1 Pour Femme Eau de Parfum 100ml", "Women", "100", "23.49", 5,
   [("Top", "Orange, Lime, Bergamot, Petitgrain"), ("Heart", "Tuberose, Gardenia, Violet"), ("Base", "Patchouli, Honey, Vanilla")],
   "Floral · Fruity · Gourmand", "Everyday wear and casual evenings; all year round",
   "A bright, sweet floral for women – zesty orange and lime opening onto tuberose and gardenia, finished with honey and vanilla.",
   "Beverly Hills Polo Club Sport 1 Pour Femme Eau de Parfum 100ml is a women's fragrance from the Beverly Hills Polo Club Sport line. "
   "It opens with a sparkling citrus burst of orange, lime, bergamot and green petitgrain, fresh and uplifting like the 'Sport' name suggests. "
   "The heart blooms into creamy white flowers – rich tuberose and gardenia – with a soft, powdery touch of violet. "
   "As it dries down, patchouli adds depth while honey and vanilla give a warm, gently sweet finish that lingers close to the skin.",
   [("Fresh start, warm finish", "the zesty citrus opening keeps it lively, while honey and vanilla make the dry-down cosy and comforting."),
    ("Easy to wear", "a pretty floral that works for work, weekends and casual evenings without feeling heavy."),
    ("Eau de Parfum strength", "a richer concentration than an Eau de Toilette, so the floral heart stays noticeable for longer."),
    ("Affordable treat", "a generous 100ml bottle at a friendly price – a simple gift for a friend, sister or teenager.")],
   [("What does Sport 1 Pour Femme smell like?", "Juicy and citrusy at first, then creamy and floral with tuberose and gardenia, ending soft and sweet with honey and vanilla."),
    ("Is it too sweet?", "Not overly. The sweetness comes in the dry-down, balanced by the fresh citrus top and the earthy touch of patchouli, so it reads as a sweet floral rather than a dessert scent."),
    ("Is it a good gift?", "Yes. It is an easy, crowd-pleasing floral in a full-size 100ml bottle, which makes it a safe choice for birthdays and Christmas.")],
   "", "Beverly Hills Polo Club Sport 1 Pour Femme EDP 100ml – Women's Floral",
   "Shop Beverly Hills Polo Club Sport 1 Pour Femme 100ml Eau de Parfum for women. A floral gourmand with orange, tuberose, gardenia, honey and vanilla.",
   ["Floral", "Fruity", "Gourmand"], ["Floral", "Citrus", "Vanilla"], "Sport 1 Pour Femme")
P[-1]["note"] = ("Notes by tier: Supamart UK ('Sport EDP No. 1 For Women 100ML', EDP) + McCabe's Pharmacy (Sport 1 Pour Femme) agree "
    "(top orange, lime, bergamot, petitgrain / heart tuberose, gardenia, violet / base patchouli, honey, vanilla); family Floral · Fruity · Gourmand on both. "
    "McCabe's body text says EDT while its URL says EDP 100ml – supplier + Supamart + Tira 'Sports One EDP 100ml' say EDP. Women = supplier + all retailers. EAN 6291107162713 not found online. "
    "Launch year (2018, McCabe's only) not used." + AW)

# ---------------------------------------------------------------- 4 BoJ Radiance Cleansing Balm 100ml
item("Skincare", "8809606851663", "Beauty of Joseon Radiance Cleansing Balm 100ml", BOJ, "Unisex", "22.49", 2,
     "Cleansing Balm", "100", "ml", "face-cleanser", GPC["skin-care"], {"age-group": ["Adults"]},
     [BOJ, "Unisex", "Skincare", "Cleansing Balm", "Makeup Remover", "Rice", "Double Cleanse", "Korean Skincare"],
     ("Beauty of Joseon Radiance Cleansing Balm 100ml – Makeup Remover",
      "Shop Beauty of Joseon Radiance Cleansing Balm 100ml. A melting rice balm that lifts makeup and oil for soft, glowing skin. Free UK delivery over £40."),
     "A melting first-cleanse balm – rice and sea buckthorn oils dissolve makeup and leave skin soft and luminous.",
     "Beauty of Joseon Radiance Cleansing Balm 100ml is a Korean cleansing balm for everyone, made as the first step of a double cleanse. "
     "Its soft, sherbet-like texture melts on contact with the skin into a silky oil that lifts away makeup, sunscreen, excess oil and impurities. "
     "Rice is at the heart of the formula – rice bran oil, rice water and rice extract – alongside sea buckthorn oil and oat extract. "
     "It rinses off with lukewarm water, leaving skin feeling clean, soft and hydrated rather than tight, with a luminous-looking finish.",
     [keys(("Rice bran oil, rice water and rice extract", "help cleanse while keeping skin soft and moisturised."),
           ("Sea buckthorn oil", "a nourishing plant oil that helps dissolve makeup and sunscreen."),
           ("Oat extract", "a gentle, comforting ingredient for the skin.")),
      how("Scoop a small amount with the spatula provided onto dry fingertips.",
          "Massage gently over a dry face to melt away makeup and impurities.",
          "Rinse off with lukewarm water.",
          "Follow with a water-based foam or gel cleanser to complete your double cleanse.")],
     [("Brand", BOJ), ("Product Name", "Radiance Cleansing Balm"), ("Product Type", "Cleansing balm / makeup remover"),
      ("Volume", "100ml / 3.38 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; especially good for dry skin"),
      ("Best For", "Evening first cleanse, removing makeup and SPF")],
     [("Melts in seconds", "the sherbet-like balm turns to a silky oil as you massage, so makeup lifts without scrubbing."),
      ("Clean without tightness", "skin feels soft and comfortable after rinsing, not stripped."),
      ("Mess-free", "the included spatula keeps the jar clean and makes it easy to take just enough."),
      ("K-beauty favourite", "a cult Beauty of Joseon step built around rice, the brand's signature ingredient.")],
     [("Does it remove makeup and sunscreen?", "Yes – as an oil-based balm it is designed to dissolve makeup, sunscreen and excess oil. Massage a little longer over the eye area or heavier makeup, then rinse."),
      ("Do I need a second cleanser afterwards?", "Beauty of Joseon recommends following it with a water-based foam or gel cleanser, the classic Korean double cleanse, to remove any remaining residue."),
      ("Is it suitable for dry skin?", "Yes. It is listed as suitable for dry skin, and the rice and plant oils leave skin feeling soft and hydrated after cleansing.")],
     "done",
     "Lookfantastic + Sephora UK (100ml, sherbet-like texture that melts, removes makeup/excess oil/impurities, luminous-looking finish, hydration, spatula included). "
     "Ingredients from Sephora UK INCI (sea buckthorn oil, rice bran oil, rice seed water, rice extract, oat meal extract); LF names rice + ginseng – ginseng not in Sephora's partial INCI, not used. "
     "Dry skin: Lookfantastic. How to use: both (Sephora adds the water-based second cleanse). Unisex = supplier. EAN not shown online (Kroger URL 0880960685166 ≈ same digits).")

# ---------------------------------------------------------------- 5 BoJ Revive Eye Serum 30ml
item("Skincare", "8809738316146", "Beauty of Joseon Revive Eye Serum Ginseng + Retinal 30ml", BOJ, "Unisex", "21.99", 5,
     "Eye Serum", "30", "ml", "eye-cream", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BOJ, "Unisex", "Skincare", "Eye Serum", "Retinal", "Ginseng", "Anti-Ageing", "Korean Skincare"],
     ("Beauty of Joseon Revive Eye Serum Ginseng + Retinal 30ml – Eye Serum",
      "Shop Beauty of Joseon Revive Eye Serum 30ml with 2% retinal liposome and 10% ginseng. Smooths fine lines, brightens tired eyes. Free UK delivery over £40."),
     "A featherlight night-time eye serum – encapsulated retinal and ginseng to smooth, firm and brighten tired-looking eyes.",
     "Beauty of Joseon Revive Eye Serum Ginseng + Retinal 30ml is a Korean eye serum for everyone, made for evening use. "
     "It pairs 2% retinal liposome – a fast-acting form of vitamin A, encapsulated to make it gentler on the delicate eye area – with 10% ginseng root extract, the brand's signature revitalising ingredient. "
     "Niacinamide, adenosine, ceramide NP and hyaluronic acid (sodium hyaluronate) round out the formula to hydrate and support the skin. "
     "The light, quick-absorbing texture is designed to visibly smooth fine lines, firm and brighten the under-eye area and reduce the look of puffiness, and it suits retinal beginners.",
     [keys(("2% retinal liposome", "an encapsulated vitamin A derivative that helps smooth the look of fine lines and uneven texture."),
           ("10% ginseng root extract", "revitalises and helps tired-looking skin look brighter and firmer."),
           ("Niacinamide and adenosine", "support a brighter, smoother-looking eye area."),
           ("Ceramide NP and sodium hyaluronate", "help keep the delicate skin hydrated and comfortable.")),
      how("Use in the evening only, after cleansing (and toner, if you use one).",
          "Pump 1–2 times onto your ring finger.",
          "Gently pat around the eye area until absorbed.",
          "If you are new to retinal, start every other night and build up; wear sunscreen during the day.")],
     [("Brand", BOJ), ("Product Name", "Revive Eye Serum Ginseng + Retinal"), ("Product Type", "Eye serum"),
      ("Volume", "30ml / 1.01 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Key Actives", "2% retinal liposome, 10% ginseng root extract"), ("Best For", "Evening routine; fine lines, dark circles and puffiness")],
     [("Retinal, made gentle", "the encapsulated retinal is suited to the thin eye-area skin and to people new to vitamin A."),
      ("Featherlight feel", "absorbs quickly with no stickiness, so it sits comfortably under a night cream."),
      ("Brighter mornings", "made to smooth, firm and brighten the look of tired under-eyes over time."),
      ("Great value", "a generous 30ml pump bottle – far more than a typical eye cream.")],
     [("Can I use it in the morning?", "No – use it in the evening only. Retinal can make skin more sensitive to the sun, so apply it at night and wear sunscreen the next day."),
      ("Is it suitable for retinal beginners or sensitive skin?", "It is described as suitable for all skin types, including sensitive skin, and for retinal beginners. Start every other night and build up if your skin is new to vitamin A."),
      ("Will it help with dark circles and puffiness?", "It is designed to reduce the look of fine lines, dark circles and puffiness while hydrating and firming the under-eye area. Results build with regular use.")],
     "done",
     "Lookfantastic + Cult Beauty + Well.ca (30ml, retinal liposome + ginseng eye serum; 2% retinal + 10% ginseng on LF + Well.ca; INCI incl. niacinamide, adenosine, ceramide NP, sodium hyaluronate on Well.ca). "
     "Evening only + ring finger + 1–2 pumps: LF + Cult Beauty (Well.ca says '12 pumps' – listing error, ignored). All skin types incl. sensitive, retinal beginners: LF. "
     "Sunscreen / build-up advice added as standard retinoid care (Cult Beauty Q&A mentions avoiding sun). Unisex = supplier. EAN not shown online.")

# ---------------------------------------------------------------- 6 American Crew Fiber Cream 100ml
item("Haircare", "0669316408063", "American Crew Fiber Cream 100ml", AC, "Men", "21.49", 2,
     "Hair Styling Cream", "100", "ml", "hair-cream", GPC["hair-care"], {"product-form": ["Cream"]},
     [AC, "Men", "Haircare", "Hair Styling", "Styling Cream", "Medium Hold", "Natural Shine", "Fiber"],
     ("American Crew Fiber Cream 100ml – Medium Hold Natural Shine",
      "Shop American Crew Fiber Cream 100ml: a fibrous styling cream with medium hold and natural shine for flexible, textured styles. Free UK delivery over £40."),
     "A fibrous styling cream for men – flexible, medium hold with a natural shine for textured, touchable styles.",
     "American Crew Fiber Cream 100ml is a men's hair styling cream that combines flexibility with control. "
     "Visible fibres in the cream stretch as you work it through the hair, giving texture and definition while still letting you restyle with your fingers. "
     "It gives a medium hold with a natural shine – more polished than a matte paste, but never greasy or wet-looking. "
     "Use it on damp hair for a softer, air-dried style, or on dry hair for more defined, piecey texture.",
     [keys(("Polyethylene glycol polymers", "create the stretchy, visible fibres that give texture and hold."),
           ("PVP, VP/VA copolymer and polyquaternium-69", "styling polymers for long-lasting, flexible hold."),
           ("Methyl gluceth-20", "a gentle emollient that keeps the cream smooth and workable.")),
      how("For a softer finish, apply liberally to damp hair and let it air dry.",
          "For more definition, warm a small amount between your palms and work it lightly through dry hair.",
          "Style with your fingers or a comb as desired.")],
     [("Brand", AC), ("Product Name", "Fiber Cream"), ("Product Type", "Hair styling cream"),
      ("Volume", "100ml / 3.3 fl oz"), ("Gender", "Men"), ("Hold / Shine", "Medium hold, natural shine"),
      ("Hair Type", "Short to medium-length and longer styles"), ("Best For", "Textured, flexible everyday styles")],
     [("Flexible control", "holds the shape but stays pliable, so you can rework your style during the day."),
      ("Natural shine", "a healthy-looking finish – not matte, not greasy."),
      ("Damp or dry", "softer and more natural on damp hair, more texture and definition on dry hair."),
      ("Award-winning", "a Beauty Launchpad Readers' Choice Award winner from men's grooming specialist American Crew.")],
     [("How strong is the hold?", "Medium. Use a little for light control or build up a bit more for a firmer, more defined style."),
      ("Is it shiny or matte?", "It gives a natural shine – some sheen without looking wet or greasy. If you prefer a completely matte look, a clay or paste is a better choice."),
      ("Does it suit longer hair?", "Yes. It works on short styles and is also popular on medium to longer hair, where the fibres add texture and movement without weighing hair down.")],
     "done",
     "americancrew.com (FIBER CREAM: medium hold, natural shine, combines flexibility with control, fibrous cream; key ingredients PEG polymers, methyl gluceth-20, PVP/VP-VA/polyquaternium-69; damp/dry directions; barcode 669316408063 = supplier EAN) "
     "+ Adore Beauty AU (100ml, medium hold, natural shine, non-greasy, medium to long hair, same directions). US size listed as 3.3 oz. Men = supplier + brand. John Lewis page could not be read.")

# ---------------------------------------------------------------- 7 Bobbi Brown Creamy Concealer Kit - Ivory
item("Makeup", "0716170086521", "Bobbi Brown Creamy Concealer Kit 3.1g - Ivory", BB, "Unisex", "23.49", 2,
     "Concealer", "3.1", "g", "concealer", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Concealer", "Under-Eye", "Pressed Powder", "Creamy Concealer Kit", "Ivory"],
     ("Bobbi Brown Creamy Concealer Kit - Ivory – Under-Eye Concealer",
      "Shop the Bobbi Brown Creamy Concealer Kit in Ivory: yellow-based creamy concealer plus pressed powder to brighten under-eyes. Free UK delivery over £40."),
     "A best-selling two-in-one compact – yellow-based creamy concealer and a pressed powder to brighten dark circles and keep them covered.",
     "The Bobbi Brown Creamy Concealer Kit in Ivory is an under-eye concealer compact for everyone, pairing a yellow-based Creamy Concealer with a pressed powder to set it. "
     "The concealer is made to hide under-eye darkness, with skin-smoothing emollients for a creamy, easy-to-blend texture and silica for a soft-focus finish. "
     "Setting it with the powder keeps it in place and helps stop it settling into fine lines, so the area looks fresher and more rested all day. "
     "The kit is water-, sweat- and humidity-resistant.",
     [("What's Inside", ul(["Creamy Concealer (3.1g) – yellow-based to neutralise under-eye darkness",
                             "Pressed Powder – to set the concealer for crease-free wear"])),
      keys(("Skin-smoothing emollients", "give the concealer its creamy, blendable texture."),
           ("Silica", "creates a soft-focus effect.")),
      how("Using a concealer brush, apply Creamy Concealer as close to the lash line as possible and on the inner corner of the eye.",
          "Gently blend with your fingers.",
          "For crease-free, long-lasting wear, press the Pressed Powder over the concealer with an eye blender brush.")],
     [("Brand", BB), ("Product Name", "Creamy Concealer Kit"), ("Shade", "Ivory"), ("Product Type", "Concealer and setting powder compact"),
      ("Size", "Concealer 3.1g (plus pressed powder)"), ("Gender", "Unisex"), ("Coverage / Finish", "Full coverage, natural soft-focus finish"),
      ("Best For", "Dark circles and tired-looking under-eyes; everyday wear")],
     [("Two steps, one compact", "concealer and setting powder together, so touch-ups on the go are easy."),
      ("Yellow-based brightening", "the yellow undertone helps cancel blue and purple under-eye shadows."),
      ("Stays put", "water-, sweat- and humidity-resistant, and the powder helps stop creasing."),
      ("A Bobbi Brown icon", "one of the brand's best-selling products for a fresher, well-rested look.")],
     [("How do I choose my shade?", "Pick the concealer shade that matches or is slightly lighter than your skin tone under the eyes. Check the Ivory pan against your skin in daylight before use."),
      ("Do I need to use the powder?", "It is optional, but setting the concealer with the powder gives longer, crease-free wear, especially if your under-eyes tend to crease."),
      ("Is it waterproof?", "Yes. The kit is described as water-, sweat- and humidity-resistant, so it holds up well through long days.")],
     "needs-review",
     "Macy's + Selfridges + Lookfantastic (Creamy Concealer Kit: yellow-based creamy concealer + pressed powder; emollients + silica; waterproof, sweat- and humidity-resistant; same 3-step how-to). "
     "Full coverage / natural finish: Bluemercury + LF. NEEDS REVIEW: shade Ivory not shown on any page read (shade descriptions unavailable) – 'one of the lighter shades' is from the name only; "
     "3.1g from supplier (Selfridges gives 5.9g for the whole kit, so 3.1g is probably the concealer pan – shown that way); EAN not matched (Bluemercury UPC 716170107776 is another shade). Kit may be discontinued in some markets.")

# ---------------------------------------------------------------- 8 Bobbi Brown Crushed Lip Colour - Angel
item("Makeup", "0716170191072", "Bobbi Brown Crushed Lip Colour 3.4g - Angel", BB, "Unisex", "23.49", 2,
     "Lipstick", "3.4", "g", "lipstick", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lipstick", "Crushed Lip Color", "Satin Matte", "Buildable", "Angel"],
     ("Bobbi Brown Crushed Lip Colour 3.4g - Angel – Satin-Matte Lipstick",
      "Shop Bobbi Brown Crushed Lip Colour 3.4g in Angel: a buildable satin-matte lipstick with the comfort of a balm, enriched with vitamins C and E."),
     "A lipstick that feels like a balm – buildable, satin-matte colour you can wear as a soft stain or layer up for full payoff.",
     "Bobbi Brown Crushed Lip Colour 3.4g in Angel is a buildable lipstick for everyone that combines the colour of a satin-matte lipstick with the comfortable feel of a lip balm. "
     "One swipe gives a softly blotted, lived-in stain; two or three layers build to medium-to-full coverage. "
     "The hydrating formula is enriched with vitamin E, vitamin C (ascorbyl palmitate) and beeswax, and Bobbi Brown says it lasts and resists feathering for up to 8 hours.",
     [keys(("Vitamins E and C", "antioxidant vitamins that help condition the lips."),
           ("Beeswax and castor seed oil", "give the balm-like, comfortable glide.")),
      how("Swipe once onto bare lips for a sheer, blotted-down look.",
          "Layer two or three times for more intense colour.",
          "Tip: apply to the top lip first, press lips together, then touch up; finish with a gloss for shine if you like.")],
     [("Brand", BB), ("Product Name", "Crushed Lip Colour"), ("Shade", "Angel"), ("Product Type", "Lipstick"),
      ("Size", "3.4g / 0.11 oz"), ("Gender", "Unisex"), ("Finish / Coverage", "Satin-matte; sheer to medium-full, buildable"),
      ("Best For", "Everyday colour, from desk to dinner")],
     [("Balm comfort", "feels soft and moisturising on the lips, not dry like many matte lipsticks."),
      ("Your intensity", "dab for a just-bitten stain or layer for bolder colour – one bullet, several looks."),
      ("Lasts", "made to resist feathering and keep its colour for up to 8 hours."),
      ("Lovely to give", "a Bobbi Brown classic that makes an easy treat or stocking filler.")],
     [("What finish does Crushed Lip Colour have?", "A satin-matte finish – soft colour with a subtle sheen and a comfortable, balm-like feel rather than a flat, drying matte."),
      ("Is it moisturising?", "Yes. The hydrating formula contains vitamins E and C and beeswax, so it stays comfortable on the lips through the day."),
      ("How long does it last?", "Bobbi Brown says it lasts and resists feathering for up to 8 hours. Layering it and blotting between coats helps it wear longer.")],
     "needs-review",
     "Sephora US + Bobbi Brown UK (3.4g, satin-matte with feel of a lip balm, swipe once/layer, lasts and resists feathering 8h; INCI castor seed oil, beeswax, tocopherol, ascorbyl palmitate) + Lookfantastic ('Crushed Lip Color - Angel', £28). "
     "NEEDS REVIEW: Angel colour not described on any page read (Temptalia summary suggests 'medium pink-coral', unverified) – colour words left out; please add from the bullet. EAN not matched online.")

# ---------------------------------------------------------------- 9 Biotherm Biocorps Anti-Roughness Peeling Scrub 200ml
item("Bath & Body", "3614274156959", "Biotherm Biocorps Anti-Roughness Peeling Scrub 200ml", BIO, "Unisex", "31.49", 5,
     "Body Scrub", "200", "ml", "body-scrub", GPC["body-scrub"], {},
     [BIO, "Unisex", "Bath & Body", "Body Scrub", "Exfoliator", "Biocorps", "Salicylic Acid", "Rough Skin"],
     ("Biotherm Biocorps Anti-Roughness Peeling Scrub 200ml – Body Scrub",
      "Shop Biotherm Biocorps Anti-Roughness Peeling Scrub 200ml. Salicylic acid and apricot seed powder smooth rough, dull skin. Free UK delivery over £40."),
     "A renewing body scrub – salicylic acid and fine apricot seed powder in a silky gel to smooth away roughness and dullness.",
     "Biotherm Biocorps Anti-Roughness Peeling Scrub 200ml is a body scrub for everyone, made to peel away roughness and dullness for clearer, smoother-feeling skin. "
     "It combines two kinds of exfoliation: salicylic acid gently loosens dead skin cells, while apricot seed powder, sugar and perlite buff the surface. "
     "Sweet almond and jojoba oils keep skin comfortable, and the silky gel texture rinses away cleanly. "
     "In Biotherm's own test, 92% of women said their skin felt clean and clear and 89% said it felt gently exfoliated and smooth after four weeks.",
     [keys(("Salicylic acid", "a chemical exfoliant that helps clear away dead cells and refine rough patches."),
           ("Apricot seed powder, sucrose and perlite", "physical exfoliants that polish the skin's surface."),
           ("Sweet almond and jojoba oils", "help keep skin soft and comfortable after exfoliating.")),
      how("In the shower, after washing, take a small amount and warm it between your palms.",
          "Smooth over damp skin, working in circular motions from the feet upwards and from the fingertips up the arms.",
          "Focus on rough areas such as knees and elbows.",
          "Rinse off thoroughly. Use 2–3 times a week. Not for use on the face.")],
     [("Brand", BIO), ("Product Name", "Biocorps Anti-Roughness Peeling Scrub"), ("Product Type", "Body scrub"),
      ("Volume", "200ml / 6.76 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Best For", "Rough, dull or bumpy body skin; 2–3 times a week")],
     [("Double exfoliation", "acid and fine grains work together for smoother skin than a scrub alone."),
      ("Silky, not harsh", "a gel texture that glides over skin and rinses clean."),
      ("Visible difference", "made to refine rough patches such as knees and elbows for clearer-looking skin."),
      ("Fits any routine", "suitable for all skin types, so the whole household can use it.")],
     [("How often should I use it?", "Two to three times a week, in the shower after washing. Avoid using it on the same day as other strong exfoliants."),
      ("Can I use it on my face?", "No. It is made for the body only – Biotherm advises not to apply it to the face."),
      ("Is it suitable for sensitive skin?", "Biotherm says it suits every skin type, including sensitive skin. Avoid broken or irritated skin, and patch test first if you are unsure.")],
     "done",
     "Biotherm INT (renewing body scrub, peels away dullness and roughness; INCI salicylic acid, apricot seed powder, sucrose, perlite, sweet almond + jojoba oils; silky gel; all skin types incl. sensitive; not on face; how-to; 75-women self-assessment 92%/89% after 4 weeks; EAN 3614274156959 in packshot filename) "
     "+ Cosma (200ml, all skin types incl. sensitive, 2–3 times a week, EAN in image filename) + Lyko (200ml, same self-assessment figures). "
     "Frequency 2–3x/week from Biotherm FAQ + Cosma (Biotherm how-to also mentions daily with Anti-Bump serum – not used). Lyko's 'Life Plankton/peptides' not in INCI – not used. Unisex = supplier.")

# ---------------------------------------------------------------- 10 Biotherm Homme Day Control 72H Roll-On 75ml
item("Bath & Body", "3605540783023", "Biotherm Homme Day Control 72H Antiperspirant Roll-On 75ml", BIO, "Men", "27.99", 4,
     "Deodorant Roll On", "75", "ml", "antiperspirant", GPC["personal-care"], {},
     [BIO, "Men", "Bath & Body", "Antiperspirant", "Roll-On", "Day Control", "72H", "Biotherm Homme"],
     ("Biotherm Homme Day Control 72H Antiperspirant Roll-On 75ml – Men's",
      "Shop Biotherm Homme Day Control 72H Antiperspirant Roll-On 75ml for men. Up to 72 hours of dry, fresh protection with no sticky residue on skin or clothes."),
     "A long-lasting men's roll-on – up to 72 hours of dry, fresh protection with a light gel feel and no residue.",
     "Biotherm Homme Day Control 72H Antiperspirant Roll-On 75ml is a men's antiperspirant made for long, demanding days. "
     "Aluminium salts help reduce underarm moisture and odour-causing bacteria, while perlite acts as a moisture absorber and allantoin helps soothe and condition the skin. "
     "Biotherm's Protect-Technology is designed to give up to 72 hours of freshness from a single morning application. "
     "The light, gel-like liquid dries quickly to leave skin soft, with no stickiness or streaks on clothes, and a clean, fresh scent.",
     [keys(("Aluminium chlorohydrate", "the antiperspirant active that helps reduce sweat and underarm moisture."),
           ("Perlite", "a mineral moisture absorber that helps underarms feel dry."),
           ("Allantoin", "helps soothe and condition the skin.")),
      how("Use every morning on clean, dry underarms, for example after a shower.",
          "Roll on evenly and let it dry for a moment before dressing.",
          "Do not apply to broken or irritated skin; avoid contact with the eyes.")],
     [("Brand", BIO), ("Product Name", "Homme Day Control 72H Antiperspirant Roll-On"), ("Product Type", "Roll-on antiperspirant"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Protection", "Up to 72 hours"),
      ("Best For", "Long days, travel, sport and warm weather; all year")],
     [("Up to 72-hour protection", "the extra-long-lasting version of Day Control, for days that run on and on."),
      ("Dry, not sticky", "a light gel that dries fast and leaves no residue on skin or clothes."),
      ("Skin-friendly", "soothing allantoin makes it comfortable for daily use."),
      ("Clean, fresh scent", "smells fresh without clashing with your fragrance.")],
     [("What is the difference between Day Control 72H and the regular Day Control?", "The 72H roll-on is the extra-long-lasting version, designed to give up to 72 hours of freshness, compared with the standard 48-hour Day Control."),
      ("Is it an antiperspirant or a deodorant?", "It is an antiperspirant: aluminium salts help reduce underarm sweat as well as odour, and perlite absorbs moisture."),
      ("Does it mark clothes?", "No. The light gel formula is designed to dry quickly with no stickiness and no streaks on clothing.")],
     "done",
     "Lookfantastic (up to 72h freshness, dermatologically tested, every morning after shower, no stickiness/streaks; alcohol-free claim LF only – not used) + Medino (72h, aluminium salts reduce bacteria & moisture, perlite humidity absorber, allantoin, Protect-Technology, INCI) "
     "+ parfumdreams (72h freshness, light gel-like, no residue, fresh scent, all skin types, eye-contact warning). Men = supplier + all. EAN not shown online. "
     "Different from the store's ACTIVE 48H 'Biotherm Homme Day Control Deodorant Roll-On 75ml' (EAN 3367729021028).")

write_outputs()
