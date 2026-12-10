import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)
def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))
def feats(*pairs): return ("Key Features", ul([f"<strong>{a}:</strong> {b}" for a, b in pairs]))
DEO = ("deodorant", GPC["personal-care"], {})
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})
GEL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]})
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
NM = "Nicki Minaj"; PR = "Paco Rabanne"; PO = "Police"
SPRAY_HOW = how("Shake well before use.",
                "Hold about 15cm from the skin and spray onto clean, dry underarms.",
                "Reapply during the day as needed.",
                "Aerosol: extremely flammable – keep away from heat and do not spray near the eyes or on broken skin.")

# 1 Nicki Minaj Pink Friday Body Mist 235ml
item("0812256026563", "Nicki Minaj Pink Friday Body Mist 235ml", NM, "Women", "16.99", 5,
     "Body Mist", "235", "ml", *MIST(["Fruity", "Floral", "Musky"], ["Fruity", "Floral", "Vanilla"]),
     [NM, "Women", "Bath & Body", "Body Mist", "Pink Friday", "Fruity Floral"],
     ("Nicki Minaj Pink Friday Body Mist 235ml – Women's Fruity Floral",
      "Shop Nicki Minaj Pink Friday Body Mist 235ml for women. A playful fruity floral mist with star fruit, blackberry, lotus, caramel and creamy vanilla."),
     "A bubbly fruity floral – star fruit, blackberry and mandarin over lotus, finished with caramel, vanilla and soft musk.",
     "Nicki Minaj Pink Friday Body Mist 235ml is a women's body mist that carries Pink Friday, the fruity floral named after Nicki Minaj's debut album, in a light, spray-all-over format. "
     "It bursts open with tangy star fruit, dark blackberry and Italian mandarin, then softens into a heart of lotus and star jasmine. "
     "As it settles, caramel and juicy pear melt into creamy vanilla, skin musk and a hint of woods, so the sparkle of the opening ends in a warm, cuddly sweetness.",
     [notes(("Top", "Star Fruit, Blackberry, Italian Mandarin"), ("Heart", "Lotus, Star Jasmine"),
            ("Base", "Caramel, Pear, Vanilla, Musk, Woods")),
      how("Hold about 15–20cm away and mist over the body after showering, or onto pulse points such as the wrists and neck.",
          "Top up whenever you want a fresh burst of scent.",
          "Keep away from the eyes.")],
     [("Brand", NM), ("Product Name", "Pink Friday Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "235ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Musky"),
      ("Best For", "Everyday wear, nights out and holidays; spring and summer")],
     [("Fun from the first spray", "tangy star fruit and blackberry give it an instantly upbeat feel."),
      ("Sweet, creamy finish", "caramel, vanilla and musk leave a soft, cosy trail."),
      ("Head-to-toe freshness", "a large 235ml bottle made for generous spritzing."),
      ("A gift for fans", "an affordable treat for anyone who loves Nicki Minaj or sweet fruity scents.")],
     [("What does Pink Friday smell like?", "Like a fruity cocktail with a dessert on the side – tangy star fruit and berries first, then airy lotus and jasmine, drying down to caramel, vanilla and warm musk."),
      ("Is the body mist the same scent as the Pink Friday perfume?", "It carries the same Pink Friday fragrance, but as a lighter mist it sits more softly on the skin and is designed to be refreshed through the day."),
      ("Can I wear it with other scents?", "Yes. Its fruity-vanilla character layers well under the Pink Friday Eau de Parfum or other sweet florals for a fuller trail.")],
     "done",
     "EAN 0812256026563 matched on GiftExpress only (8oz/237ml); 235ml / 8 fl oz from Superdrug, Cosmetify, Walmart, FragranceNet. Notes agreed by Superdrug + FragranceNet (Walmart same, no tiers); fan wiki's different list not used. Family fruity floral (Superdrug, FragranceNet, Walmart). Pulse points: Superdrug + Walmart. Album name = widely known. Launch year single-source – not used. Women.")

# 2 Paco Rabanne 1 Million Deodorant Stick 75ml
item("3349666007990", "Paco Rabanne 1 Million Deodorant Stick 75ml", PR, "Men", "27.49", 5,
     "Deodorant Stick", "75", "ml", *DEO,
     [PR, "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "1 Million"],
     ("Paco Rabanne 1 Million Deodorant Stick 75ml – Men's Spicy Leather",
      "Shop Paco Rabanne 1 Million Deodorant Stick 75ml for men. The spicy leather scent of 1 Million – blood mandarin, mint, cinnamon and amber – in a stick."),
     "The bold, spicy-leather swagger of 1 Million – blood mandarin and peppermint over cinnamon, rose and warm leather – in a neat deodorant stick.",
     "Paco Rabanne 1 Million Deodorant Stick 75ml is a men's deodorant scented with 1 Million, the gold-ingot fragrance the house introduced in 2008. "
     "The scent opens fresh and bright with blood mandarin and cool peppermint, turns spicy in the heart with cinnamon and a touch of rose, "
     "and settles into a warm, sensual base of leather and amber. As a stick it glides on cleanly and gives you a discreet everyday layer of the same confident signature.",
     [notes(("Top", "Blood Mandarin, Peppermint"), ("Heart", "Rose, Cinnamon"), ("Base", "Leather, Amber")),
      how("Twist up a small amount and apply to clean, dry underarms, after showering or before dressing.",
          "Allow a moment to dry before putting on clothes.",
          "Avoid broken or irritated skin.")],
     [("Brand", PR), ("Product Name", "1 Million Deodorant Stick"), ("Product Type", "Deodorant stick"),
      ("Size", "75ml"), ("Gender", "Men"), ("Fragrance Family", "Leather · Spicy · Fresh"),
      ("Best For", "Daily grooming and layering with 1 Million Eau de Toilette; autumn and winter especially")],
     [("Signature scent, everyday step", "the spicy-leather 1 Million character from morning onwards."),
      ("Layers with the fragrance", "wear it beneath the Eau de Toilette or Parfum for a more consistent trail."),
      ("Mess-free stick", "compact and spill-proof for the gym bag or weekend case."),
      ("Ready-made gift", "an easy present for any 1 Million fan, or a partner to the bottle.")],
     [("What does 1 Million deodorant smell like?", "Fresh and spicy at first – juicy blood mandarin and cool mint – then warm cinnamon and rose, finishing on smooth leather and amber."),
      ("Is it an antiperspirant?", "No. It is a deodorant: it helps keep you smelling fresh rather than stopping perspiration."),
      ("Is the stick 75ml or 75g?", "Rabanne lists it as 75ml; some retailers quote 75g. It is the same 1 Million deodorant stick.")],
     "done",
     "EAN 3349666007990 matched on eBay UK catalogue (75ml men's deo stick) + Galaxus (75g); stockfile also lists 3349668625260 (Galaxus, likely newer pack). 75ml per Rabanne UK, Escentual, John Lewis (LookFantastic/Galaxus 75g). Deodorant, not antiperspirant (brand + all retailers); not alcohol-free (Escentual INCI). Notes = 1 Million EDT pyramid agreed by Harrods + John Lewis (TPS same, tiers swapped); grapefruit single-source left out. Family Fresh Leather/Spice (John Lewis) + fresh spicy (Harrods, TPS). 2008: John Lewis + TPS. Vendor kept as supplier 'Paco Rabanne' (brand now styled 'Rabanne'). Men.")

# 3 Paco Rabanne 1 Million Shower Gel 150ml
item("3349668554768", "Paco Rabanne 1 Million Shower Gel 150ml", PR, "Men", "27.99", 5,
     "Shower Gel", "150", "ml", *GEL,
     [PR, "Men", "Bath & Body", "Shower Gel", "Body Wash", "1 Million"],
     ("Paco Rabanne 1 Million Shower Gel 150ml – Men's Spicy Leather Wash",
      "Shop Paco Rabanne 1 Million Shower Gel 150ml for men. A rich-lathering, non-drying wash scented with blood mandarin, cinnamon, leather and amber."),
     "Start the day with 1 Million – a rich, foaming shower gel carrying blood mandarin, cinnamon and warm leather.",
     "Paco Rabanne 1 Million Shower Gel 150ml is a men's shower gel scented with the house's best-known fragrance for him. "
     "It works into a rich, generous lather that cleanses without leaving the skin feeling tight, so it is comfortable for everyday use. "
     "The scent rises with the steam: zesty blood mandarin and peppermint first, then spicy cinnamon and rose, softening into leather and amber that stay lightly on the skin after you towel off – "
     "the perfect first layer before a spray of the Eau de Toilette.",
     [notes(("Top", "Blood Mandarin, Peppermint"), ("Heart", "Rose, Cinnamon"), ("Base", "Leather, Amber")),
      feats(("Rich lather", "a generous foam that spreads easily over the body."),
            ("Non-drying", "conditions while it cleanses, leaving skin smooth and supple."),
            ("Light scent veil", "leaves a hint of 1 Million on the skin after showering.")),
      how("Squeeze a little onto wet skin or a sponge.",
          "Massage into a lather, then rinse thoroughly.",
          "Follow with 1 Million Eau de Toilette or deodorant for a longer-lasting scent.")],
     [("Brand", PR), ("Product Name", "1 Million Shower Gel"), ("Product Type", "Shower gel"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Leather · Spicy · Fresh"),
      ("Best For", "Morning showers and getting ready to go out; all year round")],
     [("Shower-time luxury", "turns a routine wash into a moment with a designer scent."),
      ("Comfortable skin", "rich foam that cleanses without that tight, dry feeling."),
      ("Builds your fragrance", "a scented base that helps your 1 Million spray feel fuller."),
      ("Gifting made easy", "a smart stocking filler or add-on for a 1 Million lover.")],
     [("What does 1 Million shower gel smell like?", "Bright and spicy – blood mandarin and mint with a warm wave of cinnamon, finishing on soft leather and amber."),
      ("Will it dry out my skin?", "It is formulated to be non-drying: retailers describe it as conditioning and hydrating, leaving skin smooth after rinsing."),
      ("Does the scent stay after showering?", "A light trace of 1 Million lingers on the skin. For a stronger, longer trail, follow with the Eau de Toilette.")],
     "done",
     "EAN 3349668554768 matched on eBay.de catalogue (150ml men); 150ml confirmed by Rabanne UK, Escentual, LookFantastic, John Lewis. Rich lather: Escentual + John Lewis. Conditioning/hydrating, non-drying: Escentual + LookFantastic. Scent lingers: Escentual + LookFantastic ('lightly fragrances'). Notes = 1 Million EDT (Harrods + John Lewis). INCI ingredients (glycerin, panthenol, vit E) single-source – not listed. Sensitive skin single-source – not claimed. Men.")

# 4 Paco Rabanne Olympea Deodorant Spray 150ml
item("3349668528745", "Paco Rabanne Olympea Deodorant Spray 150ml", PR, "Women", "26.99", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     [PR, "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "Olympea"],
     ("Paco Rabanne Olympea Deodorant Spray 150ml – Women's Salty Vanilla",
      "Shop Paco Rabanne Olympea Deodorant Spray 150ml for women. A deodorant in the salted vanilla scent of Olympéa, with mandarin, ginger lily and jasmine."),
     "Olympéa's sensual salted vanilla – green mandarin, ginger lily and jasmine over cashmere wood – in a fresh deodorant spray.",
     "Paco Rabanne Olympea Deodorant Spray 150ml is a women's deodorant scented with Olympéa, the modern-goddess fragrance created by perfumers Anne Flipo and Dominique Ropion. "
     "It opens luminous and fresh with green mandarin, water jasmine and ginger lily, then reveals the scent's famous twist: a salted vanilla accord that is warm and creamy with a sea-breeze edge. "
     "Cashmere wood, sandalwood and ambergris round off the dry-down, giving everyday odour protection a soft, addictive glow.",
     [notes(("Top", "Green Mandarin, Ginger Lily, Water Jasmine"), ("Heart", "Salted Vanilla"),
            ("Base", "Cashmere Wood, Sandalwood, Ambergris")),
      SPRAY_HOW],
     [("Brand", PR), ("Product Name", "Olympea Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Oriental · Salty-Sweet"),
      ("Best For", "Daily freshness and layering with Olympéa Eau de Parfum; all year round")],
     [("That salty-sweet twist", "the salted vanilla that makes Olympéa so recognisable."),
      ("Odour protection with glamour", "a deodorant that leaves a soft, sensual veil of scent."),
      ("Perfect partner", "spray before your Olympéa Eau de Parfum for a seamless trail."),
      ("Thoughtful gift", "a lovely extra for anyone who already adores the perfume.")],
     [("What does Olympéa smell like?", "Fresh and radiant at first – green mandarin, jasmine and ginger lily – then creamy vanilla with a salty, skin-like edge, resting on soft woods and ambergris."),
      ("What is a 'salted vanilla' accord?", "It is the signature of Olympéa: a warm, creamy vanilla given a mineral, sea-salt nuance, so it feels sensual and fresh rather than sugary."),
      ("Does it stop sweating?", "No. It is a deodorant rather than an antiperspirant, made to keep you smelling fresh, not to block perspiration.")],
     "done",
     "EAN 3349668528745 matched on eBay UK (women's deo spray 150ml), Galaxus + Glam4u. 150ml also Lyko, Cosmetify. Deodorant, no antiperspirant claim (Lyko, Cosmetify). Notes = Olympéa: top/heart agreed by Lyko + Harrods + Escentual; base cashmere wood (Lyko, Harrods), sandalwood (Escentual, Galaxus), ambergris (all). Family fresh oriental (Harrods) / floral amber (Escentual). Perfumers Flipo + Ropion: Escentual + NST. Launch year single-source – not used. How to use: generic aerosol guidance (not found on retailer pages). Women.")

# 5 Police Contemporary Deodorant Spray 200ml
item("0679602383165", "Police Contemporary Deodorant Spray 200ml", PO, "Men", "13.49", 5,
     "Deodorant Spray", "200", "ml", *DEO,
     [PO, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Contemporary"],
     ("Police Contemporary Deodorant Spray 200ml – Men's Aromatic Woody",
      "Shop Police Contemporary Deodorant Spray 200ml for men. An aromatic woody body spray with bergamot, juniper, lavender, rosemary and sandalwood."),
     "A crisp aromatic-woody body spray – bergamot and juniper, a herbal heart of lavender and rosemary, and a clean sandalwood base.",
     "Police Contemporary Deodorant Spray 200ml is a men's deodorant body spray scented with Police Contemporary, the brand's aromatic woody fragrance for men. "
     "It starts sharp and invigorating with bergamot, juniper and grapefruit, moves into a green, herbal heart of lavender, rosemary, mint and clary sage softened by geranium, jasmine and violet, "
     "and dries down to sandalwood, cedar, oakmoss and musk with a smooth hint of tonka. It is a classic, clean-cut scent that suits everyday wear.",
     [notes(("Top", "Bergamot, Juniper, Grapefruit"),
            ("Heart", "Lavender, Rosemary, Mint, Clary Sage, Geranium, Jasmine, Violet"),
            ("Base", "Sandalwood, Cedar, Oakmoss, Musk, Tonka Bean")),
      SPRAY_HOW],
     [("Brand", PO), ("Product Name", "Contemporary Deodorant Spray Pour Homme"), ("Product Type", "Deodorant body spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Woody"),
      ("Best For", "Work, gym and everyday wear; spring and summer")],
     [("Clean and herbal", "lavender, rosemary and mint give a fresh, barbershop-style feel."),
      ("Big 200ml can", "plenty for daily use at a very friendly price."),
      ("Matches the EDT", "pairs naturally with Police Contemporary Eau de Toilette."),
      ("Easy add-on gift", "a handy extra for a stocking or a gym bag.")],
     [("What does Police Contemporary smell like?", "Fresh and green – zesty bergamot and juniper, then lavender, rosemary and a touch of mint, settling into clean woods and soft musk."),
      ("Is it a deodorant or an antiperspirant?", "It is a deodorant body spray: it keeps you smelling fresh but is not designed to reduce sweating."),
      ("Is this the same scent as Police Contemporary Eau de Toilette?", "Yes, it carries the Contemporary fragrance, so it is a good way to layer the scent or wear it lightly on its own.")],
     "done",
     "EAN 0679602383165 found on Qogita only ('Deodorant Police 200ml'); name confirmed by Cosmetify; line code 38 matches Contemporary EDT 0679602381109 (Galaxus) – identity inferred from that. Notes = Contemporary EDT agreed by Fragrantica, Notino UK, Galaxus, FragranceX (Perfume.com different list ignored). Family aromatic woody (Notino, Fragrantica, FragranceX). Deodorant, not antiperspirant (Lyko, Notino range). How to use: Notino + Lyko. Title uses 'Deodorant Spray' (supplier: 'Deodorant Pour Homme'). Men.")

# 6 Police Extreme Deodorant Spray 200ml
item("0679602203166", "Police Extreme Deodorant Spray 200ml", PO, "Men", "13.49", 5,
     "Deodorant Spray", "200", "ml", *DEO,
     [PO, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Extreme"],
     ("Police Extreme Deodorant Spray 200ml – Men's Woody Aromatic",
      "Shop Police Extreme Deodorant Spray 200ml for men. A spicy woody body spray with apple, mint, nutmeg, carrot seed, cedarwood, vetiver and amber."),
     "A punchy woody-aromatic spray where crisp apple and mint meet nutmeg and carrot seed over cedar, vetiver and amber.",
     "Police Extreme Deodorant Spray 200ml is a men's deodorant body spray carrying the scent of Police Extreme, a woody aromatic for men. "
     "The opening is lively and a little unexpected – crunchy apple, cool mint, lemon and a crack of pepper – before the heart turns warmer and earthier with nutmeg, carrot seed, geranium and lavender. "
     "The base is grounded and masculine: cedarwood, patchouli and vetiver wrapped in amber and musk, a bolder alternative to a simple fresh spray.",
     [notes(("Top", "Apple, Mint, Lemon, Pepper"), ("Heart", "Carrot Seed, Nutmeg, Geranium, Lavender"),
            ("Base", "Cedarwood, Patchouli, Vetiver, Amber, Musk")),
      SPRAY_HOW],
     [("Brand", PO), ("Product Name", "Extreme Deodorant Spray"), ("Product Type", "Deodorant body spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic · Spicy"),
      ("Best For", "Evenings out and everyday wear; autumn and winter")],
     [("More character", "fruit, spice and earthy woods for men who want more than 'fresh'."),
      ("Warm finish", "amber, vetiver and patchouli give it a confident, grown-up base."),
      ("Value size", "a 200ml can that lasts and lasts."),
      ("Gym-bag friendly", "a quick refresh after training or before heading out.")],
     [("What does Police Extreme smell like?", "Crisp and spicy – fresh apple, mint and pepper first, then nutmeg and earthy carrot seed, finishing on cedar, vetiver and warm amber."),
      ("Which Police fragrance does it match?", "It carries the Police Extreme scent – the Eau de Toilette sold as Police Extreme for Him and as Police Contemporary Extreme – so the two layer together naturally."),
      ("When is it best to wear?", "Its spicy, woody warmth suits cooler days and evenings, but it is easy enough to use as an everyday deodorant all year.")],
     "done",
     "EAN 0679602203166 matched on Qogita + Galaxus ('Police Extreme Deodorant Spray 200ml'); also Cosmetify, Tira. Fragrance = Police Extreme for Him EDT (EAN 0679602201018, same line code; Superdrug). Notes agreed by 2+ of Superdrug, Notino UK, Fragrantica. Family woody/aromatic woody (Notino, FragranceX). Deodorant, not antiperspirant. Same EDT EAN 0679602201018 is called 'Contemporary Extreme' by the supplier and in our shop, 'Extreme for Him' by Superdrug – FAQ says both names. Men.")

# 7 Police Frozen Deodorant Spray 200ml
item("0679602233620", "Police Frozen Deodorant Spray 200ml", PO, "Men", "13.49", 5,
     "Deodorant Spray", "200", "ml", *DEO,
     [PO, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Frozen"],
     ("Police Frozen Deodorant Spray 200ml – Men's Woody Aromatic",
      "Shop Police Frozen Deodorant Spray 200ml for men. A cool, spicy woody body spray with green apple, lemon, cardamom, nutmeg, cedarwood and amber."),
     "Icy-fresh green apple and lemon warmed by cardamom, nutmeg and pepper, settling on cedar, sandalwood and amber.",
     "Police Frozen Deodorant Spray 200ml is a men's deodorant body spray scented with Police Frozen, a woody aromatic fragrance with a cool, crisp personality. "
     "It opens with a chilled snap of green apple and lemon, then warms through a spiced heart of cardamom, nutmeg and pepper lifted by a touch of jasmine. "
     "The dry-down is smooth and comfortable – cedarwood and sandalwood with amber and musk – so the 'frozen' freshness of the start melts into something warmer on the skin.",
     [notes(("Top", "Green Apple, Lemon"), ("Heart", "Cardamom, Nutmeg, Pepper, Jasmine"),
            ("Base", "Cedarwood, Sandalwood, Amber, Musk")),
      SPRAY_HOW],
     [("Brand", PO), ("Product Name", "Frozen Deodorant Spray"), ("Product Type", "Deodorant body spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic · Spicy"),
      ("Best For", "Daytime, office and active days; all year round")],
     [("Cool start, warm finish", "an icy apple-citrus burst that dries down to soft woods."),
      ("Spiced, not sweet", "cardamom and nutmeg add interest without heaviness."),
      ("Layer the line", "wear it with Police Frozen Eau de Toilette for a fuller trail."),
      ("Great value", "a generous 200ml can for everyday freshness.")],
     [("What does Police Frozen smell like?", "Like biting into a cold green apple – crisp and citrusy – followed by gentle spices and a smooth woody, ambery base."),
      ("Is it suitable for everyday use?", "Yes. It is a light deodorant body spray made for daily use and quick top-ups during the day."),
      ("Can I wear it with the Frozen Eau de Toilette?", "Yes. It carries the same Frozen scent, so spraying the deodorant first helps the Eau de Toilette feel fuller.")],
     "done",
     "EAN 0679602233620 matched on Qogita + LeGuide (GTIN, size text inconsistent 150/200 – offer 200ml); Notino UK + Lyko list the deo spray. Fragrance = Police Frozen EDT (0679602231015, same line code; TPS). Notes agreed by TPS + Fragrantica (apple, jasmine, cardamom, nutmeg, pepper, musk, amber) + lemon, cedar, sandalwood (TPS + FragranceX); mandarin, fir, patchouli single-source left out. Family woody aromatic (TPS, FragranceX). Launch year single-source – not used. Men.")

# 8 Police Goodvibes Perfumed Body Lotion 100ml (needs-review)
item("0679602186704", "Police Goodvibes Perfumed Body Lotion 100ml", PO, "Women", "14.99", 5,
     "Body Lotion", "100", "ml", *LOTION,
     [PO, "Women", "Bath & Body", "Body Lotion", "To Be Goodvibes", "Perfumed Body Lotion"],
     ("Police Goodvibes Perfumed Body Lotion 100ml – Women's Fruity Floral",
      "Shop Police Goodvibes Perfumed Body Lotion 100ml for women. A light perfumed lotion with orange, grapefruit, pear, peony, heliotrope and soft vanilla."),
     "A sunny fruity-floral body lotion – sweet orange and grapefruit, juicy pear and peony, and a soft vanilla glow.",
     "Police Goodvibes Perfumed Body Lotion 100ml is a women's perfumed body lotion carrying the scent of Police To Be Goodvibes for Her. "
     "Smoothed over the skin, it leaves a light, moisturised feel and a cheerful veil of fragrance: sweet orange and grapefruit with a watery freshness and a hint of black pepper, "
     "a fruity-floral heart of pear, peony and almondy heliotrope, and a warm finish of vanilla, patchouli and amber.",
     [notes(("Top", "Sweet Orange, Grapefruit, Aquatic Notes, Black Pepper"), ("Heart", "Pear, Heliotrope, Peony"),
            ("Base", "Vanilla, Patchouli, Amber")),
      how("Smooth over clean, dry skin after a bath or shower.",
          "Massage in until absorbed.",
          "Layer with To Be Goodvibes for Her for a longer-lasting scent.")],
     [("Brand", PO), ("Product Name", "Goodvibes Perfumed Body Lotion"), ("Product Type", "Perfumed body lotion"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "After-shower care and layering; spring and summer")],
     [("Feel-good fragrance", "bright citrus and fruity florals that live up to the Goodvibes name."),
      ("Soft skin", "a light lotion that moisturises without feeling heavy."),
      ("Handy size", "a 100ml size that is easy to pack for weekends away."),
      ("Budget-friendly treat", "a cheerful little gift or stocking filler.")],
     [("What does Goodvibes body lotion smell like?", "Happy and fresh – sweet orange and grapefruit, then juicy pear and soft peony, settling into creamy vanilla and warm amber."),
      ("Which Police fragrance does it match?", "It carries the scent of Police To Be Goodvibes for Her, so it layers naturally with that Eau de Parfum."),
      ("Is it heavy on the skin?", "No. It is a lightweight perfumed lotion that is massaged in until absorbed, leaving skin soft and lightly scented.")],
     "needs-review",
     "NEEDS REVIEW: EAN 0679602186704 not found online; only standalone listing is Cosmetify (no EAN). Identity inferred: same 186 prefix as To Be Goodvibes for Her EDP (0679602186124, Superdrug) + women's gift sets contain this 100ml lotion with same scent (Lyko, Promofarma) – please check the pack says Goodvibes for Her. Notes = To Be Goodvibes for Her agreed by Fragrantica, Superdrug, Promofarma, Lyko. Lotion claims kept generic (moisturising: Cosmetify; hydrating in set context: Promofarma + Lyko). Line marked discontinued at Superdrug/Lyko. Women.")

# 9 Police Miss Bouquet Deodorant Spray 200ml (needs-review)
item("0679602503129", "Police Miss Bouquet Deodorant Spray 200ml", PO, "Women", "14.99", 5,
     "Deodorant Spray", "200", "ml", *DEO,
     [PO, "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "Miss Bouquet"],
     ("Police Miss Bouquet Deodorant Spray 200ml – Women's Fruity Floral",
      "Shop Police Miss Bouquet Deodorant Spray 200ml for women. A pretty fruity floral deodorant with orange, blackcurrant, rose, jasmine and soft vanilla."),
     "A pretty, playful bouquet – orange and blackcurrant opening onto rose and jasmine, finished with vanilla and musk.",
     "Police Miss Bouquet Deodorant Spray 200ml is a women's deodorant body spray scented with Police Miss Bouquet, a fruity floral. "
     "It opens juicy and bright with orange, bergamot and tart blackcurrant, blossoms into a classic heart of rose and jasmine, "
     "and settles on a soft, slightly sweet base of vanilla, musk and patchouli – a feminine, feel-good scent to freshen up with every day.",
     [notes(("Top", "Orange, Bergamot, Blackcurrant"), ("Heart", "Rose, Jasmine"), ("Base", "Patchouli, Musk, Vanilla")),
      SPRAY_HOW],
     [("Brand", PO), ("Product Name", "Miss Bouquet Deodorant Spray"), ("Product Type", "Deodorant body spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Everyday freshness, work and weekends; spring and summer")],
     [("A bouquet in a can", "rose and jasmine with a juicy fruit lift."),
      ("Soft vanilla finish", "a gentle, slightly sweet dry-down that is easy to wear."),
      ("Generous 200ml", "lots of sprays for a small price."),
      ("Little extra gift", "a fun add-on for a birthday or stocking.")],
     [("What does Miss Bouquet smell like?", "Fresh and fruity at first – orange, bergamot and blackcurrant – then a romantic rose and jasmine heart, drying down to soft vanilla and musk."),
      ("Can I spray it on my body as well as underarms?", "It is a deodorant body spray, so it is made for underarms, and many people also use body sprays for a light all-over freshen-up – keep it away from the face and eyes."),
      ("Is it an antiperspirant?", "No. It is a deodorant that helps keep you smelling fresh; it is not designed to reduce sweating.")],
     "needs-review",
     "NEEDS REVIEW: EAN 0679602503129 not found on any page; deo spray listed only by Cosmetify (women's floral deodorant, no EAN). Line code 50 matches Miss Bouquet EDT (UPC 0679602501101, eBay). Notes = Miss Bouquet EDT agreed by Fragrantica + eBay (FragranceX near-identical: blueberry, cyclamen). Family fruity floral (FragranceX, Fragrantica accords). Fragrantica lists unisex; supplier/retailers women – kept Women. How to use: generic aerosol guidance from Police deo range (Notino, Lyko). Please check the can.")

# 10 Police Original Deodorant Spray 200ml
item("0679602253161", "Police Original Deodorant Spray 200ml", PO, "Men", "13.49", 5,
     "Deodorant Spray", "200", "ml", *DEO,
     [PO, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Original"],
     ("Police Original Deodorant Spray 200ml – Men's Aromatic Fragrance",
      "Shop Police Original Deodorant Spray 200ml for men. A classic aromatic body spray with bergamot, mint, lavender, geranium, violet, cedar and musk."),
     "The classic Police scent – bergamot, mint and lavender over geranium and violet, finished with cedar and musk.",
     "Police Original Deodorant Spray 200ml is a men's deodorant body spray scented with Police Original, the aromatic fragrance the brand introduced in 1998. "
     "It opens cool and clean with bergamot, mint and lavender, softens through a gentle heart of geranium and violet, "
     "and finishes on a dry, masculine base of cedar, sandalwood and musk. Straightforward and easy to like, it is a no-fuss everyday deodorant with a familiar, well-groomed smell.",
     [notes(("Top", "Bergamot, Mint, Lavender"), ("Heart", "Geranium, Violet"), ("Base", "Cedar, Sandalwood, Musk")),
      SPRAY_HOW],
     [("Brand", PO), ("Product Name", "Original Deodorant Spray"), ("Product Type", "Deodorant body spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fresh"),
      ("Best For", "Everyday wear and post-gym refreshes; all year round")],
     [("A timeless classic", "the aromatic Police signature that has been around since 1998."),
      ("Fresh and clean", "mint and lavender keep it crisp from the first spray."),
      ("Layers with the EDT", "pairs naturally with Police Original Eau de Toilette for a fuller trail."),
      ("Pocket-friendly", "a large can at an everyday price.")],
     [("What does Police Original smell like?", "Clean and classic – fresh bergamot, mint and lavender, a soft floral touch of geranium and violet, then dry cedar and musk."),
      ("Is it the same scent as Police Original Eau de Toilette?", "Yes. It carries the Original fragrance, so you can wear it alone or layer it under the Eau de Toilette."),
      ("How often can I use it?", "Apply to clean, dry underarms daily and reapply during the day whenever you need a refresh.")],
     "done",
     "EAN 0679602253161 matched on Qogita ('POLICE Original Men's Deodorant Body Spray 200ml'); also Notino UK (same scent as Original), Welzo, Flannels, Lyko. Notino INCI has no aluminium salts (single source – no aluminium-free claim made); deodorant, not antiperspirant (one retailer title says 'anti perspirant' – not used). Notes = Police Original EDT agreed by Fragrantica + FragranceX; clary sage single-source left out. 1998: Fragrantica + FragranceX. How to use: Notino + Lyko. Men.")

write_outputs()
