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
DK, DO, CX, BB, YL = "DKNY", "Dodge", "COSRX", "Bobbi Brown", "Yardley"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
FB_PYR = [("Top", "Grapefruit, Blackcurrant, Apricot"), ("Heart", "Lily of the Valley, Rose, Jasmine"), ("Base", "Blond Woods, Red Apple")]

# ---------------------------------------------------------------- 1 DKNY Be Delicious Fresh Blossom gift set 30ml + 7ml
FS("0022548432655", DK, "DKNY Be Delicious Fresh Blossom Eau de Parfum Gift Set 30ml + 7ml", "Women", "30", "40.49", 2,
   FB_PYR, "Floral · Fruity", "Gifting – birthdays, Christmas and Mother's Day; daytime wear in spring and summer",
   "A pretty, petal-soft gift – sparkling grapefruit and apricot, a heart of lily of the valley and rose, and a crisp red-apple finish.",
   "The DKNY Be Delicious Fresh Blossom Gift Set brings together a 30ml Eau de Parfum and a 7ml Eau de Parfum for women, so the scent can live on the dressing table and travel in a handbag. "
   "Fresh Blossom, launched in 2009 as the romantic floral take on the Be Delicious family, begins with a zesty lift of grapefruit softened by juicy apricot and blackcurrant. "
   "As it settles, lily of the valley, rose and jasmine bloom into a light, airy bouquet. "
   "The finish is gentle and clean: blond woods with a bite of red apple, a quiet reminder of the apple that defines every Be Delicious scent.",
   [("Two sizes, one scent", "a 30ml spray for home and a 7ml mini for top-ups on the go."),
    ("Light and optimistic", "a fruity floral that feels sunny without ever being heavy or sweet."),
    ("Easy daytime wear", "soft enough for the office, school run or weekend plans."),
    ("Gift-ready", "boxed and ready to give, with no wrapping dilemmas.")],
   [("What is included in the gift set?", "A 30ml DKNY Be Delicious Fresh Blossom Eau de Parfum and a 7ml Be Delicious Fresh Blossom Eau de Parfum, presented together in a gift box."),
    ("What kind of scent is Fresh Blossom?", "It is a fresh floral fruity – think a sunny spring morning: tangy grapefruit and apricot at first, a soft bouquet of lily of the valley, rose and jasmine, and a light woody finish with a hint of red apple."),
    ("Who would this set suit as a present?", "Anyone who likes light, feminine florals rather than rich or sweet perfumes. The two sizes make it a thoughtful choice for someone who travels or likes to carry a scent with her.")],
   "", "DKNY Be Delicious Fresh Blossom EDP Gift Set 30ml + 7ml – Women's",
   "Shop the DKNY Be Delicious Fresh Blossom Gift Set for women: 30ml + 7ml Eau de Parfum. A fruity floral with apricot, rose and lily of the valley.",
   ["Floral", "Fruity"], ["Floral", "Fruity", "Rose", "Jasmine"], "Be Delicious Fresh Blossom Gift Set", volume="30ml EDP + 7ml EDP",
   extra_blocks=[("What's Inside", ul(["DKNY Be Delicious Fresh Blossom Eau de Parfum 30ml", "DKNY Be Delicious Fresh Blossom Eau de Parfum 7ml"]))], **EDP)
P[-1]["form"] = "Eau de Parfum Gift Set"
P[-1]["note"] = ("Contents 30ml EDP + 7ml EDP = Cosmetify + Medino (Medino alone says 'travel-sized'; spray vs splash not stated – written as '7ml Eau de Parfum'). "
                 "Notes (Fresh Blossom) = Superdrug + Fragrance Direct + Medino + Notino (top grapefruit, cassis, apricot / heart lily of the valley, rose, jasmine / base blond woods, red apple; skin accord on 2 only – not used); Parfumo lists different notes – ignored. "
                 "Launch 2009 = Notino + NST. Fruity floral = Notino + Medino. Set EAN 0022548432655 not found online. NB The Perfume Shop/Superdrug sell a different 30ml + 15ml set (EAN 0085715962454). Women = supplier + retailers." + AW)

# ---------------------------------------------------------------- 2 DKNY Be Delicious duo 2 x 30ml
BD_PYR = [("Top", "Cucumber, Grapefruit, Magnolia"), ("Heart", "Rose, Violet, Lily of the Valley, Tuberose"), ("Base", "White Amber, Sandalwood, Woods")]
FS("0085715952172", DK, "DKNY Be Delicious & Fresh Blossom Eau de Parfum Gift Set 2 x 30ml", "Women", "30", "39.99", 5,
   [], "Fruity · Floral", "Gifting; switching between crisp daytime and soft floral moods, spring through summer",
   "Two DKNY favourites in one box – crisp green apple and cucumber in Be Delicious, apricot and soft blossoms in Fresh Blossom.",
   "This DKNY Be Delicious Gift Set for women pairs two 30ml Eau de Parfum sprays: the original Be Delicious and its floral sister, Be Delicious Fresh Blossom. "
   "Be Delicious, first launched in 2004, is the crisp one – it opens green and juicy with apple, cucumber and grapefruit, moves into a delicate heart of rose, violet, lily of the valley and tuberose, and settles on white amber, sandalwood and woods. "
   "Fresh Blossom is the softer, more romantic of the two, opening with grapefruit, apricot and blackcurrant before a bouquet of lily of the valley, rose and jasmine and a light finish of blond woods and red apple. "
   "Together they give a fresh, apple-bright scent for busy days and a gentler floral for when you want something prettier.",
   [("Two scents for two moods", "crisp and green one day, soft and floral the next."),
    ("Ideal for discovering the range", "two 30ml sizes let her try both before choosing a favourite."),
    ("Handbag-friendly", "30ml sprays are easy to carry for touch-ups."),
    ("A ready-made present", "boxed together, so it is ideal for birthdays, Christmas or a thank-you.")],
   [("What is the difference between Be Delicious and Fresh Blossom?", "Be Delicious is crisp and green, built around apple, cucumber and grapefruit with a woody amber base. Fresh Blossom is softer and more floral, led by apricot, lily of the valley, rose and jasmine."),
    ("Are both bottles full Eau de Parfum sprays?", "Yes – the set contains a 30ml Be Delicious Eau de Parfum spray and a 30ml Be Delicious Fresh Blossom Eau de Parfum spray."),
    ("Is it a good gift for someone who already loves Be Delicious?", "Yes. It gives her the scent she knows alongside Fresh Blossom, a softer floral variation she can wear on days when she wants a change.")],
   "", "DKNY Be Delicious & Fresh Blossom EDP Gift Set 2 x 30ml – Women's",
   "Shop the DKNY Be Delicious Gift Set for women: Be Delicious and Fresh Blossom Eau de Parfum, 2 x 30ml. Crisp apple and soft florals. Free UK delivery.",
   ["Fruity", "Floral"], ["Fruity", "Floral", "Rose", "Fresh"], "Be Delicious & Be Delicious Fresh Blossom Gift Set", volume="2 x 30ml / 2 x 1 fl oz",
   extra_blocks=[("Fragrance Notes", "<h3>Be Delicious</h3>" + kd(BD_PYR) + "<h3>Be Delicious Fresh Blossom</h3>" + kd(FB_PYR)),
                 ("What's Inside", ul(["DKNY Be Delicious Eau de Parfum 30ml spray", "DKNY Be Delicious Fresh Blossom Eau de Parfum 30ml spray"]))], **EDP)
P[-1]["form"] = "Eau de Parfum Gift Set"
P[-1]["note"] = ("Contents 30ml Be Delicious EDP spray + 30ml Fresh Blossom EDP spray = Carrefour UAE (code 085715952172 in URL/image – matches barcode) + Fragrance Direct + Lookfantastic + Cosmetify. "
                 "Be Delicious notes = Notino + Parfumo (+ Fragrance Direct/Carrefour untiered): apple confirmed but tier disputed (Notino top, Parfumo heart) – left out of the tiers, mentioned in the text only. Launch 2004 = Notino + Parfumo. "
                 "Fresh Blossom notes = Superdrug + Fragrance Direct + Medino + Notino; launch 2009 = Notino + NST. Apple-shaped bottle single-source – not described. Women = supplier + retailers." + AW)

# ---------------------------------------------------------------- 3 Dodge Legacy Fever 4 x 20ml EDT (men)
FS("0849017016242", DO, "Dodge Legacy Fever Eau de Toilette Gift Set 4 x 20ml", "Men", "20", "21.99", 5,
   [], "Assorted men's scents – fresh, aromatic and woody", "Gifting for car fans; travel, the gym bag and trying a new scent each day",
   "Four men's Eau de Toilette scents named after Dodge muscle-car legends, boxed together in handy 20ml sprays.",
   "The Dodge Legacy Fever Gift Set is a men's collection of four 20ml Eau de Toilette sprays, each named after an icon from Dodge's performance heritage: Demon, Charger, Super Bee and Hellcat. "
   "Instead of committing to one bottle, he gets a line-up of four different men's fragrances to rotate through the week, from fresh and citrusy to more aromatic and woody styles. "
   "The 20ml size makes each one easy to slip into a gym bag, glovebox or carry-on, and the boxed set makes an instantly recognisable present for anyone who loves classic American cars.",
   [("Four scents in one box", "a different fragrance for work, weekends, the gym and nights out."),
    ("Made for car fans", "each spray carries the name of a legendary Dodge model."),
    ("Travel-ready sizes", "compact 20ml bottles that fit in a pocket, bag or glovebox."),
    ("Great-value gift", "a fun, ready-boxed present for birthdays, Christmas or Father's Day.")],
   [("Which scents are in the Dodge Legacy Fever set?", "Four 20ml Eau de Toilette sprays named Demon, Charger, Super Bee and Hellcat."),
    ("Is this a good present for someone who loves cars?", "Yes – the fragrances are officially named after Dodge performance models, so it is a natural pick for muscle-car fans, and the four-bottle format lets him find a favourite."),
    ("Are the 20ml bottles practical for travel?", "Yes. At 20ml each they are small enough for hand luggage and easy to keep in a bag or car for a quick refresh.")],
   "", "Dodge Legacy Fever Eau de Toilette Gift Set 4 x 20ml – Men's",
   "Shop the Dodge Legacy Fever Gift Set for men: four 20ml Eau de Toilette sprays – Demon, Charger, Super Bee and Hellcat. Free UK delivery over £40.",
   ["Aromatic", "Woody"], ["Fresh", "Woody"], "Legacy Fever Gift Set", volume="4 x 20ml / 4 x 0.7 fl oz",
   extra_blocks=[("What's Inside", ul(["Dodge Demon Eau de Toilette 20ml", "Dodge Charger Eau de Toilette 20ml",
                                        "Dodge Super Bee Eau de Toilette 20ml", "Dodge Hellcat Eau de Toilette 20ml"]))],
   status="needs-review", **EDT)
P[-1]["form"] = "Eau de Toilette Gift Set"
P[-1]["note"] = ("NEEDS REVIEW: 4 x 20ml EDT men's set = TJ Hughes + Cosmetify. TJ Hughes names the 4th scent 'SRT', not 'Hellcat'; Dodge's official 4 x 0.68oz pocket set (life.dodge.com) names Demon, Charger, Super Bee and Hellcat (= supplier) – please check the box. "
                 "Notes per scent not confirmed by 2 sources (only the official US pocket-set page; TJ Hughes lists conflict) – description kept general, no notes listed. EAN 0849017016242 not found online. "
                 "New brand collection 'Dodge' created. Men = supplier + retailers." + AW)

# ---------------------------------------------------------------- 4 Dodge Legacy Hellcat SRT 100ml EDT + hair & body wash
FS("0849017016334", DO, "Dodge Legacy Hellcat SRT Eau de Toilette 100ml Gift Set with Hair & Body Wash", "Men", "100", "23.49", 5,
   [("Top", "Citrus"), ("Heart", "Lavender, Geranium, Vetiver")],
   "Aromatic · Citrus · Woody", "Everyday wear, the gym and weekends; gifting for car enthusiasts, all year round",
   "A bold, clean aromatic for men – a bright citrus kick, a heart of lavender, geranium and vetiver, and a warm resinous trail.",
   "The Dodge Legacy Hellcat SRT Gift Set pairs a 100ml men's Eau de Toilette with a 100ml Hair & Body Wash in the same scent, named after Dodge's supercharged Hellcat. "
   "The fragrance starts with a sharp, energising burst of citrus that feels as quick off the line as its namesake. "
   "Its heart is a classic barbershop trio of lavender and geranium grounded by earthy vetiver, giving it a confident, well-groomed character. "
   "As it dries down it turns warmer and more resinous, so the power promised by the Hellcat name comes through as a scent with plenty of attitude but nothing harsh.",
   [("Shower-to-spray routine", "the matching Hair & Body Wash starts the scent in the shower before the Eau de Toilette."),
    ("Clean, confident character", "citrus and lavender keep it fresh while vetiver adds grown-up depth."),
    ("For every day", "an easy, versatile men's scent for work, the gym and weekends."),
    ("Instant car-fan gift", "the Hellcat SRT name makes it a fun, ready-boxed present for Dodge and muscle-car lovers.")],
   [("What is in the Dodge Hellcat SRT gift set?", "A 100ml Dodge Hellcat Eau de Toilette spray and a 100ml Hair & Body Wash, presented together in a gift box."),
    ("What does Dodge Hellcat smell like?", "Fresh and zesty at first, then clean and aromatic with lavender and geranium over earthy vetiver, settling into a warmer, slightly resinous finish – a modern take on a classic barbershop scent."),
    ("Can the wash be used on hair as well as body?", "Yes – it is a two-in-one Hair & Body Wash, so it can be used to cleanse both, leaving a light trace of the Hellcat scent.")],
   "", "Dodge Legacy Hellcat SRT EDT 100ml Gift Set – Men's Aromatic",
   "Shop the Dodge Legacy Hellcat SRT Gift Set for men: 100ml Eau de Toilette and 100ml Hair & Body Wash. Citrus, lavender, geranium and vetiver notes.",
   ["Aromatic", "Citrus"], ["Citrus", "Lavender"], "Legacy Hellcat SRT Gift Set", volume="100ml / 3.4 fl oz EDT + 100ml Hair & Body Wash",
   extra_blocks=[("What's Inside", ul(["Dodge Hellcat Eau de Toilette 100ml spray", "Dodge Hellcat Hair & Body Wash 100ml"]))], **EDT)
P[-1]["form"] = "Eau de Toilette Gift Set"
P[-1]["note"] = ("UPC 849017016334 = The Perfume Spot 'Dodge Hellcat 2 Piece Gift Set' (3.4oz EDT + 3.4oz Hair & Body Wash) + TJ Hughes UK ('Hellcat SRT 2 Piece Gift Set: EDT 100ml + Hair & Body Wash 100ml'); supplier says 'Body Wash' – written as Hair & Body Wash; Cosmetify 'body lotion' – outlier, ignored. "
                 "Notes: official Dodge pocket-set page (top bergamot, black pepper, lime / heart lavender, geranium, vetiver / base cedar, labdanum, elemi) + The Perfume Spot (citrus / lavender, vetiver, geranium / resin, pine, leather): only agreed tiers shown (top citrus, heart lavender, geranium, vetiver); base not agreed – described only as 'warm, resinous'. "
                 "Fougère single-source – family written as aromatic citrus woody. Men = supplier + retailers." + AW)

# ---------------------------------------------------------------- 5 COSRX Advanced Snail Mucin Power Sheet Mask 25ml
item("Skincare", "8809598452442", "COSRX Advanced Snail Mucin Power Sheet Mask 25ml", CX, "Unisex", "13.99", 5,
     "Sheet Mask", "25", "ml", "face-mask", GPC["skin-care"], {},
     [CX, "Unisex", "Skincare", "Face Mask", "Sheet Mask", "Advanced Snail", "Snail Mucin", "Hydrating", "Korean Skincare"],
     ("COSRX Advanced Snail Mucin Power Sheet Mask 25ml – Hydrating Mask",
      "Shop COSRX Advanced Snail Mucin Power Sheet Mask 25ml. A cellulose sheet soaked in snail mucin essence for rich, soothing hydration in 10–20 minutes."),
     "A soothing, essence-soaked sheet mask from COSRX's Advanced Snail line – a fast, drenching drink of hydration for tired skin.",
     "COSRX Advanced Snail Mucin Power Sheet Mask is a single-use sheet mask for all skin types, soaked in 25ml of essence built around snail secretion filtrate (35,000 ppm). "
     "The natural-derived cellulose sheet holds the essence against the skin for 10 to 20 minutes, delivering rich hydration and nourishment to help dull, dry or stressed-looking skin feel comforted and refreshed. "
     "Supporting ingredients include glycerin, panthenol, allantoin and sodium hyaluronate, so skin is left soft, supple and dewy rather than sticky. "
     "It is a simple way to bring the cult Advanced Snail range into a weekly pamper routine or a quick pre-event boost.",
     [keys(("Snail secretion filtrate (35,000 ppm)", "the signature COSRX Advanced Snail ingredient, for hydration and nourishment."),
           ("Panthenol and allantoin", "skin-conditioning ingredients that help keep skin comfortable."),
           ("Sodium hyaluronate and glycerin", "humectants that help draw in and hold moisture.")),
      how("After cleansing and toning, unfold the sheet and smooth it evenly over your face.",
          "Leave on for 10–20 minutes.",
          "Remove the mask and gently pat the remaining essence into the skin.",
          "Follow with your usual moisturiser if you like.")],
     [("Brand", CX), ("Product Name", "Advanced Snail Mucin Power Sheet Mask"), ("Product Type", "Single-use hydrating sheet mask"),
      ("Size", "25ml essence"), ("Gender", "Unisex"), ("Skin Type", "All skin types – dry, normal, combination, oily and sensitive"),
      ("Best For", "A weekly hydration boost, before a special occasion or after travel")],
     [("Drenching hydration", "a sheet soaked in essence gives dry, tired skin a quick, intensive moisture boost."),
      ("Cult K-beauty ingredient", "the same snail secretion filtrate that made the Advanced Snail range famous."),
      ("Ten-minute pamper", "a spa-style treatment that fits into any evening."),
      ("No rinsing needed", "simply pat in the leftover essence and carry on with your routine.")],
     [("How long should I leave the sheet mask on?", "COSRX recommends 10 to 20 minutes. Then remove the sheet and pat the remaining essence gently into your skin – there is no need to rinse."),
      ("Is it suitable for sensitive skin?", "It is designed for all skin types, including sensitive skin. It does contain tea tree leaf oil, so if you are sensitive to essential oils, patch test first."),
      ("Can I use it with the rest of the Advanced Snail range?", "Yes – it fits naturally into an Advanced Snail routine: cleanse, tone, use the sheet mask, then follow with an essence or cream such as Advanced Snail 92 All In One Cream.")],
     "needs-review",
     "NEEDS REVIEW: pack size – 25ml per sheet = Just My Look UK + Lookfantastic AU + Nahdi; single sheets sold by Ulta, Watsons, Just My Look, while COSRX itself sells a 10-sheet box. "
     "(Note replaced in P.json by records step: supplier cost £2.41 = one sheet; price £13.99 flagged.) "
     "Snail secretion filtrate 35,000 ppm, cellulose sheet, hydration/nourishment, how to use = COSRX + Ulta + Watsons + Just My Look; INCI (panthenol, allantoin, sodium hyaluronate, tea tree leaf oil) = Ulta + Watsons; skin types = Ulta + COSRX. Cruelty-free single-source – not used.")

# ---------------------------------------------------------------- 6 COSRX Full Fit Propolis Honey Overnight Mask 60ml
item("Skincare", "8809598453630", "COSRX Full Fit Propolis Honey Overnight Mask 60ml", CX, "Unisex", "23.99", 5,
     "Overnight Mask", "60", "ml", "face-mask", GPC["skin-care"], {"product-form": ["Cream"]},
     [CX, "Unisex", "Skincare", "Face Mask", "Overnight Mask", "Propolis", "Honey", "Soothing", "Hydrating", "Korean Skincare"],
     ("COSRX Full Fit Propolis Honey Overnight Mask 60ml – Sleeping Mask",
      "Shop COSRX Full Fit Propolis Honey Overnight Mask 60ml. A 3-in-1 propolis, honey and royal jelly mask that hydrates and soothes stressed skin."),
     "A honey-rich overnight mask with propolis and royal jelly – it hydrates while you sleep and calms skin that feels hot or stressed.",
     "COSRX Full Fit Propolis Honey Overnight Mask 60ml is a unisex 3-in-1 treatment that can be used as an overnight sleeping mask, a 15-minute wash-off mask or a rich morning cream. "
     "Propolis extract leads the formula, joined by honey extract and royal jelly extract to give dry, tired-looking skin intensive hydration. "
     "It is also designed to soothe and cool skin that feels irritated, flushed or heated – after too much sun, for example – while beeswax helps support the skin barrier and lock in moisture. "
     "Skin wakes up feeling softer, calmer and more comfortable.",
     [keys(("Propolis extract", "the hero ingredient, first on the list, for nourishing and soothing care."),
           ("Honey and royal jelly extracts", "rich, hydrating extracts that leave skin soft and comfortable."),
           ("Beeswax", "helps support the skin barrier and seal in moisture."),
           ("Panthenol, allantoin and sodium hyaluronate", "conditioning and hydrating helpers.")),
      how("Overnight mask: apply a generous layer as the last step of your evening routine and leave on while you sleep.",
          "Wash-off mask: apply a thick layer, leave for 15 minutes, then wipe away with toner or rinse with lukewarm water.",
          "Morning cream: apply a thin layer as the last skincare step, then continue with makeup.")],
     [("Brand", CX), ("Product Name", "Full Fit Propolis Honey Overnight Mask"), ("Product Type", "3-in-1 overnight mask / wash-off mask / cream"),
      ("Volume", "60ml / 2.03 fl oz"), ("Gender", "Unisex"), ("Skin Concern", "Dryness, dullness and skin that feels irritated or heated"),
      ("Best For", "Night-time repair, winter dryness and soothing after sun")],
     [("Three products in one", "use it as a sleeping mask, a quick wash-off mask or a nourishing day cream."),
      ("Calming comfort", "designed to soothe and cool skin that feels flushed, irritated or overheated."),
      ("Wake up hydrated", "honey, royal jelly and beeswax help skin hold on to moisture overnight."),
      ("Cult COSRX propolis", "part of the brand's popular Full Fit Propolis range.")],
     [("Do I need to wash it off in the morning?", "If you use it as an overnight mask, simply cleanse as normal in the morning. You can also use it as a 15-minute wash-off mask or as a light layer of cream under makeup."),
      ("Is it good for sunburned or irritated skin?", "COSRX designed it to soothe and cool skin that feels irritated, flushed or heated, including after sun exposure. It is not a substitute for medical care for a severe burn."),
      ("Is it vegan?", "No. It contains propolis, honey, royal jelly and beeswax, all of which come from bees.")],
     "done",
     "COSRX official + Lookfantastic + Beauty Bay (60ml; 3-in-1 overnight / 15-min wash-off / morning cream; propolis, honey, royal jelly extracts, beeswax, glycerin, sodium hyaluronate, panthenol, allantoin, adenosine; intensive hydration; soothes/cools irritated, heated or sunburned skin = COSRX + Beauty Bay; beeswax barrier = Lookfantastic). "
     "Percentages conflict (COSRX 59.9% propolis vs Beauty Bay 'more than 87%') – left out. No retailer states skin type (brand tags only) – not given as a spec. EAN not found online. No gender marketed; supplier Unisex kept.")

# ---------------------------------------------------------------- 7 Bobbi Brown Extra Lip Tint 2.3g Bare Raspberry
item("Makeup", "0716170192888", "Bobbi Brown Extra Lip Tint 2.3g – Bare Raspberry", BB, "Unisex", "23.49", 5,
     "Lip Balm", "2.3", "g", "lip-balm", GPC["skin-care"], {},
     [BB, "Unisex", "Makeup", "Lip Balm", "Tinted Lip Balm", "Extra Lip Tint", "Bare Raspberry", "Plumping"],
     ("Bobbi Brown Extra Lip Tint 2.3g – Bare Raspberry Tinted Lip Balm",
      "Shop Bobbi Brown Extra Lip Tint 2.3g in Bare Raspberry: a sheer, oil-infused tinted lip balm with plumping peptides. Free UK delivery over £40."),
     "A sheer, oil-infused tinted balm that softens lips and gives them a barely-there wash of colour.",
     "Bobbi Brown Extra Lip Tint 2.3g in Bare Raspberry is a sheer tinted lip balm for everyone, made for days when you want soft, healthy-looking lips with just a hint of colour. "
     "The lightweight balm is infused with jojoba, avocado and olive oils for comfort, plus squalane, ceramide and cocoa seed butter to help lips feel smooth. "
     "It also contains palmitoyl tripeptide-1, a plumping peptide that helps lips look fuller and reduces the look of fine, dry lines. "
     "Wear it alone for a natural flush, layer it over lipstick, or tap a little onto the cheeks.",
     [keys(("Jojoba, avocado and olive oils", "nourishing oils that keep lips soft and comfortable."),
           ("Palmitoyl tripeptide-1", "a peptide used to give lips a plumper, smoother look."),
           ("Squalane, ceramide and cocoa seed butter", "help lips feel smooth and conditioned.")),
      how("Swipe directly onto bare lips for a sheer wash of colour.",
          "Layer over or under lipstick for added comfort.",
          "Tap a little onto the cheeks with your fingertip for a soft flush.")],
     [("Brand", BB), ("Product Name", "Extra Lip Tint"), ("Shade", "Bare Raspberry"), ("Product Type", "Sheer tinted lip balm"),
      ("Size", "2.3g / 0.08 oz"), ("Gender", "Unisex"), ("Finish", "Sheer"),
      ("Best For", "Everyday, no-makeup makeup and keeping lips comfortable in cold weather")],
     [("Balm comfort, a hint of colour", "the easy way to look polished without committing to lipstick."),
      ("Plumper-looking lips", "peptides help lips look fuller and smoother."),
      ("Lip and cheek", "one stick for a soft flush on lips and cheeks."),
      ("Handbag essential", "a slim bullet that is easy to reapply on the go.")],
     [("How sheer is Extra Lip Tint?", "Very sheer – it gives a light, barely-there wash of colour rather than full coverage, so it looks natural and is easy to apply without a mirror."),
      ("Is this the same as Bobbi Brown Extra Lip Tinted Balm?", "No. This is the original 2.3g Extra Lip Tint. Bobbi Brown has since relaunched the range as Extra Lip Tinted Balm (2.5g) with an updated formula."),
      ("Is it fragrance free?", "No – the formula contains fragrance (parfum), so if you are sensitive to fragrance, check the ingredient list before use.")],
     "done",
     "Ulta (0.0811oz ≈ 2.3g, 'Sheer Oil-Infused Lip Balm'; jojoba/avocado/olive oils, palmitoyl tripeptide-1, ceramide NG, squalane, cocoa seed butter; plumping; how to use) + Harrods (lightweight, sheer, plumping, 'barely-there flush of colour') + Zalando FR (Bare Raspberry 2.3g; sheer; contains parfum, linalool, citral, limonene) + Tira (Bare Raspberry 2.3g). "
     "This is the original Extra Lip Tint, not the 2.5g 'Extra Lip Tinted Balm' relaunch (its claims not used). Shade colour not described by 2 sources – left at the shade name. EAN 0716170192888 not found online. Taxonomy Lip Balms (hb-3-2-9-9-1). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Bobbi Brown Intensive Skin Serum Concealer 6ml Porcelain
item("Makeup", "0716170276380", "Bobbi Brown Intensive Skin Serum Concealer 6ml – Porcelain", BB, "Unisex", "23.49", 2,
     "Concealer", "6", "ml", "concealer", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Concealer", "Under-Eye", "Serum Concealer", "Intensive Skin Serum", "Porcelain"],
     ("Bobbi Brown Intensive Skin Serum Concealer 6ml – Porcelain",
      "Shop Bobbi Brown Intensive Skin Serum Concealer 6ml in Porcelain: medium, buildable coverage in a serum texture that brightens tired under-eyes."),
     "A weightless serum concealer that brightens dark circles with medium, buildable coverage – makeup and skincare in one.",
     "Bobbi Brown Intensive Skin Serum Concealer 6ml in Porcelain is an under-eye concealer for everyone, with a lightweight serum texture that blends easily and never feels heavy. "
     "It gives medium, buildable coverage to brighten and even out the under-eye area and help visibly counteract dark circles and excess pigmentation. "
     "The formula is boosted with skin-loving extracts – cordyceps mushroom, Indian tree root and bamboo grass – together with sodium hyaluronate to boost moisture and re-energise tired-looking skin. "
     "It is suitable for all skin types and free from parabens, phthalates and sulfates.",
     [keys(("Cordyceps mushroom extract", "part of the skincare complex that helps re-energise tired-looking skin."),
           ("Indian tree root and bamboo grass extracts", "botanical extracts that work alongside the coverage."),
           ("Sodium hyaluronate", "helps boost moisture in the delicate under-eye area.")),
      how("Use the doe-foot applicator to apply a thin layer under the eye, up to the lash line (over a corrector if you use one).",
          "Pat gently with your fingertips to blend.",
          "Finish with a concealer brush (sold separately) for a seamless result, and build up where needed.")],
     [("Brand", BB), ("Product Name", "Intensive Skin Serum Concealer"), ("Shade", "Porcelain"), ("Product Type", "Serum concealer"),
      ("Volume", "6ml / 0.2 fl oz"), ("Gender", "Unisex"), ("Coverage", "Medium, buildable"), ("Skin Type", "All skin types"),
      ("Best For", "Brightening dark circles and tired under-eyes, every day")],
     [("Brightens tired eyes", "evens the under-eye area and helps visibly counteract dark circles."),
      ("Serum-light feel", "a weightless texture that blends in seconds and feels comfortable all day."),
      ("Coverage you control", "start sheer and build to medium where you need it."),
      ("Skincare benefits", "botanical extracts and sodium hyaluronate help the eye area look refreshed.")],
     [("How much coverage does it give?", "Medium, buildable coverage. One thin layer brightens and evens; tap on a second layer where dark circles are deeper."),
      ("Can I use it with Bobbi Brown Corrector?", "Yes – apply it over Corrector for very dark circles: corrector first to neutralise the shadow, then a thin layer of the Serum Concealer to brighten and blend."),
      ("Is it suitable for sensitive or dry under-eyes?", "It is designed for all skin types and has a hydrating serum texture with sodium hyaluronate, so it does not feel heavy or drying. It is free from parabens, phthalates and sulfates.")],
     "done",
     "UPC 716170276380 = Bluemercury 'Intensive Skin Serum Concealer' Porcelain (medium buildable; paraben/phthalate/sulfate free). 6ml = John Lewis + Woolworths ZA + Lookfantastic (7ml = older version). "
     "Medium coverage = John Lewis + Galaxus + Bluemercury; cordyceps / Indian tree root / bamboo grass = John Lewis + Woolworths + Lookfantastic + Galaxus; sodium hyaluronate = Bluemercury + Woolworths; brightens, counteracts dark circles, boosts moisture, re-energises = John Lewis + Woolworths; all skin types = Lookfantastic + Galaxus; how to use = John Lewis + Woolworths + Lookfantastic. "
     "Supplier shade '01 Porcelain': '01' not confirmed (old Lookfantastic 'Porcelain 1') – titled 'Porcelain'. Shade description single-source – not used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Yardley English Rose Hand Cream 75ml
item("Bath & Body", "5056179307742", "Yardley English Rose Hand Cream 75ml", YL, "Women", "14.49", 5,
     "Hand Cream", "75", "ml", "hand-cream", GPC["skin-care"], {},
     [YL, "Women", "Bath & Body", "Hand Cream", "English Rose", "Moisturising", "Shea Butter", "Nail Care"],
     ("Yardley English Rose Hand Cream 75ml – Women's Moisturising Cream",
      "Shop Yardley English Rose Hand Cream 75ml for women. A non-greasy hand cream with shea butter, rose water and vitamin E. Free UK delivery over £40."),
     "A quick-absorbing rose hand cream with shea butter and rose water – soft hands, cared-for nails and a pretty floral scent.",
     "Yardley English Rose Hand Cream 75ml is a moisturising hand cream for women, scented with Yardley's romantic English Rose fragrance. "
     "Shea butter, sunflower oil, evening primrose oil and monoi oil nourish dry hands, while rose water and panthenol help them feel soft and comfortable. "
     "Vitamin E completes the formula, and the cream also conditions nails and cuticles. "
     "It absorbs quickly with no greasy feel, leaving a soft trail of rose bud, magnolia and violet over warm woods and musk.",
     [keys(("Shea butter", "rich nourishment for dry hands."),
           ("Sunflower, evening primrose and monoi oils", "help soften skin and condition nails and cuticles."),
           ("Rose water and vitamin E", "soothing rose water with antioxidant vitamin E."),
           ("Panthenol", "helps skin feel smooth and comfortable.")),
      ("Scent", kd([("Top", "Sparkling citrus, rose, tea accord"), ("Heart", "Rose bud, magnolia, violet, cassis"), ("Base", "Warm woods, patchouli, musks")])),
      how("Smooth a small amount onto clean, dry hands whenever they need it.",
          "Massage in until absorbed, paying attention to nails and cuticles.")],
     [("Brand", YL), ("Product Name", "English Rose Hand Cream"), ("Product Type", "Moisturising hand cream"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry hands"),
      ("Best For", "Everyday use, winter dryness and keeping in a handbag or on the desk")],
     [("Soft, not sticky", "absorbs quickly with no greasy finish, so you can carry on straight away."),
      ("Nails and cuticles too", "nourishing oils help condition nails and cuticles as well as skin."),
      ("Classic English rose", "a delicate, uplifting rose fragrance from a heritage British brand."),
      ("Perfect little gift", "a handy 75ml tube for stockings, secret Santa or a thank-you.")],
     [("Is it greasy?", "No. It is designed to absorb quickly and leave hands soft without a greasy feel."),
      ("What does it smell like?", "A soft, romantic English rose – rose bud and violet with a hint of sparkling citrus and tea, settling on warm woods and musk."),
      ("Will it help with dry winter hands?", "Yes – shea butter and a blend of nourishing oils help soften and moisturise dry hands, and it also conditions nails and cuticles. Reapply as often as needed.")],
     "done",
     "EAN 5056179307742 = Superdrug (Yardley London English Rose Hand Cream 75ml; INCI incl. panthenol) + Notino UK (75ml) + MyHairAndBeauty (75ml). Shea butter, sunflower, evening primrose, monoi oils, vitamin E, rose water; moisturising, quick-absorbing, non-greasy; nails and cuticles; scent pyramid = Superdrug + MyHairAndBeauty. "
     "Vegan + 'all skin types' + directions single-source (Notino) – directions written generically. Women = supplier (Superdrug titles sister hand creams 'for Women').")

# ---------------------------------------------------------------- 10 Yardley English Rose Luxury Soap 100g
item("Bath & Body", "4035773063743", "Yardley English Rose Luxury Soap 100g", YL, "Unisex", "12.99", 5,
     "Soap", "100", "g", "bar-soap", GPC["body-wash"], {"age-group": ["Adults"], "fragrance": ["Rose", "Floral"]},
     [YL, "Unisex", "Bath & Body", "Soap", "Bar Soap", "English Rose", "Shea Butter", "Luxury Soap"],
     ("Yardley English Rose Luxury Soap 100g – Shea Butter Bar Soap",
      "Shop Yardley English Rose Luxury Soap 100g. A finely milled bar soap with rose water and shea butter for a rich, creamy rose-scented lather every day."),
     "A finely milled rose soap with shea butter and rose water – a creamy lather and the classic scent of an English garden.",
     "Yardley English Rose Luxury Soap 100g is a finely milled bar soap that creates a rich, luxurious lather for hands and body. "
     "Enriched with rose water and shea butter, it cleanses gently and leaves skin feeling soft and lightly scented. "
     "The fragrance is Yardley's English Rose: sparkling citrus, rose and a tea accord open onto rose bud, magnolia, violet and cassis, finishing on warm woods, patchouli and musk. "
     "Yardley states it is made with 97% naturally derived ingredients and responsibly sourced palm oil.",
     [keys(("Rose water", "adds a fresh, soothing rose touch."),
           ("Shea butter", "helps leave skin soft and comfortable after washing."),
           ("Glycerin", "a skin-friendly humectant that helps prevent a tight feel.")),
      ("Scent", kd([("Top", "Sparkling citrus, rose, tea accord"), ("Heart", "Rose bud, magnolia, violet, cassis"), ("Base", "Warm woods, patchouli, musks")])),
      how("Work the bar into a lather with warm water.",
          "Massage over wet hands or body.",
          "Rinse thoroughly and keep the bar on a draining soap dish between uses.")],
     [("Brand", YL), ("Product Name", "English Rose Luxury Soap"), ("Product Type", "Finely milled bar soap"),
      ("Weight", "100g"), ("Gender", "Unisex"), ("Skin Type", "Hands and body; everyday use"),
      ("Best For", "Guest bathrooms, everyday washing and small gifts")],
     [("Rich, creamy lather", "finely milled for a smooth bar that lathers beautifully."),
      ("Soft-feeling skin", "shea butter and rose water leave skin cared-for, not stripped."),
      ("Timeless rose scent", "Yardley's English Rose fragrance gently scents the bathroom."),
      ("Thoughtfully made", "97% naturally derived ingredients and responsibly sourced palm oil, according to Yardley.")],
     [("Can I use it on my body as well as my hands?", "Yes – lather it up and use it on hands or all over the body, then rinse thoroughly."),
      ("What does English Rose smell like?", "A classic, fresh rose: sparkling citrus and tea to start, then rose bud, magnolia and violet, softened by warm woods and musk."),
      ("How do I make the bar last longer?", "Keep it on a draining soap dish away from running water so it can dry out between uses – a finely milled bar like this lasts well when kept dry.")],
     "done",
     "Yardley UK site + Fragrance Direct (finely milled, rich lather; rose water + shea butter; 97% naturally derived, responsibly sourced palm oil; scent pyramid) + Superdrug (INCI sodium palmate, glycerin, shea butter, parfum; work into lather and rinse) + Cosmetify (single 100g 'English Rose Luxury Soap'). "
     "Yardley UK sells it as 3 x 100g; EAN 4035773063743 (403 prefix) not found online – likely a single-bar/export pack; supplier = 100g, so titled as a single 100g bar. Vegan only on Yardley/Fragrance Direct (possibly same source) – not used. "
     "Supplier gender Unisex kept; Superdrug/Cosmetify market it for women.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-16-b3")
