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
DG, EA, ET, EL, AV = "Dolce & Gabbana", "Elizabeth Arden", "Elizabeth Taylor", "Elemis", "Aveda"

# ---------------------------------------------------------------- 1 The One For Men EDP Intense 50ml
frag(bc="3423473051855", vendor=DG, title="Dolce & Gabbana The One For Men Eau de Parfum Intense 50ml", gender="Men", size="50", price="46.49", qty=5,
     pyr=[("Top", "Neroli, Cypress, Cardamom"), ("Heart", "Cashmeran, Clary Sage, Benzoin"), ("Base", "Leather, Patchouli, Labdanum")],
     family="Leather · Amber · Woody · Spicy", best_for="Evenings, dinners and special occasions – autumn and winter especially",
     hook="A smouldering, sophisticated leather scent – bright neroli and cardamom melting into soft cashmeran and black leather.",
     opening="Dolce & Gabbana The One For Men Eau de Parfum Intense 50ml is a deeper, more sensual take on the classic The One for men, launched in 2020 and created by perfumer Jean-Christophe Hérault. "
             "It opens with luminous neroli, crisp cypress and a warm spark of cardamom. "
             "The heart softens into cashmeran, aromatic clary sage and resinous benzoin, giving the scent a smooth, enveloping feel. "
             "It dries down on leather, patchouli and labdanum – and this is where the 'Intense' shows: the leather base gives it a darker, richer and more lingering trail than the original. "
             "As an eau de parfum intense, it is made for a confident, lasting presence.",
     love=[("The One, made darker", "the elegance of the original The One reworked with leather and resins for a more seductive character."),
           ("Warm and refined", "spice and soft woods keep it polished rather than heavy, ideal for evenings out."),
           ("Black-and-gold bottle", "the square, geometric The One flacon in gloss black with gold detailing."),
           ("A considered gift", "a 50ml size that is easy to give to someone who loves rich, grown-up fragrances.")],
     faqs=[("What does The One For Men Intense smell like?", "Warm, smooth and a little smoky: a fresh, spicy opening of neroli and cardamom that settles into a soft, resinous leather on the skin."),
           ("How is it different from The One For Men Eau de Parfum?", "The Intense is deeper and more sensual. The original is more of a warm spicy-tobacco classic, while the Intense centres on leather, patchouli and labdanum for a darker, evening-ready trail."),
           ("Is this the same as The One Gold Intense?", "No. This is the 2020 The One For Men Eau de Parfum Intense in the black bottle. The One Gold For Men Intense is a separate, later fragrance.")],
     note="EAN 3423473051855 = Jomashop (The One Intense EDP 1.7oz) + eBay UK title + Modesens; stockfile also lists 8057971181582 for this item. 50ml EDP Intense = Harrods + Jomashop. "
          "Notes = majority of Harrods, MightyApe, The Perfume Girl, ScentAdvice, Tendance-parfums (neroli, cypress, cardamom / cashmeran, clary sage, benzoin / leather, patchouli, labdanum); "
          "Escentual gives a different pyramid (lemon, bergamot, coriander top; oakwood base) – majority used. Leather family = Perfume Girl + Tendance; amber/spicy/woody = Escentual + Tendance. "
          "2020 = Perfume Girl + ScentAdvice; perfumer J-C Hérault = Escentual + Tendance + Perfume Girl + ScentAdvice. Black bottle with gold detailing = Perfume Girl + ScentAdvice + Escentual + Harrods. "
          "Not the newer The One Gold Intense. Harrods/Escentual show it out of stock (possibly being phased out). Men = supplier + sources.",
     seo_t="Dolce & Gabbana The One For Men Eau de Parfum Intense 50ml – Leather",
     seo_d="Shop Dolce & Gabbana The One For Men Eau de Parfum Intense 50ml. A rich leather fragrance with neroli, cardamom and patchouli. Free UK delivery over £40.",
     of=["Leather", "Woody", "Spicy"], fr=["Spicy", "Woody"], pname="The One For Men Eau de Parfum Intense",
     concl="Eau de Parfum Intense")

# ---------------------------------------------------------------- 2 Blue Grass EDP 100ml
frag(bc="0085805555313", vendor=EA, title="Elizabeth Arden Blue Grass Eau de Parfum 100ml", gender="Women", size="100", price="21.49", qty=5,
     pyr=[("Top", "Lavender, Bergamot, Orange"), ("Heart", "Rose, Jasmine, Geranium, Lily of the Valley, Hyacinth"), ("Base", "Sandalwood, Vetiver")],
     family="Floral · Fresh · Woody", best_for="Everyday wear, daytime and the office – spring and summer especially",
     hook="A timeless, fresh floral bouquet – airy lavender and bergamot over rose, jasmine and a soft sandalwood finish.",
     opening="Elizabeth Arden Blue Grass Eau de Parfum 100ml is one of the house's most enduring women's fragrances, a fresh, feminine floral with a gently spicy, woody undertone. "
             "It opens clean and bright with lavender, bergamot and orange, like a breath of fresh air. "
             "A green, floral heart follows, with rose, jasmine, geranium, lily of the valley and hyacinth lifted by herbaceous, slightly spicy nuances. "
             "It settles on a smooth base of sandalwood and vetiver that keeps the bouquet soft and polished. "
             "As an eau de parfum, it gives the classic a little more depth and staying power.",
     love=[("A true classic", "a much-loved Elizabeth Arden signature with a fresh, elegant character that never feels dated."),
           ("Easy to wear", "clean and floral enough for every day, from the office to weekend lunches."),
           ("Generous 100ml", "a large bottle for anyone who wears it as their everyday scent."),
           ("Gift with nostalgia", "a thoughtful choice for someone who has loved Blue Grass for years.")],
     faqs=[("What does Blue Grass smell like?", "Fresh and clean at first, with lavender and citrus, then softly floral and green, drying down to a gentle, woody warmth – classic and understated."),
           ("Is Blue Grass an old-fashioned fragrance?", "It is a heritage scent, but its fresh lavender-and-floral style feels clean and elegant rather than heavy, so it suits modern everyday wear."),
           ("When is it best to wear?", "It shines in the daytime and in warmer months, but its soft woody base also makes it a comfortable year-round signature.")],
     note="EAN 0085805555313 = The Perfume Shop (Blue Grass EDP Spray 100ml) + Superdrug (EDP 100ml) + eBay titles. EDP 100ml = TPS + Superdrug + elizabetharden.com. "
          "Notes = TPS + Superdrug (identical pyramid, probably shared supplier copy; trimmed); FragranceX lists differ but overlap on lavender, bergamot, rose, jasmine, geranium, sandalwood. "
          "Floral = TPS + Superdrug + EA site + FragranceX; 'fresh feminine floral with spicy woody undertones' = EA site. Launch year left out (1934 vs 1989 conflict). "
          "TPS and Superdrug show it unavailable online. Women = supplier + sources.",
     seo_t="Elizabeth Arden Blue Grass Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Elizabeth Arden Blue Grass 100ml Eau de Parfum for women. A fresh, timeless floral with lavender, rose and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Lavender", "Rose", "Sandalwood"], pname="Blue Grass Eau de Parfum")

# ---------------------------------------------------------------- 3 Fifth Avenue Gift Set
frag(bc="0085805255800", vendor=EA, title="Elizabeth Arden Fifth Avenue Eau de Parfum 125ml Gift Set with Body Lotion", gender="Women", size="125", price="35.99", qty=5,
     pyr=[("Top", "Magnolia, Lilac, Linden Blossom, Lily of the Valley, Mandarin, Bergamot"),
          ("Heart", "Violet, Rose, Ylang-Ylang, Jasmine, Tuberose, Peach, Clove, Nutmeg"),
          ("Base", "Amber, Musk, Sandalwood, Iris, Vanilla")],
     family="Floral · Fruity", best_for="Daytime, work and city outings all year round – and birthday or Christmas gifting",
     hook="A bright, sophisticated city floral – dewy magnolia and lilac, a heart of violet and rose, and a soft amber-vanilla finish – paired with matching body lotion.",
     opening="The Elizabeth Arden Fifth Avenue Gift Set for women pairs a 125ml Fifth Avenue Eau de Parfum spray with a 100ml moisturising body lotion in the same scent. "
             "The fragrance, launched in 1996, opens fresh and luminous with magnolia, lilac, linden blossom and lily of the valley, brightened by mandarin and bergamot. "
             "Its heart blooms with violet, rose, ylang-ylang, jasmine and tuberose, with a juicy touch of peach and a warm hint of clove and nutmeg. "
             "It dries down softly on amber, musk, sandalwood, iris and vanilla. "
             "Smoothing on the lotion first helps the fragrance feel seamless from skin to spray.",
     extra_blocks=[("What's Inside", ul(["Elizabeth Arden Fifth Avenue Eau de Parfum spray, 125ml",
                                         "Elizabeth Arden Fifth Avenue moisturising body lotion, 100ml"]))],
     love=[("Layer the scent", "the body lotion and eau de parfum share the same fragrance, so you can build a softer, longer-lasting veil."),
           ("Large 125ml bottle", "a full-size eau de parfum, not a travel spray."),
           ("Polished and modern", "a fresh, elegant floral that feels just as right at the office as on a day out in town."),
           ("Ready to give", "a two-piece set that makes an easy, generous present.")],
     faqs=[("What is in the Fifth Avenue Gift Set?", "A 125ml Fifth Avenue Eau de Parfum spray and a 100ml Fifth Avenue moisturising body lotion."),
           ("What does Fifth Avenue smell like?", "Fresh and graceful: springlike white and lilac flowers up top, a rounded floral heart with a hint of peach and spice, and a soft, warm amber-musk finish."),
           ("Who is this set a good gift for?", "Anyone who loves a classic, sophisticated floral – it is especially nice for someone who likes to layer a lotion and perfume in the same scent.")],
     note="EAN 0085805255800 = Galaxus CH (5th Avenue EDP 125ml 2-piece set) + Shangrila Perfumes (Art 85805255800, 4.2oz EDP + 3.3oz body lotion) + Health1st IE title + eBay US titles; stockfile also lists 0085805580902. "
          "Contents (125ml EDP + 100ml body lotion, 2 pieces) = Lookfantastic x2 + Shangrila + Health1st + EA UK site. Not the 3-piece sets (other barcodes). "
          "Notes = EA UK site + Lookfantastic 14237611 + Shangrila (identical; origin words 'Bulgarian/Indian/Tibetan' left out); Cartlow puts clove in base. "
          "Floral = LF + Cartlow + EA ('modern floral'); fruity floral = LF 13664968. 1996 = Cartlow + FragranceNet. Women = supplier + sources.",
     seo_t="Elizabeth Arden Fifth Avenue Eau de Parfum 125ml Gift Set – Women's",
     seo_d="Shop the Elizabeth Arden Fifth Avenue gift set for women: 125ml Eau de Parfum and 100ml body lotion. A fresh, elegant floral. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Rose", "Jasmine", "Vanilla"], pname="Fifth Avenue Eau de Parfum Gift Set",
     volume="125ml / 4.2 fl oz Eau de Parfum + 100ml Body Lotion")

# ---------------------------------------------------------------- 4 Green Tea Lavender EDT 100ml
frag(bc="0085805100865", vendor=EA, title="Elizabeth Arden Green Tea Lavender Eau de Toilette 100ml", gender="Women", size="100", price="20.49", qty=5,
     pyr=[("Top", "Amalfi Lemon, Mandarin, Chamomile, Mint"), ("Heart", "Lavender, Green Tea, Oolong Tea, Magnolia"), ("Base", "Musk, Birch, Ambrette")],
     family="Aromatic · Citrus", best_for="Relaxed daytime wear, weekends and unwinding in the evening – spring and summer especially",
     hook="A calming, aromatic twist on Green Tea – zesty lemon and mint, soothing lavender and tea, and a soft musky finish.",
     opening="Elizabeth Arden Green Tea Lavender Eau de Toilette 100ml is a relaxing women's fragrance from the Green Tea collection, launched in 2010. "
             "It opens with a sparkling burst of Amalfi lemon and mandarin, cooled by mint and softened by chamomile. "
             "At the heart, lavender meets green tea and oolong tea, with a touch of magnolia – this is where the name comes through, the herbal calm of lavender woven into the clean freshness of tea. "
             "It settles on a light base of musk, birch and ambrette for a soft, skin-like finish. "
             "As an eau de toilette, it is light and easy to reapply through the day.",
     love=[("Calm in a bottle", "lavender and chamomile give the fresh Green Tea signature a soothing, unwinding mood."),
           ("Light and refreshing", "a breezy eau de toilette that never feels heavy, even on warm days."),
           ("Spritz freely", "the generous 100ml bottle is made for everyday, any-time wear."),
           ("An easy gift", "a gentle, crowd-pleasing scent for anyone who loves clean, herbal fragrances.")],
     faqs=[("What does Green Tea Lavender smell like?", "Clean, herbal and soothing: a zesty, minty lift first, then a soft blend of lavender and tea, finishing with a light, musky warmth."),
           ("How is it different from the original Green Tea?", "It keeps the fresh, citrus-and-tea character of Green Tea but adds lavender, chamomile and mint for a calmer, more aromatic feel."),
           ("Can men wear it too?", "It is made for women, but its aromatic lavender-and-tea character is gentle and fresh, so many people find it easy to share.")],
     note="EAN 0085805100865 = Argos (Green Tea Lavender EDT 100ml); Carrefour UAE + vperfumes use 85805100865 as product ID for the same EDT 100ml. "
          "Notes = Fragrantica + Argos + Carrefour + Osmoz + vperfumes (lemon, mandarin, chamomile, mint / lavender, green tea, magnolia / musk, birch, ambrette); oolong = Osmoz + vperfumes + NST; Argos omits birch. "
          "Amalfi lemon as named by sources. Aromatic = Fragrantica + Argos; citrus aromatic = Osmoz. 2010 = Fragrantica + Osmoz + Parfumo + NST. Perfumer not confirmed. "
          "Women = supplier + sources (reviewers often call it unisex).",
     seo_t="Elizabeth Arden Green Tea Lavender Eau de Toilette 100ml – Women's",
     seo_d="Shop Elizabeth Arden Green Tea Lavender 100ml Eau de Toilette for women. A calming aromatic with lemon, lavender and green tea. Free UK delivery over £40.",
     of=["Aromatic", "Citrus"], fr=["Lavender", "Citrus", "Fresh"], pname="Green Tea Lavender Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 True Love EDT 100ml
frag(bc="0719346373906", vendor=EA, title="Elizabeth Arden True Love Eau de Toilette 100ml", gender="Women", size="100", price="21.49", qty=5,
     pyr=[("Top", "Apricot, Peach, Freesia, Green Notes"), ("Heart", "Iris, Jasmine, Heliotrope, Lily of the Valley, Rose"), ("Base", "Sandalwood, Cedar, Amber, Vanilla")],
     family="Floral · Oriental", best_for="Daytime, dates and romantic occasions – all year round",
     hook="A soft, romantic floral – juicy apricot and peach, powdery iris and heliotrope, and a warm sandalwood-vanilla glow.",
     opening="Elizabeth Arden True Love Eau de Toilette 100ml is a tender, romantic floral fragrance for women, first launched in 1994. "
             "It opens with ripe apricot and peach, freshened by freesia and green notes. "
             "The heart is a soft bouquet of iris, jasmine, heliotrope, lily of the valley and rose, giving the scent a gentle, slightly powdery warmth. "
             "It dries down to sandalwood, cedar, amber and vanilla, wrapping the flowers in a creamy, comforting finish – the kind of soft, close scent that lives up to its name. "
             "As an eau de toilette, it is light enough for everyday wear.",
     love=[("Softly romantic", "a gentle, feminine floral made for close, comforting moments."),
           ("Fruit meets flowers", "juicy apricot and peach give the classic floral heart a fresh, modern lift."),
           ("Warm, cosy finish", "sandalwood, amber and vanilla leave a soft trail that feels like a hug."),
           ("A meaningful gift", "a lovely choice for anniversaries, Valentine's Day or simply to say 'I love you'.")],
     faqs=[("What does True Love smell like?", "Soft and sweetly floral: fresh peachy fruit at first, then a powdery bouquet of iris and white flowers, settling into a warm, creamy vanilla-wood finish."),
           ("Is True Love a heavy fragrance?", "No. It is an eau de toilette with a soft, gentle character, so it suits daytime as well as evenings."),
           ("Is it a good gift for a partner?", "Yes. Its romantic, approachable style and its name make it a natural choice for anniversaries and Valentine's Day.")],
     note="EAN 0719346373906 = Galaxus CH (True Love EDT 100ml); also seen in search results for Kaufland.de, eBay AU, Proshop, Tesco (not opened). EDT 100ml = Galaxus + Escentual. "
          "Notes = Fragrantica + Escentual + Galaxus + Osmoz (current/reformulated pyramid; Osmoz omits rose and orris; orris folded into iris). Floral oriental = Fragrantica + ardenperfumes blog; Osmoz 'floral aldehyde', Escentual 'floral'. "
          "1994 = Fragrantica + Osmoz + Escentual + blog. Perfumer left out (Grojsman vs Astori conflict). Bottle not described. Women = supplier + sources.",
     seo_t="Elizabeth Arden True Love Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Elizabeth Arden True Love 100ml Eau de Toilette for women. A soft, romantic floral with apricot, iris, jasmine and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Fruity", "Vanilla", "Sandalwood"], pname="True Love Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Diamonds & Rubies EDT 100ml
frag(bc="0719346450607", vendor=ET, title="Elizabeth Taylor Diamonds & Rubies Eau de Toilette 100ml", gender="Women", size="100", price="22.99", qty=3,
     pyr=[("Top", "Red Rose, Peach, Almond Wood, Lilac, Lily"), ("Heart", "Rose, Spices, Heliotrope, Ylang-Ylang, Orchid, Jasmine, Lily of the Valley"),
          ("Base", "Vanilla, Sandalwood, Amber, Benzoin, Musk, Cedar")],
     family="Floral · Oriental · Spicy", best_for="Evenings, celebrations and dressing up – autumn and winter especially",
     hook="A rich, glamorous rose fragrance – red rose and peach, a spiced floral heart and a warm vanilla-amber base.",
     opening="Elizabeth Taylor Diamonds & Rubies Eau de Toilette 100ml is a warm, opulent floral for women, launched in 1993 and inspired by Elizabeth Taylor's famous rubies. "
             "It opens with red rose and juicy peach, given a soft, nutty edge by almond wood alongside lilac and lily. "
             "The heart deepens with more rose, warm spices, heliotrope, ylang-ylang, orchid and jasmine – the spice is what gives the scent its ruby-red glow. "
             "It dries down to a sensual base of vanilla, sandalwood, amber, benzoin, musk and cedar. "
             "Despite its depth, the eau de toilette strength keeps it wearable.",
     love=[("Old-Hollywood glamour", "a fragrance from Elizabeth Taylor's jewel-inspired collection, made to feel special."),
           ("Rose with warmth", "spice and amber turn a classic rose into something richer and more seductive."),
           ("Made for occasions", "a natural choice for evenings, parties and the festive season."),
           ("Great value gift", "a generous 100ml bottle of a much-loved classic.")],
     faqs=[("What does Diamonds & Rubies smell like?", "Lush and warm: a fruity red rose at first, then a spiced, creamy floral heart, finishing with a soft glow of vanilla, amber and woods."),
           ("When is the best time to wear it?", "Its warm, spicy character is perfect for evenings and cooler months, especially around celebrations and the festive season."),
           ("How is it different from White Diamonds?", "White Diamonds is a bright, powdery white floral, while Diamonds & Rubies is a warmer, spicier rose-led scent with a richer vanilla-amber base.")],
     note="EAN 0719346450607 = eBay.com item (UPC 719346450607, D&R EDT 3.3/3.4oz) + eBay UK titles + Honeypot Cosmetics UK ((CH)450607, 100ml EDT). No major UK retailer page shows the EAN. "
          "EDT 100ml = Fragrance Direct + Notino UK + Justmylook. Notes = Perfumania + Justmylook (identical) + Mighty Ape, with Chemist Warehouse NZ + Fragrance Direct agreeing; cyclamen/bitter almond (Mighty Ape only) left out. "
          "Floral oriental = Mighty Ape + Justmylook + Perfumania ('warm & spicy oriental'); CW NZ says woody amber. 1993 = FragranceNet + Mighty Ape + elizabethtaylor.com; rubies inspiration = brand site. "
          "Perfumer/bottle not confirmed. White Diamonds comparison is general (brand family). Women = supplier + sources.",
     seo_t="Elizabeth Taylor Diamonds & Rubies Eau de Toilette 100ml – Women's",
     seo_d="Shop Elizabeth Taylor Diamonds & Rubies 100ml Eau de Toilette for women. A warm floral oriental with rose, peach and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Spicy"], fr=["Rose", "Floral", "Spicy", "Vanilla"], pname="Diamonds & Rubies Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Elemis Superfood Glow Priming Moisturiser 60ml
item("Skincare", "0641628511242", "Elemis Superfood Glow Priming Moisturiser 60ml", EL, "Unisex", "40.99", 5,
     "Face Cream", "60", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [EL, "Unisex", "Skincare", "Moisturiser", "Primer", "Superfood", "Glow", "Vegan", "Silicone-Free"],
     ("Elemis Superfood Glow Priming Moisturiser 60ml – Moisturiser & Primer",
      "Shop Elemis Superfood Glow Priming Moisturiser 60ml, a vegan 3-in-1 moisturiser, primer and highlighter with kombucha and green tea for a dewy glow."),
     "A three-in-one moisturiser, primer and highlighter that hydrates dull skin and leaves a fresh, dewy glow.",
     "Elemis Superfood Glow Priming Moisturiser 60ml is a unisex daily moisturiser that also works as a hydrating make-up primer and a subtle highlighter, suitable for all skin types. "
     "It is designed for dull, dehydrated skin, helping it look brighter, softer and more balanced. "
     "Fermented superfoods – kombucha, ginger root and green tea seed oil – are paired with a prebiotic, while illuminating microminerals give a soft, lit-from-within radiance. "
     "The formula is silicone-free and vegan.",
     [keys(("Kombucha ferment and fermented ginger root", "help energise dull, tired-looking skin."),
           ("Fermented green tea seed oil", "a nourishing oil rich in antioxidants."),
           ("Prebiotic (alpha-glucan oligosaccharide)", "helps support the skin's natural balance."),
           ("Illuminating microminerals", "reflect light for a subtle, dewy glow.")),
      how("Use every morning after cleansing.",
          "Smooth a pea-sized amount over the face and neck using upward strokes.",
          "To highlight, dab a rice-grain amount onto the cheekbones, the bridge of the nose and the cupid's bow.",
          "Apply make-up on top as usual.")],
     [("Brand", EL), ("Product Name", "Superfood Glow Priming Moisturiser"), ("Product Type", "Moisturiser, primer and highlighter (3-in-1)"),
      ("Volume", "60ml / 2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull or dehydrated skin"),
      ("Key Ingredients", "Kombucha, fermented ginger, green tea seed oil, prebiotic, microminerals"), ("Best For", "Daily morning hydration and a make-up-ready glow")],
     [("Three steps in one", "moisturise, prime and highlight with a single product – ideal for quick mornings."),
      ("A natural-looking glow", "light-reflecting microminerals add radiance without glitter."),
      ("Make-up ready", "creates a smooth, hydrated base for foundation."),
      ("Vegan and silicone-free", "a vegan, cruelty-free formula made without silicones.")],
     [("Can I use it instead of a primer?", "Yes. It is designed to moisturise and prime in one step, so you can apply make-up straight on top."),
      ("Will it make my skin look shiny?", "It gives a soft, dewy radiance rather than shine. For a stronger highlight, tap a little extra onto the high points of the face."),
      ("Does it contain SPF?", "No. It has no SPF, so use a sunscreen during the day.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 0641628511242 not found on any retailer page (Galaxus CH/Space NK use 641628501243, Galaxus DE 641628601240; meros.io shows 641628511242 is an Elemis code, product not named – possibly salon/regional version). Please check the barcode and size on the pack. "
     "60ml = Boots + Lookfantastic + Harrods + Space NK + Escentual. 3-in-1 moisturiser/primer/highlighter = Boots + LF + Space NK. Kombucha, ginger, green tea seed oil, prebiotic, microminerals = Boots + LF INCI + Harrods + Space NK + Escentual. "
     "Silicone-free = Boots + LF + Escentual + Space NK; vegan + cruelty-free = Space NK + Escentual; all skin types = Harrods + Space NK + Escentual. How to use = Boots + LF + Space NK. No SPF anywhere. Contains parfum. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Elemis Superfood Midnight Facial 50ml
item("Skincare", "0641628401314", "Elemis Superfood Midnight Facial Sleeping Cream 50ml", EL, "Unisex", "36.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [EL, "Unisex", "Skincare", "Night Cream", "Sleeping Cream", "Superfood", "Hydrating", "Vegan", "Prebiotic"],
     ("Elemis Superfood Midnight Facial 50ml – Overnight Sleeping Cream",
      "Shop Elemis Superfood Midnight Facial 50ml, a vegan prebiotic gel-cream with camu camu and cocoa butter that hydrates and plumps skin overnight."),
     "A nourishing overnight gel-cream that hydrates and plumps while you sleep, for skin that looks rested by morning.",
     "Elemis Superfood Midnight Facial Sleeping Cream 50ml is a unisex night cream with a soft, prebiotic gel-cream texture, suitable for all skin types. "
     "It works overnight to replenish dehydrated skin, so it feels soft, comfortable and looks plumper when you wake. "
     "Vitamin C-rich camu camu helps skin look brighter, cocoa and shea butters cushion and moisturise, and banana flower extract acts as a prebiotic to support the skin's natural balance. "
     "The formula is vegan and made without parabens.",
     [keys(("Camu camu", "a natural source of vitamin C that helps skin look brighter."),
           ("Cocoa butter and shea butter", "rich butters that soften and moisturise."),
           ("Banana flower extract", "a prebiotic that hydrates and helps support the skin's microbiome."),
           ("Sweet almond oil", "a nourishing plant oil for a soft, smooth feel.")),
      how("Use every evening after cleansing.",
          "Warm a pea-sized amount between your palms.",
          "Smooth over the face and neck using upward strokes, avoiding the eye area.",
          "Leave on overnight.")],
     [("Brand", EL), ("Product Name", "Superfood Midnight Facial"), ("Product Type", "Overnight sleeping cream (gel-cream)"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dehydrated skin"),
      ("Key Ingredients", "Camu camu, cocoa butter, shea butter, banana flower prebiotic"), ("Best For", "Nightly hydration and plumping")],
     [("Works while you sleep", "an overnight cream that replenishes moisture so skin looks refreshed in the morning."),
      ("Rich but comfortable", "a gel-cream texture that feels nourishing without heaviness."),
      ("Prebiotic care", "banana flower extract helps support a healthy-looking skin balance."),
      ("Vegan formula", "vegan, cruelty-free and paraben-free.")],
     [("Is it a night cream or an overnight mask?", "It is a nourishing night cream with a sleeping-mask feel: apply it as the last step of your evening routine and leave it on until morning."),
      ("Can I use it every night?", "Yes. It is designed for nightly use after cleansing."),
      ("Is it suitable for oily skin?", "It is designed for all skin types and has a gel-cream texture, though it is especially helpful for dehydrated skin. It contains fragrance, so patch test first if your skin is very sensitive.")],
     "done",
     "EAN 0641628401314 = Galaxus DE (Superfood Midnight Facial 50ml); Space NK shows 6416284013140 (same digits + 0). Current retail name is 'Superfood Midnight Facial' (LF, Cult Beauty, Harrods, Space NK, Galaxus); Escentual 'Superfood Midnight Facial Sleeping Cream' – title uses that, supplier name had 'Nourishing Sleeping Cream'. "
     "Gel-cream = Space NK + Escentual. Camu camu, cocoa butter, banana flower prebiotic = LF INCI + Harrods + Space NK + Escentual + Cult Beauty; shea + sweet almond in INCI. All skin types = LF + Harrods + Space NK + Escentual. "
     "Vegan/cruelty-free/paraben-free = Space NK + Escentual. How to use = Space NK + Escentual + Cult Beauty (every evening; LF says at least twice a week). Contains parfum. Kale/goji/avocado (Cult Beauty) not in INCI – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- Sap Moss shared
SM_NOTE = ("Iceland moss + larch tree sap = Lookfantastic + Cult Beauty + Galaxus + Aveda hub page; coconut = Aveda + Cult Beauty/INCI. Silicone-free = LF + Cult Beauty (+ John Lewis/Galaxus). "
           "Vegan + Leaping Bunny/cruelty-free = Aveda (range) + Galaxus. All hair types, dry/frizz-prone = LF + Galaxus/John Lewis. Aroma jasmine + organic olibanum + cypress = LF + Cult Beauty + Aveda. "
           "Relaunched formula per Aveda. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Sap Moss Conditioner 200ml
item("Haircare", "0018084001950", "Aveda Sap Moss Weightless Hydration Conditioner 200ml", AV, "Unisex", "31.99", 5,
     "Conditioner", "200", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Cream"], "conditioner-effect": ["Detangling"]},
     [AV, "Unisex", "Haircare", "Conditioner", "Sap Moss", "Hydrating", "Anti-Frizz", "Silicone-Free", "Vegan"],
     ("Aveda Sap Moss Weightless Hydration Conditioner 200ml – Dry Hair",
      "Shop Aveda Sap Moss Weightless Hydration Conditioner 200ml, a vegan, silicone-free conditioner with Iceland moss that hydrates and detangles dry hair."),
     "A weightless, silicone-free conditioner that hydrates, detangles and calms frizz without weighing hair down.",
     "Aveda Sap Moss Weightless Hydration Conditioner 200ml is a unisex conditioner for dry, frizz-prone hair, suitable for all hair types. "
     "It hydrates and detangles while staying light, so hair feels soft and smooth rather than coated or flat. "
     "The formula is built around Iceland moss and larch tree sap, with coconut and kukui seed oils for extra softness, and it is silicone-free. "
     "It carries Aveda's earthy aroma of jasmine, certified organic olibanum and cypress.",
     [keys(("Iceland moss", "helps deliver weightless hydration."),
           ("Larch tree sap", "helps hydrate and detangle."),
           ("Coconut oil and kukui seed oil", "nourishing oils that soften and smooth.")),
      how("After shampooing, smooth through hair from roots to ends.",
          "Rinse thoroughly.",
          "For textured hair, it can also be used as a leave-in: apply to towel-dried hair, focusing on mid-lengths and ends, and do not rinse.")],
     [("Brand", AV), ("Product Name", "Sap Moss Weightless Hydration Conditioner"), ("Product Type", "Hydrating conditioner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; ideal for dry, frizz-prone hair"),
      ("Aroma", "Earthy jasmine, olibanum and cypress"), ("Best For", "Everyday hydration and detangling")],
     [("Moisture without weight", "softens and hydrates while leaving hair light and full of movement."),
      ("Easier detangling", "helps the comb glide through and smooths frizz."),
      ("Rinse-out or leave-in", "a flexible formula that can double as a leave-in for textured hair."),
      ("Vegan and silicone-free", "a vegan, cruelty-free formula made without silicones.")],
     [("Will it weigh down fine hair?", "It is designed to be weightless, hydrating without heaviness, so it suits fine hair as well as thicker textures."),
      ("Can I leave it in?", "Yes. On textured hair you can apply it to towel-dried mid-lengths and ends and leave it in for extra softness."),
      ("Which shampoo should I use with it?", "It pairs with Aveda Sap Moss Weightless Hydration Shampoo for a complete hydrating routine.")],
     "done",
     "EAN 0018084001950 = Kruidvat NL (Sap Moss Conditioner 200ml) + Galaxus DE (GTIN 18084001950, 200ml). 200ml = Kruidvat + Galaxus + Lookfantastic + Cult Beauty. "
     "Coconut + kukui oils = LF INCI (Cult Beauty page shows shampoo INCI in error). Leave-in for textured hair = LF + Cult Beauty. " + SM_NOTE)

# ---------------------------------------------------------------- 10 Sap Moss Shampoo 200ml
item("Haircare", "0018084001929", "Aveda Sap Moss Weightless Hydration Shampoo 200ml", AV, "Unisex", "28.99", 4,
     "Shampoo", "200", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [AV, "Unisex", "Haircare", "Shampoo", "Sap Moss", "Hydrating", "Anti-Frizz", "Silicone-Free", "Vegan"],
     ("Aveda Sap Moss Weightless Hydration Shampoo 200ml – Dry Hair",
      "Shop Aveda Sap Moss Weightless Hydration Shampoo 200ml, a vegan, silicone-free shampoo with Iceland moss that cleanses and hydrates dry, frizzy hair."),
     "A gentle, hydrating shampoo that cleanses and restores moisture to dry, frizz-prone hair while keeping it light.",
     "Aveda Sap Moss Weightless Hydration Shampoo 200ml is a unisex shampoo for dry, frizz-prone hair, suitable for all hair types and textures. "
     "It cleanses while helping to restore moisture, leaving hair soft, hydrated and bouncy rather than weighed down. "
     "Iceland moss and larch tree sap are at the heart of the formula, with coconut for softness; it is 94% naturally derived and silicone-free. "
     "It has Aveda's earthy aroma of jasmine, certified organic olibanum and cypress.",
     [keys(("Iceland moss", "helps restore moisture for weightless hydration."),
           ("Larch tree sap", "helps hydrate the hair."),
           ("Coconut", "softens and conditions.")),
      how("Emulsify a small amount between your hands.",
          "Massage into wet hair and scalp.",
          "Rinse thoroughly and follow with Sap Moss Weightless Hydration Conditioner.")],
     [("Brand", AV), ("Product Name", "Sap Moss Weightless Hydration Shampoo"), ("Product Type", "Hydrating shampoo"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; ideal for dry, frizz-prone hair"),
      ("Aroma", "Earthy jasmine, olibanum and cypress"), ("Best For", "Everyday cleansing with lightweight hydration")],
     [("Hydration that stays light", "replenishes moisture without the heavy, coated feeling."),
      ("Calmer, softer hair", "helps tame dryness and frizz for smoother-looking lengths."),
      ("94% naturally derived", "a plant-powered formula that is also silicone-free."),
      ("A grounding aroma", "earthy jasmine, olibanum and cypress make wash day feel like a ritual.")],
     [("Is it sulphate-free?", "No. It contains a gentle coconut-derived cleanser (sodium coco-sulfate), but it is silicone-free and designed to hydrate as it cleanses."),
      ("Is it suitable for curly or textured hair?", "Yes. It is suitable for all hair types and textures and is especially helpful for hair that tends to be dry or frizzy."),
      ("How often can I use it?", "It is gentle enough for regular use – simply wash as often as your hair needs and follow with the Sap Moss Conditioner.")],
     "done",
     "EAN 0018084001929 = Galaxus DE (GTIN 18084001929, Sap Moss Shampoo 200ml) – only exact EAN match found. 200ml = Galaxus + Lookfantastic + Cult Beauty + John Lewis. "
     "94% naturally derived = Aveda hub + John Lewis + Cult Beauty (+ LF). Contains sodium coco-sulfate (Cult Beauty INCI) – not called sulphate-free. 'Sensitive scalp' (Galaxus only) left out. " + SM_NOTE)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs()
