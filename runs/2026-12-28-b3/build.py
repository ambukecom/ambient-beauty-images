import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
R = "Rituals"; SDJ = "Sol de Janeiro"

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def scent(*pairs): return ("Scent", kd(list(pairs)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
C62 = notes(("Top", "Pistachio, Almond"), ("Heart", "Heliotrope, Jasmine Petals"), ("Base", "Vanilla, Salted Caramel, Sandalwood"))
C40 = notes(("Top", "Black Amber Plum, Crème de Cassis"), ("Heart", "Jasmine Blooms, Brazilian Orchid"), ("Base", "Vanilla Woods, Warm Musk"))
SAKURA = scent(("Character", "Soft floral with a milky warmth"), ("Signature notes", "Cherry blossom and rice milk"))
CREAM = {"age-group": ["Adults"], "product-form": ["Cream"]}

# ---------------------------------------------------------------- 1 Rituals Sakura Foaming Shower Gel 200ml
item("8719134155877", "Rituals The Ritual of Sakura Foaming Shower Gel 200ml", R, "Women", "19.99", 5,
     "Shower Gel", "200", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Foam"]},
     [R, "Women", "Bath & Body", "Shower Gel", "Body Wash", "The Ritual of Sakura", "Floral", "Cherry Blossom"],
     ("Rituals The Ritual of Sakura Foaming Shower Gel 200ml",
      "Shop Rituals Sakura Foaming Shower Gel 200ml, a gel that turns to silky foam, scented with cherry blossom and rice milk." + FREE),
     "A gel-to-foam shower treat with the soft, renewing scent of cherry blossom and creamy rice milk.",
     "Rituals The Ritual of Sakura Foaming Shower Gel 200ml is a women's shower gel that transforms into a soft, silky foam the moment it meets water. "
     "The scent opens milky and gently green, with a crisp freshness, before sweet cherry blossom comes through and settles into a soft floral finish. "
     "With 91% ingredients of natural origin, including rice extract and cherry blossom extract, it turns an everyday shower into a calm moment of renewal.",
     [SAKURA,
      keys(("Rice extract", "the 'rice milk' of the Sakura ritual, part of its creamy character"),
           ("Cherry blossom extract", "the signature flower of the Sakura collection")),
      how("Squeeze a small amount of gel into wet hands or onto a sponge.",
          "Work it with water into a soft foam and massage over the body.",
          "Rinse well. Avoid contact with the eyes.")],
     [("Brand", R), ("Product Name", "The Ritual of Sakura Foaming Shower Gel"), ("Product Type", "Gel-to-foam shower gel"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Scent Family", "Floral · Fresh"),
      ("Best For", "Daily showers, especially spring mornings")],
     [("Gel that turns to foam", "a little gel becomes a rich, silky lather with water."),
      ("Mostly natural origin", "91% of its ingredients are of natural origin."),
      ("Calming cherry blossom", "a soft, milky floral that makes the shower feel like a small ritual."),
      ("Build the Sakura ritual", "pair it with the Sakura body care and mists for a matching scent.")],
     [("What does the Sakura shower gel smell like?", "Soft and fresh: a milky, slightly green start that turns into sweet cherry blossom and a gentle floral finish."),
      ("Is it vegan?", "It is listed as vegan by Sephora UK."),
      ("How much should I use?", "Only a small amount – the gel expands into a generous foam once you add water.")],
     "done",
     "EAN 8719134155877 = Redcare Pharmacie (200ml). Rituals UK (art. 1115587): gel that turns into silky foam, 91% natural origin, cherry blossom & rice milk, rice + cherry blossom extracts. "
     "Sephora UK (vegan, INCI) + Redcare: milky, green/zesty opening then sweet cherry floral. John Lewis 'floral woody' (1 source) left out. No skin type stated. Supplier gender Women kept.")

# ---------------------------------------------------------------- 2 Rituals Sakura Shimmering Body Spray 150ml
item("8719134194470", "Rituals The Ritual of Sakura Shimmering Body Spray 150ml", R, "Women", "24.99", 5,
     "Body Spray", "150", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral"], "fragrance": ["Floral"]},
     [R, "Women", "Bath & Body", "Body Mist", "Shimmer", "The Ritual of Sakura", "Floral", "Cherry Blossom"],
     ("Rituals Sakura Shimmering Body Spray 150ml | Cherry Blossom",
      "Shop Rituals Sakura Shimmering Body Spray 150ml, a non-sticky shimmer mist scented with cherry blossom and rice milk." + FREE),
     "A radiant shimmer mist that veils the skin in glow and the soft scent of cherry blossom and rice milk.",
     "Rituals The Ritual of Sakura Shimmering Body Spray 150ml is a women's shimmering body mist that gives skin instant radiance with every spritz. "
     "It blends three shades of shimmer so the glow flatters every skin tone, and the non-sticky formula dries quickly to a soft sheen. "
     "Rituals' bestselling Sakura scent of cherry blossom and creamy rice milk lingers on the skin, light and feminine rather than heavy.",
     [SAKURA,
      keys(("Three-tone shimmer", "mineral shimmer pigments blended to suit all skin tones"),
           ("Rice and cherry blossom extracts", "the signature ingredients of the Sakura ritual")),
      how("Shake well before use.", "Spray onto the skin from about 20cm away.", "Let it air dry for a soft, even glow.")],
     [("Brand", R), ("Product Name", "The Ritual of Sakura Shimmering Body Spray"), ("Product Type", "Shimmering body mist"),
      ("Volume", "150ml / 5.1 fl oz"), ("Gender", "Women"), ("Scent Family", "Floral"),
      ("Best For", "Evenings out, parties and summer days when you want a glow")],
     [("Instant glow", "a fine mist of shimmer for radiant shoulders, arms and legs."),
      ("Flatters every skin tone", "three shades of shimmer blend into one natural-looking sheen."),
      ("Non-sticky", "dries quickly, so it feels light on the skin."),
      ("A lovely gift", "the much-loved Sakura scent in a pretty, glowing format.")],
     [("Will the shimmer suit my skin tone?", "Yes – it combines three shades of shimmer so the glow works on all skin tones."),
      ("Does it feel sticky?", "No. The formula is non-sticky; just let it air dry after spraying."),
      ("What does it smell like?", "Soft and floral: Rituals' cherry blossom and rice milk scent, gentle and lightly creamy.")],
     "done",
     "EAN 8719134194470 = Superdrug + Rituals Oman URL. Rituals UK (art. 1119447), John Lewis, Beauty Bay: instant radiance, 3 shimmer shades for all skin tones, non-sticky, long-lasting scent, cherry blossom & rice milk, "
     "shake, spray ~20cm, air dry. Rice + cherry blossom extracts, mica/TiO2/iron oxides (Rituals OM, Beauty Bay). Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Sol de Janeiro Beija Flor Elasti-Cream 240ml
item("0810912032200", "Sol de Janeiro Beija Flor Elasti-Cream 240ml", SDJ, "Women", "43.49", 5,
     "Body Cream", "240", "ml", "body-lotion", GPC["skin-care"], CREAM,
     [SDJ, "Women", "Bath & Body", "Body Cream", "Beija Flor", "Cheirosa 68", "Firming", "Fruity", "Floral"],
     ("Sol de Janeiro Beija Flor Elasti-Cream 240ml | Body Cream",
      "Shop Sol de Janeiro Beija Flor Elasti-Cream 240ml, a rich body cream with cacay oil and squalane that helps skin look firmer." + FREE),
     "A rich, bouncy body cream that helps skin look firmer and smoother, wrapped in juicy dragonfruit, jasmine and vanilla.",
     "Sol de Janeiro Beija Flor Elasti-Cream 240ml is a women's moisture-rich body cream made to support the skin's elasticity and improve the look of crepey skin, including on the chest. "
     "Cacay oil, a natural retinol alternative, encourages smoother-looking skin, while plant squalane and plant-based collagen help it feel plump and supple with 24-hour moisture. "
     "It is scented with Cheirosa '68: pink dragonfruit up front, a heart of Brazilian jasmine and a soft finish of sheer vanilla.",
     [notes(("Top", "Pink Dragonfruit"), ("Heart", "Brazilian Jasmine"), ("Base", "Sheer Vanilla")),
      keys(("Cacay oil", "a gentle, natural retinol alternative that supports cell turnover"),
           ("Plant squalane", "locks in moisture for soft, supple skin"),
           ("Plant-based collagen", "helps skin feel bouncy and firm")),
      how("Warm a generous amount between your hands.", "Massage into the body in circular motions, twice daily.",
          "Can also be used on the neck and chest. For the body, not the face.")],
     [("Brand", SDJ), ("Product Name", "Beija Flor Elasti-Cream"), ("Product Type", "Firming body cream"),
      ("Volume", "240ml / 8.1 fl oz"), ("Gender", "Women"), ("Scent", "Cheirosa '68 – fruity floral"),
      ("Best For", "Daily body care, all year round")],
     [("Firmer-looking skin", "made to support elasticity and smooth the look of crepey skin."),
      ("Retinol alternative", "cacay oil works gently, so it suits everyday use."),
      ("All-day moisture", "24-hour hydration that leaves skin soft and supple."),
      ("Cheirosa '68 scent", "a joyful dragonfruit, jasmine and vanilla blend that lingers on the skin.")],
     [("Does it contain retinol?", "No. It uses cacay oil, described as a natural retinol alternative, to support smoother-looking skin."),
      ("Can I use it on my chest and neck?", "Yes – it is made to improve the look of crepey skin, including on the chest. It is not for the face."),
      ("What does Cheirosa '68 smell like?", "Fruity and floral: juicy pink dragonfruit, Brazilian jasmine and a soft veil of sheer vanilla.")],
     "done",
     "Brand (soldejaneiro.com, 240ml/8.1 fl oz) + Sephora UK 240ml: elasticity, crepey skin incl. chest, 24h moisture, cacay oil (retinol alternative), squalane; plant collagen (Sephora UK + Space NK). "
     "Notes: only pink dragonfruit / Brazilian jasmine / sheer vanilla agreed by 2 sources (brand also lists lychee, ocean air, hibiscus, sun musk). "
     "EAN: Space NK shows 8109120322008 (same code, their format) – no page shows 0810912032200 exactly. Supplier gender Women kept.")

# ---------------------------------------------------------------- 4 Sol de Janeiro Body Badalada Lotion 400ml
item("0810912037472", "Sol de Janeiro Body Badalada Vitamin-Infused Body Lotion 400ml", SDJ, "Women", "28.49", 5,
     "Body Lotion", "400", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Lotion"]},
     [SDJ, "Women", "Bath & Body", "Body Lotion", "Body Badalada", "Cheirosa 62", "Hydrating", "Gourmand"],
     ("Sol de Janeiro Body Badalada Body Lotion 400ml | Cheirosa 62",
      "Shop Sol de Janeiro Body Badalada Vitamin-Infused Body Lotion 400ml, a light lotion with hyaluronic acid and Brazil nut oil." + FREE),
     "A weightless, second-skin lotion that drenches the body in moisture and the cult pistachio and salted caramel of Cheirosa '62.",
     "Sol de Janeiro Body Badalada Vitamin-Infused Body Lotion 400ml is a women's body lotion with a lightweight, fast-absorbing texture that melts in to a non-sticky, second-skin finish. "
     "Hyaluronic acid, Brazil nut oil and prickly pear extract give 24-hour hydration and leave skin soft and soothed. "
     "It carries Cheirosa '62, the brand's signature scent: pistachio and almond on top, heliotrope and jasmine in the heart, and a warm base of vanilla, salted caramel and sandalwood.",
     [C62,
      keys(("Hyaluronic acid", "a blend that draws in and holds moisture"),
           ("Brazil nut oil", "nourishes and softens"),
           ("Prickly pear extract", "helps soothe and hydrate the skin")),
      how("Massage generously into clean skin.", "Use circular motions over the bum, legs, tummy and arms.",
          "Use daily, after showering. Contains nut oil.")],
     [("Brand", SDJ), ("Product Name", "Body Badalada Vitamin-Infused Body Lotion"), ("Product Type", "Hydrating body lotion"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Scent", "Cheirosa '62 – warm gourmand"), ("Best For", "Everyday hydration, all year round")],
     [("Second-skin feel", "light, fast-absorbing and never sticky."),
      ("24-hour hydration", "hyaluronic acid and Brazil nut oil keep skin soft all day."),
      ("The famous Cheirosa '62", "the warm pistachio and salted caramel scent fans love."),
      ("Generous 400ml bottle", "plenty for daily, all-over use.")],
     [("Is it the same scent as Brazilian Bum Bum Cream?", "Yes – both are scented with Cheirosa '62, so they layer together perfectly."),
      ("Is it heavy or greasy?", "No. It is lightweight and fast-absorbing with a weightless, non-sticky finish."),
      ("Which skin types is it for?", "It is suitable for all skin types. It contains Brazil nut oil, so avoid it if you have a nut allergy.")],
     "done",
     "EAN 0810912037472 = Superdrug Marketplace 400ml (no longer available there). Sephora UK + Notino + Cult Beauty: lightweight, fast-absorbing, second-skin, 24h hydration, non-sticky; hyaluronic acid, Brazil nut oil, prickly pear. "
     "Cheirosa '62 tiers agreed by Sephora UK + Notino. All skin types (Notino, Superdrug). Brand product page not reachable. Superdrug's murumuru/cupuaçu text contradicts others – ignored. Supplier gender Women kept.")

# ---------------------------------------------------------------- 5 Sol de Janeiro Bom Dia Bright Body Cream 240ml
item("0851604006697", "Sol de Janeiro Bom Dia Bright Body Cream 240ml", SDJ, "Women", "40.99", 5,
     "Body Cream", "240", "ml", "body-lotion", GPC["skin-care"], CREAM,
     [SDJ, "Women", "Bath & Body", "Body Cream", "Bom Dia Bright", "Cheirosa 40", "Brightening", "Exfoliating"],
     ("Sol de Janeiro Bom Dia Bright Body Cream 240ml | AHA Cream",
      "Shop Sol de Janeiro Bom Dia Bright Body Cream 240ml, a light AHA and vitamin C cream that smooths bumpy skin and evens tone." + FREE),
     "A brightening body cream that smooths bumpy, uneven skin while it hydrates, scented with juicy plum, jasmine and vanilla woods.",
     "Sol de Janeiro Bom Dia Bright Body Cream 240ml is a women's lightweight body cream that gently exfoliates while it moisturises. "
     "Fruit AHAs from mango and banana retexturise rough, bumpy skin, vitamin C ester visibly brightens and evens tone, and willow bark and cupuaçu butter keep skin comfortable with 24-hour hydration. "
     "It wears the Cheirosa '40 scent – black amber plum and cassis, a heart of jasmine and Brazilian orchid, then vanilla woods and warm musk.",
     [C40,
      keys(("Fruit AHAs (mango and banana)", "gently exfoliate to smooth rough, bumpy texture"),
           ("Vitamin C ester", "visibly brightens and evens skin tone"),
           ("Cupuaçu butter", "softens and hydrates")),
      how("Apply all over the body daily, morning or night.", "For bumpy areas, use twice a day for faster results.",
          "Wait 24 hours after waxing or sugaring, and wear SPF daily as it contains AHAs. Not for the face.")],
     [("Brand", SDJ), ("Product Name", "Bom Dia Bright Body Cream"), ("Product Type", "Exfoliating, brightening body cream"),
      ("Volume", "240ml / 8.1 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry, rough or bumpy skin, including keratosis pilaris"),
      ("Scent", "Cheirosa '40 – fruity floral gourmand"), ("Best For", "Smoothing skin all year, especially before summer")],
     [("Smoother skin", "fruit AHAs work on rough, bumpy texture and 'strawberry skin'."),
      ("Visible glow", "vitamin C ester brightens and evens out tone."),
      ("Hydration too", "24-hour moisture in a light cream."),
      ("Cheirosa '40 scent", "a bright plum and jasmine blend that makes mornings feel sunny.")],
     [("Will it help with strawberry skin or keratosis pilaris?", "It is designed for rough, bumpy skin including keratosis pilaris, and for areas prone to ingrown hairs."),
      ("Do I need sunscreen with it?", "Yes. It contains AHAs, so wear SPF daily while you use it."),
      ("Is this the Bom Dia Bright Cream?", "Yes – it is the 240ml Bom Dia Bright Body Cream, sold by some shops as Bom Dia Body Cream.")],
     "done",
     "Supplier 'Bom Dia Body Cream' = Bom Dia Bright Body Cream: EAN 0851604006697 on Superdrug (no longer available there); Space NK 240ml shows 8516040066972 (same code). "
     "Brand + Lookfantastic + Space NK: fruit AHAs (mango, banana), vitamin C ester, 24h hydration, KP/bumpy skin; willow bark (brand, LF), cupuaçu (Space NK, LF). Cheirosa '40 tiers brand + LF. Supplier gender Women kept.")

# ---------------------------------------------------------------- 6 Sol de Janeiro Bom Dia Bright Body Scrub 220g
item("0810912034778", "Sol de Janeiro Bom Dia Bright Body Scrub 220g", SDJ, "Unisex", "39.49", 5,
     "Body Scrub", "220", "g", "body-scrub", GPC["body-scrub"], {},
     [SDJ, "Unisex", "Bath & Body", "Body Scrub", "Bom Dia Bright", "Cheirosa 40", "Exfoliating", "Brightening"],
     ("Sol de Janeiro Bom Dia Bright Body Scrub 220g | AHA BHA",
      "Shop Sol de Janeiro Bom Dia Bright Body Scrub 220g, a 10% AHA/BHA scrub with crushed passionfruit seeds for smoother skin." + FREE),
     "A resurfacing body scrub that polishes away bumps and dullness, scented with plum, jasmine and vanilla woods.",
     "Sol de Janeiro Bom Dia Bright Body Scrub 220g is a unisex resurfacing scrub that combines chemical and physical exfoliation in one step. "
     "A 10% AHA/BHA complex of glycolic, lactic and salicylic acids clarifies and helps clear clogged pores and ingrown hairs, while crushed maracujá (passionfruit) seeds buff away rough, bumpy texture. "
     "Skin is left smoother, brighter and more even, with the fruity floral Cheirosa '40 scent of black amber plum, jasmine and vanilla woods.",
     [C40,
      keys(("10% AHA/BHA complex", "glycolic and lactic acids with salicylic acid to clarify and smooth"),
           ("Crushed maracujá seeds", "natural physical exfoliation, with no microbeads"),
           ("Fruit extracts", "sugar cane, papaya, mango and pineapple")),
      how("Massage onto damp skin in circular motions for 60 seconds, then rinse.", "Use twice a week.",
          "Avoid the eyes and stop if irritation occurs. Use sunscreen during use and for a week after. For the body only.")],
     [("Brand", SDJ), ("Product Name", "Bom Dia Bright Body Scrub"), ("Product Type", "AHA/BHA resurfacing body scrub"),
      ("Size", "220g / 7.8 oz"), ("Gender", "Unisex"), ("Skin Type", "Bumpy, rough or blemish-prone body skin, including keratosis pilaris"),
      ("Scent", "Cheirosa '40 – fruity floral gourmand"), ("Best For", "Weekly body exfoliation, before shaving season or holidays")],
     [("Two-way exfoliation", "acids and passionfruit seeds work together for smoother skin."),
      ("Clearer-looking skin", "helps with clogged pores, ingrown hairs and 'strawberry skin'."),
      ("Brighter, even tone", "reveals a fresher, more radiant look."),
      ("Vegan, no microbeads", "paraben-free with natural seed exfoliants.")],
     [("How often should I use it?", "Twice a week is enough – massage for about 60 seconds and rinse."),
      ("Can I use it on my face?", "No. It is designed for the body only."),
      ("Is it suitable for bumpy skin or ingrown hairs?", "Yes. It was made for keratosis pilaris, blemish-prone bodies and areas prone to ingrown hairs.")],
     "done",
     "EAN 0810912034778 = Superdrug GTIN. Brand + John Lewis + Lookfantastic: 220g, 10% AHA/BHA (glycolic, lactic, salicylic), crushed maracujá seeds, sugar cane/papaya/mango/pineapple, KP + ingrown hairs, vegan, no microbeads, 60s twice weekly, SPF. "
     "Cheirosa '40 tiers brand + LF. Looks discontinued at UK retailers (out of stock / no longer available). Supplier gender Unisex kept (no source gives a gender).")

# ---------------------------------------------------------------- 7 Sol de Janeiro Bom Dia Bright Body Wash 385ml
item("0810912032682", "Sol de Janeiro Bom Dia Bright Body Wash 385ml", SDJ, "Women", "28.49", 5,
     "Body Wash", "385", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [SDJ, "Women", "Bath & Body", "Body Wash", "Shower Gel", "Bom Dia Bright", "Cheirosa 40", "Exfoliating"],
     ("Sol de Janeiro Bom Dia Bright Body Wash 385ml | AHA BHA",
      "Shop Sol de Janeiro Bom Dia Bright Body Wash 385ml, a clarifying AHA/BHA gel wash that gently exfoliates and brightens skin." + FREE),
     "A clarifying gel body wash that gently exfoliates and brightens, with a juicy plum, jasmine and vanilla woods scent.",
     "Sol de Janeiro Bom Dia Bright Body Wash 385ml is a women's sulphate-free clarifying body wash that exfoliates as it cleanses. "
     "Fruit AHAs from mango and banana, vegan lactic acid and salicylic acid gently lift away dullness and help remove pore-clogging oil, leaving skin visibly brighter and smoother. "
     "The shower fills with Cheirosa '40 – black amber plum and crème de cassis, a heart of jasmine and Brazilian orchid, and a warm trail of vanilla woods and musk.",
     [C40,
      keys(("Fruit AHAs (mango and banana)", "gently exfoliate for a brighter look"),
           ("Salicylic acid", "helps clear pore-clogging oil"),
           ("Vegan lactic acid", "smooths and softens the skin")),
      how("Massage over wet skin for 30–60 seconds.", "Rinse well.", "For the body only; avoid the eyes.")],
     [("Brand", SDJ), ("Product Name", "Bom Dia Bright Clarifying AHA BHA Body Wash"), ("Product Type", "Clarifying gel body wash"),
      ("Volume", "385ml / 13 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Scent", "Cheirosa '40 – fruity floral gourmand"), ("Best For", "Daily showers, all year round")],
     [("Cleanse and exfoliate", "AHAs and BHA brighten skin in an everyday shower."),
      ("Sulphate-free", "a gentle gel that still cleanses deeply."),
      ("Pairs with Bom Dia Bright", "use with the Bom Dia Bright cream and scrub for a full smoothing routine."),
      ("Sunny scent", "Cheirosa '40 makes the morning shower feel bright and fresh.")],
     [("Is it gentle enough for daily use?", "Yes. It is a sulphate-free gel made to gently exfoliate in your everyday shower."),
      ("Can I use it on my face?", "No – it has not been tested on the face, so keep it for the body."),
      ("What does it smell like?", "Fruity and floral with a gourmand warmth: plum and cassis, jasmine and orchid, then vanilla woods and musk.")],
     "done",
     "Superdrug's 385ml listing shows EAN 0810912034693; the supplier stockfile lists BOTH 0810912032682 and 0810912034693 for this item (old + 'New & Improved' version, Harrods INCI differs slightly) – listed under the Clean Variant barcode. "
     "Brand + Lookfantastic: Bom Dia Bright Clarifying AHA BHA Body Wash 385ml/13 fl oz, sulphate-free, fruit AHAs (mango, banana), salicylic + vegan lactic acid, 30–60s then rinse, not tested on face; all skin types (Harrods). "
     "Cheirosa '40 tiers brand + LF. Superdrug 'creamy citrus' text contradicts – ignored. Supplier gender Women kept.")

# ---------------------------------------------------------------- 8 Sol de Janeiro Bum Bum Body Scrub 220g
item("0810912030619", "Sol de Janeiro Bum Bum Body Scrub 220g", SDJ, "Women", "39.49", 5,
     "Body Scrub", "220", "g", "body-scrub", GPC["body-scrub"], {},
     [SDJ, "Women", "Bath & Body", "Body Scrub", "Brazilian Bum Bum", "Cheirosa 62", "Exfoliating", "Gourmand"],
     ("Sol de Janeiro Bum Bum Body Scrub 220g | Cheirosa 62",
      "Shop Sol de Janeiro Bum Bum Body Scrub 220g, an ultra-fine sugar scrub with cupuaçu seeds and coconut oil for soft, smooth skin." + FREE),
     "A fine sugar scrub that polishes and softens with a hint of shimmer, wrapped in pistachio, salted caramel and vanilla.",
     "Sol de Janeiro Bum Bum Body Scrub 220g is a women's gentle, ultra-fine exfoliating scrub that smooths and moisturises in one step. "
     "Sugar crystals and crushed cupuaçu seeds buff away dryness, coconut oil leaves skin soft and nourished, and guaraná – with five times the caffeine of coffee – energises, finishing with a subtle shimmer. "
     "It carries the cult Cheirosa '62 scent: pistachio and almond, heliotrope and jasmine, then a warm base of vanilla, salted caramel and sandalwood.",
     [C62,
      keys(("Sugar crystals and crushed cupuaçu seeds", "ultra-fine exfoliants, with no microbeads"),
           ("Coconut oil", "moisturises as you scrub"),
           ("Guaraná", "an energising Brazilian seed with five times the caffeine of coffee")),
      how("Warm a generous scoop in your hands.", "Apply to wet skin and massage in circular motions, then rinse.",
          "Use 3–4 times a week and follow with Brazilian Bum Bum Cream. Not tested on sensitive skin – patch test first.")],
     [("Brand", SDJ), ("Product Name", "Bum Bum Body Scrub"), ("Product Type", "Sugar body scrub"),
      ("Size", "220g / 7.8 oz"), ("Gender", "Women"), ("Skin Type", "Normal, dry, combination and oily skin"),
      ("Scent", "Cheirosa '62 – warm gourmand"), ("Best For", "Smooth skin before self-tan, holidays and everyday pampering")],
     [("Gentle but effective", "ultra-fine sugar and seeds smooth without feeling harsh."),
      ("Scrub and moisturise", "coconut oil leaves skin soft, not stripped."),
      ("Subtle shimmer", "skin looks polished and glowy after rinsing."),
      ("Signature Cheirosa '62", "the famous Bum Bum scent, perfect under the matching cream.")],
     [("Is it good before fake tan?", "Yes – it smooths the skin, which helps self-tan go on evenly."),
      ("How often can I use it?", "The brand suggests 3–4 times a week, followed by Brazilian Bum Bum Cream."),
      ("Is it suitable for sensitive skin?", "It has not been tested on sensitive skin, so do a patch test first.")],
     "done",
     "Size is 220g, not 220ml as in the supplier name (brand ~7.76 oz, Sephora 7.8 oz / 220g, LF + Harrods 220g) – title uses 220g. EAN matches Space NK US title (8109120306190); Space NK UK shows 8109120340378 = 0810912034037, which the supplier stockfile lists as a second EAN for this item (newer version). "
     "Brand + Sephora + LF: sugar crystals, crushed cupuaçu seeds, coconut oil, guaraná (5x caffeine), subtle shimmer, warm scoop on wet skin, follow with Bum Bum Cream; 3–4x/week + patch test (brand). Cheirosa '62 tiers brand + LF. Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 Sol de Janeiro Brazilian Bum Bum Cream 240ml
item("0810912032019", "Sol de Janeiro Brazilian Bum Bum Cream 240ml", SDJ, "Women", "43.49", 5,
     "Body Cream", "240", "ml", "body-lotion", GPC["skin-care"], CREAM,
     [SDJ, "Women", "Bath & Body", "Body Cream", "Brazilian Bum Bum", "Cheirosa 62", "Firming", "Gourmand"],
     ("Sol de Janeiro Brazilian Bum Bum Cream 240ml | Cheirosa 62",
      "Shop Sol de Janeiro Brazilian Bum Bum Cream 240ml, a fast-absorbing firming body cream with guaraná and cupuaçu butter." + FREE),
     "The cult fast-absorbing body cream that visibly firms and smooths, scented with pistachio, salted caramel and vanilla.",
     "Sol de Janeiro Brazilian Bum Bum Cream 240ml is a women's lightweight, fast-absorbing body cream that visibly firms and tightens while it hydrates for 24 hours. "
     "Guaraná extract, cupuaçu butter, squalane and açaí oil leave skin smooth and radiant, and in a clinical test it reduced the look of cellulite after four weeks of twice-daily use. "
     "Its Cheirosa '62 scent is the brand's signature: pistachio and almond on top, heliotrope and jasmine petals, and a warm base of vanilla, salted caramel and sandalwood.",
     [C62,
      keys(("Guaraná extract", "an energising Brazilian seed that helps skin look firmer"),
           ("Cupuaçu butter", "rich hydration that melts into the skin"),
           ("Squalane and açaí oil", "softness and a healthy-looking glow")),
      how("Massage in circular motions over the bum, legs, tummy and arms.", "Use after every shower for best results.",
          "Not for broken skin. Contains nut oils.")],
     [("Brand", SDJ), ("Product Name", "Brazilian Bum Bum Cream"), ("Product Type", "Firming body cream"),
      ("Volume", "240ml / 8.1 fl oz"), ("Gender", "Women"), ("Scent", "Cheirosa '62 – warm gourmand"),
      ("Best For", "Daily body care, all year round")],
     [("Visibly firmer skin", "clinically tested to improve the look of firmness and cellulite."),
      ("Fast-absorbing", "a light cream that sinks in quickly, so you can dress straight away."),
      ("24-hour hydration", "skin stays soft and radiant all day."),
      ("The iconic scent", "Cheirosa '62 is one of the most loved body scents – a popular gift.")],
     [("What does Bum Bum Cream smell like?", "Warm and addictive: pistachio and almond, soft heliotrope and jasmine, then vanilla, salted caramel and sandalwood."),
      ("Does it really firm the skin?", "In the brand's clinical test of 34 people using it twice daily for four weeks, skin looked firmer and smoother."),
      ("Is it safe if I have a nut allergy?", "It contains nut oils, including Brazil nut oil, so it is not suitable if you are allergic to nuts.")],
     "done",
     "EAN matches Space NK result title (8109120320196, SKU UK200024307). Brand + Space NK: 240ml/8.1 fl oz, lightweight fast-absorbing, visibly firms/tightens, cellulite look, 24h hydration, clinically tested (34 people, 4 weeks twice daily), "
     "guaraná, cupuaçu butter, squalane, açaí oil, coconut + Brazil nut oil, contains nuts; bum/legs/tummy/arms after shower. Cheirosa '62 tiers brand + Space NK. Supplier gender Women kept.")

# ---------------------------------------------------------------- 10 Sol de Janeiro Bum Bum Body Firmeza Oil 100ml
item("0810912033191", "Sol de Janeiro Bum Bum Body Firmeza Oil 100ml", SDJ, "Women", "44.99", 5,
     "Body Oil", "100", "ml", "body-oil", GPC["skin-care"], {},
     [SDJ, "Women", "Bath & Body", "Body Oil", "Brazilian Bum Bum", "Cheirosa 62", "Firming", "Gourmand"],
     ("Sol de Janeiro Bum Bum Body Firmeza Oil 100ml | Firming Oil",
      "Shop Sol de Janeiro Bum Bum Body Firmeza Oil 100ml, a light firming and depuffing body oil with guaraná caffeine and squalane." + FREE),
     "A silky, glow-giving body oil that visibly firms and depuffs, warmed by pistachio, salted caramel and vanilla.",
     "Sol de Janeiro Bum Bum Body Firmeza Oil 100ml is a women's lightweight, nourishing body oil that visibly firms and depuffs without leaving an oily film. "
     "Its Guaraná Caffeine+ Complex works with microalgae extract, Brazilian olive oil, squalane and jojoba oil to improve the look of tone and texture and leave a glowy finish. "
     "It shares the Cheirosa '62 scent of the Bum Bum range – pistachio and almond, heliotrope and jasmine, drying down to vanilla, salted caramel and sandalwood.",
     [C62,
      keys(("Guaraná Caffeine+ Complex", "guaraná, jaboticaba and muira puama to help skin look firmer and less puffy"),
           ("Microalgae extract", "supports smoother-looking skin"),
           ("Brazilian olive oil, squalane and jojoba", "nourish and add glow without greasiness")),
      how("Massage all over the body in circular motions, morning and/or night.",
          "Use after Bum Bum Body Scrub, or under Brazilian Bum Bum Cream for extra glow.",
          "Try a gentle tummy massage when you feel bloated.")],
     [("Brand", SDJ), ("Product Name", "Bum Bum Body Firmeza Oil"), ("Product Type", "Firming and depuffing body oil"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Scent", "Cheirosa '62 – warm gourmand"), ("Best For", "Body massage and summer glow, all year round")],
     [("Firm and depuff", "made to visibly firm skin and reduce the look of puffiness."),
      ("No oily film", "a light oil that absorbs and leaves skin glowing, not greasy."),
      ("Massage ritual", "lovely for a calming tummy or leg massage."),
      ("Layer the Bum Bum range", "works with the Bum Bum scrub and cream in the same Cheirosa '62 scent.")],
     [("Will it leave my skin greasy?", "No. It is lightweight and absorbs without leaving an oily film, just a soft glow."),
      ("Can I use it with Brazilian Bum Bum Cream?", "Yes – apply the oil first and the cream on top, both share the Cheirosa '62 scent."),
      ("Does it help with bloating?", "It is designed to depuff; in a small user test most volunteers said their stomach felt less bloated after massaging it in.")],
     "done",
     "Sephora + Lookfantastic + Harrods + Notino UK: Bum Bum Body Firmeza Oil 100ml, lightweight, no oily film, firms + depuffs, tone/texture, glowy; Guaraná Caffeine+ Complex (guaraná, jaboticaba, muira puama), microalgae, Brazilian olive oil, squalane, jojoba. "
     "Cheirosa '62 (LF; pistachio, salted caramel, vanilla in 3 sources; full tiers Notino = brand '62 tiers). All skin types (Harrods). EAN only seen in Notino image paths. Bloating claim: Sephora (10 volunteers). Supplier gender Women kept.")

write_outputs()
