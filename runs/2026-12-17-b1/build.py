import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EA, CK, BB, HB, YL = "Elizabeth Arden", "Calvin Klein", "Bobbi Brown", "Hugo Boss", "Yardley"
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 1 Elizabeth Arden Advanced Ceramide Capsules 60
item("Skincare", "0085805574598", "Elizabeth Arden Advanced Ceramide Capsules Daily Youth Restoring Serum – 60 Capsules", EA, "Women", "41.49", 1,
     "Anti-Ageing Serum", "60", "capsules", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [EA, "Women", "Skincare", "Face Serum", "Ceramide Capsules", "Ceramides", "Anti-Ageing", "Skin Barrier"],
     ("Elizabeth Arden Advanced Ceramide Capsules Serum – 60 Capsules",
      "Shop Elizabeth Arden Advanced Ceramide Capsules Daily Youth Restoring Serum, 60 capsules. A ceramide face serum for a smoother, firmer-looking complexion."),
     "A month of morning-and-night ceramide care – 60 sealed capsules of silky serum that help skin look smoother, firmer and more hydrated.",
     "Elizabeth Arden Advanced Ceramide Capsules Daily Youth Restoring Serum is a pack of 60 single-use capsules, the larger size of the brand's bestselling ceramide serum, made for women who want a simple daily anti-ageing step. "
     "Each twist-open capsule holds just enough lightweight serum for the face and neck, kept away from air and light until the moment you use it. "
     "The formula centres on skin-identical ceramides that help reinforce the skin's natural moisture barrier, so the complexion feels comfortable and supple and the look of fine lines and wrinkles is softened over time. "
     "The formula is fragrance-free and preservative-free, and the capsules are biodegradable.",
     [keys(("Ceramides 1, 3 and 6 II", "skin-identical lipids that help strengthen the moisture barrier and keep skin hydrated."),
           ("Cholesterol and phytosphingosine", "barrier lipids that work alongside the ceramides."),
           ("Squalane, vitamin E and tsubaki (camellia) seed oil", "nourishing oils that leave skin soft and smooth."),
           ("Retinyl palmitate", "a vitamin A ester (not retinol) included in the formula.")),
      how("Twist the tab of a capsule around twice to open it.",
          "Squeeze the serum onto your fingertips.",
          "Smooth over freshly cleansed face and neck, morning and evening.",
          "Follow with moisturiser, and SPF in the daytime.")],
     [("Brand", EA), ("Product Name", "Advanced Ceramide Capsules Daily Youth Restoring Serum"), ("Product Type", "Face serum in single-use capsules"),
      ("Quantity", "60 capsules (around a month, used twice daily)"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Best For", "Daily morning and evening anti-ageing care, all year round")],
     [("A full month's supply", "60 capsules cover twice-daily use for around 30 days – better value than the 30-capsule pack."),
      ("Always freshly opened", "the serum stays sealed from air and light until you twist the capsule."),
      ("Kind to most skin", "fragrance-free and preservative-free, with ceramides that support a comfortable, hydrated skin barrier."),
      ("A beauty-bag classic", "the iconic gold capsules make a much-loved gift for skincare fans.")],
     [("How long does a pack of 60 capsules last?", "One capsule covers the face and neck, so using one in the morning and one at night, the pack lasts about a month."),
      ("Does it contain retinol?", "No. It contains retinyl palmitate, a gentler vitamin A ester, alongside ceramides, cholesterol and nourishing oils – it is not a retinol serum."),
      ("Can I use it with my other skincare?", "Yes. Apply it after cleansing and before your moisturiser; in the morning, finish with sunscreen as usual.")],
     "done",
     "EAN 0085805574598 = 60 capsules on Proshop SE + Danaperfumerias + UPCitemdb (model A0123877); 30-cap = 085805197865 (drafted 16/12 b4). Name + 60 caps = John Lewis + Lookfantastic + Sephora UK. "
     "Ceramides 1/3/6 II, cholesterol, phytosphingosine, squalane, retinyl palmitate, tocopherol = Sephora UK + Lookfantastic; tsubaki oil = Lookfantastic + Macy's. Fragrance-free, preservative-free, biodegradable capsules = John Lewis + Proshop. "
     "How to use = Lookfantastic + John Lewis + Sephora UK. All skin types = John Lewis (+ brand page for 30 caps). Clinical % claims not used. "
     "Doubt: non-Gold 60-cap serum shows sold out at Lookfantastic/Macy's/Sephora UK (newer 'Advanced Gold Ceramide' is a different product – check box is not Gold). Gender Women = supplier (retailers list unisex/no gender).")

# ---------------------------------------------------------------- 2 Calvin Klein Eternity for Men Aftershave Lotion 100ml
t = "Calvin Klein Eternity for Men Aftershave Lotion 100ml"
add(cat_name="Fragrances", bc="0088300605538", title=t, vendor=CK, type=TYPE["Men"], gender="Men", cat=TAXON["aftershave"],
    price="27.49", cmp=None, qty=5, tags=[CK, "Men", "Aftershave"],
    seo=("Calvin Klein Eternity for Men Aftershave 100ml – Men's Fougère", "Shop Calvin Klein Eternity for Men Aftershave Lotion 100ml. A classic aromatic fougère with lavender, mandarin, bergamot, sandalwood and vetiver."),
    form="Aftershave Lotion (Splash)", size="100", unit="ml", gpc=GPC["fragrance"], status="done",
    mf={"product-form": ["Liquid"]},
    note="Name/100ml = Escentual ('after shave lotion') + Lookfantastic + Rowlands + Cosmetify ('Aftershave Splash'); EAN 88300605538 = Galaxus ('Eternity Aftershave lotion 100 ml'). Second supplier code 3616306097414 not found anywhere. "
         "Notes = Escentual + Lookfantastic (+ Well.co.uk, TOFS EDT); juniper only 3 of 4 – left out; Rowlands/JustMyLook give a different pyramid – ignored. Aromatic fougère = Rowlands + TOFS. 1989 + Carlos Benaim (Eternity for Men scent) = TOFS + scentadvice. "
         "Tones and softens after shaving = Escentual; layer with EDT = JustMyLook + Cosmetify. Alcohol content unconfirmed – not mentioned. Men = supplier + all sources." + AW,
    desc=std_body(
        "The clean, timeless Eternity for Men signature in an after-shave lotion – crisp lavender and mandarin over warm sandalwood and vetiver.",
        "Calvin Klein Eternity for Men Aftershave Lotion is a 100ml splash-style aftershave for men, carrying the scent of the 1989 classic created by perfumer Carlos Benaim. "
        "Splashed onto the face and neck after shaving, it opens cool and bright with lavender, mandarin, bergamot and lemon. "
        "Coriander, lily and orange blossom bring a soft, clean floral warmth to the heart, before the scent settles into a smooth base of sandalwood, amber, musk and vetiver. "
        "The result is the familiar Eternity character – fresh, aromatic and quietly masculine – as a finishing step that tones and softens freshly shaved skin.",
        [notes(("Top", "Lavender, Mandarin, Bergamot, Lemon"), ("Heart", "Coriander, Lily, Orange Blossom"), ("Base", "Sandalwood, Amber, Musk, Vetiver")),
         how("After shaving, pour a little into your palms.", "Pat gently over the face and neck.", "Wear alone or before Eternity for Men Eau de Toilette.")],
        [("Brand", CK), ("Product Name", "Eternity for Men Aftershave Lotion"), ("Concentration", "Aftershave lotion (splash)"),
         ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fougère"),
         ("Best For", "Daily shaving routine, the office and weekends; all year round")],
        [("A classic you can trust", "Eternity for Men has been a clean, confident signature since 1989."),
         ("Part of the routine", "finishes your shave with a refreshing splash that tones and softens the skin."),
         ("Layers with the EDT", "lighter than the Eau de Toilette, so you can build the scent through the day."),
         ("An easy gift", "a dependable choice for anyone who already wears Eternity for Men.")],
        [("What does Eternity for Men Aftershave smell like?", "Clean and fresh: a cool hit of lavender and citrus, a soft floral middle, then warm, smooth woods and musk – the same character as Eternity for Men Eau de Toilette, but lighter."),
         ("Is this a lotion or a balm?", "It is an aftershave lotion in a splash bottle – a liquid you pour into your hands and pat on after shaving, rather than a cream balm."),
         ("Can I wear it with Eternity for Men Eau de Toilette?", "Yes. It shares the same scent, so using the aftershave first and the Eau de Toilette afterwards gives a fuller, longer-lasting trail.")]))

# ---------------------------------------------------------------- 3 Elizabeth Arden Beauty EDP 100ml
FS("0085805785345", EA, "Elizabeth Arden Beauty Eau de Parfum 100ml", "Women", "100", "22.49", 5,
   [("Top", "Bergamot, Rice Flower, Green Notes"), ("Heart", "Blue Lotus, Ginger Lily, Orchid"), ("Base", "Sandalwood, White Amber, Musk")],
   "Floral · Green", "Everyday wear, the office and daytime occasions; spring and summer",
   "A light, sparkling floral – green bergamot and rice flower, a soft heart of blue lotus and orchid, and a musky sandalwood finish.",
   "Elizabeth Arden Beauty is a 100ml Eau de Parfum for women, launched in 2002 and also sold as ArdenBeauty. "
   "It opens fresh and airy with bergamot, rice flower and crisp green notes. "
   "The heart turns softly floral with blue lotus, ginger lily and orchid, gentle and feminine rather than heady. "
   "As it dries down, sandalwood, white amber and musk give the flowers a smooth, clean warmth that stays close and polished on the skin.",
   [("Effortlessly wearable", "a soft green floral that feels right from morning meetings to dinner."),
    ("Fresh but feminine", "the sparkle of bergamot and green notes balanced by delicate lotus and orchid."),
    ("Great value 100ml", "a generous bottle at an everyday price."),
    ("A gentle gift", "an understated floral for anyone who prefers subtle, elegant scents.")],
   [("What does Elizabeth Arden Beauty smell like?", "Like fresh flowers on a bright morning: green and citrusy at first, then soft lotus, lily and orchid, settling into clean, creamy sandalwood and musk."),
    ("Is Beauty the same as ArdenBeauty?", "Yes – it is the same Elizabeth Arden fragrance from 2002; retailers use both names."),
    ("Is it suitable for the office?", "Yes. It is a light, sparkling floral with a soft musky base, so it is polished and pleasant without being overpowering.")],
   "", "Elizabeth Arden Beauty Eau de Parfum 100ml – Women's Green Floral",
   "Shop Elizabeth Arden Beauty 100ml Eau de Parfum for women. A light green floral with bergamot, blue lotus, orchid, sandalwood and white amber.",
   ["Floral", "Fresh"], ["Floral", "Fresh", "Sandalwood"], "Beauty (ArdenBeauty)", **EDP)
P[-1]["note"] = ("Name/100ml EDP = Escentual (ArdenBeauty, 100ml out of stock) + JustMyLook. EAN 85805785345 only as Sharaf DG 'model number' + Carrefour UAE product code – weak match. "
                 "Notes = Escentual + JustMyLook + Osmoz + scentadvice (lily also on Osmoz/scentadvice – left out). Launch 2002 = JustMyLook + Osmoz + scentadvice; perfumer (scentadvice only) not used. "
                 "Floral green = Osmoz + Sharaf DG (Escentual 'floral'; JustMyLook 'oriental woody' – ignored). Light, sparkling = Escentual; everyday = JustMyLook. Women = supplier + sources." + AW)

# ---------------------------------------------------------------- 4 Elizabeth Arden 5th Avenue EDP 125ml
FS("0085805390600", EA, "Elizabeth Arden 5th Avenue Eau de Parfum 125ml", "Women", "125", "26.49", 5,
   [("Top", "Lilac, Linden Blossom, Magnolia, Lily of the Valley, Mandarin, Bergamot"),
    ("Heart", "Rose, Violet, Ylang-Ylang, Jasmine, Tuberose, Peach, Clove, Nutmeg"),
    ("Base", "Amber, Musk, Sandalwood, Iris, Vanilla")],
   "Floral · Fresh", "Daytime, the office and elegant occasions; spring and summer",
   "A sophisticated, classically feminine floral – lilac and magnolia, a bouquet of rose and tuberose, and a soft amber-vanilla finish.",
   "Elizabeth Arden 5th Avenue is a 125ml Eau de Parfum for women, the house's celebrated 1996 floral inspired by the energy and elegance of New York's most famous avenue. "
   "It opens fresh and springlike with lilac, linden blossom, magnolia and lily of the valley, lifted by mandarin and bergamot. "
   "The heart is a generous floral bouquet of rose, violet, ylang-ylang, jasmine and tuberose, with a touch of peach and a gentle warmth of clove and nutmeg. "
   "It dries down to a smooth, powdery base of amber, musk, sandalwood, iris and vanilla – sweet, delicate and polished.",
   [("A true modern classic", "the original 5th Avenue, loved since 1996 for its refined, feminine character."),
    ("Polished all day", "a fresh floral that moves easily from the office to an elegant lunch or evening out."),
    ("Generous 125ml bottle", "a large size of a signature scent, ideal for everyday wear."),
    ("Timeless gift", "a sophisticated choice for mothers, friends and anyone who loves classic florals.")],
   [("What does 5th Avenue smell like?", "Fresh, sweet and elegant: springtime lilac and magnolia first, then a full bouquet of rose, jasmine and tuberose with a hint of spice, softening into powdery iris, amber and vanilla."),
    ("Is this the original 5th Avenue?", "Yes – this is the original 1996 5th Avenue Eau de Parfum, not 5th Avenue NYC or My 5th Avenue, which are separate fragrances."),
    ("When is 5th Avenue best worn?", "Its fresh floral character suits daytime, work and spring and summer, while the soft amber and vanilla base keeps it elegant for special occasions too.")],
   "", "Elizabeth Arden 5th Avenue Eau de Parfum 125ml – Women's Floral",
   "Shop Elizabeth Arden 5th Avenue 125ml Eau de Parfum for women. A classic fresh floral with lilac, magnolia, rose, tuberose, amber and vanilla.",
   ["Floral", "Fresh"], ["Floral", "Rose", "Jasmine", "Vanilla"], "5th Avenue", volume="125ml / 4.2 fl oz", **EDP)
P[-1]["note"] = ("EAN 0085805390600 = Elizabeth Arden Salsify product sheet (5th Avenue EDP Spray 125ml, SKU A0137470) + Superdrug (no longer available online). Supplier 'Fifth Avenue' – brand spelling '5th Avenue' used. "
                 "Notes = brand sheet + Escentual + Parfumo ('Bulgarian' rose origin dropped per standard). Fresh floral = brand sheet + Parfumo (Escentual/Superdrug 'floral'). Launch 1996 = Parfumo + scentadvice (Ann Gottlieb = developer, not named). "
                 "Sweet, delicate, sophisticated, NY-inspired = brand sheet + Superdrug. Women = supplier + sources." + AW)

# ---------------------------------------------------------------- 5 Elizabeth Arden Green Tea Coconut Breeze EDT 100ml
FS("0085805260101", EA, "Elizabeth Arden Green Tea Coconut Breeze Eau de Toilette 100ml", "Women", "100", "18.99", 5,
   [("Top", "Salted Coconut, Coconut Shavings, Coriander Seed, Bergamot"), ("Heart", "Green Tea Accord, Floral Accords"), ("Base", "White Amber, Musk, Oakmoss")],
   "Citrus · Fresh · Tropical", "Daytime, holidays and warm weather; spring and summer",
   "A breezy, beach-inspired twist on Green Tea – salted coconut and bergamot over fresh green tea and soft white amber.",
   "Elizabeth Arden Green Tea Coconut Breeze is a 100ml Eau de Toilette for women, a 2024 addition to the Green Tea collection that brings a sunny, tropical mood to the signature tea scent. "
   "It opens with salted coconut and coconut shavings, brightened by bergamot and a hint of coriander seed, more sea breeze than suntan lotion. "
   "The heart keeps the familiar fresh green tea accord, softened by airy florals, and the scent dries down to a light, clean base of white amber, musk and oakmoss. "
   "As an Eau de Toilette it is easy and uplifting, made for spritzing freely through the day.",
   [("Holiday in a bottle", "salty coconut and citrus bring a sunny, beachy feel on grey days."),
    ("Light and uplifting", "a fresh Eau de Toilette that never feels heavy."),
    ("A Green Tea with a twist", "the much-loved tea accord made creamier and more tropical."),
    ("Summer gift idea", "a cheerful choice for anyone who loves coconut and fresh scents.")],
   [("Does Green Tea Coconut Breeze smell like suntan lotion?", "Not really – the coconut is salty and airy rather than creamy-sweet, paired with bergamot and green tea for a fresh, breezy beach feel."),
    ("How is it different from the original Green Tea?", "The original is zesty, minty and herbal; Coconut Breeze keeps the green tea heart but adds salted coconut on top for a softer, more tropical scent."),
    ("When should I wear it?", "It is perfect for warm days, holidays and weekends, and lovely any time you want a light, uplifting fragrance.")],
   "", "Elizabeth Arden Green Tea Coconut Breeze EDT 100ml – Women's Citrus",
   "Shop Elizabeth Arden Green Tea Coconut Breeze 100ml Eau de Toilette for women. A breezy citrus scent with salted coconut, bergamot and green tea.",
   ["Citrus", "Fresh", "Fruity"], ["Citrus", "Fresh"], "Green Tea Coconut Breeze", **EDT)
P[-1]["note"] = ("EAN 085805260101 = Elizabeth Arden UK (SKU A0135766, sold out) + aio.lv + Rossmann URL. 100ml EDT = brand + Lookfantastic + Rossmann. "
                 "Notes = brand UK + Lookfantastic + Parfumo + Rossmann; heart also lists captive materials Karmaflor/Mahonial/Petalia – shown as 'Floral Accords'. Launch 2024 = Parfumo + Now Smell This; perfumer (Parfumo only) not used. "
                 "Citrus = brand ('citrus floral fruity') + Lookfantastic; tropical/beach-inspired = brand + Lookfantastic. 100% vegan claim brand-only – not used. Women = supplier + Rossmann/aio/Lyko." + AW)

# ---------------------------------------------------------------- 6 Elizabeth Arden Green Tea EDP 100ml
FS("0085805268848", EA, "Elizabeth Arden Green Tea Eau de Parfum 100ml", "Women", "100", "19.99", 5,
   [("Top", "Caraway, Rhubarb, Lemon, Orange Zest, Bergamot"), ("Heart", "Peppermint, Green Tea, Jasmine, Carnation, Fennel, Celery"), ("Base", "Oakmoss, Musk, Amber")],
   "Citrus · Aromatic · Fresh", "Daytime, the gym bag and warm weather; spring and summer",
   "The original zesty, revitalising Green Tea – sparkling lemon and rhubarb, cool peppermint and green tea, and a soft musky finish.",
   "Elizabeth Arden Green Tea is a 100ml Eau de Parfum for women and the original 1999 Green Tea scent, created by perfumer Francis Kurkdjian. "
   "It opens with a bright, zesty burst of lemon, orange zest and bergamot, sharpened by tart rhubarb and a herbal touch of caraway. "
   "Cool peppermint and the signature green tea accord lead the heart, with jasmine, carnation, fennel and celery adding an unusual green, aromatic freshness. "
   "It settles on a light base of oakmoss, musk and amber, keeping the whole scent clean, energising and easy to wear.",
   [("Instantly refreshing", "a zesty, herbal scent that feels like a cool drink on a warm day."),
    ("An iconic original", "the 1999 Green Tea that started a whole family of fragrances."),
    ("Everyday easy", "light enough to spray freely after the gym, at work or at weekends."),
    ("Great-value gift", "a much-loved classic in a generous 100ml bottle.")],
   [("What does Elizabeth Arden Green Tea smell like?", "Clean, zesty and cooling: citrus and rhubarb at first, then minty green tea with soft herbs and flowers, finishing on light musk and moss – like iced tea on a summer day."),
    ("Is this the original Green Tea?", "Yes – it is the original 1999 Green Tea scent. Some European retailers call this 100ml spray 'Eau Parfumée', while UK retailers sell it as Eau de Parfum."),
    ("Is Green Tea good for summer?", "Very – its zesty, minty freshness is ideal for warm weather, holidays and daytime, though plenty of fans wear it all year round.")],
   "", "Elizabeth Arden Green Tea Eau de Parfum 100ml – Women's Fresh Citrus",
   "Shop Elizabeth Arden Green Tea 100ml Eau de Parfum for women. The zesty original with lemon, rhubarb, peppermint, green tea, musk and amber.",
   ["Citrus", "Aromatic", "Fresh"], ["Citrus", "Fresh"], "Green Tea", **EDP)
P[-1]["note"] = ("EAN 0085805268848 = Superdrug ('Green Tea Eau de Parfum Spray 100ml', no longer online) + Cocooncenter ('Green Tea Eau Parfumée 100ml'); Boots + Lookfantastic sell it as EDP 100ml. Same 1999 Green Tea juice – titled EDP per UK retail; no 'stronger' claim made. "
                 "Notes = Superdrug + Boots + Lookfantastic (identical; Parfumo/Tendance shorter – ignored). Launch 1999 + Francis Kurkdjian = Parfumo + Tendance + scentadvice. Citrus/aromatic/fresh = Boots + Superdrug + Tendance. "
                 "Iced tea on a summer day = Cocooncenter; energising = Superdrug + Boots. Women = supplier + sources." + AW)

# ---------------------------------------------------------------- 7 Bobbi Brown Lip Pencil 1.15g Beige (needs-review)
item("Makeup", "0716170141480", "Bobbi Brown Lip Pencil 1.15g – Beige", BB, "Unisex", "23.49", 3,
     "Lip Pencil", "1.15", "g", "lip-liner", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Lip Liner", "Lip Pencil", "Beige", "Long-Lasting"],
     ("Bobbi Brown Lip Pencil 1.15g – Beige Velvety Lip Liner",
      "Shop Bobbi Brown Lip Pencil 1.15g in Beige. A long-lasting, velvety lip liner that defines lips and stops lipstick feathering. Free UK delivery over £40."),
     "A velvety, long-lasting lip liner in a soft beige – the easy way to sculpt and define your lips.",
     "Bobbi Brown Lip Pencil 1.15g in Beige is a creamy, long-wearing lip liner for everyone, designed to give lips a precise, defined shape. "
     "Its velvety texture glides on smoothly to trace the natural lip line, and it helps keep lipstick and gloss neatly in place so colour does not bleed or feather. "
     "Use it on its own as an all-over neutral lip colour, or layer it under your favourite lipstick or gloss for a fuller, longer-lasting finish.",
     [how("Sharpen to a fine point.", "Follow the natural outline of your lips, before or after lipstick.",
          "For longer wear, fill in the whole lip as a base for lipstick or gloss.")],
     [("Brand", BB), ("Product Name", "Lip Pencil"), ("Shade", "Beige"), ("Product Type", "Lip liner pencil"),
      ("Weight", "1.15g"), ("Gender", "Unisex"), ("Finish", "Velvety"),
      ("Best For", "Defining lips every day and helping lipstick last longer")],
     [("Precise definition", "sculpts and shapes the lips with a smooth, controlled line."),
      ("No more feathering", "helps keep lipstick and gloss exactly where you put it."),
      ("Velvety comfort", "a soft, creamy texture that feels comfortable on the lips."),
      ("Works with everything", "layers beautifully with other lip colours or wears alone.")],
     [("Can I wear Lip Pencil on its own?", "Yes. Fill in the whole lip for a soft, velvety neutral colour, or just line the lips for subtle definition."),
      ("Will it stop my lipstick bleeding?", "That is what it is made for – lining the lips before lipstick helps keep the colour crisp at the edges and stops it feathering."),
      ("What shade is Beige?", "Beige is a soft, neutral lip liner shade. Shades can look different on each skin tone, so it is worth trying it on the lips before a special occasion.")],
     "needs-review",
     "NEEDS REVIEW: shade/barcode – EAN 716170141480 shows 'Lip Pencil #22 Beige 1.15g' on eBay AU + brandedperfume + frenchfragrance (search titles only), but Amazon CA/ES/AE + Walmart title the same code '10 Nude' (Walmart selector says Beige). Please check the pencil. "
     "Beige is no longer in the brand's 12-shade UK range (current size 1g; 1.15g = older fill) – shade not described by the brand, so the colour is kept general. Supplier name 'Long-lasting Velvety Lip Liner' = brand 'Lip Pencil' (tagline 'Velvety lip liner', brand UK) + Notino ('long-lasting lip liner', 1.15g). "
     "Defines/velvety/layers = brand UK; prevents bleeding, long-lasting = Notino; how to use = brand UK. 8-hour claim (Walmart only) and current-formula ingredients not used. Unisex = supplier.")

# ---------------------------------------------------------------- 8 Bobbi Brown Long-Wear Cream Shadow Stick 1.6g Bronze
item("Makeup", "0716170311197", "Bobbi Brown Long-Wear Cream Shadow Stick 1.6g – Bronze", BB, "Unisex", "25.49", 1,
     "Eye Shadow", "1.6", "g", "cream-eyeshadow", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Eyeshadow", "Cream Shadow Stick", "Long-Wear", "Bronze", "Waterproof"],
     ("Bobbi Brown Long-Wear Cream Shadow Stick 1.6g – Bronze",
      "Shop Bobbi Brown Long-Wear Cream Shadow Stick 1.6g in Bronze. A waterproof, crease-resistant cream eyeshadow stick that blends with your fingertips."),
     "Swipe-and-go bronze eyeshadow in a creamy, waterproof stick – warm colour that stays put without creasing.",
     "Bobbi Brown Long-Wear Cream Shadow Stick 1.6g in Bronze is a cream eyeshadow in an easy twist-up stick, made for anyone who wants fast, polished eye colour. "
     "The smooth, creamy formula glides straight onto the lid and blends out with a fingertip – no brush or tugging needed. "
     "Once set, it is waterproof and resists creasing and smudging, so the warm bronze colour keeps looking fresh through long days and nights out. "
     "Wear it as a quick all-over wash of colour, smudge it along the lash line, or use it as a base under powder shadows.",
     [how("Swipe the stick across the eyelid.", "Blend quickly with your fingertips before it sets.",
          "Build up a second layer for more depth, or use it as a base under powder eyeshadow.")],
     [("Brand", BB), ("Product Name", "Long-Wear Cream Shadow Stick"), ("Shade", "Bronze"), ("Product Type", "Cream eyeshadow stick"),
      ("Weight", "1.6g"), ("Gender", "Unisex"), ("Formula", "Waterproof, crease-resistant, long-wear"),
      ("Best For", "Quick everyday eye looks, travel and evenings out; all skin tones")],
     [("Effortless application", "swipe on and blend with your fingers – no brushes required."),
      ("Stays put", "a waterproof, long-wear formula that resists creasing and smudging."),
      ("Warm, flattering colour", "a bronze shade that adds instant warmth and definition to the eyes."),
      ("Perfect for travel", "a slim stick that slips easily into a make-up bag.")],
     [("How do I apply a cream shadow stick?", "Swipe it directly onto the lid, then blend with your fingertips while it is still creamy. It sets quickly, so blend straight away."),
      ("Will it crease on oily lids?", "It is designed to be long-wearing and crease-resistant once set. If your lids are very oily, a thin layer of eye primer underneath can help."),
      ("Can I use it as an eyeshadow base?", "Yes – it works well as a base under powder shadows, intensifying their colour and helping them last longer.")],
     "done",
     "EAN 716170311197 = Bronze on Boozt + Cocopanda search titles (pages blocked/now another shade); brand UK lists shade 'Bronze' (not 'Golden Bronze'); John Lewis 1.6g Bronze in stock. "
     "Finish disputed (Lookfantastic: holiday shimmer shade, 'true light bronze', sold out; John Lewis: 'multi-chrome') – no finish claimed. Waterproof, long-wear, non-creasing, non-smudging, blends with fingertips, no brush = brand UK + John Lewis ('up to 24 hours' brand/JL – hours not used; older copy says 8h). "
     "How to use = brand UK + John Lewis; complements all skin tones = brand. Brand now calls it 'Long-Wear Cream Eyeshadow Stick'. Unisex = supplier (Ounass 'for women').")

# ---------------------------------------------------------------- 9 Hugo Boss Boss Bottled Deodorant Spray 150ml (men)
item("Bath & Body", "0737052355054", "Hugo Boss Boss Bottled Deodorant Spray 150ml", HB, "Men", "18.99", 5,
     "Deodorant Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     [HB, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Boss Bottled", "Woody Spicy"],
     ("Hugo Boss Boss Bottled Deodorant Spray 150ml – Men's Deodorant",
      "Shop Hugo Boss Boss Bottled Deodorant Spray 150ml for men. The iconic woody, spicy Boss Bottled scent with apple, geranium, clove and sandalwood."),
     "The signature Boss Bottled scent in an all-over deodorant spray – crisp apple, warm clove and smooth sandalwood.",
     "Hugo Boss Boss Bottled Deodorant Spray 150ml is a men's perfumed deodorant that carries the scent of BOSS Bottled, one of the brand's best-known fragrances. "
     "It opens with a fresh, fruity apple note, moves into a spicy-floral heart of geranium and clove, and settles on a warm, woody base of sandalwood, cedarwood and vetiver. "
     "Sprayed onto clean underarms, it keeps you smelling fresh and confident, and it makes an easy first layer before the Eau de Toilette.",
     [notes(("Top", "Apple"), ("Heart", "Geranium, Clove"), ("Base", "Sandalwood, Cedarwood, Vetiver")),
      how("Shake well before use.", "Hold the can away from the body and spray onto clean, dry underarms.", "Do not use on broken or irritated skin.")],
     [("Brand", HB), ("Product Name", "BOSS Bottled Deodorant Spray"), ("Product Type", "Perfumed deodorant spray (not an antiperspirant)"),
      ("Volume", "150ml"), ("Gender", "Men"), ("Fragrance Family", "Woody · Spicy · Fruity"),
      ("Best For", "Everyday freshness; layering with BOSS Bottled Eau de Toilette")],
     [("Iconic scent", "the warm, sophisticated BOSS Bottled signature from the first step of your routine."),
      ("Fresh all day", "a light, quick-drying spray for a clean, confident feel."),
      ("Builds your fragrance", "layer it under the Eau de Toilette for a richer, longer-lasting scent."),
      ("Everyday gift", "an easy present or stocking filler for any BOSS Bottled fan.")],
     [("Is Boss Bottled Deodorant Spray an antiperspirant?", "No. It is a perfumed deodorant – it keeps you smelling fresh but contains no aluminium salts, so it is not designed to stop sweating."),
      ("Does it smell like BOSS Bottled Eau de Toilette?", "Yes. It shares the BOSS Bottled character of fresh apple, spicy geranium and clove, and warm woods, so it pairs perfectly with the fragrance."),
      ("Is it suitable for sensitive skin?", "It contains alcohol and fragrance, which can irritate very sensitive skin, so avoid spraying straight after shaving and patch test first if you are unsure.")],
     "done",
     "EAN 0737052355054 = The Perfume Shop + Escentual image file names. Name/150ml deodorant = Hugo Boss UK + The Perfume Shop + Escentual. Notes from brand UK (fruity top / geranium, clove / sandalwood, cedar, vetiver) + Escentual ('apple, spice and woods'); The Perfume Shop longer list ignored. "
     "Deodorant not antiperspirant, alcohol denat. first ingredient, no aluminium = The Perfume Shop INCI + brand/Escentual naming. How to use = The Perfume Shop. Men = supplier + brand.")

# ---------------------------------------------------------------- 10 Yardley Gardenia & Coconut Milk Botanical Hand Wash 500ml
HWASH = ("hand-soap", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Liquid"]})
item("Bath & Body", "5056179303492", "Yardley Gardenia & Coconut Milk Botanical Hand Wash 500ml", YL, "Unisex", "13.49", 5,
     "Hand Wash", "500", "ml", *HWASH,
     [YL, "Unisex", "Bath & Body", "Hand Wash", "Gardenia & Coconut Milk", "Botanical", "Floral"],
     ("Yardley Gardenia & Coconut Milk Botanical Hand Wash 500ml",
      "Shop Yardley Gardenia & Coconut Milk Botanical Hand Wash 500ml. A creamy floral hand wash in a pump bottle for soft hands. Free UK delivery over £40."),
     "A soft, creamy floral hand wash – white gardenia petals wrapped in smooth coconut milk.",
     "Yardley Gardenia & Coconut Milk Botanical Hand Wash 500ml is a unisex liquid hand wash for the kitchen or bathroom, blending the lush scent of gardenia with the creamy warmth of coconut milk. "
     "Each pump gives a gentle lather that cleanses hands and rinses away easily, with coconut milk and glycerin in the formula to help leave skin feeling soft and comfortable. "
     "The large 500ml pump bottle means fewer refills and a pretty, fragrant touch by every sink.",
     [("Scent", "<p>Creamy and floral: sweet white gardenia softened by smooth, milky coconut.</p>"),
      how("Pump a small amount onto wet hands.", "Lather well over hands and fingers.", "Rinse thoroughly with water.")],
     [("Brand", YL), ("Product Name", "Gardenia & Coconut Milk Botanical Hand Wash"), ("Product Type", "Liquid hand wash, pump bottle"),
      ("Volume", "500ml"), ("Gender", "Unisex"), ("Scent", "Gardenia & coconut milk"),
      ("Best For", "Everyday hand washing in the kitchen, bathroom or guest loo")],
     [("Creamy floral scent", "gardenia and coconut milk make every hand wash feel like a small treat."),
      ("Soft, comfortable hands", "a gentle lather with coconut milk and glycerin."),
      ("Big 500ml pump", "easy to use and long-lasting for busy households."),
      ("Pairs with the range", "complements other Yardley botanical hand washes around the home.")],
     [("What does Gardenia & Coconut Milk smell like?", "Soft, creamy and floral – the sweet, white-flower scent of gardenia blended with smooth, milky coconut, light rather than sugary."),
      ("Does it dry out your hands?", "It is a gentle everyday hand wash with coconut milk and glycerin in the formula, designed to leave hands feeling soft after washing."),
      ("Is it the same as Yardley Gardenia & Coconut Moisturising Hand Wash?", "The same barcode has been sold under both names, so packaging may say 'Botanical' or 'Moisturising' – the gardenia and coconut milk scent is the same.")],
     "done",
     "EAN 5056179303492 = Perfume Hub ('Gardenia Coconut Milk Botanical Hand Wash 500ml', unisex) + Welzo + eBay UK (same EAN as 'Gardenia And Coconut Moisturising Hand Wash 500ml' – naming varies by batch). Brand page now redirects – no brand copy. "
     "Scent gardenia + coconut milk = Afro Hair Boutique + Glow Empire + Cosmetify; pump bottle + gentle lather = Glow Empire + Cosmetify; coconut milk + glycerin = eBay listing; how to use = Afro Hair Boutique. "
     "Vegan (2 retailers, not brand), 96% natural (1 source), recycled plastic (1 source) and scent pyramid (1 source) – not used. Unisex = supplier + retailers.")

write_outputs()
