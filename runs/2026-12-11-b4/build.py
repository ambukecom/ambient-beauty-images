import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def inside(*x): return ("What's Inside", ul(list(x)))
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
CREAM = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]})
OIL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Liquid"]})
GIFT = ("bath-gift-set", GPC["body-wash"], {"age-group": ["Adults"]})
SDJ = "Sol de Janeiro"; TOL = "Taylor of London"
SDJ_MIST_HOW = how("Spray all over the body, hair and clothes, holding the bottle at arm's length.",
                   "Layer over the matching Sol de Janeiro body cream to help the scent last.",
                   "For external use only; flammable – keep away from heat and flames.")
C40 = notes(("Top", "Black Amber Plum, Crème de Cassis"), ("Heart", "Jasmine Blooms, Brazilian Orchid"),
            ("Base", "Vanilla Woods, Warm Musk"))
C59 = notes(("Top", "Velvet Plum, Sugared Violet"), ("Heart", "Vanilla Orchid, Whipped Amber"),
            ("Base", "Sheer Sandalwood, Fresh Vetiver"))

# 1 Bom Dia Jet Set
item("0810912034730", "Sol de Janeiro Bom Dia Jet Set Gift Set – Clarifying Body Wash 90ml, Bright Cream 50ml & Cheirosa '40 Perfume Mist 30ml",
     SDJ, "Unisex", "33.49", 5, "Gift Set", "90", "ml", *GIFT,
     [SDJ, "Unisex", "Bath & Body", "Gift Set", "Bom Dia", "Cheirosa 40", "AHA", "Vitamin C", "Travel Size"],
     ("Sol de Janeiro Bom Dia Jet Set – Brightening Body Care Gift Set",
      "Shop the Sol de Janeiro Bom Dia Jet Set: AHA BHA body wash, Bom Dia Bright Cream and Cheirosa '40 mist in travel sizes. Free UK delivery over £40."),
     "A brightening body routine to go – fruit acids and vitamin C for smoother skin, finished with the warm plum and vanilla of Cheirosa '40.",
     "The Sol de Janeiro Bom Dia Jet Set is a unisex body care gift set that puts the whole Bom Dia Bright routine into three travel sizes: a 90ml Clarifying AHA BHA Body Wash, a 50ml Bom Dia Bright Cream and a 30ml Cheirosa '40 Perfume Mist. "
     "The wash uses fruit AHAs, salicylic acid and vitamin C to clear away dullness and smooth rough, bumpy patches, and the cream carries on that work as it moisturises, leaving skin looking brighter and more even. "
     "The mist then adds the sultry, warm floral Cheirosa '40 – juicy black amber plum opening onto jasmine and orchid and settling into vanilla woods.",
     [inside("Bom Dia Bright Clarifying AHA BHA Body Wash 90ml", "Bom Dia Bright Cream 50ml", "Cheirosa '40 Perfume Mist 30ml"),
      keys(("Fruit AHAs", "Gently exfoliate to smooth rough texture and reveal brighter-looking skin"),
           ("Salicylic acid (BHA)", "Helps clarify and keep bumpy areas smoother"),
           ("Vitamin C", "Boosts radiance and helps even out the look of skin tone")),
      C40,
      how("Body Wash: massage onto wet skin and rinse.",
          "Bright Cream: massage all over the body after showering.",
          "Perfume Mist: finish by spraying over the body, hair and clothes. Flammable – keep away from heat and flames.",
          "As the routine contains AHAs, wear SPF on exposed skin.")],
     [("Brand", SDJ), ("Product Name", "Bom Dia Jet Set"), ("Product Type", "Body care gift set"),
      ("Contents", "Body Wash 90ml, Bright Cream 50ml, Cheirosa '40 Perfume Mist 30ml"), ("Gender", "Unisex"),
      ("Skin Concerns", "Dullness, rough or bumpy texture, uneven tone"),
      ("Best For", "Gifting, holidays and a pre-summer glow; all year round")],
     [("A full glow routine", "cleanse, treat and scent in three coordinated steps that work together."),
      ("Smoother, brighter skin", "AHAs, BHA and vitamin C target dullness and rough patches on the body."),
      ("Made for travelling", "compact sizes slip easily into a wash bag or weekend case."),
      ("An easy introduction", "a great way to try Bom Dia Bright and Cheirosa '40 before buying full sizes.")],
     [("Who is the Bom Dia Jet Set for?", "Anyone whose body skin looks dull or feels rough and bumpy – on arms, legs or elsewhere – and who wants a simple wash-and-cream routine to smooth and brighten it."),
      ("What does the Cheirosa '40 mist smell like?", "Warm and sultry – dark, juicy plum and cassis first, then soft jasmine and orchid, drying down to creamy vanilla woods and musk."),
      ("Do I need sun protection when using it?", "The wash and cream contain exfoliating acids, so it is sensible to wear SPF on any skin exposed to the sun while using them.")],
     "done",
     "Supplier stockfile EANs 0810912034730 + 0810912038189. EAN match Space NK (UK200051155, 8109120347308). Contents (Bom Dia Bright Clarifying AHA BHA Body Wash 90ml, Bom Dia Bright Cream 50ml, Cheirosa '40 Perfume Mist 30ml) agreed by Space NK, Lookfantastic, Sephora US. AHAs, vitamin C, salicylic acid: Space NK, Sephora US, Lookfantastic. Cheirosa 40 notes by tier: Lookfantastic + Space NK (Sephora US key notes consistent). How to use: Space NK + Lookfantastic; order Sephora US; flammable Space NK. Cupuaçu/açaí/willow bark (LF only) not used. Brand markets without gender; Unisex kept (supplier).")

# 2 Brazilian Bum Bum Cream 75ml
item("0810912032040", "Sol de Janeiro Brazilian Bum Bum Cream 75ml", SDJ, "Women", "25.49", 5,
     "Body Cream", "75", "ml", *CREAM,
     [SDJ, "Women", "Bath & Body", "Body Cream", "Brazilian Bum Bum", "Cheirosa 62", "Guaraná", "Firming"],
     ("Sol de Janeiro Brazilian Bum Bum Cream 75ml – Firming Body Cream",
      "Shop Sol de Janeiro Brazilian Bum Bum Cream 75ml. A fast-absorbing firming body cream with guaraná and cupuaçu butter in the Cheirosa 62 scent."),
     "The cult firming body cream – guaraná and cupuaçu butter wrapped in a sunny gourmand scent of pistachio, salted caramel and vanilla.",
     "Sol de Janeiro Brazilian Bum Bum Cream 75ml is a fast-absorbing women's body cream made to visibly firm and smooth skin while reducing the look of cellulite. "
     "Guaraná extract works on tightening and smoothing, while cupuaçu butter, açaí oil and squalane give lasting softness without a heavy, greasy feel. "
     "It is scented with Cheirosa 62, the warm, sunny gourmand that made the cream famous – nutty pistachio and almond up top, a soft heart of heliotrope and jasmine, and a moreish finish of salted caramel, vanilla and sandalwood.",
     [keys(("Guaraná extract", "Helps visibly firm and smooth the skin"),
           ("Cupuaçu butter", "Rich Amazonian butter that softens and hydrates"),
           ("Açaí oil", "Nourishes and helps keep skin supple"),
           ("Squalane", "Lightweight moisture that absorbs quickly")),
      notes(("Top", "Pistachio, Almond"), ("Heart", "Heliotrope, Jasmine Petals"),
            ("Base", "Vanilla, Salted Caramel, Sandalwood")),
      how("Massage in circular motions over the bum, tummy, arms and legs, ideally after showering.",
          "Use morning or night.",
          "For the body only, not the face; patch test first if your skin is sensitive.")],
     [("Brand", SDJ), ("Product Name", "Brazilian Bum Bum Cream"), ("Product Type", "Body cream"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Skin Concerns", "Firmness, smoothness, look of cellulite"),
      ("Best For", "Daily body care; all year round, especially before holidays")],
     [("Feels firmer and smoother", "guaraná and nourishing butters leave skin looking tighter and more even."),
      ("Sinks in fast", "a whipped, non-greasy texture so you can dress straight away."),
      ("That famous scent", "pistachio and salted caramel make every application feel like a little holiday."),
      ("Handy 75ml jar", "perfect for travel, the gym bag or trying it for the first time.")],
     [("Why is it called Bum Bum Cream?", "Brazilian slang for bottom, 'bumbum' is where many people use it first – it is designed to firm and smooth the bum, thighs, tummy and arms, though you can apply it all over."),
      ("What does Brazilian Bum Bum Cream smell like?", "Warm and edible – roasted pistachio and almond, a soft floral touch, and a sweet salted-caramel and vanilla finish, like sun-warmed skin on holiday."),
      ("Is it suitable for sensitive skin?", "The brand has not tested it specifically on sensitive skin, so do a small patch test before using it all over.")],
     "done",
     "EAN match Space NK IE 75ml (UK200024308, 8109120320400). Name/75ml: brand + Lookfantastic. Firming/smoothing/look of cellulite: brand + Space NK. Guaraná + cupuaçu butter: brand, Space NK, LF; açaí oil: brand + LF; squalane: brand + Space NK. Cheirosa 62 notes by tier: brand, Space NK, LF. How to use: brand, Space NK, LF. Not tested on sensitive skin + patch test: brand. Clinical stats (brand only), coconut oil/vegan (LF only) not used. Title uses official name 'Bum Bum Cream' (supplier 'Body Cream'). Women (supplier).")

# 3 Cheirosa '40
item("0810912031555", "Sol de Janeiro Brazilian Crush Cheirosa '40 Hair & Body Fragrance Mist 90ml", SDJ, "Women", "28.49", 5,
     "Body Mist", "90", "ml", *MIST(["Floral", "Fruity"], ["Floral", "Fruity", "Jasmine", "Vanilla"]),
     [SDJ, "Women", "Bath & Body", "Body Mist", "Cheirosa 40", "Bom Dia Bright", "Warm Floral"],
     ("Sol de Janeiro Cheirosa '40 Hair & Body Mist 90ml – Women's Floral",
      "Shop Sol de Janeiro Cheirosa '40 Hair & Body Fragrance Mist 90ml for women. A sultry warm floral with black amber plum, jasmine and vanilla woods."),
     "Sultry and glowing – black amber plum and cassis melting into jasmine, orchid and vanilla woods.",
     "Sol de Janeiro Brazilian Crush Cheirosa '40 Hair & Body Fragrance Mist 90ml is a women's perfume mist carrying Cheirosa '40, the warm floral scent of the Bom Dia Bright range. "
     "It opens dark and juicy with black amber plum and crème de cassis. "
     "Jasmine blooms and Brazilian orchid unfold in the heart, and the mist dries down to vanilla woods and warm musk – a rich, golden finish that suits evenings as much as sunny mornings.",
     [C40, SDJ_MIST_HOW],
     [("Brand", SDJ), ("Product Name", "Brazilian Crush Cheirosa '40 Hair & Body Fragrance Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Warm Floral · Fruity"),
      ("Best For", "Evenings, nights out and autumn–winter, or a warm touch on summer days")],
     [("Richer than most mists", "deep plum and vanilla woods give it real warmth and character."),
      ("Hair and body in one", "spritz it through hair and over clothes as well as skin."),
      ("Perfect with Bom Dia Bright", "layer it over the matching cream for a longer-lasting scent."),
      ("Vegan and cruelty-free", "a feel-good choice in recyclable packaging.")],
     [("What does Cheirosa '40 smell like?", "Like ripe dark fruit and flowers on warm skin – plum and blackcurrant liqueur first, then jasmine and orchid, finishing creamy with vanilla woods and musk."),
      ("Is this the same as the Cheirosa '40 Perfume Mist?", "Yes. 'Brazilian Crush Cheirosa '40' is the earlier name for the same Bom Dia Bright scent, now often sold simply as Cheirosa '40 Perfume Mist."),
      ("Can I spray it on my hair?", "Yes. It is made for hair and body – mist it lightly over hair from arm's length for a soft scent that moves with you.")],
     "done",
     "Supplier stockfile EANs 0810912031555 + 3194453930452. EAN match Lookfantastic (SKU 12865578) + Space NK (UK200030255), both 8109120315550. Name: Sephora UK (Brazilian Crush… Hair and Body Fragrance Mist 90ml), Space NK/LF 'Cheirosa '40 Perfume Mist 90ml'; Bom Dia Bright scent: brand page title. Notes by tier: brand, Space NK, Sephora UK. Warm floral: brand + Space NK. Hair use: brand + Space NK. Vegan/cruelty-free/recyclable: Sephora UK + Space NK. Flammable: Space NK. Women (supplier; brand markets without gender).")

# 4 Cheirosa '76
item("0810912036314", "Sol de Janeiro Cheirosa '76 Perfume Mist 90ml", SDJ, "Unisex", "27.49", 5,
     "Body Mist", "90", "ml", *MIST(["Floral", "Oriental"], ["Floral", "Fruity", "Jasmine", "Vanilla", "Oriental"]),
     [SDJ, "Unisex", "Bath & Body", "Body Mist", "Cheirosa 76", "After Hours", "Amber Floral"],
     ("Sol de Janeiro Cheirosa '76 Perfume Mist 90ml – Unisex Amber Floral",
      "Shop Sol de Janeiro Cheirosa '76 Perfume Mist 90ml, unisex. An after-dark amber floral with black currant, midnight jasmine and caramelised patchouli."),
     "Rio after dark – black currant and pear nectar over midnight jasmine, vanilla crème and caramelised patchouli.",
     "Sol de Janeiro Cheirosa '76 Perfume Mist 90ml is a unisex perfume mist with an amber floral character, inspired by Rio at dusk and previously known as After Hours. "
     "It opens with a bright, fruity spark of black currant and pear nectar. "
     "Midnight jasmine, lush freesia and a smooth vanilla crème form the heart, before it settles into amber woods and caramelised patchouli for a darker, more seductive finish than Sol de Janeiro's sunny daytime scents.",
     [notes(("Top", "Black Currant, Pear Nectar"), ("Heart", "Midnight Jasmine, Vanilla Crème, Lush Freesia"),
            ("Base", "Amber Woods, Caramelized Patchouli")),
      how("Spritz from head to toe, any time you want a lift.",
          "Hold at arm's length and mist over skin and clothes.",
          "For external use only; flammable – keep away from heat and flames.")],
     [("Brand", SDJ), ("Product Name", "Cheirosa '76 Perfume Mist"), ("Product Type", "Perfume mist"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Amber · Floral"),
      ("Best For", "Evenings, date nights and parties; autumn and winter especially")],
     [("Made for after dark", "amber woods and patchouli give it a sultrier edge than a typical body mist."),
      ("Fruity spark to start", "black currant and pear keep the opening lively and fresh."),
      ("Easy to top up", "a 90ml bottle that fits in a bag for a quick refresh before going out."),
      ("A stylish gift", "a great pick for anyone who loves warm, grown-up scents.")],
     [("What does Cheirosa '76 smell like?", "Like a warm evening out – juicy dark berries and pear first, then night-blooming jasmine and creamy vanilla, ending in amber and a caramel-tinged patchouli."),
      ("Is Cheirosa '76 the same as After Hours?", "Yes. The mist was previously sold as After Hours Perfume Mist and has been renamed Cheirosa '76 – the scent is the same."),
      ("When is the best time to wear it?", "Its amber and patchouli base makes it ideal for evenings and cooler months, though a light spritz works any time you want something richer.")],
     "done",
     "EAN match Lookfantastic (SKU 15408988, 810912036314) + Space NK (UK200052401, 8109120363148). Name: brand + Sephora UK. Previously After Hours: Sephora US + brand old URL redirect. Notes by tier: brand + Sephora UK (Space NK partial, consistent). Amber floral: brand scent wheel + Lookfantastic (Rio at dusk). How to use: Sephora UK, Sephora US, Space NK. Flammable: Space NK. Long-lasting (Space NK only), vegan (one source) not used. Unisex (supplier; brand markets without gender).")

# 5 Cheirosa '87
item("0810912033610", "Sol de Janeiro Cheirosa '87 Rio Radiance Perfume Mist 90ml", SDJ, "Women", "28.49", 5,
     "Body Mist", "90", "ml", *MIST(["Floral"], ["Floral", "Vanilla"]),
     [SDJ, "Women", "Bath & Body", "Body Mist", "Cheirosa 87", "Rio Radiance", "Solar Floral"],
     ("Sol de Janeiro Cheirosa '87 Rio Radiance Mist 90ml – Women's Floral",
      "Shop Sol de Janeiro Cheirosa '87 Rio Radiance Perfume Mist 90ml for women. A sunny solar floral with coconut milk, tuberose, ylang ylang and vanilla."),
     "Bottled beach-day glow – creamy coconut milk and warm sand over solar tuberose, ylang ylang and vanilla.",
     "Sol de Janeiro Cheirosa '87 Rio Radiance Perfume Mist 90ml is a women's hair and body mist in the brand's sunny solar floral scent, formerly known simply as Rio Radiance. "
     "As the name promises, it captures that sun-soaked glow: leite de coco (coconut milk) and warm sand open it like a day on the beach in Rio. "
     "Solar tuberose and ylang ylang bring a bright, creamy floral heart, and it settles into creamy vanilla and amber essence for a warm, radiant finish.",
     [notes(("Top", "Leite de Coco, Warm Sand"), ("Heart", "Solar Tuberose, Ylang Ylang"),
            ("Base", "Creamy Vanilla, Amber Essence")),
      how("Spray all over the body and through the hair.",
          "Mist over clothes too for a scent that lingers.",
          "For external use only; flammable – keep away from heat and flames.")],
     [("Brand", SDJ), ("Product Name", "Cheirosa '87 Rio Radiance Perfume Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Solar Floral"),
      ("Best For", "Holidays, sunny days and summer evenings – or a dose of sunshine in winter")],
     [("Holiday in a bottle", "coconut, sand and white flowers bring back the feeling of sun on skin."),
      ("Creamy, glowing florals", "tuberose and ylang ylang feel bright and warm rather than powdery."),
      ("Hair and body", "spritz it everywhere – skin, hair and clothes."),
      ("Cruelty-free", "a feel-good mist you can enjoy every day.")],
     [("What does Cheirosa '87 smell like?", "Like a sunny afternoon on the beach – creamy coconut and warm sand, sun-warmed tuberose and ylang ylang, finishing soft and golden with vanilla and amber."),
      ("Is Cheirosa '87 the same as Rio Radiance?", "Yes. This is the Rio Radiance scent, renamed Cheirosa '87 – the fragrance itself has not changed."),
      ("Is it good for summer?", "It is made for it: the solar, coconut-and-flowers character is perfect for holidays and hot days, and just as nice for bringing a little warmth to colder months.")],
     "done",
     "EAN match Cult Beauty (SKU 14568344 'Rio Radiance Perfume Mist 90ml', 810912033610) + Space NK (UK200038509, 8109120336104). Name Cheirosa 87 + Rio Radiance: brand, Space NK, Cult Beauty. Notes by tier: brand + Space NK (Cult Beauty 'mango' not used). Solar floral: brand + Space NK. Hair use: Space NK + Cult Beauty. Cruelty-free: Space NK + Cult Beauty. Flammable: Space NK. Vegan (one source) not used. Women (supplier; brand markets without gender).")

# 6 Cheirosa '68
item("0810912032255", "Sol de Janeiro Cheirosa '68 Beija Flor Perfume Mist 90ml", SDJ, "Women", "28.49", 5,
     "Body Mist", "90", "ml", *MIST(["Fruity", "Floral"], ["Fruity", "Floral", "Jasmine", "Vanilla"]),
     [SDJ, "Women", "Bath & Body", "Body Mist", "Cheirosa 68", "Beija Flor", "Fruity Floral"],
     ("Sol de Janeiro Cheirosa '68 Beija Flor Mist 90ml – Women's Fruity",
      "Shop Sol de Janeiro Cheirosa '68 Beija Flor Perfume Mist 90ml for women. A vibrant fruity floral with pink dragon fruit, lychee, jasmine and vanilla."),
     "Bright and vibrant – pink dragon fruit and lychee over Brazilian jasmine, hibiscus and a breath of ocean air.",
     "Sol de Janeiro Cheirosa '68 Beija Flor Perfume Mist 90ml is a women's hair and body mist in the vibrant fruity floral scent of the Beija Flor collection. "
     "It opens juicy and exotic with pink dragon fruit and lychee essence. "
     "Brazilian jasmine and hibiscus bloom in the heart, freshened by an airy ocean accord, and it settles into sheer vanilla and sun musk – light, fresh and joyful rather than heavy.",
     [notes(("Top", "Pink Dragon Fruit, Lychee Essence"), ("Heart", "Brazilian Jasmine, Ocean Air, Hibiscus"),
            ("Base", "Sheer Vanilla, Sun Musk")),
      how("Spray all over the body, hair and clothes.",
          "Layer over Beija Flor Elasti-Cream for a fuller, longer-lasting scent.",
          "For external use only; flammable – keep away from heat and flames.")],
     [("Brand", SDJ), ("Product Name", "Cheirosa '68 Beija Flor Perfume Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Daytime, weekends and holidays; spring and summer especially")],
     [("Instantly uplifting", "juicy dragon fruit and lychee give a bright, happy burst of scent."),
      ("Fresh, airy florals", "jasmine and hibiscus with an ocean breeze keep it light enough to wear every day."),
      ("Completes the Beija Flor ritual", "pairs perfectly with the Beija Flor body wash and Elasti-Cream."),
      ("Lovely to give", "a cheerful gift for anyone who likes fresh, fruity scents.")],
     [("What does Cheirosa '68 smell like?", "Fresh and fruity – exotic dragon fruit and lychee, then jasmine and hibiscus with a sea-breeze freshness, finishing with soft vanilla and musk."),
      ("Which products share the Cheirosa '68 scent?", "It is the signature scent of Sol de Janeiro's Beija Flor collection, so it matches the Beija Flor body wash and Elasti-Cream for easy layering."),
      ("Is it a light or strong scent?", "It is a light, airy mist – perfect for spritzing generously and refreshing through the day rather than an intense perfume.")],
     "done",
     "Supplier name 'Crush Cheirosa 68 Perfume Mist 90ml Spray'. EAN match Lookfantastic (SKU 13828469, 810912032255) + Space NK (UK200036608, 8109120322558). Name + Beija Flor: brand page title/collection, Space NK, Sephora UK, John Lewis title. Notes by tier: brand + Space NK. Fruity floral: brand scent wheel + Space NK. Hair use + Elasti-Cream layering: brand + Space NK. Vegan/gluten-free/paraben-free (Space NK only), nut-free (brand only) not used. Women (supplier; brand markets without gender).")

# 7 Delícia Drench Jet Set
item("0810912035980", "Sol de Janeiro Delícia Drench Jet Set Gift Set – Shower Oil 90ml, Body Butter 50ml & Cheirosa '59 Perfume Mist 30ml",
     SDJ, "Unisex", "38.99", 5, "Gift Set", "90", "ml", *GIFT,
     [SDJ, "Unisex", "Bath & Body", "Gift Set", "Delícia Drench", "Cheirosa 59", "Dry Skin", "Travel Size"],
     ("Sol de Janeiro Delícia Drench Jet Set – Nourishing Body Care Gift Set",
      "Shop the Sol de Janeiro Delícia Drench Jet Set: shower oil, body butter and Cheirosa '59 mist in travel sizes for dry skin. Free UK delivery over £40."),
     "Deep moisture for dry skin, start to finish – velvet plum, whipped amber and sandalwood in a three-step ritual.",
     "The Sol de Janeiro Delícia Drench Jet Set is a unisex body care gift set that brings the nourishing Delícia Drench routine together in travel sizes: a 90ml Shower Oil, a 50ml Body Butter and a 30ml Cheirosa '59 Perfume Mist. "
     "Made for dry, flaky skin, the shower oil cleanses without stripping and the rich butter locks moisture in, both built around bacuri butter, prebiotic hibiscus and hyaluronic acid with a soothing complex of copaíba resin and passionflower seed oil. "
     "The mist finishes everything with Cheirosa '59, a warm gourmand of velvet plum and sugared violet that melts into vanilla orchid, whipped amber and sheer sandalwood.",
     [inside("Delícia Drench Shower Oil 90ml", "Delícia Drench Body Butter 50ml", "Cheirosa '59 Perfume Mist 30ml"),
      keys(("Bacuri butter", "Rich Amazonian butter that deeply nourishes dry skin"),
           ("Prebiotic hibiscus", "Helps support the skin's natural balance"),
           ("Hyaluronic acid", "Draws in and holds moisture"),
           ("Copaíba resin and passionflower seed oil", "A Brazilian complex that helps soothe skin")),
      C59,
      how("Shower Oil: massage onto damp skin and rinse.",
          "Body Butter: massage all over the body, focusing on the driest areas.",
          "Perfume Mist: spray over the body, hair and clothes to finish. Flammable – keep away from heat and flames.")],
     [("Brand", SDJ), ("Product Name", "Delícia Drench Jet Set"), ("Product Type", "Body care gift set"),
      ("Contents", "Shower Oil 90ml, Body Butter 50ml, Cheirosa '59 Perfume Mist 30ml"), ("Gender", "Unisex"),
      ("Skin Type", "Dry, flaky skin"),
      ("Best For", "Winter skin, gifting and travel; autumn and winter especially")],
     [("Rescue for dry skin", "a cleanse-and-moisturise duo designed to drench thirsty skin with lasting comfort."),
      ("Cosy gourmand scent", "plum, amber and vanilla make the whole routine feel indulgent."),
      ("Three steps, one scent", "layering oil, butter and mist helps the fragrance last longer."),
      ("Gift-ready trio", "a thoughtful present for anyone who battles dry winter skin.")],
     [("Is the Delícia Drench Jet Set good for very dry skin?", "Yes – it is designed for dry, flaky skin, combining a non-stripping shower oil with a rich body butter of bacuri butter and hyaluronic acid."),
      ("What does Cheirosa '59 smell like?", "Warm and soft – plush plum and sugared violet first, then vanilla orchid and whipped amber, drying down to sheer sandalwood with a fresh hint of vetiver."),
      ("Does the shower oil leave skin greasy?", "No. It is a cleansing oil that you massage onto damp skin and rinse away, leaving skin feeling soft and cared for rather than oily.")],
     "needs-review",
     "Contents (Shower Oil 90ml, Body Butter 50ml, Cheirosa 59 Perfume Mist 30ml) agreed by brand, Sephora UK, Sephora US, Space NK; supplier 'Scented Mist' = Cheirosa 59. Bacuri butter, prebiotic hibiscus, copaíba/passionflower complex: brand + Sephora US; hyaluronic acid: brand + Space NK/Sephora UK INCI. Cheirosa 59 notes by tier: brand + Sephora UK. Dry, flaky skin: brand copy (Space NK 'all skin types', Sephora US normal/dry/combination). How to use: Sephora UK + brand. NEEDS REVIEW: EAN 0810912035980 not found online – Space NK set carries 810912038226; check the box barcode/contents. Vegan (Sephora UK only) not used. Unisex (supplier).")

# 8 Delícia Drench Shower Oil 385ml
item("0810912035577", "Sol de Janeiro Delícia Drench Shower Oil 385ml", SDJ, "Women", "28.49", 5,
     "Shower Oil", "385", "ml", *OIL,
     [SDJ, "Women", "Bath & Body", "Shower Oil", "Delícia Drench", "Cheirosa 59", "Dry Skin", "Vegan"],
     ("Sol de Janeiro Delícia Drench Shower Oil 385ml – Nourishing Body Wash",
      "Shop Sol de Janeiro Delícia Drench Shower Oil 385ml. A vegan oil-to-lather body cleanser with bacuri butter and prebiotic hibiscus for dry skin."),
     "A shower oil that drenches skin in comfort – bacuri butter and Brazilian oils, scented with velvet plum, amber and sandalwood.",
     "Sol de Janeiro Delícia Drench Shower Oil 385ml is a replenishing women's body cleanser that turns from a silky oil into a soft lather on wet skin, cleansing without that tight, stripped feeling. "
     "Bacuri butter and a blend of Brazilian oils including andiroba nourish as you wash, while prebiotic hibiscus helps support the skin barrier, and it can double as a shave oil. "
     "It carries Cheirosa '59, a warm gourmand of velvet plum and sugared violet that softens into vanilla orchid, whipped amber and sheer sandalwood.",
     [keys(("Bacuri butter", "Deeply nourishes and softens dry skin"),
           ("Prebiotic hibiscus", "Helps support a healthy-feeling skin barrier"),
           ("Brazilian oil blend with andiroba", "Cleanses gently while leaving skin comfortable")),
      C59,
      how("Massage over damp or wet skin for 30–60 seconds, then rinse.",
          "Can also be used as a shave oil.",
          "Follow with Delícia Drench Body Butter for extra moisture.")],
     [("Brand", SDJ), ("Product Name", "Delícia Drench Shower Oil"), ("Product Type", "Shower oil / body cleanser"),
      ("Volume", "385ml / 13 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry skin"),
      ("Best For", "Daily showers; especially autumn and winter when skin feels dry")],
     [("Cleanses without stripping", "an oil-to-lather formula that leaves dry skin feeling soft, not tight."),
      ("Wash and shave in one", "the slippery oil texture doubles as a shave oil."),
      ("A warm, cosy scent", "Cheirosa '59 turns an everyday shower into a treat."),
      ("Vegan, generous size", "a 385ml bottle with no mineral oil or parabens.")],
     [("How is a shower oil different from a body wash?", "It starts as an oil and turns into a light lather on wet skin, so it cleanses while leaving a more cushioned, comfortable feel – ideal if regular washes leave you dry."),
      ("What does Delícia Drench smell like?", "Like a warm dessert with a floral edge – soft plum and violet, creamy vanilla and amber, with sandalwood and a fresh touch of vetiver at the end."),
      ("Can I use it for shaving?", "Yes. It doubles as a shave oil, so you can cleanse and shave in one step.")],
     "needs-review",
     "Name/385ml (13 oz): brand, Lookfantastic, Sephora UK, Sephora CA, Space NK. Oil-to-foam/milk cleanser ('oil-to-lather' used), shave oil: brand + Sephora CA. Bacuri butter + prebiotic hibiscus: brand, LF, Sephora CA; andiroba oil blend: brand + LF. Cheirosa 59 notes by tier: brand + LF. Vegan: brand + Sephora UK; no mineral oil/parabens: brand + Sephora CA. How to use: LF, Sephora UK, Space NK. NEEDS REVIEW: EAN 0810912035577 not found online – Space NK 385ml carries 810912035553; check bottle barcode. Women (supplier).")

# 9 Taylor of London Chique Body Spray 75ml
item("0025929180053", "Taylor of London Chique Body Spray 75ml", TOL, "Women", "13.99", 5,
     "Body Spray", "75", "ml", *MIST(["Floral", "Woody"], ["Floral", "Rose", "Jasmine"]),
     [TOL, "Women", "Bath & Body", "Body Spray", "Chique", "Floral Chypre"],
     ("Taylor of London Chique Body Spray 75ml – Women's Floral Chypre",
      "Shop Taylor of London Chique Body Spray 75ml for women. A classic aldehydic floral chypre with rose, jasmine, ylang-ylang, oakmoss and soft musk."),
     "A timeless, elegant floral chypre – sparkling aldehydes and rose over a mossy, musky base.",
     "Taylor of London Chique Body Spray 75ml is a women's body spray in Chique, a classic floral chypre in the grown-up, polished style of traditional perfumery. "
     "It opens crisp and sparkling, with aldehydes lifting a bouquet of rose and jasmine. "
     "Creamy ylang-ylang softens the florals, and the scent settles into the mossy, slightly earthy warmth of oakmoss and patchouli, smoothed with musk.",
     [("Fragrance Notes", kd([("Key notes", "Aldehydes, Rose, Jasmine, Ylang-Ylang, Oakmoss, Patchouli, Musk")])),
      how("Hold about 15cm from the body and spray onto skin or lightly over clothes.",
          "Reapply through the day whenever you want a refresh.",
          "Avoid the eyes and broken skin.")],
     [("Brand", TOL), ("Product Name", "Chique Body Spray"), ("Product Type", "Body spray"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Chypre"),
      ("Best For", "Everyday wear, the office and special occasions; all year round")],
     [("Classic elegance", "a refined floral chypre for anyone who loves traditional, sophisticated scents."),
      ("Light and easy", "a body spray format that is gentle enough to use generously every day."),
      ("Handbag friendly", "the 75ml size is ideal for topping up on the go."),
      ("Great value", "an affordable way to enjoy a timeless feminine fragrance.")],
     [("What does Chique smell like?", "Clean, polished and classic – a fizzy aldehydic sparkle with rose and jasmine, softened by creamy ylang-ylang and grounded with mossy oakmoss, patchouli and musk."),
      ("Who would enjoy Chique?", "Anyone who prefers traditional, elegant florals to modern sweet scents – it has the refined, mossy character of classic chypre perfumes."),
      ("Is there a stronger version of Chique?", "Taylor of London also makes Chique as a concentrated cologne, a more intense fragrance format for anyone who wants a richer trail than this light body spray.")],
     "needs-review",
     "EAN match eBay catalogue (GTIN 0025929180053) + Welzo (GTIN 25929180053). Name/75ml: Superdrug, Welzo, eBay. Women: Superdrug, Welzo, Beautyset, eBay. Floral chypre: Fragrantica (Milton Lloyd Chique) + Rackhams 150ml. Key notes appear in Fragrantica + Welzo Chique PdT and partly body-spray pages (Superdrug aldehydes/florals, Rackhams, Beautyset). NEEDS REVIEW: tier-by-tier notes for the body spray not confirmed by 2 sources, so notes listed without tiers; how-to-use generic (only Superdrug gives directions). Aerosol/deodorant not confirmed – described as body spray. Concentrated cologne 50ml exists in our stockfile.")

# 10 Taylor of London Tweed Body Spray 75ml
item("0025929180381", "Taylor of London Tweed Body Spray 75ml", TOL, "Women", "13.99", 5,
     "Body Spray", "75", "ml", *MIST(["Floral", "Woody", "Musky"], ["Floral", "Lavender", "Rose", "Jasmine", "Sandalwood"]),
     [TOL, "Women", "Bath & Body", "Body Spray", "Tweed", "Floral Woody"],
     ("Taylor of London Tweed Body Spray 75ml – Women's Floral Woody Musk",
      "Shop Taylor of London Tweed Body Spray 75ml for women. A cosy floral woody musk with lemon, lavender, honey, rose, beeswax, sandalwood and cocoa."),
     "Comforting and classic – zesty citrus and lavender over honeyed florals, beeswax, sandalwood and cocoa.",
     "Taylor of London Tweed Body Spray 75ml is a women's body spray in Tweed, a warm floral woody musk with a cosy, old-fashioned charm. "
     "It opens fresh and herbal with lemon, lime and basil. "
     "A soft heart of lavender, geranium, jasmine, rose and violet is sweetened with honey, before it dries down to a rich, comforting base of beeswax, sandalwood, patchouli, amber, cocoa, musk and cedarwood.",
     [notes(("Top", "Lemon, Lime, Basil"), ("Heart", "Lavender, Geranium, Jasmine, Honey, Rose, Violet"),
            ("Base", "Beeswax, Sandalwood, Patchouli, Amber, Cocoa, Musk, Cedarwood")),
      how("Mist over the body and clothes from arm's length after showering.",
          "Reapply through the day as you like.",
          "Avoid the eyes and broken skin.")],
     [("Brand", TOL), ("Product Name", "Tweed Body Spray"), ("Product Type", "Body spray"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Woody · Musky"),
      ("Best For", "Everyday wear; autumn and winter especially")],
     [("Warm and comforting", "honey, beeswax and cocoa give it a soft, snug feel like a favourite jumper."),
      ("Fresh start", "lemon, lime and basil keep the opening bright before the warmth comes through."),
      ("Light everyday format", "a body spray you can use freely, morning or evening."),
      ("Budget-friendly gift", "a thoughtful little present for fans of classic British scents.")],
     [("What does Tweed smell like?", "Fresh citrus and herbs first, then a gentle bouquet of lavender, rose and violet sweetened with honey, settling into a warm, slightly waxy base of sandalwood, amber and cocoa."),
      ("Is Tweed a good scent for colder months?", "Yes. Its honeyed, woody-musky base feels cosy and comforting, which makes it especially nice in autumn and winter."),
      ("How is the body spray different from Tweed Parfum de Toilette?", "The body spray is a lighter format, designed to be misted generously over the body and clothes, while the parfum de toilette is a stronger fragrance to apply to pulse points.")],
     "done",
     "EAN match eBay catalogue (GTIN 0025929180381, multi-pack listing) + Welzo (GTIN 25929180381). Name/75ml: Superdrug, Rackhams, Red Label Outlet, Welzo, eBay. Women: Rackhams, Red Label Outlet, Welzo, Tesco. Notes by tier: Fragrantica (Milton Lloyd Tweed) + Rackhams 75ml body spray, exact match (Welzo/desertcart partial, consistent). Family: Fragrantica 'floral woody musk' (Rackhams floral chypre, RLO floral aromatic – sources differ). Different Lentheric-style Tweed pyramid (Superdrug/TJ Hughes PdT, Tesco) and 'since 1936' not used. How to use: Red Label Outlet only, kept generic. Aerosol not confirmed – described as body spray.")

write_outputs()
