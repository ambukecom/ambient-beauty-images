import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, tags, seo, hook, opening, blocks, specs, love, faqs,
         status, note, kind="mist", of=(), fr=()):
    if kind == "mist":
        cat, gpc = TAXON["body-mist"], GPC["fragrance"]
        mf = {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": list(of), "fragrance": list(fr)}
    elif kind == "gel":
        cat, gpc = TAXON["body-wash"], GPC["body-wash"]
        mf = {"age-group": ["Adults"], "product-form": ["Gel"], "fragrance": list(fr)}
    else:
        cat, gpc, mf = TAXON["deodorant"], GPC["personal-care"], {}
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=cat,
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))

MIST_HOW = ("How to Use", ul(["Hold about 15–20cm from the body and mist over clean, dry skin.",
                              "Spritz after a bath or shower and refresh through the day as you like.",
                              "Avoid the eyes and any irritated or broken skin."]))
STICK_HOW = ("How to Use", ul(["Twist up a little product and glide evenly over clean, dry underarms.",
                               "Let it settle for a moment before dressing; reapply as needed.",
                               "For external use only. Do not use on broken or irritated skin, and keep out of reach of children."]))
AEROSOL = ["Shake well and hold about 15cm from the body; spray in short bursts.",
           "Avoid the eyes and do not use on broken or irritated skin.",
           "Extremely flammable pressurised container: keep away from heat and flames, protect from sunlight and temperatures above 50°C, and do not pierce or burn, even after use. Use in a well-ventilated area."]

# 1 Britney Spears Island Fantasy Body Mist 235ml
item("0719346630856", "Britney Spears Island Fantasy Body Mist 235ml", "Britney Spears", "Women", "14.99", 5, "Body Mist", "235", "ml",
     ["Britney Spears", "Women", "Bath & Body", "Body Mist", "Island Fantasy", "Fruity Floral"],
     ("Britney Spears Island Fantasy Body Mist 235ml – Women's Fruity Floral",
      "Shop Britney Spears Island Fantasy Body Mist 235ml for women. A tropical fruity floral with watermelon, mandarin, freesia and sugar cane musk."),
     "A sunny, tropical fruity floral – juicy watermelon and mandarin, a bouquet of freesia and jasmine, and a sweet sugar cane finish.",
     "Britney Spears Island Fantasy Body Mist 235ml is a women's fragrance mist carrying Island Fantasy, the holiday-spirited member of the Fantasy family introduced in 2013. "
     "It opens like a fruit platter on the beach – cool watermelon, mandarin, clementine and red berries – then softens into a light floral heart of freesia, jasmine and violet. "
     "The dry-down is soft and skin-close, with musk and a touch of sugar cane sweetness, so the 'island' in the name comes through as sun-warmed fruit and a breezy, carefree feel. "
     "As a mist it is lighter than an Eau de Toilette and made for generous, all-over spritzing.",
     [notes(("Top", "Watermelon, Mandarin, Clementine, Red Berries"), ("Heart", "Freesia, Jasmine, Violet"), ("Base", "Musk, Sugar Cane")), MIST_HOW],
     [("Brand", "Britney Spears"), ("Product Name", "Island Fantasy"), ("Product Type", "Body mist"),
      ("Volume", "235ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Holidays, beach days and casual wear; spring and summer")],
     [("Holiday in a bottle", "watermelon and citrus make it feel instantly bright and summery, even on a grey day."),
      ("Light and easy to wear", "a soft mist you can spray head to toe without it feeling heavy."),
      ("Part of the Fantasy family", "a fresher, fruitier take for anyone who loves the Britney Spears Fantasy range."),
      ("Fun, affordable gift", "a big, colourful bottle that makes a cheerful present for teens and young adults.")],
     [("What does Island Fantasy smell like?", "Juicy and tropical – think chilled watermelon and mandarin slices, a soft floral breeze of freesia and jasmine, then a sweet, musky finish like sun-warmed skin."),
      ("How is it different from the original Fantasy?", "Original Fantasy is sweet and dessert-like with cupcake and white chocolate notes; Island Fantasy is fresher and fruitier, built around watermelon, citrus and light florals."),
      ("When is the best time to wear it?", "It is at its best in warm weather – on holiday, at the beach or for relaxed summer days – and it is light enough to reapply whenever you want a lift.")],
     "done",
     "EAN 0719346630856 matched on divineperfume.uk ('Island Fantasy Body Mist For Women (235ml)'); eBay US same UPC 'Fine Fragrance Mist 8 fl oz'. Size kept to supplier 235ml (8 fl oz = 236ml; divineperfume says both). Notes agreed by all tiers: Parfumo + Osmoz (NST, divineperfume same notes untiered) – Island Fantasy EDT pyramid, no separate mist pyramid published. Fruity floral (Osmoz, NST, Parfumo). 2013 (Parfumo, Osmoz, NST). Pump vs aerosol not confirmed. Women.",
     of=("Fruity", "Floral"), fr=("Fruity", "Floral"))

# 2 Britney Spears Midnight Fantasy Fragrance Mist 236ml
item("0719346635035", "Britney Spears Midnight Fantasy Fragrance Mist 236ml", "Britney Spears", "Women", "16.99", 5, "Body Mist", "236", "ml",
     ["Britney Spears", "Women", "Bath & Body", "Body Mist", "Midnight Fantasy", "Fruity Floral"],
     ("Britney Spears Midnight Fantasy Fragrance Mist 236ml – Women's Fruity",
      "Shop Britney Spears Midnight Fantasy Fragrance Mist 236ml for women. A dark, sweet fruity floral with black cherry, plum, orchid and vanilla."),
     "A darker, dreamier Fantasy – black cherry and plum over night-blooming orchid, wrapped in warm amber and vanilla.",
     "Britney Spears Midnight Fantasy Fragrance Mist 236ml is a women's fragrance mist carrying Midnight Fantasy, the evening sister of the original Fantasy, launched in 2007. "
     "It opens rich and fruity with black cherry, raspberry and plum, then moves into a velvety floral heart of night-blooming orchid, iris and freesia. "
     "As it dries down, amber, soft musk and vanilla add a warm, sweet glow – which is how the 'midnight' in the name is delivered: deeper fruit, softer florals and a cosy, after-dark finish rather than a bright daytime sparkle. "
     "In mist form it is lighter than the Eau de Parfum and easy to wear all over.",
     [notes(("Top", "Black Cherry, Raspberry, Plum"), ("Heart", "Orchid, Iris, Freesia"), ("Base", "Amber, Musk, Vanilla")), MIST_HOW],
     [("Brand", "Britney Spears"), ("Product Name", "Midnight Fantasy"), ("Product Type", "Fragrance mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity"),
      ("Best For", "Evenings out, date nights and parties; autumn and winter")],
     [("Sweet with a dark twist", "black cherry and plum give it more depth than a typical fruity mist."),
      ("Cosy vanilla finish", "warm amber and vanilla make it feel soft and comforting as it settles."),
      ("Layer with the perfume", "matches Midnight Fantasy Eau de Parfum, so it works as a light base or a top-up."),
      ("A crowd-pleasing gift", "a long-time favourite in a generous 236ml bottle at a friendly price.")],
     [("What does Midnight Fantasy smell like?", "Like a bowl of dark berries and sweet plums beside a bunch of soft flowers, finishing warm and vanilla-sweet – fruity and feminine with a slightly mysterious edge."),
      ("Is it different from the original Fantasy?", "Yes. Fantasy is bright and dessert-like with cupcake and white chocolate notes; Midnight Fantasy is darker and fruitier, with black cherry, plum, orchid and vanilla."),
      ("Is it better for day or night?", "It is designed with evenings in mind and suits cooler months best, but as a light mist it is soft enough to wear during the day too.")],
     "done",
     "EAN 0719346635035 matched on eBay UK item 358108128266 ('Midnight Fantasy Fine Fragrance Mist 236ml'); Studio.co.uk sells the 236ml Midnight mist (no EAN). Notes agreed all tiers: Osmoz, Studio (mist page), Tesco (EDP) – Parfumo page ignored (corrupted notes). Floral fruity (Osmoz, Studio, Tesco). Launch 2007 (Osmoz, Studio, Parfumo; Tesco 2006). Pump vs aerosol not confirmed. Women.",
     of=("Fruity", "Floral"), fr=("Fruity", "Floral", "Vanilla"))

# 3 Britney Spears Prerogative Fragrance Body Mist 236ml
item("0719346233439", "Britney Spears Prerogative Fragrance Mist 236ml", "Britney Spears", "Unisex", "15.49", 5, "Body Mist", "236", "ml",
     ["Britney Spears", "Unisex", "Bath & Body", "Body Mist", "Prerogative", "Woody Amber"],
     ("Britney Spears Prerogative Fragrance Mist 236ml – Unisex Woody Amber",
      "Shop Britney Spears Prerogative Fragrance Mist 236ml, a unisex body mist. Apricot, goji berry and pink pepper over coffee, sandalwood and amber."),
     "A bold, gender-free scent – juicy apricot and pink pepper, a shot of espresso, and a smooth sandalwood and amber base.",
     "Britney Spears Prerogative Fragrance Mist 236ml is a unisex body mist carrying Prerogative, the gender-neutral fragrance Britney launched in 2018 as a scent for everyone. "
     "It opens with a fruity, slightly spicy sparkle of apricot nectar, goji berry and pink pepper, then turns intriguing as roasted coffee meets the creamy, unusual floral of red calla lily. "
     "The dry-down is warm and smooth – sandalwood and amber – with a hint of saffron, giving a sweet woody finish that sits easily on anyone's skin. "
     "As a mist it is lighter than a perfume and easy to spray all over.",
     [notes(("Top", "Apricot, Goji Berry, Pink Pepper"), ("Heart", "Coffee, Red Calla Lily"), ("Base", "Sandalwood, Amber")), MIST_HOW],
     [("Brand", "Britney Spears"), ("Product Name", "Prerogative"), ("Product Type", "Fragrance mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Woody · Amber · Fruity"),
      ("Best For", "Everyday wear, casual nights out and sharing; autumn and winter")],
     [("Made for everyone", "a genuinely shareable scent, designed from the start to be gender-neutral."),
      ("Unexpected coffee heart", "the espresso note gives a modern, moreish twist on a fruity fragrance."),
      ("Warm, smooth finish", "sandalwood and amber leave a soft, cosy trail that is never sharp."),
      ("Generous and great value", "a large 236ml mist to spritz freely, or to give as an easy present.")],
     [("What does Prerogative smell like?", "Fruity and warm – ripe apricot with a peppery kick, then a rich espresso note softened by flowers, settling into creamy sandalwood and amber."),
      ("Can both men and women wear it?", "Yes. Prerogative was launched as a unisex fragrance, and its coffee, pepper and woody notes balance the fruit so it suits anyone."),
      ("Is it the same as Prerogative Ego?", "No. Prerogative Ego is a separate flanker with its own scent; this mist is the original Prerogative fragrance.")],
     "done",
     "EAN 0719346233439 matched on brandedhousehold.co.uk ('Prerogative Fragrance Mist 236ml For Women') + luxeperfumes.co.uk (SKU 719346233439). Notes agreed: top apricot, goji, pink pepper (Parfumo, Luxe, Ferwer); heart coffee, red calla lily (Parfumo, Luxe); base sandalwood, amber (Parfumo, Luxe, Ferwer). Saffron tier disagrees – mentioned only in the text, not in notes list. Family not agreed (floral-woody / woody oriental / amber) – written 'woody amber'. 2018 (NST, Yahoo/Allure, Luxe). GENDER: supplier Unisex kept = brand positioning (gender-neutral launch); UK retailers (Branded Household, The Range, Luxe) market it for women. Title uses retailer name 'Fragrance Mist' (supplier: 'Fragrance Body Mist'). Unisex.",
     of=("Woody", "Fruity"), fr=("Woody", "Fruity"))

# 5 Brut Attraction Totale All-In-One Hair & Body Shower Gel 500ml
item("8886467049477", "Brut Attraction Totale All-In-One Hair & Body Shower Gel 500ml", "Brut", "Men", "13.99", 5, "Shower Gel", "500", "ml",
     ["Brut", "Men", "Bath & Body", "Shower Gel", "Hair & Body Wash", "Attraction Totale", "2-in-1"],
     ("Brut Attraction Totale Hair & Body Shower Gel 500ml – Men's 2-in-1",
      "Shop Brut Attraction Totale All-In-One Hair & Body Shower Gel 500ml for men. A fresh, fruity 2-in-1 wash with zesty lemon, lime and blackcurrant."),
     "A fresh, fruity 2-in-1 wash for men – zesty lemon, lime and mandarin over a dark blackcurrant base.",
     "Brut Attraction Totale All-In-One Hair & Body Shower Gel 500ml is a men's 2-in-1 wash that cleanses both hair and body in one quick step. "
     "It lathers up with a bright, zesty burst of lemon, lime and mandarin, then settles into a deeper, fruity blackcurrant note with a green edge – a lively, masculine scent that wakes you up in the morning. "
     "It washes away dirt and the day's build-up and leaves you feeling fresh, and the big 500ml bottle keeps the shower routine simple.",
     [notes(("Top", "Lemon, Lime, Mandarin"), ("Base", "Blackcurrant")),
      ("How to Use", ul(["Apply to wet hair and body and work into a lather.", "Rinse thoroughly.",
                         "Avoid contact with the eyes; if this happens, rinse well with water."]))],
     [("Brand", "Brut"), ("Product Name", "Attraction Totale All-In-One Hair & Body Shower Gel"),
      ("Product Type", "2-in-1 hair and body wash"), ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Men"),
      ("Scent", "Fresh · Fruity · Citrus"), ("Best For", "Daily showers, the gym bag and travel; all year")],
     [("One bottle, two jobs", "washes hair and body together, so there is less to carry and less to think about."),
      ("Zesty wake-up scent", "lemon, lime and blackcurrant make the morning shower feel brisk and energising."),
      ("Large 500ml bottle", "lasts well for daily use and is handy to share at home."),
      ("Simple everyday value", "an easy, practical extra for a gift bag or gym kit.")],
     [("What does Attraction Totale smell like?", "Sharp and zesty at first, like freshly cut lemon and lime, then fruitier and a little darker as the blackcurrant comes through."),
      ("Can I use it on my hair?", "Yes. It is an all-in-one formula made to wash both hair and body; just lather and rinse thoroughly."),
      ("Is it suitable for the gym bag?", "Yes. As a 2-in-1 it replaces separate shampoo and shower gel, which makes it handy after sport or when travelling.")],
     "needs-review",
     "needs-review: IMPORT LABELLING – EAN 8886467049477 (888 = GS1 Singapore; Purplle says made in India) matched on aio.lv ('Attraction Totale All-In-One Hair & Body 500 ml') + eBay product 4063616638; Medino + Cosmetify list the UK item. Supplier name omits 'All-In-One Hair & Body' – title uses the pack name. Check the bottle has UK/EU labelling (UK Responsible Person, English ingredients). Scent: top lemon, lime, mandarin; base blackcurrant (Medino, Purplle); galbanum tier disagrees – left out; no heart tier. No INCI found – no ingredient claims. Men. Taxonomy Body Wash.",
     kind="gel", fr=("Citrus", "Fruity"))

# 6 Brut Sport Style Deodorant Spray 200ml
item("8711700634342", "Brut Sport Style Deodorant Spray 200ml", "Brut", "Men", "13.49", 3, "Deodorant Spray", "200", "ml",
     ["Brut", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Sport Style"],
     ("Brut Sport Style Deodorant Spray 200ml – Men's Fresh Body Spray",
      "Shop Brut Sport Style Deodorant Spray 200ml for men. A fresh, energetic body spray with odour protection and a quick-drying, non-sticky finish."),
     "A fresh, sporty men's deodorant spray made for active days – clean, energetic and quick to dry.",
     "Brut Sport Style Deodorant Spray 200ml is a men's aerosol deodorant body spray with the lively, outdoorsy character of the Sport Style fragrance. "
     "It sprays on fresh and clean, helps keep body odour in check and dries quickly without a sticky feel, so it is easy to use before training, after the gym or on the way out the door. "
     "As a deodorant rather than an anti-perspirant, it focuses on keeping you smelling fresh, and the big 200ml can lasts well with regular use.",
     [("How to Use", ul(AEROSOL))],
     [("Brand", "Brut"), ("Product Name", "Sport Style"), ("Product Type", "Deodorant body spray"),
      ("Volume", "200ml"), ("Gender", "Men"), ("Scent", "Fresh · Sporty"),
      ("Best For", "The gym, sport and busy days; all year")],
     [("Built for active days", "a fresh, sporty scent that suits training sessions and busy mornings."),
      ("Quick-drying", "no sticky residue, so you can dress straight away."),
      ("Large 200ml can", "plenty for everyday use at a very friendly price."),
      ("Classic Brut name", "a familiar, dependable choice for the gym bag or a stocking filler.")],
     [("Is it an anti-perspirant?", "No. Sport Style is a deodorant body spray that helps control body odour and leaves a fresh scent; it does not claim to stop sweating."),
      ("Can I spray it all over?", "Yes. It is a body spray, so you can use it on the underarms and body – hold it about 15cm away and use short bursts."),
      ("Is it a good choice for the gym?", "Yes. Its fresh, sporty character and quick-drying finish make it a handy pick-me-up after exercise.")],
     "needs-review",
     "needs-review: SCENT NOTES not confirmed – EAN 8711700634342 matched on Welzo, Galaxus CH, eBay UK ('Deodorant Spray for Men', 200ml). Notes disagree (Medino citrus/woods; Welzo looks like Brut Original pyramid; Parfumo accords citrus/spicy/fruity/woody only) – no notes listed, scent kept general. Deodorant, not antiperspirant (no source says AP). Odour control + long-lasting (Medino, Welzo), quick-drying/no sticky residue (Welzo only). Aerosol warnings = standard UK wording, check the can. Men.",
     kind="deo")

# 7 Calvin Klein CK Free Deodorant Stick 75g
item("3607342020849", "Calvin Klein CK Free Deodorant Stick 75g", "Calvin Klein", "Men", "16.99", 5, "Deodorant Stick", "75", "g",
     ["Calvin Klein", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "CK Free", "Woody Aromatic"],
     ("Calvin Klein CK Free Deodorant Stick 75g – Men's Woody Aromatic",
      "Shop Calvin Klein CK Free Deodorant Stick 75g for men. A woody aromatic deodorant with juniper, star anise, coffee, suede and cedar. Free UK delivery."),
     "A modern woody aromatic for men – juniper and star anise, a suede-and-coffee heart and a dry cedar finish.",
     "Calvin Klein CK Free Deodorant Stick 75g is a men's deodorant stick carrying CK Free, the woody aromatic fragrance Calvin Klein introduced in 2009. "
     "It opens crisp and slightly exotic with jackfruit, juniper berry, wormwood and star anise, then warms into a smooth heart of buchu, coffee, suede and tobacco. "
     "The finish is dry and woody – cedar, oak and patchouli – for a relaxed, easy-going masculine scent. "
     "The stick glides on smoothly without mess, giving long-lasting odour protection that travels well.",
     [notes(("Top", "Jackfruit, Juniper Berry, Wormwood, Star Anise"), ("Heart", "Buchu, Coffee, Suede, Tobacco"), ("Base", "Cedar, Oak, Patchouli")), STICK_HOW],
     [("Brand", "Calvin Klein"), ("Product Name", "CK Free"), ("Product Type", "Deodorant stick"),
      ("Size", "75g"), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic"),
      ("Best For", "Everyday wear, the office and travel; autumn and winter")],
     [("Smooth, mess-free glide", "a solid stick that is quick to apply and easy to pack."),
      ("A grown-up woody scent", "coffee, suede and cedar give it more character than a basic sports deodorant."),
      ("Pairs with the Eau de Toilette", "shares the CK Free fragrance, so it layers neatly with the CK Free EDT."),
      ("Handy add-on gift", "a useful extra for anyone who already wears CK Free.")],
     [("What does CK Free smell like?", "Fresh and herbal to start, with juniper and aniseed, then softer and warmer like suede and a hint of coffee, drying down to clean, dry woods."),
      ("Is it an antiperspirant?", "No. It is a deodorant that gives long-lasting odour protection; it does not claim to stop perspiration."),
      ("Is it good for travel?", "Yes. As a solid stick it is compact, mess-free and easy to carry in a wash bag or gym kit.")],
     "done",
     "EAN 3607342020849 matched on Superdrug (mp-00497422, 75g), Galaxus AT (75 g), eBay UK. Notes all tiers agreed by Parfumo, Notino UK, Lyko (ironwood left out – 2 of 3). Woody aromatic (Notino, Superdrug). 2009 (Parfumo, NST review). Deodorant, odour protection (Galaxus up to 24h, Superdrug long-lasting) – no 24h claim written. Alcohol-free NOT claimed (eBay only). Men.",
     kind="deo")

# 8 Calvin Klein CK One Deodorant Spray 150ml
item("3614225971518", "Calvin Klein CK One Deodorant Spray 150ml", "Calvin Klein", "Unisex", "17.99", 5, "Deodorant Spray", "150", "ml",
     ["Calvin Klein", "Unisex", "Bath & Body", "Deodorant", "Deodorant Spray", "CK One", "Citrus Aromatic"],
     ("Calvin Klein CK One Deodorant Spray 150ml – Unisex Citrus Aromatic",
      "Shop Calvin Klein CK One Deodorant Spray 150ml, a unisex body spray with the clean citrus aromatic CK One scent of bergamot, pineapple and musk."),
     "The iconic clean, shareable scent of CK One – bright bergamot and pineapple, a soft floral heart and a musky, woody finish.",
     "Calvin Klein CK One Deodorant Spray 150ml is a unisex deodorant spray carrying CK One, the fresh citrus aromatic fragrance that redefined shared scents when it launched in 1994. "
     "It opens with a sparkling burst of bergamot, lemon and mandarin lifted by cardamom, pineapple and papaya, then moves into a light, clean floral heart of jasmine, violet, rose, lily-of-the-valley and orris with a touch of nutmeg. "
     "The dry-down is soft and fresh – musk, amber, cedar, sandalwood and oakmoss. "
     "Spray it under the arms or over the body for long-lasting freshness and odour protection.",
     [notes(("Top", "Bergamot, Cardamom, Pineapple, Papaya, Mandarin, Lemon"), ("Heart", "Jasmine, Violet, Rose, Lily-of-the-Valley, Nutmeg, Orris Root"),
            ("Base", "Musk, Amber, Cedar, Sandalwood, Oakmoss")),
      ("How to Use", ul(["Shake well and spray under the arms or over the body from about 15cm.",
                         "Let it dry before dressing, and reapply as needed. Layer with CK One Eau de Toilette for a longer-lasting scent."] + AEROSOL[1:]))],
     [("Brand", "Calvin Klein"), ("Product Name", "CK One"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml"), ("Gender", "Unisex"), ("Fragrance Family", "Citrus · Aromatic"),
      ("Best For", "Everyday wear, the gym and warm days; spring and summer")],
     [("A true unisex classic", "the same clean, easy CK One scent that couples have shared since the 90s."),
      ("Fresh all over", "use it under the arms or as a light body spray."),
      ("Layers with the EDT", "a perfect partner for CK One Eau de Toilette."),
      ("Simple, popular gift", "recognisable, affordable and suits almost anyone.")],
     [("What does CK One smell like?", "Clean and bright, like fresh citrus and a hint of juicy fruit on just-washed skin, with soft flowers and a gentle musky warmth underneath."),
      ("Can men and women both use it?", "Yes. CK One was created as a shared, unisex fragrance, and the deodorant spray is made for everyone."),
      ("Is it an antiperspirant?", "No. It is a deodorant spray that gives long-lasting freshness and odour protection; it does not claim to stop sweating.")],
     "done",
     "EAN 3614225971518 matched on Superdrug ('Calvin Klein One Deo Spray 150ml', mp-00503328), Galaxus AT, OnBuy. 152g weight not confirmed – 150ml only. Notes all tiers agreed by Wikipedia + Scento (OnBuy subset). Citrus aromatic (Wikipedia, Escentual). 1994 (Wikipedia, Scento). Deodorant (Galaxus odour protection), underarms or body (Superdrug). Aerosol warnings standard wording – check can. Unisex (Superdrug, Galaxus, OnBuy).",
     kind="deo")

# 9 Calvin Klein CK One Deodorant Stick 75g
item("0088300108978", "Calvin Klein CK One Deodorant Stick 75g", "Calvin Klein", "Unisex", "16.99", 5, "Deodorant Stick", "75", "g",
     ["Calvin Klein", "Unisex", "Bath & Body", "Deodorant", "Deodorant Stick", "CK One", "Citrus Aromatic"],
     ("Calvin Klein CK One Deodorant Stick 75g – Unisex Citrus Aromatic",
      "Shop Calvin Klein CK One Deodorant Stick 75g, a unisex deodorant stick with the fresh citrus aromatic CK One scent for all-day odour protection."),
     "Clean, fresh and made to share – CK One's sparkling citrus and soft musk in an easy, mess-free stick.",
     "Calvin Klein CK One Deodorant Stick 75g is a unisex deodorant stick carrying CK One, the citrus aromatic fragrance Calvin Klein launched in 1994. "
     "Its scent starts bright with bergamot, lemon, pineapple and papaya, passes through a gentle floral heart of jasmine, violet and lily-of-the-valley, and settles into soft musk, amber and woods. "
     "The stick glides on smoothly, dries quickly without residue and gives long-lasting, all-day odour protection, so you stay fresh from morning to evening.",
     [notes(("Top", "Bergamot, Cardamom, Pineapple, Papaya, Mandarin, Lemon"), ("Heart", "Jasmine, Violet, Rose, Lily-of-the-Valley, Nutmeg, Orris Root"),
            ("Base", "Musk, Amber, Cedar, Sandalwood, Oakmoss")), STICK_HOW],
     [("Brand", "Calvin Klein"), ("Product Name", "CK One"), ("Product Type", "Deodorant stick"),
      ("Size", "75g"), ("Gender", "Unisex"), ("Fragrance Family", "Citrus · Aromatic"),
      ("Best For", "Everyday wear, work and travel; all year")],
     [("No residue", "a smooth stick that dries quickly, so it is easy to dress straight after."),
      ("All-day freshness", "long-lasting odour protection with the clean CK One scent."),
      ("Shared by design", "one deodorant the whole household can use."),
      ("Travel-friendly", "a solid stick with no spray or spills – ideal for the wash bag.")],
     [("What does the CK One deodorant stick smell like?", "Fresh and clean, like a squeeze of citrus with a hint of tropical fruit, softening to light flowers and warm musk – the same easy scent as CK One Eau de Toilette."),
      ("Is it suitable for men and women?", "Yes. CK One is a unisex fragrance, and this stick is made for anyone."),
      ("Will it stop me sweating?", "It is a deodorant, not an antiperspirant: it keeps odour away and you smelling fresh, but it does not claim to block sweat.")],
     "done",
     "EAN 0088300108978 matched on eBay UK ('75 g') + Rossmann DE (barcode in URL, 75 ml). Supplier says 75ml; UK retailers (Superdrug, John Lewis, Escentual) sell it as 75g – title uses 75g, check pack. Notes = CK One pyramid (Wikipedia + Scento all tiers; Escentual stick page matches top). 1994. Deodorant, long-lasting odour protection (Superdrug, Escentual), no residue/quick-drying (Superdrug). Alcohol-free NOT claimed (Escentual INCI has no alcohol but no 2-source claim). Unisex (Escentual, Rossmann).",
     kind="deo")

# 10 Calvin Klein Euphoria Men Deodorant Stick 75g
item("0088300178445", "Calvin Klein Euphoria Men Deodorant Stick 75g", "Calvin Klein", "Men", "17.49", 5, "Deodorant Stick", "75", "g",
     ["Calvin Klein", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Euphoria Men", "Alcohol-Free"],
     ("Calvin Klein Euphoria Men Deodorant Stick 75g – Alcohol-Free Woody",
      "Shop Calvin Klein Euphoria Men Deodorant Stick 75g. An alcohol-free men's deodorant with warm pepper, ginger, sage, amber, patchouli and suede."),
     "A warm, spicy-woody men's deodorant – pepper and ginger, aromatic sage and a smooth amber, patchouli and suede finish.",
     "Calvin Klein Euphoria Men Deodorant Stick 75g is an alcohol-free men's deodorant stick carrying Euphoria Men, the woody aromatic fragrance Calvin Klein introduced in 2006. "
     "It opens with a spicy kick of pepper and ginger, then turns aromatic and green with sage, black basil and cedar leaf. "
     "The dry-down is sensual and warm – amber, patchouli and soft suede – which is where the 'euphoria' comes in: a confident, magnetic finish rather than a sharp sporty one. "
     "The stick goes on without residue and keeps you feeling fresh all day.",
     [notes(("Top", "Pepper, Ginger"), ("Heart", "Sage, Black Basil, Cedar Leaf"), ("Base", "Amber, Patchouli, Suede")), STICK_HOW],
     [("Brand", "Calvin Klein"), ("Product Name", "Euphoria Men"), ("Product Type", "Deodorant stick (alcohol-free)"),
      ("Size", "75g"), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic"),
      ("Best For", "Evenings, dates and the office; autumn and winter")],
     [("Alcohol-free formula", "a gentler choice that glides on without residue."),
      ("Warm and magnetic", "spice, suede and amber give it a sophisticated, evening-ready feel."),
      ("Matches the Eau de Toilette", "layer it with Euphoria Men EDT for a longer-lasting scent."),
      ("Easy gift", "a practical, recognisable present for anyone who wears Euphoria Men.")],
     [("What does Euphoria Men smell like?", "Spicy and warm – cracked pepper and ginger, then herbal sage, finishing with smooth, slightly leathery suede and amber."),
      ("Is this the men's or women's Euphoria?", "It is Euphoria Men, the masculine version. The women's Euphoria is a separate fragrance with its own deodorant."),
      ("Is it suitable for sensitive underarms?", "It is alcohol-free and goes on without residue, which many people find gentler. If your skin is very sensitive, patch test first and stop using it if irritation occurs.")],
     "done",
     "EAN 0088300178445 = Euphoria MEN (eBay DE 'Euphoria Men Deodorant Stick 75 ml'; Walmart, Best Buy CA, eBay US 'for Men 2.6 oz'). Supplier name 'Euphoria Deodorant Stick 75ml' – title adds 'Men' and uses UK size 75g (Superdrug, Escentual 'Euphoria Men Deodorant Stick (Alcohol Free) 75g'). Alcohol-free: Superdrug, Escentual, Walmart. Notes agreed all tiers: Parfumo, Notino UK, Superdrug (4th base redwood/rosewood disagree – left out; rain/sudachi untiered – left out). Woody aromatic (Notino, Escentual). 2006 (Parfumo, Notino). Men.",
     kind="deo")

write_outputs(".")
