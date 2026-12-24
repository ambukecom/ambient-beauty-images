import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e17"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
PJ, PO = "Pepe Jeans", "Police"

# ---------------------------------------------------------------- 1 Cocktail Edition For Him gift set
frag(bc="8436581947441", vendor=PJ, title="Pepe Jeans For Him Cocktail Edition Eau de Toilette 30ml Gift Set with Shower Gel and Aftershave Balm",
     gender="Men", size="30", price="24.99", qty=5,
     pyr=[("Top", "Yuzu, Grapefruit, Violet Leaf"), ("Heart", "Ginger, Cardamom, Thyme"), ("Base", "Cedar, Dry Woods, Moss")],
     family="Woody · Spicy · Citrus", best_for="Warm-weather days, holidays and casual wear – spring and summer especially",
     hook="A zesty, summery trio for him – sparkling yuzu and grapefruit, a warm ginger-cardamom heart and a dry cedar finish, with matching shower gel and balm.",
     opening="The Pepe Jeans For Him Cocktail Edition Gift Set brings together a 30ml Eau de Toilette for men with a 50ml shower gel and a 50ml aftershave balm in the same scent. "
             "Cocktail Edition, launched in 2019, opens with a bright, juicy splash of yuzu and grapefruit sharpened by green violet leaf. "
             "The heart turns warmer and more aromatic as ginger, cardamom and thyme come through – the spicy kick that gives the 'cocktail' its bite. "
             "It dries down on cedar, dry woods and moss for a clean, slightly earthy finish. "
             "Use the shower gel first and finish with the balm after shaving to layer the fragrance through your routine.",
     extra_blocks=[("What's Inside", ul(["Pepe Jeans For Him Cocktail Edition Eau de Toilette spray, 30ml",
                                         "Pepe Jeans For Him Cocktail Edition shower gel, 50ml",
                                         "Pepe Jeans For Him Cocktail Edition aftershave balm, 50ml"]))],
     love=[("A full grooming routine", "shower gel, aftershave balm and eau de toilette share one fresh scent, from morning wash to final spritz."),
           ("Made for sunny days", "the citrus-and-ginger character feels lively and light in warm weather."),
           ("Travel-friendly 30ml", "a compact spray that slips easily into a gym bag or weekend case."),
           ("An easy present", "a ready-made three-piece set for birthdays, Christmas or Father's Day.")],
     faqs=[("What is in the Cocktail Edition gift set?", "A 30ml Pepe Jeans For Him Cocktail Edition Eau de Toilette spray, a 50ml shower gel and a 50ml aftershave balm."),
           ("Is Cocktail Edition the same as the original Pepe Jeans For Him?", "No. The original For Him is a fruity, coffee-tinged aromatic scent, while Cocktail Edition is a brighter woody-spicy blend built around yuzu, grapefruit and ginger."),
           ("Can I use the aftershave balm on its own?", "Yes. The balm is designed to soothe and condition skin after shaving, and it carries a light hint of the fragrance on its own or under the spray.")],
     note="Contents 30ml EDT + 50ml shower gel + 50ml aftershave balm = Cosmetify (Glamour Beauty listing) + IDN Cosmetics + supplier name. "
          "Notes = Cosmetify + Notino FR (Cocktail Edition 30ml) + TJ Hughes (Cocktail Edition 100ml) – identical pyramid; ScentAdvice lists the same notes untiered; IDN gives a different split (lemon-eucalyptus etc.) – majority used. "
          "Woody/spicy = Notino + TJ Hughes + Cosmetify. 2019 = ScentAdvice + TJ Hughes. EAN 8436581947441 not found online (no EAN match). Men = supplier + sources.",
     seo_t="Pepe Jeans For Him Cocktail Edition EDT 30ml Gift Set – Men's Woody",
     seo_d="Shop the Pepe Jeans For Him Cocktail Edition gift set: 30ml EDT, shower gel and aftershave balm. Yuzu, ginger and cedar. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Citrus"], fr=["Citrus", "Spicy", "Woody"], pname="For Him Cocktail Edition Eau de Toilette Gift Set",
     volume="30ml / 1 fl oz Eau de Toilette + 50ml Shower Gel + 50ml Aftershave Balm", **EDT)

# ---------------------------------------------------------------- 2 For Him gift set 100ml + 80ml SG
frag(bc="8411114057323", vendor=PJ, title="Pepe Jeans For Him Eau de Toilette 100ml Gift Set with Shower Gel",
     gender="Men", size="100", price="33.99", qty=5,
     pyr=[("Top", "Pineapple, Bergamot, Mandarin"), ("Heart", "Lavender, Nutmeg"), ("Base", "Coffee, Vanilla, Amberwood")],
     family="Aromatic · Fruity · Woody", best_for="Everyday wear, weekends and nights out – all year round",
     hook="A fresh-meets-cosy signature for him – juicy pineapple and bergamot, aromatic lavender and a smooth roasted-coffee base, paired with matching shower gel.",
     opening="The Pepe Jeans For Him Gift Set pairs a full 100ml Eau de Toilette for men with an 80ml shower gel in the same fragrance. "
             "The scent opens fruity and bright with pineapple, bergamot and mandarin. "
             "Lavender leads the heart, warmed by a touch of nutmeg for an aromatic, slightly spicy middle. "
             "It settles on roasted coffee, vanilla and amberwood, which give the dry-down its smooth, gently sweet and woody character. "
             "As an eau de toilette it feels easy and versatile, and starting with the shower gel lets the fragrance build from the shower onwards.",
     extra_blocks=[("What's Inside", ul(["Pepe Jeans For Him Eau de Toilette spray, 100ml",
                                         "Pepe Jeans For Him shower gel, 80ml"]))],
     love=[("Fresh to cosy", "a lively fruity start that turns into a warm coffee-and-vanilla trail."),
           ("Full-size bottle", "the set includes a generous 100ml eau de toilette, not a travel size."),
           ("Layer the scent", "the matching shower gel gives a light base for the spray to sit on."),
           ("A dependable gift", "a two-piece set that suits birthdays, Christmas and anniversaries.")],
     faqs=[("What does Pepe Jeans For Him smell like?", "Bright and fruity at first, then aromatic with lavender, finishing on a warm, smooth blend of coffee, vanilla and woods."),
           ("Is the shower gel the same scent as the eau de toilette?", "Yes. Both pieces carry the Pepe Jeans For Him fragrance, so you can use them together."),
           ("Is this a good everyday fragrance?", "Yes. As an eau de toilette with a fresh opening and soft, warm base, it is easy to wear day to day and also works for evenings out.")],
     note="Contents 100ml EDT + 80ml shower gel = Cosmetify (Perfume Click / Sense42 listings) + supplier name only – no second retailer found for this exact set; EAN 8411114057323 not found online. "
          "Notes = Notino FR (pineapple, bergamot, mandarin blossom / lavender, nutmeg / roasted coffee beans, vanilla, amber wood) + Moonpig For Him set (pineapple, bergamot, mandarin / nutmeg, coffee, lavender / amberwood, vanilla, roasted coffee) + Superdrug (citrus, bergamot, mandarin / lavender / coffee liqueur, woody). "
          "Aromatic fruity = Notino; fresh/spicy/sweet = Cosmetify. Men = supplier + sources. NEEDS REVIEW: confirm set contents and EAN on the physical box.",
     status="needs-review",
     seo_t="Pepe Jeans For Him Eau de Toilette 100ml Gift Set – Men's Aromatic",
     seo_d="Shop the Pepe Jeans For Him gift set: 100ml Eau de Toilette and 80ml shower gel. A fruity aromatic with lavender and coffee. Free UK delivery over £40.",
     of=["Aromatic", "Fruity"], fr=["Fruity", "Lavender"], pname="For Him Eau de Toilette Gift Set",
     volume="100ml / 3.4 fl oz Eau de Toilette + 80ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 3 London Calling For Her EDP 80ml
frag(bc="8436581945133", vendor=PJ, title="Pepe Jeans London Calling For Her Eau de Parfum 80ml",
     gender="Women", size="80", price="28.49", qty=5,
     pyr=[("Top", "Blackcurrant, Ginger, Gin, Lemon, Pear"), ("Heart", "Cucumber, Jasmine, Lily of the Valley, Orange Blossom"), ("Base", "Amberwood, Vanilla, Tonka Bean")],
     family="Fruity · Floral · Amber Vanilla", best_for="Brunches, parties and evenings out – spring and summer especially",
     hook="A sparkling, cocktail-inspired fruity floral – blackcurrant, gin and pear over jasmine, finishing on warm vanilla and tonka.",
     opening="Pepe Jeans London Calling For Her Eau de Parfum 80ml is a playful women's fragrance launched in 2021, with a fresh British-inspired twist on the brand's cocktail scents. "
             "It opens with a fizzy mix of blackcurrant, ginger, gin, lemon and juicy pear, like a long summer drink. "
             "The heart cools down with crisp cucumber alongside jasmine, lily of the valley and orange blossom. "
             "It dries down on amberwood, vanilla and tonka bean for a soft, sweet and warm finish. "
             "As an eau de parfum, it gives the bright opening a lasting, cosy trail.",
     love=[("Fun and fizzy", "a refreshing, drink-like opening that feels instantly upbeat."),
           ("Sweet but fresh", "cucumber and florals keep the vanilla base light rather than heavy."),
           ("Daytime to night", "bright enough for a garden party, warm enough for an evening out."),
           ("A cheerful gift", "an affordable eau de parfum for anyone who loves fruity, sweet scents.")],
     faqs=[("What does London Calling For Her smell like?", "Juicy and sparkling at first, with blackcurrant, pear and a gin-and-ginger fizz, then fresh and floral, settling into a soft vanilla-tonka warmth."),
           ("Is it a sweet fragrance?", "It leans sweet in the dry-down thanks to vanilla and tonka bean, but the fruity, cucumber-fresh start keeps it lively and easy to wear."),
           ("Is there a men's version?", "Yes, there is a London Calling For Him, but it is a different, spicier composition – this bottle is the women's eau de parfum.")],
     note="EAN 8436581945133 not found online (no EAN match). 80ml EDP = Druni + Cosmetify + Parfum-Centrum. "
          "Notes = Cosmetify + Parfum-Centrum + Parfumo (all list blackcurrant, ginger/ginger ale, gin, lemon, pear / cucumber, jasmine, lily of the valley, orange blossom / amberwood, vanilla, tonka); Druni gives a shorter list. "
          "Origin words (Madagascar/Bourbon) left out. 2021 = Parfumo + Cosmetify. Amber vanilla = Parfum-Centrum + Cosmetify; sweet-fruity = Parfumo. Women = supplier + sources.",
     seo_t="Pepe Jeans London Calling For Her Eau de Parfum 80ml – Women's Fruity",
     seo_d="Shop Pepe Jeans London Calling For Her 80ml Eau de Parfum. A fruity floral with blackcurrant, gin, jasmine and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla"], pname="London Calling For Her Eau de Parfum")

# ---------------------------------------------------------------- 4 London Calling For Him EDP 100ml
frag(bc="8436581945140", vendor=PJ, title="Pepe Jeans London Calling For Him Eau de Parfum 100ml",
     gender="Men", size="100", price="34.99", qty=5,
     pyr=[("Top", "Lemon, Plum, Clove"), ("Heart", "Clary Sage, Lavender, Sage"), ("Base", "Vanilla, Nutmeg, Patchouli")],
     family="Spicy · Fruity · Aromatic", best_for="Evenings, dates and cooler days – autumn and winter especially",
     hook="A warm, spiced fruity signature for him – lemon and plum lifted by clove, aromatic sage and lavender, and a vanilla-patchouli base.",
     opening="Pepe Jeans London Calling For Him Eau de Parfum 100ml is a confident men's fragrance launched in 2021. "
             "It opens with zesty lemon and rich, jammy plum, spiced up with clove for a fruity-warm first impression. "
             "The heart turns aromatic with clary sage, lavender and sage, giving it a clean, herbal backbone. "
             "It dries down on vanilla, nutmeg and patchouli for a smooth, sweet-spicy and slightly earthy trail. "
             "As an eau de parfum, it offers more depth and staying power than a light eau de toilette.",
     love=[("Spice with a twist", "plum and clove give a distinctive, fruity-warm opening that stands out from typical fresh scents."),
           ("Herbal and smooth", "sage and lavender keep it polished, while vanilla adds a comfortable warmth."),
           ("Big 100ml bottle", "plenty for regular wear across the colder months."),
           ("Great value gift", "an easy present for someone who likes warm, spicy fragrances.")],
     faqs=[("What does London Calling For Him smell like?", "Fruity and spicy at first with lemon, plum and clove, then herbal with sage and lavender, finishing warm and sweet with vanilla, nutmeg and patchouli."),
           ("Is it a fresh or a warm fragrance?", "It is mainly warm and spicy. The lemon gives a quick bright start, but the character is built on spice, herbs and a vanilla base."),
           ("Is it the same as London Calling For Her?", "No. The women's version is a fruity, gin-and-pear floral, while this men's eau de parfum is spicier and more aromatic.")],
     note="EAN 8436581945140 = Galaxus CH (London Calling EDP 100ml, men, 2021). 100ml = Galaxus + Druni + Parfum-Centrum. "
          "Notes = Parfumo (clove, lemon, plum chutney / clary sage, lavender, sage / vanilla, nutmeg, patchouli) + Cosmetify (same, untiered) + Parfum-Centrum (same tiers); makeup.uk partly agrees (lemon, spices / lavender, nutmeg, sage / vanilla). "
          "Druni's pyramid for Him copies the women's notes – ignored. 'Bourbon' origin left out. 2021 = Parfumo + makeup.uk + Galaxus. Spicy/fruity = Parfumo + Cosmetify. Men = supplier + sources.",
     seo_t="Pepe Jeans London Calling For Him Eau de Parfum 100ml – Men's Spicy",
     seo_d="Shop Pepe Jeans London Calling For Him 100ml Eau de Parfum for men. A warm spicy scent with plum, clove, lavender and vanilla. Free UK delivery over £40.",
     of=["Spicy", "Fruity", "Aromatic"], fr=["Spicy", "Fruity", "Lavender"], pname="London Calling For Him Eau de Parfum")

# ---------------------------------------------------------------- 5 SoBold EDP 100ml Refill
frag(bc="8436581949308", vendor=PJ, title="Pepe Jeans SoBold Eau de Parfum 100ml Refill",
     gender="Men", size="100", price="28.49", qty=5,
     pyr=[("Top", "Bergamot, Mandarin, Freshly Washed T-Shirt Accord"), ("Heart", "Lavender, Clary Sage, Violet Leaf"), ("Base", "Tobacco, White Leather, Tonka Bean, Vetiver")],
     family="Aromatic · Leather · Woody", best_for="Everyday wear, the office and evenings out – all year round",
     hook="A clean, rebellious aromatic for him – crisp bergamot and a fresh-laundry accord over lavender, with tobacco and white leather underneath.",
     opening="Pepe Jeans SoBold Eau de Parfum 100ml Refill is the refill bottle for the men's SoBold eau de parfum, a fragrance the brand describes as full of character, power and rebellion. "
             "It opens fresh and bright with bergamot and mandarin, plus a clean 'freshly washed T-shirt' accord. "
             "Lavender, clary sage and violet leaf form an aromatic, green heart. "
             "It dries down on tobacco, white leather, toasted tonka and vetiver – this is where the 'bold' comes in, adding a smooth, slightly smoky depth. "
             "As an eau de parfum, it is made for a confident, lasting trail.",
     extra_blocks=[("About the Refill", ul(["100ml refill of SoBold Eau de Parfum for men",
                                            "Use it to top up your refillable SoBold eau de parfum bottle instead of buying a new one"]))],
     love=[("Refill and reuse", "keep your SoBold bottle going and cut down on packaging."),
           ("Clean but deep", "fresh laundry and citrus up top, tobacco and leather in the dry-down."),
           ("Versatile wear", "smart enough for the office, with enough depth for an evening out."),
           ("Great value", "a full 100ml of eau de parfum for SoBold fans.")],
     faqs=[("Is this the same scent as SoBold Eau de Parfum?", "Yes. It is the SoBold Eau de Parfum, supplied in a 100ml refill bottle for topping up your existing SoBold bottle."),
           ("What does SoBold smell like?", "Fresh and clean at first with citrus and a laundry-like accord, then aromatic with lavender and sage, finishing on smooth tobacco, white leather and tonka."),
           ("Do I need the original bottle?", "Yes, the refill is meant to top up the refillable SoBold eau de parfum bottle, which you keep and spray from. Check your bottle is the refillable SoBold eau de parfum before topping up.")],
     note="100ml EDP refill + notes = Pepe Jeans UK + EU brand pages (sobold eau de parfum refill PMF100240AA) + FragranceNet (SoBold EDP refillable spray; same notes, 2023, masculine). "
          "Brand writes the name 'sobold' (one word) – supplier 'So Bold'. 'Haitian' origin left out. EAN 8436581949308 not found online. "
          "Brand page does not say whether the refill has a spray – description avoids the claim; dispenser metafield left out, product form Liquid. Men = supplier + FragranceNet (brand page gives no gender).",
     seo_t="Pepe Jeans SoBold Eau de Parfum 100ml Refill – Men's Aromatic Leather",
     seo_d="Shop the Pepe Jeans SoBold 100ml Eau de Parfum refill for men. An aromatic scent with bergamot, lavender, tobacco and leather. Free UK delivery over £40.",
     of=["Aromatic", "Leather", "Woody"], fr=["Lavender", "Citrus", "Woody"], pname="SoBold Eau de Parfum Refill")
P[-1]["mf"]["product-form"] = ["Liquid"]
del P[-1]["mf"]["dispenser-type"]

# ---------------------------------------------------------------- 6 Police Gentleman EDT 100ml
frag(bc="0679602241106", vendor=PO, title="Police Gentleman Eau de Toilette 100ml",
     gender="Men", size="100", price="21.49", qty=1,
     pyr=[("Top", "Bergamot, Lemon, Grapefruit, Mandarin, Cardamom, Pepper"), ("Heart", "Geranium, Cinnamon, Saffron, Tobacco, Quince"),
          ("Base", "Patchouli, Vetiver, Cedarwood, Sandalwood, Tonka Bean, Musk")],
     family="Oriental · Spicy · Woody", best_for="Office days, dinners and evenings – autumn and winter especially",
     hook="A warm, polished spicy-woody scent for men – sparkling citrus and pepper, a saffron-tobacco heart and a smooth sandalwood-tonka base.",
     opening="Police Gentleman Eau de Toilette 100ml is a refined men's fragrance with a classic, well-dressed character. "
             "It opens with a lively mix of bergamot, lemon, grapefruit and mandarin, sharpened by cardamom and pepper. "
             "The heart warms up with geranium, cinnamon, saffron, tobacco and a fruity hint of quince – the spicy, slightly smoky core that gives it its gentlemanly feel. "
             "It dries down on patchouli, vetiver, cedarwood, sandalwood, tonka bean and musk for a smooth, woody finish. "
             "As an eau de toilette, it is easy to wear from day into evening.",
     love=[("Smart and warm", "spice and tobacco give a grown-up, put-together feel without being heavy."),
           ("Citrus lift", "a fresh, peppery opening keeps it lively at the start."),
           ("Day-to-night", "comfortable at the office and confident enough for dinner."),
           ("Budget-friendly classic", "a 100ml bottle that makes a great-value present.")],
     faqs=[("What does Police Gentleman smell like?", "Fresh citrus and pepper at first, then a warm, spicy heart of saffron, cinnamon and tobacco, finishing on smooth woods, tonka and musk."),
           ("Is Police Gentleman suitable for the office?", "Yes. It is warm and spicy but polished, so a couple of sprays work well for work as well as evenings."),
           ("Is it better in winter or summer?", "Its saffron, tobacco and woody base make it especially good in cooler months, though the citrus opening keeps it wearable all year.")],
     note="EAN 0679602241106 = The Perfume Shop (Police Gentleman EDT Spray 100ml). 100ml EDT = TPS + Notino UK. "
          "Notes = TPS + Notino UK (bergamot, lemon/citron, grapefruit, mandarin/tangerine, cardamom, pepper / geranium, cinnamon, saffron, tobacco, quince / patchouli, vetiver, cedar, sandalwood, tonka, musk); oakmoss (TPS) vs oak (Notino) disagree – left out. "
          "Oriental = TPS; spicy woody = Notino. Launch year left out (TPS only). Men = supplier + sources.",
     seo_t="Police Gentleman Eau de Toilette 100ml – Men's Spicy Woody",
     seo_d="Shop Police Gentleman 100ml Eau de Toilette for men. A warm spicy woody fragrance with citrus, saffron, tobacco and sandalwood. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Woody"], fr=["Spicy", "Woody", "Citrus", "Sandalwood"], pname="Gentleman Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Police To Be Born To Shine Woman EDP 75ml
frag(bc="0679602159104", vendor=PO, title="Police To Be Born To Shine Woman Eau de Parfum 75ml",
     gender="Women", size="75", price="23.99", qty=5,
     pyr=[("Top", "Mandarin, Bergamot, Apple Blossom, Cinnamon"), ("Heart", "Plum, Rose, Jasmine, Coffee"), ("Base", "Patchouli, Sandalwood, Vanilla, Cashmere Wood")],
     family="Oriental · Gourmand · Floral", best_for="Evenings, parties and date nights – autumn and winter especially",
     hook="A sweet, rebellious oriental for women – mandarin and cinnamon, a heart of plum, rose and coffee, and a creamy vanilla finish.",
     opening="Police To Be Born To Shine Woman Eau de Parfum 75ml is a confident women's fragrance from the Police To Be collection, launched in 2022. "
             "It opens with bright mandarin and bergamot softened by apple blossom, with a warm spark of cinnamon. "
             "The heart brings together juicy plum, rose and jasmine with a rich coffee accord, giving it its gourmand edge. "
             "It settles on patchouli, sandalwood, vanilla and cashmere wood for a smooth, warm and enveloping dry-down. "
             "As an eau de parfum, it is made to leave a lingering, noticeable trail – the 'shine' in its name.",
     love=[("Sweet with attitude", "coffee, cinnamon and vanilla give a warm, gourmand character with a bold twist."),
           ("Florals with depth", "rose and jasmine are wrapped in plum and woods for a rich, grown-up feel."),
           ("Middle-size 75ml", "a handy size between the 40ml and 125ml bottles of the range."),
           ("Night-out ready", "a warm, eye-catching scent for parties and evenings.")],
     faqs=[("What does Born To Shine Woman smell like?", "Bright citrus and cinnamon at first, then a fruity-floral heart of plum, rose and jasmine with coffee, drying down to warm vanilla, patchouli and soft woods."),
           ("Is it a gourmand fragrance?", "Yes, in part. The coffee accord and vanilla give it a sweet, gourmand side, balanced by florals and woods – retailers class it as an oriental vanilla scent."),
           ("Is there a men's Born To Shine?", "Yes, Police also makes To Be Born To Shine for Men, a separate eau de toilette. This bottle is the women's eau de parfum.")],
     note="EAN 0679602159104 not found online (no EAN match). 75ml EDP = Lyko + Red Label Outlet (40/75/125ml range = Red Label + Lyko). "
          "Notes = Lyko + Superdrug (125ml) + Red Label Outlet (identical: mandarin, bergamot, apple blossom, cinnamon / plum, rose, jasmine, coffee / patchouli, sandalwood, vanilla, cashmere wood); Parfumo adds cedarwood/Pomarose. "
          "Origin words (Italian, damask, white) left out. 2022 = Parfumo + Red Label Outlet. Oriental vanilla = Superdrug; gourmand amber = Lyko + Red Label. Men's version exists in store (To Be Born To Shine Men EDT 75ml). Women = supplier + sources.",
     seo_t="Police To Be Born To Shine Woman Eau de Parfum 75ml – Women's Oriental",
     seo_d="Shop Police To Be Born To Shine Woman 75ml Eau de Parfum. A sweet oriental with mandarin, plum, coffee and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand", "Floral"], fr=["Vanilla", "Rose", "Jasmine", "Spicy"], pname="To Be Born To Shine Woman Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
