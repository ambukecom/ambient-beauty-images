import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
SDJ = "Sol de Janeiro"
SUP = "Supplier gender Women kept (brand markets without gender). "

def item(bc, title, price, form, size, cat, gpc, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=SDJ, type="Bath & Body", gender="Women", cat=TAXON[cat],
        price=price, cmp=None, qty=5, form=form, size=size, unit="ml", gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(top, heart, base): return ("Fragrance Notes", kd([("Top", top), ("Heart", heart), ("Base", base)]))
def how(*steps): return ("How to Use", ul(list(steps)))
def inside(*x): return ("What's Inside", ul(list(x)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
FL = {"240": "240ml / 8.1 fl oz", "90": "90ml / 3 fl oz"}

def mist(bc, title, price, size, pname, of, fr, tags, seo, hook, opening, nb, howb, family, best, extra_specs, love, faqs, note,
         status="done"):
    mf = {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr}
    specs = [("Brand", SDJ), ("Product Name", pname), ("Product Type", "Perfume mist"), ("Volume", FL[size]),
             ("Gender", "Women"), ("Fragrance Family", family)] + extra_specs + [("Best For", best)]
    item(bc, title, price, "Body Mist", size, "body-mist", GPC["fragrance"], mf,
         [SDJ, "Women", "Bath & Body", "Body Mist", "Perfume Mist"] + tags, seo, hook, opening, [nb, howb],
         specs, love, faqs, status, note)

C62 = notes("Pistachio, Almond", "Heliotrope, Jasmine Petals", "Vanilla, Salted Caramel, Sandalwood")
C59 = notes("Velvet Plum, Sugared Violet", "Vanilla Orchid, Whipped Amber", "Sheer Sandalwood, Fresh Vetiver")
C71 = notes("Caramelised Vanilla, Sea Salt", "Toasted Macadamia Nut, White Chocolate", "Tonka Bean, Coconut Blossom")
FLAM = "For external use only. Flammable – keep away from heat and flames."

# ---------------------------------------------------------------- 1 Bum Bum Jet Set (gift set)
item("0810912032613",
     "Sol de Janeiro Bum Bum Jet Set Gift Set – Bum Bum Cream 50ml, 4 Play Shower Cream-Gel 90ml & Cheirosa '62 Perfume Mist 30ml",
     "35.99", "Gift Set", "50", "bath-gift-set", GPC["body-wash"], {"age-group": ["Adults"]},
     [SDJ, "Women", "Bath & Body", "Gift Set", "Brazilian Bum Bum", "Cheirosa 62", "Travel Size", "Gourmand"],
     ("Sol de Janeiro Bum Bum Jet Set Gift Set | Cream, Gel & Mist",
      "Shop the Sol de Janeiro Bum Bum Jet Set: Bum Bum Cream, 4 Play Shower Cream-Gel and Cheirosa '62 mist in travel sizes. Free UK delivery over £40."),
     "The cult Bum Bum routine in travel sizes – wash, cream and mist, all wrapped in the pistachio and salted caramel of Cheirosa '62.",
     "The Sol de Janeiro Bum Bum Jet Set is a women's body care gift set that brings together three Brazilian Bum Bum favourites: "
     "a 50ml Brazilian Bum Bum Cream, a 90ml Brazilian 4 Play Shower Cream-Gel and a 30ml Cheirosa '62 Perfume Mist. "
     "The shower cream-gel cleanses with a creamy lather, the fast-absorbing cream follows with guaraná, cupuaçu butter, açaí and coconut oils to leave skin soft and smooth, "
     "and the mist finishes the ritual with the sunny gourmand scent the range is famous for – nutty pistachio and almond warming into salted caramel and vanilla.",
     [inside("Brazilian Bum Bum Cream 50ml", "Brazilian 4 Play Shower Cream-Gel 90ml", "Cheirosa '62 Perfume Mist 30ml"),
      keys(("Guaraná", "A natural source of caffeine, used in the Bum Bum range"),
           ("Cupuaçu butter", "A rich Amazonian butter that softens and moisturises"),
           ("Açaí and coconut oils", "Nourishing oils that help keep skin supple")),
      C62,
      how("Shower Cream-Gel: massage into wet skin, then rinse.",
          "Bum Bum Cream: massage into skin in circular motions to help it absorb.",
          "Perfume Mist: spray all over the body; it can also go on hair and clothes. " + FLAM)],
     [("Brand", SDJ), ("Product Name", "Bum Bum Jet Set"), ("Product Type", "Body care gift set"),
      ("Contents", "Bum Bum Cream 50ml, 4 Play Shower Cream-Gel 90ml, Cheirosa '62 Perfume Mist 30ml"), ("Gender", "Women"),
      ("Scent", "Cheirosa '62 – warm gourmand"), ("Formula", "Vegan, cruelty-free"),
      ("Best For", "Gifting, holidays and weekends away; all year round")],
     [("The full Bum Bum ritual", "cleanse, moisturise and scent in three steps that share one signature fragrance."),
      ("Sized for travel", "compact bottles slip into a wash bag, gym kit or carry-on."),
      ("A gift that feels like a holiday", "the sunny Cheirosa '62 scent makes it an easy present for any Sol de Janeiro fan."),
      ("Try before the full size", "a simple way to discover the cult cream before committing to a big jar.")],
     [("What order should I use the products in?", "Wash with the 4 Play Shower Cream-Gel, smooth on the Bum Bum Cream while skin is still slightly warm, then spritz the Cheirosa '62 mist to finish."),
      ("What does the set smell like?", "All three carry Cheirosa '62: warm and nutty, with pistachio and almond up top, a soft heliotrope and jasmine heart, and a cosy salted caramel and vanilla finish."),
      ("Is it a good gift?", "Yes – it is a ready-made, travel-friendly introduction to Sol de Janeiro's best-known range, ideal for birthdays, Christmas or a holiday treat.")],
     "done",
     "Set name + contents (Brazilian Bum Bum Cream 50ml, Brazilian 4 Play Shower Cream-Gel 90ml, 30ml Cheirosa '62 mist) agreed by Sephora US, Lookfantastic, Harrods, Beauty Bay, Cult Beauty, Mecca (supplier calls the gel '90 Shower Gel'). "
     "Guaraná, cupuaçu, açaí, coconut oil = Sephora US + Cult Beauty + Mecca + Beauty Bay. How to use = Mecca + Lookfantastic + Sephora US. Vegan + cruelty-free = Sephora US + Lookfantastic + Beauty Bay. "
     "Cheirosa '62 tiers = brand + Lookfantastic + Sephora UK. Sulfate-free claim contradicted by INCI – not used. EAN 0810912032613 not found on any page (name/contents match only) – please check the box; Cult Beauty has 2 listings (set may have been re-issued). " + SUP)

# ---------------------------------------------------------------- 2 Cheirosa '48 240ml
mist("0810912035911", "Sol de Janeiro Cheirosa '48 Perfume Mist 240ml", "35.99", "240", "Cheirosa '48 Perfume Mist",
     ["Fruity", "Gourmand"], ["Fruity", "Vanilla"], ["Cheirosa 48", "Fruity", "Gourmand", "Vegan"],
     ("Sol de Janeiro Cheirosa '48 Perfume Mist 240ml | Guava",
      "Shop Sol de Janeiro Cheirosa '48 Perfume Mist 240ml, a juicy fruity gourmand of guava nectar, coconut water, orchid and vanilla. Free UK delivery over £40."),
     "A juicy, tropical gourmand mist – guava nectar and coconut water melting into sunlit orchid and a soft vanilla cloud.",
     "Sol de Janeiro Cheirosa '48 Perfume Mist 240ml is a women's all-over perfume mist in the brand's juicy gourmand scent. "
     "It opens like a glass of something tropical, with sweet guava nectar and cool coconut water, then brightens in the heart as sunlit orchid meets a twist of lemon and powdery orris. "
     "The dry-down turns soft and skin-close, with pink musk and a vanilla cloud that keeps the fruit cosy rather than sharp. "
     "Lighter than a perfume, it is made to be sprayed generously, and the 240ml bottle lasts through plenty of top-ups.",
     notes("Guava Nectar, Coconut Water", "Sunlit Orchid, Lemon Twist, Wild Orris", "Pink Musk, Vanilla Cloud"),
     how("Spritz all over the body, any time of day.", "Top up whenever you want a fresh burst of scent.", FLAM),
     "Fruity · Gourmand", "Warm days, holidays and everyday wear", [("Formula", "Vegan, cruelty-free")],
     [("Tropical in a spritz", "guava and coconut water bring an instant holiday feeling."),
      ("Sweet but soft", "musk and vanilla round the fruit off so it never turns sugary."),
      ("Spray-happy size", "240ml for generous, head-to-toe use."),
      ("Vegan and cruelty-free", "a feel-good formula to reach for every day.")],
     [("What does Cheirosa '48 smell like?", "Juicy and tropical: ripe guava and coconut water first, then bright orchid with a hint of lemon, settling into soft pink musk and vanilla."),
      ("Is Cheirosa '48 a summer scent?", "It shines in warm weather and on holiday, but its creamy vanilla base makes it easy to wear all year."),
      ("What can I layer it with?", "Its fruity-creamy character pairs well with a lightly scented or unscented body lotion, and with other Sol de Janeiro gourmand scents if you like a sweeter trail.")],
     "EAN match: Space NK UK200056698 240ml shows 8109120359110 (their format of 0810912035911). Name/size 240ml = brand + Sephora US + Ulta + Harrods. Notes by tier identical on brand + Ulta + Harrods + Space NK. "
     "Fruity Gourmand = brand + Ulta (Sephora US says fruity floral – not used). Vegan + cruelty-free = Sephora US + Ulta. Hair use: 'Hair & Body' name only – not claimed. " + SUP)

# ---------------------------------------------------------------- 3 Cheirosa '59 90ml
mist("0810912035218", "Sol de Janeiro Cheirosa '59 Perfume Mist 90ml", "29.49", "90", "Cheirosa '59 Perfume Mist",
     ["Woody", "Gourmand"], ["Fruity", "Vanilla", "Sandalwood"], ["Cheirosa 59", "Delícia Drench", "Woody", "Gourmand", "Travel Size"],
     ("Sol de Janeiro Cheirosa '59 Perfume Mist 90ml | Plum",
      "Shop Sol de Janeiro Cheirosa '59 Perfume Mist 90ml, a woody gourmand of velvet plum, vanilla orchid and sandalwood. Free UK delivery over £40."),
     "A velvety woody gourmand – plum and sugared violet sinking into vanilla orchid and sheer sandalwood, in a size that goes everywhere.",
     "Sol de Janeiro Cheirosa '59 Perfume Mist 90ml is a women's perfume mist in Cheirosa '59, the scent of the brand's Delícia Drench range. "
     "It begins rich and plush, with velvet plum softened by a sugared violet, then deepens into a heart of vanilla orchid and whipped amber. "
     "Sheer sandalwood and fresh vetiver keep the base smooth and a little dry, so the sweetness stays elegant. "
     "The 90ml bottle is the easy one to carry – in a handbag, gym bag or carry-on – for a top-up whenever you need it.",
     C59, how("Spritz from head to toe, anytime and anywhere.", "Keep it in your bag and re-spray through the day.", FLAM),
     "Woody · Gourmand", "Evenings, cosy days and travel; autumn and winter",
     [("Formula", "Vegan, cruelty-free"), ("Matching Range", "Delícia Drench")],
     [("Plush and grown-up", "plum and vanilla orchid feel indulgent, while sandalwood keeps it refined."),
      ("Bag-sized", "90ml slips into a handbag or carry-on for on-the-go top-ups."),
      ("Matches Delícia Drench", "the same scent as the range's body care, for easy layering."),
      ("Vegan and cruelty-free", "a feel-good formula from Sol de Janeiro.")],
     [("What does Cheirosa '59 smell like?", "Soft and velvety: juicy plum and a sugary violet first, then creamy vanilla orchid and amber, drying down to smooth sandalwood with a fresh touch of vetiver."),
      ("Is this the Delícia Drench scent?", "Yes. Cheirosa '59 is the fragrance of the Delícia Drench range, so it layers naturally with its body care."),
      ("Is the 90ml good for travel?", "Yes – it is the compact size, easy to pack for weekends away and handy for refreshing your scent during the day.")],
     "EAN match: Space NK UK200041105 90ml shows 8109120352180 (their format). '59 = Delícia Drench scent (brand ritual + Harrods title). Current brand name 'Cheirosa 59 Perfume Mist' (supplier's 'Hair and Body Fragrance Mist' is the older name). "
     "Notes identical on brand + Harrods + Space NK + Sephora UK. Woody Gourmand = brand + Space NK + Harrods. Vegan + cruelty-free = Sephora US + Space NK. Mood-boost claim (1 consumer study) not used. " + SUP)

# ---------------------------------------------------------------- 4 Cheirosa '59 240ml
mist("0810912035232", "Sol de Janeiro Cheirosa '59 Perfume Mist 240ml", "38.49", "240", "Cheirosa '59 Perfume Mist",
     ["Woody", "Gourmand"], ["Fruity", "Vanilla", "Sandalwood"], ["Cheirosa 59", "Delícia Drench", "Woody", "Gourmand", "Vegan"],
     ("Sol de Janeiro Cheirosa '59 Perfume Mist 240ml | Woody",
      "Shop Sol de Janeiro Cheirosa '59 Perfume Mist 240ml for women: velvet plum, sugared violet, vanilla orchid and sandalwood. Free UK delivery over £40."),
     "A soft-focus woody gourmand – velvet plum and violet wrapped in vanilla orchid, whipped amber and sandalwood.",
     "Sol de Janeiro Cheirosa '59 Perfume Mist 240ml is the full-size women's mist in Cheirosa '59, the warm, velvety scent behind the Delícia Drench range. "
     "The first spray is fruity and gently sweet – velvet plum with a sugared violet – before the heart turns creamy with vanilla orchid and whipped amber. "
     "As it settles, sheer sandalwood and fresh vetiver give it a polished woody finish that feels comforting rather than sugary. "
     "With 240ml to play with, it is made for spraying freely, morning and night.",
     C59, how("Mist all over the body after showering or before going out.",
              "For a deeper trail, layer it over Delícia Drench body care.", FLAM),
     "Woody · Gourmand", "Evenings and everyday comfort; autumn and winter",
     [("Formula", "Vegan, cruelty-free"), ("Matching Range", "Delícia Drench")],
     [("Comfort in a bottle", "creamy vanilla and amber make it a cosy, wrap-around scent."),
      ("Not too sweet", "sandalwood and vetiver keep the gourmand side polished."),
      ("Full 240ml", "plenty for daily head-to-toe spritzing."),
      ("Lovely to give", "a generous size of a much-loved Sol de Janeiro scent.")],
     [("How does Cheirosa '59 compare with Cheirosa '62?", "'62 is nutty and caramel-sweet; '59 is darker and more velvety, built on plum, vanilla orchid and sandalwood."),
      ("When is the best time to wear it?", "Its warm, creamy character suits evenings and cooler months, though it is soft enough to wear every day."),
      ("Can I layer it with the body care?", "Yes – Cheirosa '59 is the Delícia Drench scent, so spraying it over the range's body butter or shower oil builds a richer trail.")],
     "EAN match: Space NK UK200041104 240ml shows 8109120352326 (their format; page tab title wrongly says 90ml). 240ml size = brand + Sephora US + Sephora UK. Notes/family/claims as the 90ml (brand + Harrods + Space NK + Sephora UK; vegan + CF Sephora US + Space NK). "
     "Brand also sells a 240ml refill – please check the stock is the spray bottle. " + SUP)

# ---------------------------------------------------------------- 5 Cheirosa '71 240ml
mist("0810912031975", "Sol de Janeiro Cheirosa '71 Perfume Mist 240ml", "39.99", "240", "Cheirosa '71 Perfume Mist",
     ["Gourmand", "Oriental"], ["Vanilla"], ["Cheirosa 71", "Gourmand", "Amber", "Vegan"],
     ("Sol de Janeiro Cheirosa '71 Perfume Mist 240ml | Vanilla",
      "Shop Sol de Janeiro Cheirosa '71 Perfume Mist 240ml, an amber gourmand of caramelised vanilla, macadamia, white chocolate and tonka. Free UK delivery."),
     "A warm, decadent amber gourmand – caramelised vanilla and sea salt melting into toasted macadamia and white chocolate.",
     "Sol de Janeiro Cheirosa '71 Perfume Mist 240ml is a women's hair and body perfume mist with a warm, cosy amber gourmand character. "
     "It opens with caramelised vanilla lifted by a pinch of sea salt, so the sweetness feels salty-sweet rather than sugary. "
     "The heart is pure indulgence – toasted macadamia nut and creamy white chocolate – before tonka bean and coconut blossom leave a smooth, lingering finish. "
     "It can be sprayed on the body, hair and clothes, and the 240ml bottle gives plenty for daily use.",
     C71, how("Use all over the body, anytime and anywhere.", "It can also be sprayed on hair and clothes for a lingering scent.",
              "Formulated without tree nuts, but traces may be present – the brand advises a patch test first. " + FLAM),
     "Amber · Gourmand", "Cosy evenings and cooler months, all year round",
     [("Formula", "Vegan, cruelty-free")],
     [("Salty-sweet indulgence", "sea salt keeps the caramelised vanilla moreish, never cloying."),
      ("Hair and body", "spray it through hair as well as on skin and clothes."),
      ("Generous 240ml", "the big bottle for spraying freely, day after day."),
      ("A crowd-pleasing gift", "a warm dessert-like scent that gourmand lovers adore.")],
     [("What does Cheirosa '71 smell like?", "Like a warm dessert: caramelised vanilla with a hint of sea salt, toasted macadamia and white chocolate, finishing on creamy tonka and coconut blossom."),
      ("Is it the same as the Bum Bum Cream scent?", "No – Bum Bum Cream uses Cheirosa '62 (pistachio and salted caramel). '71 is a separate, vanilla-led amber gourmand."),
      ("Can I spray it on my hair?", "Yes – it can be used on the body, hair and clothes.")],
     "EAN match: Space NK UK200036605 240ml shows 8109120319756 (their format). Current brand name 'Cheirosa 71 Perfume Mist' (supplier's 'Hair and Body Fragrance Mist' is the older name). Notes identical on brand + Ulta + Harrods + Space NK + Sephora UK + Boots IE. "
     "Amber Gourmand = brand + Ulta (+ Space NK). Vegan + cruelty-free = Sephora UK + Ulta. Hair use = brand FAQ + Space NK. Trace tree-nut / patch-test advice = brand. " + SUP)

# ---------------------------------------------------------------- 6 Cheirosa '71 90ml
mist("0810912030848", "Sol de Janeiro Cheirosa '71 Perfume Mist 90ml", "28.49", "90", "Cheirosa '71 Perfume Mist",
     ["Gourmand", "Oriental"], ["Vanilla"], ["Cheirosa 71", "Gourmand", "Amber", "Travel Size"],
     ("Sol de Janeiro Cheirosa '71 Perfume Mist 90ml | Gourmand",
      "Shop Sol de Janeiro Cheirosa '71 Perfume Mist 90ml, a handbag-size mist of caramelised vanilla, sea salt, macadamia and white chocolate. Free UK delivery."),
     "Salted caramel-style vanilla, toasted macadamia and white chocolate in a pocket-friendly mist you can carry everywhere.",
     "Sol de Janeiro Cheirosa '71 Perfume Mist 90ml is the travel-friendly women's size of the brand's warm amber gourmand. "
     "Caramelised vanilla and a hint of sea salt make the opening glow, then toasted macadamia and white chocolate give the heart a rich, creamy sweetness. "
     "Tonka bean and coconut blossom leave a soft, comforting trail that sits close to the skin. "
     "At 90ml it is easy to keep in a handbag for top-ups, and it can be sprayed on the body, hair and clothes.",
     C71, how("Spritz over the body whenever you like; it also works on hair and clothes.",
              "Carry it with you and re-spray during the day or before an evening out.",
              "The brand advises a patch test first. " + FLAM),
     "Amber · Gourmand", "Evenings out, travel and cooler days", [("Formula", "Vegan, cruelty-free")],
     [("Dessert-warm", "vanilla, macadamia and white chocolate for a cosy, feel-good scent."),
      ("Handbag size", "90ml is ideal for touch-ups on the go and for travel."),
      ("Hair, skin and clothes", "one mist to scent every layer."),
      ("A sweet little gift", "perfect for stockings, birthdays or anyone new to Sol de Janeiro.")],
     [("What does Cheirosa '71 smell like?", "Rich and cosy – caramelised vanilla with a salty edge, then nutty macadamia and white chocolate, finishing on tonka and coconut blossom."),
      ("Is the 90ml the same scent as the 240ml?", "Yes – it is the same Cheirosa '71 mist in a smaller, more portable bottle."),
      ("Is it suitable for daytime?", "Yes. It is a light mist, so it is easy to wear by day, while its warm gourmand character also suits evenings.")],
     "UPC 0081091203084 (Kroger/Smith's 3 oz URL) = supplier code without check digit; Space NK 90ml UK200028277 shows 8109120308484 (their format). 90ml / 3 oz = brand + Sephora US. Notes = brand + Space NK + Harrods. "
     "Amber gourmand = brand + Space NK. Vegan + CF = Sephora US + Ulta (240ml page). Hair use = brand FAQ + Space NK. Supplier 'Hair and Body Fragrance Mist' = older name. " + SUP)

# ---------------------------------------------------------------- 7 Cheirosa '76 240ml
mist("0810912036253", "Sol de Janeiro Cheirosa '76 Perfume Mist 240ml", "35.99", "240", "Cheirosa '76 Perfume Mist",
     ["Floral", "Oriental"], ["Floral", "Jasmine", "Fruity", "Vanilla"], ["Cheirosa 76", "Floral", "Amber", "Vegan"],
     ("Sol de Janeiro Cheirosa '76 Perfume Mist 240ml | Floral",
      "Shop Sol de Janeiro Cheirosa '76 Perfume Mist 240ml, an amber floral of black currant, pear nectar, midnight jasmine and vanilla crème. Free UK delivery."),
     "A moody, after-dark amber floral – black currant and pear nectar opening onto midnight jasmine and vanilla crème.",
     "Sol de Janeiro Cheirosa '76 Perfume Mist 240ml is a women's perfume mist with a sultry amber floral character – the scent formerly known as After Hours. "
     "It opens dark and juicy with black currant and pear nectar, then blooms into a heart of midnight jasmine, lush freesia and smooth vanilla crème. "
     "Amber woods and caramelised patchouli give the dry-down depth and warmth, making it the most evening-ready of the Cheirosa mists. "
     "The 240ml bottle lets you spray it freely from head to toe.",
     notes("Black Currant, Pear Nectar", "Midnight Jasmine, Vanilla Crème, Lush Freesia", "Amber Woods, Caramelised Patchouli"),
     how("Spritz from head to toe, anytime and anywhere.", "Reapply before heading out for the evening.", FLAM),
     "Amber · Floral", "Evenings, nights out and autumn/winter", [("Formula", "Vegan, cruelty-free")],
     [("Made for after dark", "jasmine and caramelised patchouli give it a seductive evening glow."),
      ("Juicy start", "black currant and pear nectar keep the opening bright and fruity."),
      ("Generous size", "240ml for spraying freely all over."),
      ("Gift-worthy", "a richer, moodier Sol de Janeiro scent for someone who loves florals with depth.")],
     [("What does Cheirosa '76 smell like?", "Dark and alluring: juicy black currant and pear, then night-blooming jasmine, freesia and vanilla crème, drying down to warm amber woods and patchouli."),
      ("Is Cheirosa '76 the same as After Hours?", "Yes – Cheirosa '76 is the new name for the After Hours perfume mist."),
      ("Is it more of a day or night scent?", "Its amber floral warmth is made for evenings and nights out, though a light spritz works by day in cooler months.")],
     "Supplier form column says 'Body Milk' – wrong: brand + Lookfantastic + Ulta + Sephora US/UK all list a perfume mist; built as Body Mist. '76 = former After Hours (brand blog + Sephora US + Musings of a Muse) – not Bom Dia. "
     "240ml/8.1 oz = brand + Sephora US. Notes = brand + Ulta + Sephora UK. Amber Floral = brand + Ulta. Vegan = Ulta + Sephora UK; cruelty-free = Ulta + Sephora US. Hair use only in retailer names – not claimed. EAN not found on any page (name/size match only). " + SUP)

# ---------------------------------------------------------------- 8 Cheirosa '91 240ml
mist("0810912034921", "Sol de Janeiro Cheirosa '91 Perfume Mist 240ml", "38.49", "240", "Cheirosa '91 Perfume Mist",
     ["Floral", "Fruity", "Gourmand"], ["Rose", "Fruity", "Sandalwood"], ["Cheirosa 91", "Rosa Charmosa", "Floral", "Fruity"],
     ("Sol de Janeiro Cheirosa '91 Perfume Mist 240ml | Rose",
      "Shop Sol de Janeiro Cheirosa '91 Perfume Mist 240ml, a floral gourmand of passionfruit, Rio pink rose, pistachio cream and honey caramel. Free UK delivery."),
     "A playful floral gourmand – passionfruit and pink pepper lighting up pink rose, pistachio cream and honey caramel.",
     "Sol de Janeiro Cheirosa '91 Perfume Mist 240ml is a women's perfume mist in Cheirosa '91, the scent of the brand's Rosa Charmosa range. "
     "It opens with tangy passionfruit and a fizz of pink pepper, then a heart of Rio pink rose and magnolia is softened by creamy pistachio. "
     "Honey caramel, amber, sandalwood and sugar crystals finish it with a warm, glossy sweetness, so the rose feels modern and edible rather than old-fashioned. "
     "The 240ml bottle is made for generous, everyday spritzing.",
     notes("Passionfruit, Pink Pepper", "Rio Pink Rose, Magnolia, Pistachio Cream", "Honey Caramel, Amber, Sandalwood, Sugar Crystals"),
     how("Spritz on wrists, neck and décolletage throughout the day.",
         "For more intensity, layer it with the Rosa Charmosa Dewy Cream.", FLAM),
     "Floral · Fruity · Gourmand", "Daytime, dates and spring/summer", [("Formula", "Cruelty-free"), ("Matching Range", "Rosa Charmosa")],
     [("A modern rose", "passionfruit and pistachio cream make the rose bright, sweet and fun."),
      ("Layers beautifully", "pair it with Rosa Charmosa Dewy Cream for a longer-lasting trail."),
      ("Big 240ml bottle", "spray freely every day."),
      ("Pretty present", "a fresh, romantic pick for anyone who loves rose with a sweet twist.")],
     [("What does Cheirosa '91 smell like?", "Fruity and rosy: tangy passionfruit and pink pepper, then pink rose and magnolia with creamy pistachio, settling into honey caramel, amber and sandalwood."),
      ("Is it the same as Cheirosa '91 Intense?", "No – this is the original Cheirosa '91 Perfume Mist. The Intense version is a separate product with a different blend."),
      ("Which product matches it?", "Cheirosa '91 is the Rosa Charmosa scent, so it pairs with Rosa Charmosa Dewy Cream.")],
     "Space NK shows 8109120349210 (their format of 0810912034921). Name/240ml = brand + Sephora US. Rosa Charmosa range = Sephora US + brand pairing. Notes = brand + Ulta + Space NK. Floral gourmand/fruity floral = brand + Ulta + Sephora US + Space NK. "
     "Cruelty-free = Ulta + Sephora US; vegan Ulta only – not used. Not the '91 Intense (different notes). How to use = Ulta + Sephora US. Hair use not claimed (brand page says body mist). " + SUP)

# ---------------------------------------------------------------- 9 Cheirosa '87 240ml
mist("0810912033603", "Sol de Janeiro Cheirosa '87 Perfume Mist 240ml", "39.99", "240", "Cheirosa '87 Perfume Mist",
     ["Floral"], ["Floral", "Vanilla"], ["Cheirosa 87", "Rio Radiance", "Floral", "Vegan"],
     ("Sol de Janeiro Cheirosa '87 Perfume Mist 240ml | Floral",
      "Shop Sol de Janeiro Cheirosa '87 Perfume Mist 240ml, a solar floral of coconut milk, warm sand, tuberose, ylang ylang and vanilla. Free UK delivery."),
     "A sun-soaked solar floral – coconut milk and warm sand giving way to glowing tuberose, ylang ylang and creamy vanilla.",
     "Sol de Janeiro Cheirosa '87 Perfume Mist 240ml is a women's perfume mist that bottles a day on a Brazilian beach – the scent previously known as Rio Radiance. "
     "It opens with milky leite de coco and the warmth of sun-heated sand, then a solar heart of tuberose and ylang ylang brings a radiant, sunscreen-and-flowers glow. "
     "Creamy vanilla and amber essence round it off with a soft, skin-warm finish. "
     "Made to be sprayed from head to toe, the 240ml bottle keeps that holiday feeling going all year.",
     notes("Leite de Coco (Coconut Milk), Warm Sand", "Solar Tuberose, Ylang Ylang", "Creamy Vanilla, Amber Essence"),
     how("Spritz from head to toe, anytime.", "Re-spray whenever you want a burst of sunshine.", FLAM),
     "Solar Floral", "Summer, holidays and sunny days", [("Formula", "Vegan, cruelty-free")],
     [("Holiday on the skin", "coconut milk and warm sand evoke a day at the beach."),
      ("Radiant florals", "tuberose and ylang ylang give a warm, glowing heart."),
      ("Soft finish", "vanilla and amber keep it creamy and comforting."),
      ("Big 240ml bottle", "plenty to share, pack and spray all summer.")],
     [("What does Cheirosa '87 smell like?", "Like sun-warmed skin on the beach: creamy coconut milk and warm sand, glowing tuberose and ylang ylang, then soft vanilla and amber."),
      ("Is Cheirosa '87 the same as Rio Radiance?", "Yes – Cheirosa '87 is the new name for the Rio Radiance perfume mist."),
      ("Is it only for summer?", "It is at its best in warm weather and on holiday, but many people wear it in winter as a reminder of sunshine.")],
     "Name 'Cheirosa 87 Perfume Mist', previously Rio Radiance = brand + Sephora US + Space NK. 240ml/8.1 oz = brand + Sephora US. Notes = brand + Ulta + Space NK. Solar Floral = brand + Ulta. Vegan + cruelty-free = Sephora US + Space NK + Ulta. "
     "Space NK code 8109120336104 does NOT match supplier 0810912033603 (may be the 90ml) – EAN not confirmed, please check the box. Shop already has Cheirosa '87 Rio Radiance 90ml (different size). " + SUP)

# ---------------------------------------------------------------- 10 Brazilian Crush Cheirosa '62 240ml
mist("0810912032569", "Sol de Janeiro Brazilian Crush Cheirosa '62 Perfume Mist 240ml", "34.49", "240", "Brazilian Crush Cheirosa '62 Perfume Mist",
     ["Gourmand"], ["Vanilla", "Sandalwood", "Jasmine"], ["Cheirosa 62", "Brazilian Crush", "Brazilian Bum Bum", "Gourmand", "Vegan"],
     ("Sol de Janeiro Brazilian Crush Cheirosa '62 Mist 240ml",
      "Shop Sol de Janeiro Brazilian Crush Cheirosa '62 Perfume Mist 240ml, the pistachio, salted caramel and vanilla scent of Bum Bum Cream. Free UK delivery."),
     "The cult sunny gourmand – pistachio and almond warming into salted caramel, vanilla and sandalwood.",
     "Sol de Janeiro Brazilian Crush Cheirosa '62 Perfume Mist 240ml is a women's hair and body mist in the brand's signature scent – the one that made Brazilian Bum Bum Cream famous. "
     "It opens nutty and bright with pistachio and almond, softens through a heart of heliotrope and jasmine petals, then melts into a moreish base of salted caramel, vanilla and sandalwood. "
     "The result is warm, sunny and addictive without feeling heavy. "
     "Spray it over skin, hair and clothes, or layer it over Bum Bum Cream for a longer-lasting trail.",
     C62, how("Spritz all over the body, anytime and anywhere.", "Spray on hair and clothes for a lingering scent.",
              "Layer over Brazilian Bum Bum Cream to make it last longer. The pistachio note is synthetic, but the brand says the product may contain trace tree nuts. " + FLAM),
     "Warm Gourmand", "Everyday wear, holidays and gifting; all year round",
     [("Formula", "Vegan"), ("Matching Range", "Brazilian Bum Bum")],
     [("The signature scent", "the pistachio and salted caramel fragrance fans recognise instantly."),
      ("Layers with Bum Bum Cream", "same scent, so the two build a richer, longer trail."),
      ("Hair, body and clothes", "one mist for every layer."),
      ("Full 240ml", "the big bottle for daily, generous spraying.")],
     [("Is it the same scent as Brazilian Bum Bum Cream?", "Yes – Cheirosa '62 is the fragrance of Brazilian Bum Bum Cream, so they pair perfectly."),
      ("What does Cheirosa '62 smell like?", "Warm and sunny: nutty pistachio and almond, a soft floral heart of heliotrope and jasmine, and a cosy finish of salted caramel, vanilla and sandalwood."),
      ("Is it suitable for people with nut allergies?", "The pistachio note is a synthetic fragrance, but the brand says the mist may contain trace tree nuts, so anyone with a nut allergy should check with the brand or avoid it.")],
     "Current brand name 'Cheirosa 62 Perfume Mist'; 'Brazilian Crush Cheirosa 62' = John Lewis + Cult Beauty + Sephora CA (supplier 'Crush Cheirosa 62'). 240ml/8.1 oz = brand + Sephora CA. Notes = brand + Lookfantastic + Sephora UK. "
     "Warm Gourmand = brand (+ Sephora CA). Vegan = Sephora CA + Sephora UK; cruelty-free 1 source – not used. Hair use = brand FAQ + Sephora UK + Cult Beauty. Trace tree nuts = brand. EAN not found on any page (name/size match only). " + SUP)

write_outputs()
