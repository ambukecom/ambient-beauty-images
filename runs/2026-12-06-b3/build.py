import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# 1 Ted Baker Amelia set (needs-review: heart notes + family unconfirmed, EAN on marketplace listings only)
t = "Ted Baker Amelia Eau de Toilette 50ml Gift Set with 100ml Hand Cream"
FS("5060523017461", "Ted Baker", t, "Women", "50", "29.49", 5,
   [("Top", "Rhubarb, Magnolia"), ("Base", "Tonka Bean, Maple")],
   "Floral · Sweet · Woody", "Daytime, weekends and gifting; autumn and winter",
   "A softly sweet floral with a tangy rhubarb spark, creamy magnolia and a cosy tonka and maple finish.",
   "Ted Baker Amelia Eau de Toilette 50ml Gift Set is a women's fragrance set from Ted Baker's Floret collection, pairing Amelia with a matching hand cream. The scent begins with a bright, slightly tart twist of rhubarb softened by the creamy petals of magnolia. As it settles, it turns warmer and more comforting, drying down to a smooth, gently sweet base of tonka bean and maple that feels cosy rather than sugary – a pretty, easy-to-wear fragrance with a little edge.",
   [("A pampering pair", "spray on Amelia, then smooth on the hand cream for a softer, longer-lasting veil of scent."),
    ("Unusual and approachable", "the tangy rhubarb opening sets it apart from everyday florals without being challenging."),
    ("Comforting finish", "the tonka and maple base gives a warm, snug feel that suits cooler days."),
    ("Ready to give", "boxed as a Ted Baker gift set, ideal for birthdays, Christmas or a thoughtful treat.")],
   [("What's in the Ted Baker Amelia gift set?", "Ted Baker Amelia Eau de Toilette 50ml and a 100ml hand cream, presented in a gift box."),
    ("What does Amelia smell like?", "Fresh and a little tart at first, like rhubarb with creamy white petals, then softly sweet and warm as the tonka and maple come through."),
    ("Is Amelia part of the Floret range?", "Yes. Amelia belongs to Ted Baker's Floret (Floralicious) family of fragrances, alongside scents such as Polly.")],
   "needs-review: EAN 5060523017461 matched only on 2 eBay UK listings (50ml EDT + 100ml hand cream; RRP £25, 2020); TJ Hughes sells same set (no EAN). Notes: top rhubarb, magnolia and base tonka, maple agreed by Boots (Floret Amelia) + FragranceNet (+ Parfumo unpositioned); heart NOT confirmed (FragranceNet only: licorice, jasmine, heliotrope) – heart tier left out. Almond/patchouli single source – left out. Family not confirmed by an authoritative source ('Floral · Sweet · Woody' is descriptive from the notes) – check. Women." + AW,
   "Ted Baker Amelia Eau de Toilette 50ml Gift Set – Women's Floral",
   "Shop the Ted Baker Amelia 50ml Eau de Toilette gift set with hand cream. A sweet floral for women with rhubarb, magnolia, tonka and maple notes.",
   ["Floral", "Gourmand"], ["Floral"], "Amelia Gift Set",
   extra_blocks=[("What's Inside", ul(["Ted Baker Amelia Eau de Toilette 50ml", "Ted Baker Amelia Hand Cream 100ml"]))],
   volume="50ml Eau de Toilette + 100ml Hand Cream", status="needs-review", **EDT)

# 2 Ted Baker Polly set (needs-review: accessory purse vs cardholder)
t = "Ted Baker Polly Eau de Toilette 50ml Gift Set with Cardholder"
FS("5060412679091", "Ted Baker", t, "Women", "50", "23.99", 5,
   [("Top", "Mandarin, Peach, Red Berries"), ("Heart", "Jasmine, Honeysuckle, Peony"), ("Base", "Vanilla, Patchouli, Amber, White Musk")],
   "Fruity · Floral", "Everyday wear, brunches and gifting; spring and summer",
   "A playful fruity floral of juicy peach and red berries, sweet honeysuckle and a soft vanilla musk.",
   "Ted Baker Polly Eau de Toilette 50ml Gift Set is a women's fruity floral set from Ted Baker's Floralicious collection, pairing Polly with a Ted Baker accessory. It opens with a cheerful burst of mandarin, ripe peach and red berries. A pretty, sunny heart of jasmine, honeysuckle and peony follows, and the scent settles into a soft, warm base of vanilla, amber, white musk and a touch of patchouli that keeps it from feeling too sugary.",
   [("A two-in-one present", "a favourite Ted Baker fragrance plus a stylish little extra in one box."),
    ("Bright, happy character", "juicy fruit and blossom make it an easy, cheerful scent for day-to-day wear."),
    ("Handbag-friendly size", "the 50ml bottle is easy to keep close for a spritz on the go."),
    ("Signature Ted Baker style", "a pretty spray bottle topped with the brand's T-shaped cap.")],
   [("What does Ted Baker Polly smell like?", "Like a bowl of summer fruit next to a vase of blossom – peach, mandarin and berries over honeysuckle and jasmine, finishing soft and creamy."),
    ("Is this the same as Floret Polly?", "Yes. Polly is part of Ted Baker's Floralicious collection and has also been sold as Floret Polly – it is the same fruity floral Eau de Toilette."),
    ("Who would this gift set suit?", "Anyone who likes light, sweet and fruity florals; the 50ml size and accessory make it a lovely birthday or Christmas gift, including for teens and young adults.")],
   "needs-review: EAN 5060412679091 matched on The Perfume Shop (32180EDTXS) which lists 50ml EDT + a PINK PURSE; supplier and Cosmetify (no EAN) say cardholder – titled 'with Cardholder' per supplier; CHECK THE BOX and change title/What's Inside if it is a purse. Only one EAN source found. Notes agreed by Ted Baker official, Boots, Ocado, Cosmetify (peony positioned as heart by Ted Baker + Cosmetify). Family fruity floral (Boots, Superdrug). T-shaped lid (Ted Baker). Women." + AW,
   "Ted Baker Polly Eau de Toilette 50ml Gift Set – Women's Fruity Floral",
   "Shop Ted Baker Polly 50ml Eau de Toilette gift set for women. A fruity floral with peach, red berries and vanilla. Free UK delivery over £40.",
   ["Fruity", "Floral"], ["Fruity", "Floral", "Jasmine", "Vanilla"], "Polly Gift Set",
   extra_blocks=[("What's Inside", ul(["Ted Baker Polly Eau de Toilette 50ml", "Ted Baker cardholder"]))],
   volume="50ml Eau de Toilette + Cardholder", status="needs-review", **EDT)

# 3 Ted Baker Original Skinwear 200ml + socks (needs-review: EAN not matched)
t = "Ted Baker Original Skinwear Eau de Toilette 200ml Gift Set with Socks"
FS("5060523017867", "Ted Baker", t, "Men", "200", "26.49", 5,
   [("Top", "Lime, Bergamot, Lemon"), ("Heart", "Rosemary, Cypress, Juniper"), ("Base", "Sandalwood, Amber, Musk, Cedar")],
   "Citrus · Aromatic · Woody", "Everyday wear, the office and the gym; spring and summer, worn all year",
   "A clean, zesty classic of lime and bergamot over aromatic rosemary and juniper, finished with smooth sandalwood.",
   "Ted Baker Original Skinwear Eau de Toilette 200ml Gift Set is a men's set built around Skinwear, the first fragrance Ted Baker launched back in 1998, paired with two pairs of socks. True to its name, it is designed to feel like a fresh second skin: it opens with a sharp, sparkling mix of lime, bergamot and lemon, moves into a crisp herbal heart of rosemary, cypress and juniper, and dries down to a soft, woody base of sandalwood, cedar, amber and musk.",
   [("Big bottle, great value", "a generous 200ml of an everyday favourite, so you can spray freely."),
    ("Fresh without fuss", "citrus and herbs keep it light and clean – an easy choice for work and weekends."),
    ("A fun extra", "two pairs of socks make it a playful, practical present."),
    ("A Ted Baker original", "the brand's first ever fragrance and still a go-to for fresh, relaxed style.")],
   [("What does Ted Baker Skinwear smell like?", "Like a fresh shower and a clean shirt – zingy lime and lemon, a crisp herbal middle and a soft, woody, slightly ambery finish."),
    ("Is it suitable for everyday wear?", "Yes. It is light and clean rather than heavy, so it works for the office, the gym and casual days; reapply from the large bottle as you like, as Eau de Toilette is lighter than Eau de Parfum."),
    ("What's in the gift set?", "Ted Baker Original Skinwear Eau de Toilette 200ml and two pairs of socks, presented in a gift box.")],
   "needs-review: EAN 5060523017867 NOT matched anywhere (eBay listings with this exact title could not be opened); Sports Direct/Flannels sell a 'Ted Baker Sock EDT Set' 200ml EDT + 2 pairs of socks (fragrance not named) and B&M a women's version – contents taken from supplier; check box. Notes agreed by Parfumo + The Perfume Shop 200ml page (gift-set page 39453EDTGS differs – ignored). 1998, Ted Baker's first fragrance (Parfumo, The Perfume Shop). Men." + AW,
   "Ted Baker Skinwear Eau de Toilette 200ml Gift Set – Men's Citrus",
   "Shop the Ted Baker Original Skinwear 200ml Eau de Toilette gift set with socks. A fresh citrus aromatic for men with lime, rosemary and sandalwood.",
   ["Citrus", "Aromatic", "Woody"], ["Citrus", "Fresh", "Woody"], "Original Skinwear Gift Set",
   extra_blocks=[("What's Inside", ul(["Ted Baker Original Skinwear Eau de Toilette 200ml", "2 pairs of socks"]))],
   volume="200ml / 6.8 fl oz Eau de Toilette + 2 pairs of socks", status="needs-review", **EDT)

# 4 Ted Baker W 30ml + body wash
t = "Ted Baker W Eau de Toilette 30ml Gift Set with 150ml Body Wash"
FS("5060523019175", "Ted Baker", t, "Women", "30", "20.49", 5,
   [("Top", "Violet, Peony, Fig Leaf"), ("Heart", "Raspberry, Orchid"), ("Base", "Cedarwood, Vanilla")],
   "Floral · Fruity", "Daytime, weekends and gifting; spring and summer",
   "A pretty floral fruity of violet and peony, a juicy raspberry heart and a soft vanilla-cedar finish.",
   "Ted Baker W Eau de Toilette 30ml Gift Set is a women's fragrance set featuring W, the floral fruity scent Ted Baker introduced in 2002 in its distinctive pink glass bottle, paired with a matching body wash. It opens on a delicate, slightly green bouquet of violet, peony and fig leaf. The heart turns sweeter and more playful with raspberry and orchid, before the scent settles into a gentle base of cedarwood and creamy vanilla that stays soft on the skin.",
   [("Layer it up", "start with the body wash in the shower, then spray W for a more lasting, all-over scent."),
    ("Girly but grown-up", "fresh violet and fig leaf keep the sweet raspberry and vanilla from feeling sugary."),
    ("Perfect starter size", "the 30ml bottle is ideal for handbags and for trying a new signature scent."),
    ("Easy to gift", "a ready-boxed Ted Baker set at a friendly price.")],
   [("What does Ted Baker W smell like?", "Soft and pretty: powdery violet and fresh peony with a hint of green fig leaf, then sweet raspberry and orchid, drying down to warm vanilla and smooth cedar."),
    ("Is W the same as Ted Baker Woman Pink?", "No. W is Ted Baker's 2002 floral fruity Eau de Toilette in the pink bottle; Woman Pink is a different fragrance from the Ted Baker Woman line."),
    ("What's in the gift set?", "Ted Baker W Eau de Toilette 30ml and a 150ml body wash, presented in a gift box.")],
   "EAN 5060523019175 matched on Rainbow Cosmetics ('Ted Baker W 30ml EDT, 150ml Body Wash Gift Set for Women') and Superdrug 'Giftset for Her' (code 815684; older cached page says 200ml body wash) – 150ml kept per supplier, Rainbow and Amazon listing; check box. Supplier 'W Pink' / 'shower gel': no separate W Pink scent found, it is W (pink bottle); retailers call it body wash. Notes agreed by Parfumo, Rainbow, Superdrug W 75ml (cassis only 2 – left out). 2002 (Parfumo, Rainbow). Family floral fruity (Superdrug). Women." + AW,
   "Ted Baker W Eau de Toilette 30ml Gift Set – Women's Floral Fruity",
   "Shop the Ted Baker W 30ml Eau de Toilette gift set with body wash. A floral fruity for women with violet, peony, raspberry and vanilla notes.",
   ["Floral", "Fruity"], ["Floral", "Fruity", "Vanilla"], "W Gift Set",
   extra_blocks=[("What's Inside", ul(["Ted Baker W Eau de Toilette 30ml", "Ted Baker W Body Wash 150ml"]))],
   volume="30ml / 1 fl oz Eau de Toilette + 150ml Body Wash", **EDT)

HOW = lambda extra=(), can=True: ul(["Shake the can well before use." if can else "Shake well before use.",
                          "Hold about 15cm from clean, dry skin and spray evenly.",
                          "Do not use on irritated or broken skin, and keep away from the eyes."] + list(extra))

def deo(bc, title, gender, price, qty, form, size, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=title.split(" Blue")[0] if title.startswith("Antonio") else "Adidas",
        type="Bath & Body", gender=gender, cat=TAXON["deodorant"], price=price, cmp=None, qty=qty, form=form,
        size=size, unit="ml", gpc=GPC["personal-care"], tags=tags, seo=seo, mf={},
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

# 5 Adidas Pure Game deo spray 150ml (needs-review)
deo("3607345373393", "Adidas Pure Game Deodorant Spray 150ml", "Men", "13.49", 5, "Deodorant Spray", "150",
    ["Adidas", "Men", "Bath & Body", "Deodorant", "Body Spray", "Pure Game", "Woody"],
    ("Adidas Pure Game Deodorant Spray 150ml – Men's Body Spray",
     "Shop Adidas Pure Game Deodorant Spray 150ml for men. An everyday body spray carrying the confident, sporty Pure Game scent, for a fresh daily finish."),
    "A sporty everyday deodorant spray carrying the confident Pure Game scent – fresh up top, warm and woody underneath.",
    "Adidas Pure Game Deodorant Spray 150ml is a men's deodorant body spray that brings the Pure Game fragrance into your daily routine. It helps keep you feeling fresh through training, matches and long days, with a lively, fresh opening that settles into a warmer woody trail. A quick spray after showering is all it takes, and it pairs naturally with the Pure Game Eau de Toilette and shower gel.",
    [("Scent", "<p>Fresh and lively with a warm, woody undertone, in the style of the Pure Game fragrance.</p>"),
     ("How to Use", HOW())],
    [("Brand", "Adidas"), ("Product Name", "Pure Game"), ("Product Type", "Deodorant body spray"),
     ("Size", "150ml"), ("Scent", "Fresh · Woody"), ("Gender", "Men"), ("Best For", "Sport, gym bag and everyday use; all year")],
    [("Game-day freshness", "a quick, easy spray to feel clean and ready before or after sport."),
     ("Match your routine", "pairs with Pure Game Eau de Toilette and shower gel for one consistent scent."),
     ("Great value", "a full 150ml can that slots straight into the gym bag.")],
    [("Does it smell like Pure Game aftershave?", "It carries the Pure Game scent – fresh at first with a warm, woody undertone – so it sits well alongside the Eau de Toilette."),
     ("When is the best time to use it?", "Straight after a shower or before heading out to train – a quick all-over spray gives a fresh, sporty finish that suits everyday wear all year round."),
     ("Can I use it all over?", "Yes, it is a body spray: hold it about 15cm away and mist over clean, dry skin, avoiding the face and any irritated skin.")],
    "needs-review",
    "needs-review: EAN 3607345373393 matched on Brasty ('Pure Game Deospray for men 150 ml', aerosol) only; Alza.sk and PL shops in search results only (pages failed). This looks like an older Coty-era code (Superdrug uses 3607347439233; relaunch 3616303440909) – formula version, claims (24h/48h, vegan) and exact notes NOT confirmed, so no claims or notes given; scent kept general (Brasty: citrus with woody undertones; Pure Game EDT woody spicy per Superdrug + Parfumo). Aluminium not confirmed (older version has none) – called deodorant per supplier. Check can. Google category Personal Care (2915). Men.")

# 6 Adidas Pure Game deodorant natural spray 75ml (glass)
deo("3616303322045", "Adidas Pure Game Deodorant Natural Spray 75ml", "Men", "13.49", 5, "Deodorant Spray", "75",
    ["Adidas", "Men", "Bath & Body", "Deodorant", "Deodorant Natural Spray", "Pure Game", "Aromatic Woody"],
    ("Adidas Pure Game Deodorant Natural Spray 75ml – Men's Aromatic Woody",
     "Shop Adidas Pure Game Deodorant Natural Spray 75ml for men. A perfumed glass-bottle deodorant with basil, black pepper, lavender and tonka notes."),
    "A perfumed, aromatic woody deodorant with peppery basil, lavender and a warm patchouli-tonka finish.",
    "Adidas Pure Game Deodorant Natural Spray 75ml is a men's perfumed deodorant in a glass bottle – closer to a light fragrance than a gym-bag can. It opens with an energising hit of basil and black pepper, moves into a clean lavender heart, and settles into a warmer base of patchouli and tonka bean. Use it as a fresh, scented finish after showering, on its own or alongside the Pure Game Eau de Toilette.",
    [("Fragrance Notes", kd([("Top", "Basil, Black Pepper"), ("Heart", "Lavender"), ("Base", "Patchouli, Tonka Bean")])),
     ("How to Use", ul(["Spray onto clean, dry skin, such as the underarms, chest or neck.",
                        "Do not spray towards the eyes or onto irritated or broken skin.",
                        "Contains alcohol: flammable, keep away from heat and flames."]))],
    [("Brand", "Adidas"), ("Product Name", "Pure Game"), ("Product Type", "Perfumed deodorant natural spray (glass bottle)"),
     ("Size", "75ml / 2.5 fl oz"), ("Scent", "Aromatic · Woody · Spicy"), ("Gender", "Men"), ("Best For", "Daily use and layering with the EDT; all year")],
    [("Feels like a fragrance", "a perfumed deodorant in a glass bottle, more refined than a standard aerosol."),
     ("Peppery and fresh", "basil and black pepper give it a sporty energy that suits active days."),
     ("Built to layer", "wear it with Pure Game Eau de Toilette to deepen and extend the scent.")],
    [("What's the difference between this and the Pure Game aerosol?", "This is a non-aerosol perfumed deodorant in a glass bottle with a natural spray, so it feels closer to a light fragrance; the aerosol is a body spray in a can."),
     ("What does it smell like?", "Fresh and spicy at first – green basil and cracked pepper – then clean lavender, finishing warm and slightly sweet with patchouli and tonka."),
     ("Will it stop me sweating?", "No. It is a deodorant, not an anti-perspirant: it contains no aluminium and is made to keep you smelling fresh rather than to reduce sweat.")],
    "done",
    "EAN 3616303322045 matched on op-cosmetic.sk ('deodorant in glass', INCI: alcohol denat., no propellant, no aluminium) and drogeria.nl ('natural body spray deodorant'); also Galaxus, parfumeshop.eu. Supplier name 'Perfumed Deodorant 75ml' – titled 'Deodorant Natural Spray' as retailers do. Notes: the two EAN pages give different versions (original vs 2022 relaunch) – only the agreed notes listed (basil, black pepper / lavender / patchouli, tonka). No claims (24h, vegan) confirmed – none made. Contains alcohol. Google category Personal Care (2915). Men.")

# 7 Adidas UEFA Champions League Goal deo body spray 150ml (supplier Unisex kept)
deo("3616305824912", "Adidas UEFA Champions League Goal Deo Body Spray 150ml", "Unisex", "13.49", 5, "Deodorant Spray", "150",
    ["Adidas", "Unisex", "Bath & Body", "Deodorant", "Body Spray", "UEFA Champions League", "Fougere"],
    ("Adidas UEFA Champions League Goal Deo Body Spray 150ml – Fougère",
     "Shop Adidas UEFA Champions League Goal Deo Body Spray 150ml. A fresh, sporty fougère with orange, pineapple, lavender, sage and patchouli notes."),
    "A fresh, sporty fougère with a juicy orange and pineapple kick, herbal lavender and sage, and a mossy, earthy finish.",
    "Adidas UEFA Champions League Goal Deo Body Spray 150ml is an aerosol deodorant body spray from the Adidas UEFA Champions League Goal edition, made for match days and everyday freshness alike. The scent bursts open with zesty orange and juicy pineapple, then turns aromatic with geranium, lavender and sage – the classic heart of a fougère – before drying down to a grounded base of moss, patchouli and vetiver.",
    [("Fragrance Notes", kd([("Top", "Orange, Pineapple"), ("Heart", "Geranium, Lavender, Sage"), ("Base", "Moss, Patchouli, Vetiver")])),
     ("How to Use", HOW())],
    [("Brand", "Adidas"), ("Product Name", "UEFA Champions League Goal"), ("Product Type", "Deodorant body spray (aerosol)"),
     ("Size", "150ml"), ("Scent", "Fougère · Fresh · Aromatic"), ("Gender", "Unisex"), ("Best For", "Sport, match days and the gym bag; all year")],
    [("Match-day energy", "a bright, fruity opening that gives an instant lift before kick-off or a training session."),
     ("Classic fougère backbone", "lavender, geranium and moss give it a clean, barbershop-fresh character."),
     ("A gift for football fans", "the Champions League Goal edition is an easy stocking filler for any fan."),
     ("Pairs with the range", "use with the matching Goal shower gel for a consistent scent.")],
    [("What does UEFA Champions League Goal smell like?", "Sporty and fresh: sweet orange and pineapple up front, a herbal lavender-and-sage middle, then an earthy, mossy finish with patchouli and vetiver."),
     ("Is it a deodorant or an anti-perspirant?", "It is a deodorant body spray: its formula contains no aluminium, so it keeps you smelling fresh rather than reducing sweat."),
     ("Who is it for?", "It is sold here as unisex. Most retailers market the Goal edition to men, but anyone who likes fresh, aromatic sporty scents can wear it.")],
    "done",
    "EAN 3616305824912 matched on Superdrug ('Adidas UEFA Champions League Goal Deo Body Spray 150ml') and La Famille à Table (INCI: butane/isobutane/propane, alcohol denat., no aluminium – its 'antiperspirant' title contradicted by INCI, not used). Notes agreed by Superdrug + Cosmetify (cardamom Superdrug only – left out); fougère (both). 48h claim only on sibling EAN – not claimed. GENDER: supplier says Unisex – kept per runbook; retailers (La Famille à Table, Cosmetify, Galaxus) market it to MEN – owner to confirm. Google category Personal Care (2915).")

# 8 Adidas Victory League deo 150ml (needs-review)
deo("3616303441043", "Adidas Victory League Deodorant Body Spray 150ml", "Men", "13.49", 5, "Deodorant Spray", "150",
    ["Adidas", "Men", "Bath & Body", "Deodorant", "Body Spray", "Victory League", "Spicy"],
    ("Adidas Victory League Deodorant Body Spray 150ml – Men's Spicy",
     "Shop Adidas Victory League Deodorant Body Spray 150ml for men. A vibrant, warm and spicy body spray in the style of the Victory League fragrance."),
    "A vibrant, spicy body spray with a fresh citrus lift and a warm, woody trail – the winning Victory League scent.",
    "Adidas Victory League Deodorant Body Spray 150ml is a men's deodorant body spray carrying the scent of Victory League, the warm, spicy fragrance in the Adidas line-up. It starts fresh and citrusy, picks up warmth and character as it settles, and finishes on a smooth woody, musky note. Spray it on after the shower or the gym for a confident finish, or use it alongside the Victory League Eau de Toilette.",
    [("Scent", "<p>Vibrant and spicy: a fresh citrus start, an aromatic heart with warm spice, and a woody, musky finish.</p>"),
     ("How to Use", HOW())],
    [("Brand", "Adidas"), ("Product Name", "Victory League"), ("Product Type", "Deodorant body spray"),
     ("Size", "150ml"), ("Scent", "Spicy · Woody · Citrus"), ("Gender", "Men"), ("Best For", "Gym, nights out and everyday use; autumn and winter")],
    [("Warmer than most sport sprays", "the spicy, woody character gives it more depth than a typical fresh deo."),
     ("Pairs with the EDT", "use with Victory League Eau de Toilette and shower gel for a lasting scent."),
     ("Everyday value", "a full 150ml can that keeps you feeling fresh from training to evening.")],
    [("What does Victory League deodorant smell like?", "Fresh citrus at first, then warm and gently spicy, settling into a smooth woody, musky base – energetic but with a bit of warmth."),
     ("Can I wear it with the Victory League aftershave?", "Yes. It is made in the style of the Victory League fragrance, so it sits naturally alongside the Eau de Toilette and shower gel for a more lasting scent."),
     ("Is it good for colder months?", "Yes. Its spicy, woody warmth makes it a particularly good choice for autumn and winter, though it works all year.")],
    "needs-review",
    "needs-review: EAN 3616303441043 matched only on eBay (3 listings, UPC field, 'Deodorant Body Spray 150ml', Men, made in Spain) and Perfume and Beauty Store (US); no UK/EU retailer page with the EAN. Claims 48h fragrance / vegan each tied to EAN by one source only – NOT claimed. Notes for this deo version not confirmed (relaunched vegan EDT has different notes) – scent kept general: citrus/musky accents, lavender-pear-cinnamon heart, woody base (Perfume and Beauty Store) vs EDT bergamot..cedar vanilla musk (TJ Hughes, Mighty Ape). Aluminium not confirmed. Title adds 'Body Spray' as on EAN listings. Google category Personal Care (2915). Men.")

# 9 Antonio Banderas Blue Seduction for Women deo 150ml
deo("8411061804995", "Antonio Banderas Blue Seduction for Women Deodorant Spray 150ml", "Women", "15.99", 5, "Deodorant Spray", "150",
    ["Antonio Banderas", "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "Blue Seduction", "Floral Fruity"],
    ("Antonio Banderas Blue Seduction for Women Deodorant Spray 150ml",
     "Shop Antonio Banderas Blue Seduction for Women Deodorant Spray 150ml. A floral fruity deodorant with bergamot, melon, rose, jasmine and soft musk."),
    "A light, feminine floral fruity with juicy melon and bergamot, a rose and jasmine heart and a soft musky finish.",
    "Antonio Banderas Blue Seduction for Women Deodorant Spray 150ml is a women's deodorant spray carrying the Blue Seduction for Women fragrance. It opens fresh and juicy with bergamot, melon and green violet leaf, blossoms into a romantic heart of rose and jasmine, and settles into a warm, sensual base of patchouli, musk and benzoin. It is an easy way to enjoy the scent every day, or to layer it with the matching Eau de Toilette.",
    [("Fragrance Notes", kd([("Top", "Bergamot, Melon, Violet Leaf"), ("Heart", "Rose, Jasmine"), ("Base", "Patchouli, Musk, Benzoin")])),
     ("How to Use", HOW(can=False))],
    [("Brand", "Antonio Banderas"), ("Product Name", "Blue Seduction for Women"), ("Product Type", "Deodorant spray"),
     ("Size", "150ml"), ("Scent", "Floral · Fruity · Musky"), ("Gender", "Women"), ("Best For", "Everyday wear; spring and summer")],
    [("Light and pretty", "a soft, easy scent that feels fresh and feminine for everyday wear."),
     ("Layer with the EDT", "matches Blue Seduction for Women Eau de Toilette for a longer-lasting trail."),
     ("Affordable treat", "a well-loved fragrance at an everyday price – a great top-up or stocking filler.")],
    [("What does Blue Seduction for Women smell like?", "Fresh and juicy, like melon and citrus with a hint of green, softening into rose and jasmine and a cosy, slightly sweet musk."),
     ("Is this the women's or men's Blue Seduction?", "This is Blue Seduction for Women. There is also a men's Blue Seduction deodorant with a different, aquatic-woody scent."),
     ("Can I use it with the perfume?", "Yes. It shares the Blue Seduction for Women scent, so it layers naturally with the Eau de Toilette.")],
    "done",
    "EAN 8411061804995 matched on Friday Charm ('Blue Seduction Deodorant Spray For Women 150ml'), Jomashop ('Ladies Blue Seduction Deodorant 5.1 oz') and OnlineTrade.ru ('Blue Seduction Woman 150 ml') – titled 'for Women'. Notes agreed by Friday Charm + OnlineTrade (raspberry in different tiers – left out; 'Bulgarian' rose origin left out). No claims confirmed – none made. Aerosol/aluminium not confirmed – called deodorant spray per supplier. Women.")

# 10 Antonio Banderas Blue Seduction for Men deo 150ml
deo("8411061081228", "Antonio Banderas Blue Seduction for Men Deodorant Spray 150ml", "Men", "16.99", 5, "Deodorant Spray", "150",
    ["Antonio Banderas", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Blue Seduction", "Aquatic"],
    ("Antonio Banderas Blue Seduction for Men Deodorant Spray 150ml",
     "Shop Antonio Banderas Blue Seduction for Men Deodorant Spray 150ml. A fresh amber fougère with melon, bergamot, mint, marine notes and amber."),
    "A cool, fresh amber fougère of melon, bergamot and mint, with a marine heart and a warm amber-wood finish.",
    "Antonio Banderas Blue Seduction for Men Deodorant Spray 150ml is a men's deodorant spray carrying Blue Seduction, the 2007 fragrance created by perfumer Olivier Cresp. It opens cool and fresh with melon, bergamot, mint and blackcurrant, moves into an unexpected heart of marine notes, green apple, cardamom, nutmeg and a creamy hint of cappuccino, and dries down to a warm base of woods and amber.",
    [("Fragrance Notes", kd([("Top", "Melon, Bergamot, Mint, Blackcurrant"), ("Heart", "Marine Notes, Green Apple, Cappuccino, Cardamom, Nutmeg"), ("Base", "Woody Notes, Amber")])),
     ("How to Use", HOW(can=False))],
    [("Brand", "Antonio Banderas"), ("Product Name", "Blue Seduction for Men"), ("Product Type", "Deodorant spray"),
     ("Size", "150ml"), ("Scent", "Fougère · Aquatic · Amber"), ("Gender", "Men"), ("Best For", "Everyday wear, work and warm days; all year")],
    [("Fresh with a twist", "the cappuccino and spice in the heart give it more character than a plain aquatic."),
     ("A long-time favourite", "Blue Seduction has been a popular men's scent since 2007."),
     ("Pairs with the EDT", "use with the Blue Seduction Eau de Toilette to keep the scent going all day.")],
    [("What does Blue Seduction for Men smell like?", "Cool and fresh like a sea breeze with juicy melon and mint, then a soft, spicy coffee-tinged heart, finishing warm and ambery."),
     ("Is this deodorant an anti-perspirant?", "No. It is a deodorant spray without aluminium, made to keep you smelling fresh rather than to reduce sweating."),
     ("Is it different from the women's Blue Seduction?", "Yes. The men's version is fresh, marine and ambery, while Blue Seduction for Women is a softer floral fruity scent.")],
    "done",
    "EAN 8411061081228 matched on Parfimerija Tajna RS (men's 'Blue Of Seduction Deodorant Spray', INCI alcohol denat./aqua/parfum, no aluminium) and french-house.kz (search snippet: men's, article 8411061081228; page did not load). Older men's EAN 8411061804988 also exists. Notes agreed by Tajna + Gold Nutrition (deo); Ferwer supports. 2007, Olivier Cresp. 24h claim single source (Tira) – not claimed. Contains alcohol. Men.")

write_outputs()
