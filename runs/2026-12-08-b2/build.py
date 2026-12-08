import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note, vendor="Elizabeth Arden"):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def ki(*pairs): return ("Key Ingredients", ul([f"<strong>{a}:</strong> {b}" for a, b in pairs]))
def how(*steps): return ("How to Use", ul(list(steps)))
CREAM = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]})
EA = "Elizabeth Arden"
CAUTION = "For external use only. Avoid contact with the eyes and stop using if irritation occurs."
HD_HOW = how("Apply daily, or whenever skin feels dry, all over the body.",
             "Massage in with upward circular strokes until absorbed, paying extra attention to dry areas.",
             CAUTION)

# 1 Eight Hour Cream Intensive Moisturising Body Treatment 200ml
item("0085805055097", "Elizabeth Arden Eight Hour Cream Intensive Moisturising Body Treatment 200ml", "Women", "22.99", 5,
     "Body Cream", "200", "ml", *CREAM,
     [EA, "Women", "Bath & Body", "Body Cream", "Eight Hour", "Dry Skin", "Shea Butter"],
     ("Elizabeth Arden Eight Hour Cream Intensive Body Treatment 200ml",
      "Shop Elizabeth Arden Eight Hour Cream Intensive Moisturising Body Treatment 200ml. Rich body care with shea butter for dry skin. Free UK delivery over £40."),
     "The famous Eight Hour comfort for your whole body – a rich, fast-absorbing cream with shea butter, glycerin and hyaluronic acid for dry, flaky skin.",
     "Elizabeth Arden Eight Hour Cream Intensive Moisturising Body Treatment 200ml is a women's body cream that brings the brand's best-known skin-saver to arms, legs and everywhere in between. "
     "It is an intensely moisturising cream that Elizabeth Arden says saturates deeply, helps reverse dryness and flaking and leaves skin soft and smooth for eight hours. "
     "Despite its richness it is fast-absorbing, so it suits rough spots such as elbows, knees and heels as well as daily all-over use. "
     "It is clinically, dermatologist and allergy-tested.",
     [ki(("Shea butter", "a rich, softening butter that helps nourish very dry skin."),
         ("Glycerin", "a humectant that draws moisture into the skin."),
         ("Hyaluronic acid (sodium hyaluronate)", "helps skin hold on to moisture for a plumper, smoother feel."),
         ("Vitamin E", "a conditioning antioxidant listed in the formula.")),
      ("Suitable For", "<p>Dry and dryness-prone skin, including rough, flaky areas. The cream is lightly fragranced, so patch-test first if you are sensitive to perfumed products.</p>"),
      how("Smooth generously over the body after a bath or shower, daily or as often as needed.",
          "Give extra attention to dry areas such as elbows, knees and heels.", CAUTION)],
     [("Brand", EA), ("Product Name", "Eight Hour Cream Intensive Moisturising Body Treatment"), ("Product Type", "Body cream"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry and dryness-prone skin"),
      ("Texture", "Rich but fast-absorbing cream"), ("Best For", "Daily body care, rough patches and winter-dry skin; all year round")],
     [("Eight Hour, head to toe", "the cult Eight Hour name in a body cream made for large areas of dry skin."),
      ("Visible results", "in Elizabeth Arden's own two-week study, 98% of users saw improved signs of dryness and cracking."),
      ("Rich yet quick", "a cushiony cream that sinks in fast, so you are not left feeling sticky."),
      ("A trusted gift", "a practical treat for anyone who already loves the original Eight Hour Cream.")],
     [("Is this the same as the original Eight Hour Cream?", "No. The original Eight Hour Cream Skin Protectant is a thick, multi-purpose balm in a small tube. This is a body treatment from the same family – a softer cream in a larger size, made for spreading over arms, legs and the whole body."),
      ("Will it help with flaky, cracked skin?", "That is what it is designed for. Elizabeth Arden says it helps reverse dryness and flaking, and in the brand's two-week study 98% of users saw improved signs of dryness and cracking."),
      ("Does it feel greasy?", "It is rich, but it is described as fast-absorbing, so it settles into the skin rather than sitting on top. Use a little more on very dry patches and less on areas that need only light moisture.")],
     "done",
     "Name/200ml confirmed by elizabetharden.co.uk, LookFantastic, John Lewis, Escentual. EAN not found on any web page (EA prefix 085805 consistent) – check box barcode on photos. Claims quoted from brand (saturates deeply, reverses dryness/flaking, soft and smooth for eight hours, 98% study, clinically/dermatologist/allergy-tested). Ingredients shea, glycerin, sodium hyaluronate (brand+LF+Escentual), vit E (LF+Escentual). Petrolatum NOT claimed (Escentual copy only). Contains parfum; no scent notes published. Retailers don't gender it; supplier Women kept. Taxonomy body lotion/moisturiser.")

# 2 Green Tea Citron Freesia Honey Drops Body Cream 500ml
item("0085805254490", "Elizabeth Arden Green Tea Citron Freesia Honey Drops Body Cream 500ml", "Unisex", "23.49", 5,
     "Body Cream", "500", "ml", *CREAM,
     [EA, "Unisex", "Bath & Body", "Body Cream", "Green Tea", "Honey Drops", "Citrus Floral"],
     ("Elizabeth Arden Green Tea Citron Freesia Body Cream 500ml – Unisex",
      "Shop Elizabeth Arden Green Tea Citron Freesia Honey Drops Body Cream 500ml. A sparkling citrus floral cream with bergamot and freesia. Free UK delivery."),
     "Sparkling and joyful – a moisture-rich honey-drop body cream scented with bergamot, freesia and a soft, clean musk.",
     "Elizabeth Arden Green Tea Citron Freesia Honey Drops Body Cream 500ml is a unisex body cream from the Green Tea collection, made with real drops of honey for long-lasting moisture and scent. "
     "The fragrance opens bright with bergamot, then turns floral with freesia, reseda and jasmine sambac, "
     "before settling onto a calm base of mate, white birch and musk that stays close to the skin. "
     "The 'citron' in the name is that zesty first impression; the 'freesia' gives it a fresh, airy floral heart. "
     "Shea butter, cocoa butter and aloe help soften, condition and smooth the skin.",
     [notes(("Top", "Bergamot"), ("Heart", "Freesia, Reseda, Jasmine Sambac"), ("Base", "Mate, White Birch, Musk")),
      ki(("Honey drops", "real drops of honey folded into the cream."),
         ("Green tea extract", "the signature ingredient of the Green Tea collection."),
         ("Shea and cocoa butter", "rich butters that help soften and condition dry skin."),
         ("Aloe", "a soothing plant extract that adds a light, comfortable feel.")),
      HD_HOW],
     [("Brand", EA), ("Product Name", "Green Tea Citron Freesia Honey Drops Body Cream"), ("Product Type", "Scented body cream"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Citrus · Floral · Musky"),
      ("Best For", "Fresh, uplifting everyday moisture; spring and summer mornings")],
     [("A bright start to the day", "the brand describes the scent as energising, sparkling and joyful."),
      ("Moisture and scent in one", "a rich cream that leaves skin soft, smooth and lightly fragranced."),
      ("Layer it up", "pair it with the matching Green Tea fragrance for a longer-lasting scent."),
      ("Big 500ml pot", "plenty to use all over, every day.")],
     [("What does Citron Freesia smell like?", "Fresh and sunny: a zesty bergamot opening, a light floral heart of freesia and jasmine, and a clean, softly woody musk underneath."),
      ("Can men use it?", "Yes. It is a unisex body cream, and the citrus-floral scent is fresh rather than sweet, so it suits anyone who likes a clean, bright fragrance."),
      ("What are the honey drops?", "Like the rest of the Honey Drops range, the cream contains real drops of honey, together with green tea extract, shea butter and cocoa butter, to help condition and soften the skin.")],
     "done",
     "Supplier name lacks 'Honey Drops' – official name 'Green Tea Citron Freesia Honey Drops Body Cream' 500ml (elizabetharden.co.uk, Lyko, Sephora UK title). EAN not found online (EA prefix). Notes: only those on brand + Lyko (bergamot; freesia, reseda, jasmine sambac; mate, white birch, musk); brand-only green tea/mandarin/lemongrass/black pepper left out. Ingredients from brand INCI (single source for this variant; same base as other Honey Drops creams). Gender: supplier Unisex kept; retailers give none, matching EDT sold as women's.")

# 3 Green Tea Coconut Breeze Honey Drops Body Cream 500ml
item("0085805260125", "Elizabeth Arden Green Tea Coconut Breeze Honey Drops Body Cream 500ml", "Women", "21.99", 5,
     "Body Cream", "500", "ml", *CREAM,
     [EA, "Women", "Bath & Body", "Body Cream", "Green Tea", "Honey Drops", "Coconut"],
     ("Elizabeth Arden Green Tea Coconut Breeze Body Cream 500ml – Women's",
      "Shop Elizabeth Arden Green Tea Coconut Breeze Honey Drops Body Cream 500ml for women. Salted coconut, green tea and white amber for dry skin."),
     "A holiday breeze for your skin – salted coconut and bergamot over soft green tea, with a warm white amber finish.",
     "Elizabeth Arden Green Tea Coconut Breeze Honey Drops Body Cream 500ml is a women's super-moisturising body cream with green tea, coconut scent and real honey drops. "
     "The coconut comes through straight away as a salty, beachy accord of coconut flesh and shavings, sharpened by coriander seed and bergamot so it never turns sugary. "
     "Green tea and soft florals form the heart, and the scent dries down to white amber, musk and oakmoss. "
     "The cream softens, conditions and pampers dry skin, and is a comforting choice when skin feels tight in winter.",
     [notes(("Top", "Salted Coconut, Coconut Shavings, Coriander Seed, Bergamot"), ("Heart", "Green Tea, Floral Accords"), ("Base", "White Amber, Musk, Oakmoss")),
      ki(("Honey drops", "real honey in the cream to help condition skin."),
         ("Green tea extract", "the signature ingredient of the collection."),
         ("Shea butter", "a rich butter that helps soften dry skin."),
         ("Aloe and calendula", "gentle plant extracts for a comfortable, soothed feel.")),
      HD_HOW],
     [("Brand", EA), ("Product Name", "Green Tea Coconut Breeze Honey Drops Body Cream"), ("Product Type", "Scented body cream"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Gourmand · Fresh · Amber"),
      ("Best For", "Everyday moisture with a summery scent; lovely in winter when skin is dry")],
     [("Coconut without the sugar", "a salty, breezy coconut balanced by green tea, so it smells fresh rather than sweet."),
      ("Soft, pampered skin", "a super-moisturising cream made for dry skin."),
      ("Light, easy texture", "reviewers describe it as lightweight and non-oily."),
      ("Great value size", "a 500ml pot to use generously from shoulders to toes.")],
     [("What does Coconut Breeze smell like?", "Like a sea breeze at a beach café: salted coconut and a twist of citrus first, then soft green tea, finishing warm with white amber and musk."),
      ("Is it a good winter body cream?", "Yes. It is made to soften and condition dry skin, and the sunny coconut scent is a nice reminder of summer on cold days."),
      ("Does it contain coconut oil?", "The coconut is part of the fragrance. The moisturising work is done by honey, shea butter, aloe and green tea extract.")],
     "done",
     "Name/500ml confirmed by elizabetharden.co.uk, LookFantastic, Heinemann. EAN not found online (EA prefix). Notes agreed brand + LookFantastic (floral trade-name accords left out). Ingredients green tea, honey, shea, aloe, calendula, ginkgo (brand + LF); coconut is fragrance only – no coconut oil claim. 'Lightweight, non-oily' from LF reviewers. Gender not stated by retailers; supplier Women kept.")

# 4 Green Tea Honey Drops Body Cream 500ml
item("0085805071387", "Elizabeth Arden Green Tea Honey Drops Body Cream 500ml", "Women", "21.49", 5,
     "Body Cream", "500", "ml", *CREAM,
     [EA, "Women", "Bath & Body", "Body Cream", "Green Tea", "Honey Drops", "Dry Skin"],
     ("Elizabeth Arden Green Tea Honey Drops Body Cream 500ml – Women's",
      "Shop Elizabeth Arden Green Tea Honey Drops Body Cream 500ml for women. A rich body cream with real honey and green tea extract for dry skin."),
     "The original Green Tea scent in a rich body cream – fresh, green and lightly citrus, with real honey drops for soft skin.",
     "Elizabeth Arden Green Tea Honey Drops Body Cream 500ml is a women's all-over body cream for dry skin, made with real honey and green tea extract to condition and nourish. "
     "It carries the original Green Tea fragrance: a fresh, green scent with a bright citrus lift that feels clean and calming rather than heavy. "
     "The cream drenches skin in moisture and helps lock it in, leaving it silky smooth and delicately scented. "
     "Apply it before your fragrance to help the scent last.",
     [ki(("Honey drops", "real honey to help condition and comfort dry skin."),
         ("Green tea extract", "the ingredient at the heart of the original Green Tea collection.")),
      ("Scent", "<p>Fresh, green and lightly citrus – the classic Elizabeth Arden Green Tea character.</p>"),
      how("Massage onto skin morning and night, paying attention to dry areas.",
          "Apply before spraying your fragrance to help it last longer.", CAUTION)],
     [("Brand", EA), ("Product Name", "Green Tea Honey Drops Body Cream"), ("Product Type", "Scented body cream"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry skin"),
      ("Fragrance Family", "Green · Fresh · Citrus"), ("Best For", "Everyday all-over moisture; all year round")],
     [("A modern classic", "the much-loved original Green Tea scent in a body cream."),
      ("Calm, comfortable skin", "made to condition and soothe dry skin, leaving it silky smooth."),
      ("Fragrance-friendly", "a moisturised base helps your perfume last, so it is a good first step before scent."),
      ("Super-size pot", "500ml for generous daily use.")],
     [("What does the original Green Tea smell like?", "Clean and refreshing: a green, tea-like freshness with a bright citrus edge that stays soft and easy to wear."),
      ("Is it suitable for dry skin?", "Yes. It is made for dry skin, with real honey and green tea extract to condition and nourish."),
      ("Can I wear it with other perfumes?", "Yes. The scent is light, and the brand suggests applying the cream before your fragrance to help it last.")],
     "needs-review",
     "Name/500ml confirmed by Boots, Escentual, LookFantastic ('Super Size'), Tesco. EAN not found online (EA prefix). Ingredients honey + green tea extract (3 sources); fuller INCI single-source, not listed. Scent notes CONFLICT (Boots: lemon, musk, amber; Escentual: jasmine, rhubarb, citrus) – no notes pyramid, kept general (green, fresh, citrus): needs-review. Boots markets as feminine; supplier Women kept.")

# 5 Green Tea Lychee Lime Honey Drops Body Cream 500ml
item("0085805248758", "Elizabeth Arden Green Tea Lychee Lime Honey Drops Body Cream 500ml", "Women", "23.49", 5,
     "Body Cream", "500", "ml", *CREAM,
     [EA, "Women", "Bath & Body", "Body Cream", "Green Tea", "Honey Drops", "Fruity Citrus"],
     ("Elizabeth Arden Green Tea Lychee Lime Body Cream 500ml – Women's",
      "Shop Elizabeth Arden Green Tea Lychee Lime Honey Drops Body Cream 500ml for women. A fruity citrus floral cream with lychee, lime and magnolia."),
     "Juicy and refreshing – lychee and lime over a soft floral heart of geranium and magnolia, with a calm green tea finish.",
     "Elizabeth Arden Green Tea Lychee Lime Honey Drops Body Cream 500ml is a women's scented body cream infused with honey to nourish and hydrate the skin. "
     "It opens with sweet, juicy lychee and a sharp squeeze of lime, softens into geranium and creamy magnolia, "
     "and settles onto the gentle green tea that ties the collection together. "
     "Use it after a shower to rehydrate dry, tight-feeling skin and leave it soft and lightly fragranced.",
     [notes(("Top", "Lychee, Lime"), ("Heart", "Geranium"), ("Base", "Magnolia, Green Tea")),
      ki(("Honey", "real honey in the cream to nourish and condition."),
         ("Green tea extract", "the signature extract of the Green Tea range."),
         ("Shea and cocoa butter", "rich butters that help soften dry skin."),
         ("Aloe and calendula", "comforting plant extracts.")),
      how("Apply liberally after showering, or whenever skin needs it.", "Massage in until fully absorbed.", CAUTION)],
     [("Brand", EA), ("Product Name", "Green Tea Lychee Lime Honey Drops Body Cream"), ("Product Type", "Scented body cream"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Citrus · Floral"),
      ("Best For", "Post-shower moisture on warm days; spring and summer")],
     [("Fresh, fruity lift", "lychee and lime make every application feel like a cool drink on a hot day."),
      ("Soft, hydrated skin", "honey pearls and rich butters help relieve dryness and tightness."),
      ("Easy to layer", "the light scent sits nicely under the matching Green Tea fragrance."),
      ("Generous 500ml", "plenty for all-over use.")],
     [("What does Lychee Lime smell like?", "Fruity and zesty: juicy lychee and lime up front, softened by geranium and magnolia, with a light green tea finish."),
      ("Is it good for dry skin?", "Yes. It is designed to hydrate and soften skin that feels dry or tight after showering."),
      ("Is it too sweet?", "No – the lime and green tea keep it fresh, so the lychee reads as juicy rather than sugary.")],
     "done",
     "Name/500ml confirmed by LookFantastic + elizabetharden.co.uk (16.9oz image). EAN not found online (EA prefix). Notes: lychee, lime, geranium, magnolia, green tea agreed by brand + LF (tier of magnolia differs – brand heart, LF base; LF tiers used); brand-only bergamot/water lily/mate left out; origins not used. Ingredients brand INCI + LF. How-to single source (LF). Brand page has copy errors (white tea, lips). Supplier Women kept.")

# 6 Green Tea Strawberry Basil Honey Drops Body Cream 500ml
item("0085805282707", "Elizabeth Arden Green Tea Strawberry Basil Honey Drops Body Cream 500ml", "Women", "23.49", 3,
     "Body Cream", "500", "ml", *CREAM,
     [EA, "Women", "Bath & Body", "Body Cream", "Green Tea", "Honey Drops", "Fruity Fresh"],
     ("Elizabeth Arden Green Tea Strawberry Basil Body Cream 500ml – Women's",
      "Shop Elizabeth Arden Green Tea Strawberry Basil Honey Drops Body Cream 500ml. A fruity-fresh, lightweight body cream with honey and cocoa butter."),
     "Fruity and fresh – sweet strawberry lifted by green basil in an ultra-light body cream with real honey drops.",
     "Elizabeth Arden Green Tea Strawberry Basil Honey Drops Body Cream 500ml is a women's fruity-fresh, ultra-lightweight body cream from the Green Tea collection. "
     "The scent pairs ripe strawberry with uplifting, slightly herbal basil, so it feels bright and refreshing rather than candy-sweet. "
     "Real honey, cocoa butter and green tea extract hydrate, soften and scent the skin, and the brand cites up to 24 hours of hydration in a clinical study. "
     "It melts in quickly after a bath or shower.",
     [ki(("Honey drops", "real drops of honey to help condition skin."),
         ("Cocoa butter", "a rich butter that helps soften and smooth."),
         ("Green tea extract", "the signature extract of the collection."),
         ("Shea butter", "adds extra nourishment for dry skin.")),
      ("Scent", "<p>Fruity and fresh: sweet strawberry with an uplifting green note of basil.</p>"),
      how("Massage generously onto clean skin after your shower or bath until the cream melts in completely.",
          "Focus on dry areas, and layer under the matching Green Tea Strawberry Basil fragrance for longer-lasting scent.", CAUTION)],
     [("Brand", EA), ("Product Name", "Green Tea Strawberry Basil Honey Drops Body Cream"), ("Product Type", "Scented body cream"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry skin"),
      ("Fragrance Family", "Fruity · Fresh · Green"), ("Best For", "Light everyday moisture; spring and summer")],
     [("Fruit with a twist", "basil keeps the strawberry fresh and grown-up."),
      ("Featherlight feel", "an ultra-lightweight cream that melts in without heaviness."),
      ("Lasting hydration", "up to 24 hours of hydration according to a clinical study cited by the brand."),
      ("Fun to gift", "a cheerful, generously sized treat for fans of fruity scents.")],
     [("What does Strawberry Basil smell like?", "Like a summer strawberry salad: sweet, juicy strawberry brightened by fresh green basil."),
      ("How long does it moisturise for?", "Elizabeth Arden cites up to 24 hours of hydration, based on a clinical study."),
      ("Is it a face cream?", "No. Despite its rich ingredients, this is a body cream, made to be massaged all over the body after a bath or shower.")],
     "done",
     "Supplier form 'Face Cream' is wrong – it is a body cream (recorded as Body Cream). EAN 0085805282707 matched on elizabetharden.com (UPC 085805282707, 16.9oz) + brand Salsify PIM en-GB (500ml). Claims fruity-fresh, ultra-lightweight, 24h hydration per clinical study (brand, Cosmetify, Primor). Ingredients honey, cocoa butter, green tea (2+), shea (3). Scent strawberry + basil only (white birch brand-only, MoodScentz brand-only – left out). Women.")

# 7 Red Door Body Lotion 200ml
item("0085805251642", "Elizabeth Arden Red Door Body Lotion 200ml", "Women", "23.49", 5,
     "Body Lotion", "200", "ml", *CREAM,
     [EA, "Women", "Bath & Body", "Body Lotion", "Red Door", "Floral", "Perfumed"],
     ("Elizabeth Arden Red Door Body Lotion 200ml – Women's Floral",
      "Shop Elizabeth Arden Red Door Body Lotion 200ml for women. A perfumed lotion with the classic floral scent of rose, jasmine and orange flower."),
     "An elegant, sensuous floral – red rose, jasmine and orange flower in a silky lotion that softens skin as it scents it.",
     "Elizabeth Arden Red Door Body Lotion 200ml is a women's perfumed body lotion carrying the classic Red Door fragrance, inspired by the famous Red Door Salon. "
     "The scent opens fresh and pretty with lily of the valley, freesia and wild violet, blooms into a rich heart of red rose, orange flower, jasmine and ylang-ylang, "
     "and settles on a warm base of sandalwood, honey and oakmoss. "
     "The lotion is made for daily use to smooth and soften the skin, leaving it delicately scented. "
     "Wear it alone or layer it under the Red Door fragrance.",
     [notes(("Top", "Lily of the Valley, Freesia, Wild Violet"), ("Heart", "Red Rose, Orange Flower, Jasmine, Ylang-Ylang"), ("Base", "Oakmoss, Sandalwood, Honey")),
      how("Apply to moist skin straight after a bath or shower.",
          "Smooth all over the body, then add Red Door fragrance if you want a stronger scent.", CAUTION)],
     [("Brand", EA), ("Product Name", "Red Door Body Lotion"), ("Product Type", "Perfumed body lotion"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral"),
      ("Best For", "Evenings, special occasions and autumn–winter wear")],
     [("A true classic", "the elegant Red Door floral, loved since 1989, in a lotion."),
      ("Soft, scented skin", "smooths and softens while leaving a delicate trail of fragrance."),
      ("Builds your scent", "layer it under the eau de toilette for a fuller, longer-lasting fragrance."),
      ("Timeless gift", "a graceful present for anyone who already wears Red Door.")],
     [("What does Red Door smell like?", "A rich, sophisticated bouquet: fresh lily of the valley and violet at first, then a lush heart of red rose and jasmine, settling into soft, honeyed sandalwood."),
      ("Can I use it with the perfume?", "Yes. It is designed to accompany Red Door and can be worn alone or layered with the fragrance and other Red Door body products."),
      ("Is it a good gift for an older relative?", "Red Door is a long-standing classic that many people have worn for years, so the lotion is a thoughtful, familiar gift for a fan of the fragrance.")],
     "done",
     "EAN 85805251642 matched on Galaxus (Red Door Body Lotion 200ml); also US 6.8oz listings. Not on brand UK site now. Notes = official Red Door pyramid (brand UK EDT page, brand .com deodorant page, Macy's lotion page, Tesco); Notino's longer 'oriental floral' list ignored. Description from Tesco/Macy's/FragranceNet. No INCI found – no ingredient claims. How-to Macy's (single source). Women.")

# 8 Red Door Cream Deodorant 43g
item("0085805559502", "Elizabeth Arden Red Door Cream Deodorant 43g", "Women", "17.49", 5,
     "Deodorant Cream", "43", "g", "deodorant", GPC["personal-care"], {},
     [EA, "Women", "Bath & Body", "Deodorant", "Red Door", "Cream Deodorant", "Floral"],
     ("Elizabeth Arden Red Door Cream Deodorant 43g – Women's Floral",
      "Shop Elizabeth Arden Red Door Cream Deodorant 43g for women. A creamy deodorant with the classic Red Door floral of rose, jasmine and honey."),
     "Timeless Red Door elegance for every day – a creamy deodorant scented with red rose, jasmine and warm honeyed woods.",
     "Elizabeth Arden Red Door Cream Deodorant 43g is a women's cream deodorant that carries the glamorous Red Door floral into your daily routine. "
     "The creamy texture leaves you feeling clean and fresh, with the fragrance unfolding from lily of the valley and violet into rose, orange flower and jasmine, "
     "before settling on sandalwood and honey. "
     "It is a gentle way to keep your signature scent with you from morning onwards.",
     [notes(("Top", "Lily of the Valley, Freesia, Wild Violet"), ("Heart", "Red Rose, Orange Flower, Jasmine, Ylang-Ylang"), ("Base", "Oakmoss, Sandalwood, Honey")),
      how("Apply a small amount to clean, dry underarms.",
          "For external use only. Avoid contact with the eyes; do not apply to broken, irritated or damaged skin.",
          "Stop using if irritation occurs. Keep out of reach of children.")],
     [("Brand", EA), ("Product Name", "Red Door Cream Deodorant"), ("Product Type", "Cream deodorant"),
      ("Size", "43g / 1.5 oz"), ("Gender", "Women"), ("Fragrance Family", "Floral"),
      ("Best For", "Daily wear alongside Red Door fragrance; all year round")],
     [("Signature scent, all day", "keeps the Red Door floral with you between sprays."),
      ("Creamy and comfortable", "a smooth cream texture that leaves you feeling clean and fresh."),
      ("Perfect partner", "matches Red Door eau de toilette and body lotion for a coordinated scent."),
      ("Hard-to-find format", "a cream deodorant is a lovely extra for loyal Red Door wearers.")],
     [("What does it smell like?", "Like Red Door itself: a glamorous bouquet of rose, jasmine and orange flower, softened by honey and sandalwood."),
      ("How is a cream deodorant different from a spray?", "It is applied directly to the underarm as a smooth cream rather than sprayed, so there is no mist and it is easy to apply precisely."),
      ("Does it contain aluminium?", "Yes. The ingredient list includes aluminium chlorohydrate, so choose an aluminium-free deodorant if you prefer to avoid it.")],
     "needs-review",
     "EAN 085805559502 matched on elizabetharden.com ('Red Door Cream Deodorant', 1.5 fl oz, sold out; page title tag wrongly says Blue Grass). Macy's lists 'Red Door Cream Deodorant 1.5 oz'. Size: sources give 1.5 oz, supplier 43g (1.5 oz ≈ 43g) – check box. Only one full description source (brand) – needs-review. INCI contains aluminium chlorohydrate; no sweat/hours claims made. Notes = official Red Door pyramid. Taxonomy deodorant (brand calls it deodorant). Women.")

# 9 Sunflowers Fine Fragrance Mist 236ml
item("0085805548780", "Elizabeth Arden Sunflowers Fine Fragrance Mist 236ml", "Women", "16.99", 1,
     "Body Mist", "236", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Fruity", "Floral", "Citrus"], "fragrance": ["Fruity", "Floral", "Citrus"]},
     [EA, "Women", "Bath & Body", "Body Mist", "Sunflowers", "Fruity Floral", "Fine Fragrance Mist"],
     ("Elizabeth Arden Sunflowers Fine Fragrance Mist 236ml – Women's",
      "Shop Elizabeth Arden Sunflowers Fine Fragrance Mist 236ml for women. A sunny fruity floral mist with melon, mandarin, peach, jasmine and rose."),
     "Summer joy in a mist – sparkling melon, mandarin and peach unfolding into rose and jasmine in full bloom.",
     "Elizabeth Arden Sunflowers Fine Fragrance Mist 236ml is a women's all-over body mist of the much-loved Sunflowers scent, a celebration of summer's simplicity and joy. "
     "It opens with sparkling fresh fruits – melon, mandarin, peach and bergamot – then unfolds into a heart of rose, jasmine and osmanthus, "
     "drying down softly to sandalwood, musk and amber. "
     "The mist is lighter than the eau de toilette, so you can spray it generously and refresh during the day.",
     [notes(("Top", "Melon, Mandarin, Peach, Bergamot, Lemon"), ("Heart", "Rose, Jasmine, Osmanthus, Cyclamen"), ("Base", "Sandalwood, Musk, Amber, Oakmoss, Cedar")),
      how("Spray all over the body.", "Re-apply whenever you want a fresh burst of scent.",
          "Contains alcohol: keep away from flames and avoid the eyes.")],
     [("Brand", EA), ("Product Name", "Sunflowers Fine Fragrance Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Citrus"),
      ("Best For", "Sunny days, holidays and casual daytime wear; spring and summer")],
     [("Sunshine in a bottle", "a cheerful fruity floral that feels like a bright summer morning."),
      ("Light and easy", "a softer take on Sunflowers to spray all over without overdoing it."),
      ("A nostalgic favourite", "the classic 1990s scent many people have loved for years."),
      ("Generous size", "236ml to enjoy freely all summer.")],
     [("What does Sunflowers smell like?", "Fresh and happy: juicy melon and citrus with a touch of peach, then a soft floral heart of rose and jasmine, finishing with gentle woods and musk."),
      ("Is it the same scent as Sunflowers eau de toilette?", "It is the Sunflowers scent in a lighter mist, made for spraying all over the body and topping up during the day."),
      ("Is it a good summer fragrance?", "Yes. Its fruity, sunny character is at its best on warm days, holidays and relaxed daytime outings.")],
     "done",
     "Supplier 'Sunflowers Body Mist 235ml' – official 'Sunflowers Fine Fragrance Mist 236ml' (8 fl oz). EAN 0085805548780 matched on brand Salsify PIM en-GB ('Sunflowers Fine Fragrance Mist 236ml'); Tesco + FragranceNet also list it. Size recorded as 236ml (check box). Notes = Sunflowers EDT pyramid agreed by PerfumesClub + Fragrance Direct (not stated for mist specifically). Brand: 'opens with sparkling fresh fruits'. Alcohol denat (Tesco, single source). Women.")

# 10 White Tea Pure Indulgence Body Cream 400ml
item("0085805557355", "Elizabeth Arden White Tea Pure Indulgence Body Cream 400ml", "Women", "23.49", 4,
     "Body Cream", "400", "ml", *CREAM,
     [EA, "Women", "Bath & Body", "Body Cream", "White Tea", "Shea Butter", "Woody Floral Musk"],
     ("Elizabeth Arden White Tea Pure Indulgence Body Cream 400ml – Women's",
      "Shop Elizabeth Arden White Tea Pure Indulgence Body Cream 400ml for women. A lightly scented cream with white tea, shea butter and soft musks."),
     "Calm, clean and comforting – a lightly scented body cream of white tea, soft woods and tranquil musks.",
     "Elizabeth Arden White Tea Pure Indulgence Body Cream 400ml is a women's lightly scented body cream that wraps skin in the serene White Tea fragrance. "
     "Fresh mandarin, clary sage and airy sea notes open the scent, white tea, mate and white iris form its calm heart, "
     "and it settles onto a warm, cosy base of woods, ambrette, tonka and musks. "
     "Shea butter, cocoa butter and antioxidants help soften, moisturise and pamper the skin, making this a little everyday moment of self-care.",
     [notes(("Top", "Mandarin, Clary Sage, Fern, Sea Notes"), ("Heart", "White Tea, Mate, White Iris"), ("Base", "Woods, Ambrette Seed, Tonka Bean, Amber, Musk")),
      ki(("Shea butter", "rich butter that helps soften and moisturise."),
         ("Cocoa butter", "adds a comforting, cushioned feel."),
         ("Aloe", "a soothing plant extract."),
         ("White tea extract", "the signature extract of the White Tea collection.")),
      how("Apply all over the body each day, ideally after a bath or shower.", "Massage in until absorbed.", CAUTION)],
     [("Brand", EA), ("Product Name", "White Tea Pure Indulgence Body Cream"), ("Product Type", "Scented body cream"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Woody · Floral · Musky"),
      ("Best For", "Unwinding in the evening and everyday comfort; all year round")],
     [("A moment of calm", "the soft, clean White Tea scent turns moisturising into a relaxing ritual."),
      ("Soft, pampered skin", "shea and cocoa butter help moisturise and smooth."),
      ("Gentle fragrance", "lightly scented, so it pairs easily with other perfumes or with White Tea eau de toilette."),
      ("Gift-worthy", "an elegant, generous 400ml pot for anyone who loves a clean, cosy scent.")],
     [("What does White Tea smell like?", "Soft and serene: a fresh hint of mandarin and sage, a calm heart of white tea and iris, and a warm, cosy musk finish – clean rather than sweet."),
      ("Is it heavily perfumed?", "No. It is described as lightly scented, so the fragrance is gentle and close to the skin."),
      ("Is it a good gift?", "Yes – the calming scent and generous 400ml size make it a thoughtful pamper present, especially for fans of the White Tea fragrance.")],
     "done",
     "EAN 085805557355 matched on elizabetharden.co.uk ('White Tea Pure Indulgence Body Cream' 400ml). Also M&S, John Lewis, Argos, Macy's 13.5oz. Claims 'lightly scented', 'soften, moisturise and pamper' (brand, Karen Millen, Argos). Ingredients shea, cocoa, aloe, white tea (brand INCI, Karen Millen, Argos). Notes agreed brand + Argos (brand-only Turkish rose, sapucaya left out; origins not used). Sensitive-skin claim (Argos only) not used. Women.")

write_outputs(".")
