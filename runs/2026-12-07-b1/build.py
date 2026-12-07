import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

HOW_SPRAY = ul(["Shake well and hold the spray about 15–20cm from the body.",
                "Spray over clean, dry skin – chest, neck and arms – and let it dry before dressing.",
                "Avoid the eyes and any irritated or broken skin."])

def spray(bc, title, gender, price, qty, tags, seo, hook, opening, pyr, specs, love, faqs, status, note, of, fr, how=HOW_SPRAY):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor="Armaf", type="Bath & Body", gender=gender,
        cat=TAXON["body-mist"], price=price, cmp=None, qty=qty, form="Body Spray", size="200", unit="ml",
        gpc=GPC["fragrance"], tags=tags, seo=seo,
        mf={"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": list(of), "fragrance": list(fr)},
        desc=std_body(hook, opening, [("Fragrance Notes", kd(pyr)), ("How to Use", how)], specs, love, faqs),
        status=status, note=note + AW)

# 1 Armaf Club de Nuit Milestone Soap 130g (bar soap)
add(cat_name="Bath & Body", bc="6294015144291", title="Armaf Club de Nuit Milestone Soap 130g", vendor="Armaf",
    type="Bath & Body", gender="Unisex", cat=TAXON["bar-soap"], price="18.49", cmp=None, qty=5,
    form="Soap", size="130", unit="g", gpc=GPC["body-wash"],
    tags=["Armaf", "Unisex", "Bath & Body", "Soap", "Bar Soap", "Club de Nuit", "Milestone", "Fresh Aquatic"],
    seo=("Armaf Club de Nuit Milestone Soap 130g – Unisex Fresh Aquatic Bar Soap",
         "Shop Armaf Club de Nuit Milestone Soap 130g. A perfumed bar soap with the fresh, marine Milestone scent of sea notes, red fruits and violet."),
    mf={"age-group": ["Adults"], "fragrance": ["Fresh", "Aquatic", "Fruity"]},
    desc=std_body(
        "A perfumed bar soap that brings the breezy Club de Nuit Milestone scent – sea notes, red fruits and violet – into your daily shower.",
        "Armaf Club de Nuit Milestone Soap 130g is a unisex perfumed bar soap scented with Club de Nuit Milestone, Armaf's fresh, ocean-inspired fragrance. "
        "It works up a rich, fragranced lather that cleanses the skin and leaves it feeling soft, while the scent moves from salty sea air and juicy red fruits "
        "to a soft violet and woody heart, settling on clean musk and vetiver. It is an easy way to start building the Milestone scent before you reach for the perfume.",
        [("Scent", kd([("Top", "Sea Notes, Red Fruits, Bergamot"), ("Heart", "Violet, White Woods, Sandalwood"),
                       ("Base", "Ambroxan, Musk, Vetiver")])),
         ("How to Use", ul(["Wet the bar and your skin with warm water.",
                            "Massage over damp skin until it lathers, then rinse well.",
                            "Let the bar dry between uses on a draining soap dish so it lasts longer.",
                            "For external use only; avoid contact with the eyes."]))],
        [("Brand", "Armaf"), ("Product Name", "Club de Nuit Milestone"), ("Product Type", "Perfumed bar soap"),
         ("Weight", "130g"), ("Gender", "Unisex"), ("Scent Family", "Fresh · Aquatic · Fruity"),
         ("Best For", "Daily showering, layering with the Milestone fragrance; all year")],
        [("The Milestone scent in a bar", "the same fresh marine and red-fruit character as the Club de Nuit Milestone fragrance."),
         ("Rich, fragranced lather", "cleanses and leaves skin feeling soft, with a light scent afterwards."),
         ("Made for layering", "use it before the Milestone Eau de Parfum or body spray for a fuller scent."),
         ("A thoughtful little extra", "an easy add-on gift for anyone who already loves Club de Nuit Milestone.")],
        [("What does the Milestone soap smell like?", "Fresh and clean, like a sea breeze with a fruity edge – bergamot and red berries over salty air – softening into violet and soft woods."),
         ("Can I use it with the Milestone perfume?", "Yes. It shares the Club de Nuit Milestone scent, so washing with it first is a simple way to layer the fragrance."),
         ("Is it suitable for men and women?", "Yes. It is a unisex soap, and its fresh, aquatic scent suits anyone who likes clean, airy fragrances.")]),
    status="done",
    note="EAN 6294015144291 matched on Superdrug marketplace ('Armaf Club De Nuit Milestone Soap 130gm', unisex) and The Skin Fit ('Luxury Handcrafted Soap 130gm'); Cosmetify, McGrocer, Ferwer list the 130g soap. Scent pyramid printed on 4 soap pages (Superdrug, McGrocer, Skin Fit, Ferwer) = Milestone EDP pyramid (armaf.com, Parfumo). Rich lather + soft skin: 2 sources (Cosmetify, Skin Fit / Ferwer); layering with EDP 2 sources (Skin Fit, Ferwer). INCI on retailer pages looks like a spray list – not used. Taxonomy Bar Soap hb-3-2-1-1 (no target-gender attribute). Unisex." + AW)

# 2 Armaf Club de Nuit Sillage Body Spray 200ml
spray("6295199802403", "Armaf Club de Nuit Sillage Body Spray 200ml", "Unisex", "13.99", 2,
      ["Armaf", "Unisex", "Bath & Body", "Body Spray", "Club de Nuit", "Sillage", "Citrus Floral"],
      ("Armaf Club de Nuit Sillage Body Spray 200ml – Unisex Citrus Floral",
       "Shop Armaf Club de Nuit Sillage Body Spray 200ml, unisex. A bright citrus floral with lemon, blackcurrant, iris, rose and a soft sandalwood musk."),
      "A sparkling citrus floral – zesty lemon and blackcurrant over iris and rose, finished with soft woods and clean musk.",
      "Armaf Club de Nuit Sillage Body Spray 200ml is a unisex perfumed body spray carrying Club de Nuit Sillage, the fresh citrus-floral scent Armaf introduced as an Eau de Parfum. "
      "It bursts open with bergamot, lemon and lime sharpened by ginger, blackcurrant and green violet leaf, then turns smoother and more elegant as powdery iris, rose and jasmine come through. "
      "The dry-down is clean and polished – sandalwood, cedar, musk and Ambroxan – the kind of soft, musky trail its name, sillage, refers to.",
      [("Top", "Bergamot, Lemon, Lime, Ginger, Blackcurrant, Violet Leaf"), ("Heart", "Iris, Rose, Jasmine"),
       ("Base", "Sandalwood, Cedar, Musk, Ambroxan")],
      [("Brand", "Armaf"), ("Product Name", "Club de Nuit Sillage"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Unisex"), ("Fragrance Family", "Citrus · Floral · Musky"), ("Best For", "Everyday wear, the office and smart-casual plans; spring and summer")],
      [("Crisp and elegant", "sparkling citrus and blackcurrant give it energy, while iris and rose keep it refined."),
       ("Clean musky trail", "sandalwood, musk and Ambroxan leave a soft, fresh-laundry kind of finish."),
       ("Easy all-over freshness", "a 200ml spray to use head to toe after showering or between outings."),
       ("Pairs with the EDP", "spray it first, then add the Club de Nuit Sillage Eau de Parfum for more presence.")],
      [("What does Club de Nuit Sillage smell like?", "Bright and clean – a zesty, slightly fruity citrus opening, a soft floral middle of iris and rose, and a smooth, musky woods finish."),
       ("Is Sillage for men or women?", "We list it as unisex. Some retailers sell the body spray for men, but its citrus-floral, musky character works well on anyone."),
       ("Is this an antiperspirant?", "No. It is a perfumed body spray designed to scent the skin, not to stop perspiration.")],
      "done",
      "EAN 6295199802403 matched on Onarys wholesale ('Club de Nuit Sillage Body Spray 6.8 oz / 200 ml', masculine); Cosmetify lists the 200ml spray. Notes agreed by Cosmetify, Onarys, The Skin Fit (250ml spray) and Parfumo (EDP); jasmine 3 of 4. Not an antiperspirant (Cosmetify). GENDER: supplier Unisex kept; Parfumo + Skin Fit unisex, Cosmetify + Onarys list it for MEN – owner to confirm. 'Long-lasting' not claimed. Can type not confirmed for 200ml. Unisex.",
      of=["Citrus", "Floral", "Musky"], fr=["Citrus", "Floral", "Fruity", "Sandalwood"])

# 3 Armaf Club de Nuit Untold Body Spray 200ml
spray("6295199802366", "Armaf Club de Nuit Untold Body Spray 200ml", "Unisex", "13.99", 5,
      ["Armaf", "Unisex", "Bath & Body", "Body Spray", "Club de Nuit", "Untold", "Amber Woody"],
      ("Armaf Club de Nuit Untold Body Spray 200ml – Unisex Amber Woody",
       "Shop Armaf Club de Nuit Untold Body Spray 200ml, unisex. A warm amber woody scent with saffron, jasmine, amberwood, ambergris and fir resin."),
      "A warm, glowing amber woody – saffron and jasmine over amberwood and ambergris, resting on resinous fir and cedar.",
      "Armaf Club de Nuit Untold Body Spray 200ml is a unisex perfumed body spray carrying Club de Nuit Untold, one of Armaf's richer, more evening-leaning scents. "
      "It opens with a spicy-sweet flicker of saffron softened by jasmine, then deepens into a radiant, slightly sugary heart of amberwood and ambergris. "
      "As it dries down, fir resin and cedar add a smooth, resinous warmth, so the scent stays cosy and sophisticated rather than sharp – a big, glowing fragrance in an easy body-spray format.",
      [("Top", "Saffron, Jasmine"), ("Heart", "Amberwood, Ambergris"), ("Base", "Fir Resin, Cedar")],
      [("Brand", "Armaf"), ("Product Name", "Club de Nuit Untold"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Unisex"), ("Fragrance Family", "Amber · Woody · Spicy"), ("Best For", "Evenings, dates and special occasions; autumn and winter")],
      [("Warm and magnetic", "saffron and amber give it a rich, radiant glow that feels dressed-up."),
       ("Smooth, resinous finish", "fir resin and cedar keep the sweetness grounded and grown-up."),
       ("Made for cooler months", "its cosy warmth comes into its own on autumn and winter evenings."),
       ("Generous 200ml spray", "spritz it all over or use it to top up the Club de Nuit Untold Eau de Parfum.")],
      [("What does Club de Nuit Untold smell like?", "Warm and luminous – a hint of spicy saffron and soft jasmine melting into sweet, glowing amber and smooth resinous woods."),
       ("When is the best time to wear it?", "It suits evenings, nights out and colder weather best, when its warm amber character feels most at home."),
       ("Can men and women both wear it?", "Yes. We list it as unisex – retailers market it to men, women and both, and its amber-woody warmth suits anyone who likes richer scents.")],
      "done",
      "EAN 6295199802366 matched on Onarys ('Club de Nuit Untold Men Body Spray 6.8 oz / 200 ml'); Elryan search snippet 'for Unisex – Body Sprays, 200 ml' (page did not load). 200ml spray also Cosmetify + Kiwla. Notes agreed by armaf.com, Parfumo, Kiwla (200ml spray), Life Pharmacy (125ml spray), Onarys (top/heart); base fir resin + cedar 4 sources (Onarys musk/patchouli single source – left out). Cosmetify notes + 'glass bottle' wrong – ignored. GENDER: supplier Unisex kept; Onarys/Kiwla/Cosmetify men, Life Pharmacy unisex, Parfumo women – owner to confirm. Long-lasting 3 sources but not claimed. Unisex.",
      of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Woody", "Spicy", "Jasmine"])

# 4 Armaf Club de Nuit White Imperiale Body Spray 200ml (needs-review)
spray("6295199802380", "Armaf Club de Nuit White Imperiale Body Spray 200ml", "Women", "13.99", 5,
      ["Armaf", "Women", "Bath & Body", "Body Spray", "Club de Nuit", "White Imperiale", "Floral Musk"],
      ("Armaf Club de Nuit White Imperiale Body Spray 200ml – Women's Floral",
       "Shop Armaf Club de Nuit White Imperiale Body Spray 200ml for women. A soft floral musk of lychee, rose, peony and vanilla over cashmeran and cedar."),
      "A soft, musky rose – juicy lychee and bergamot lifting a creamy heart of rose, peony and vanilla.",
      "Armaf Club de Nuit White Imperiale Body Spray 200ml is a women's perfumed body spray carrying White Imperiale, the feminine Club de Nuit scent Armaf launched in 2022. "
      "It opens bright and juicy with lychee and bergamot, warmed by a touch of nutmeg, before blooming into a soft, romantic heart of rose and peony wrapped in musk and vanilla. "
      "The dry-down turns smooth and slightly powdery, with cashmeran, cedar and a wisp of incense giving the sweetness a clean, cosy finish.",
      [("Top", "Lychee, Bergamot, Nutmeg"), ("Heart", "Rose, Peony, Musk, Vanilla"), ("Base", "Cashmeran, Cedar, Incense")],
      [("Brand", "Armaf"), ("Product Name", "Club de Nuit White Imperiale"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Women"), ("Fragrance Family", "Floral · Musky · Fruity"), ("Best For", "Daytime, brunches and date nights; spring and all year")],
      [("Soft and feminine", "rose and peony with creamy musk and vanilla feel gentle, pretty and polished."),
       ("A fruity sparkle", "lychee and bergamot add a fresh, juicy lift to the opening."),
       ("Cosy, clean finish", "cashmeran and cedar leave a smooth, skin-like trail."),
       ("Easy to reapply", "a 200ml spray for all-over fragrance that you can refresh through the day.")],
      [("What does White Imperiale smell like?", "Like a soft, musky bouquet – juicy lychee and fresh citrus first, then rose and peony with a creamy vanilla touch, drying down warm and slightly powdery."),
       ("Is it the same as Club de Nuit Imperiale?", "No. White Imperiale is a separate, feminine floral-musk scent from 2022; Club de Nuit Imperiale is an older, different fragrance."),
       ("Is it a good gift?", "Yes – its soft rose-and-musk character is easy to love, and the body spray is a friendly-priced treat or stocking filler for fans of floral scents.")],
      "needs-review",
      "needs-review: EAN 6295199802380 NOT matched on any page; the 200ml body spray is listed only by Cosmetify (Ferwer sells a 150ml White Imperiale body spray for women). Notes agreed by armaf.ae, Cosmetify, Ferwer, Arvella, TheScentBase (EDP pages; 'Turkish' rose written as rose; vetiver/base vanilla disagree – left out). Launch 2022: Arvella, TheScentBase, Ferwer. Check can (size 200ml, name, barcode). Women (Cosmetify says unisex).",
      of=["Floral", "Musky", "Fruity"], fr=["Rose", "Floral", "Fruity", "Vanilla"])

# 5 Armaf Odyssey Aqua Body Spray 200ml
spray("6294015190700", "Armaf Odyssey Aqua Body Spray 200ml", "Men", "15.99", 5,
      ["Armaf", "Men", "Bath & Body", "Body Spray", "Odyssey", "Odyssey Aqua", "Fresh Aromatic"],
      ("Armaf Odyssey Aqua Body Spray 200ml – Men's Fresh Aromatic",
       "Shop Armaf Odyssey Aqua Body Spray 200ml for men. A crisp, cool fresh aromatic with grapefruit, artemisia, mint, lavender and a clean Ambroxan base."),
      "A cool, crisp aromatic – grapefruit and artemisia sharpened by mint and lavender over a clean Ambroxan base.",
      "Armaf Odyssey Aqua Body Spray 200ml is a men's perfumed body spray carrying Odyssey Aqua, the fresh 2023 addition to Armaf's Odyssey line. "
      "True to its name, it feels like a splash of cold water: it opens with zesty orange and grapefruit and the green, slightly bitter bite of artemisia, "
      "then cools down with mint and lavender. The base of Ambroxan, patchouli and cypress keeps it clean and woody, so the freshness has some backbone.",
      [("Top", "Artemisia, Orange, Grapefruit"), ("Heart", "Mint, Lavender"), ("Base", "Ambroxan, Patchouli, Cypress")],
      [("Brand", "Armaf"), ("Product Name", "Odyssey Aqua"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Men"), ("Fragrance Family", "Fresh · Aromatic · Citrus"), ("Best For", "Gym, work and warm days; spring and summer")],
      [("Instant cool-down", "mint and citrus make it feel genuinely refreshing after a shower or workout."),
       ("Fresh with a woody edge", "cypress and patchouli give the clean opening a more grown-up finish."),
       ("Everyday essential", "a 200ml spray that's easy to keep in a gym bag or by the door."),
       ("Matches the Odyssey Aqua EDP", "use it on its own or with the Eau de Parfum to build the scent.")],
      [("What does Odyssey Aqua smell like?", "Crisp, cool and clean – juicy grapefruit and orange with a green herbal edge, a minty-lavender middle and a smooth, airy woody finish."),
       ("Is it good for summer?", "Yes. Its cool citrus and mint character is made for warm weather, holidays and post-gym freshness."),
       ("Is it the same scent as the Odyssey Aqua Eau de Parfum?", "It carries the Odyssey Aqua scent in a lighter, all-over body spray, so it works alone or as a base for the Eau de Parfum.")],
      "done",
      "EAN 6294015190700 matched on Superdrug ('ARMAF Odyssey Aqua Perfumed Body Spray 200ml', men's body sprays) and Proshop.se ('Men's Odyssey Aqua Body Spray 200 ml'); also Cosmetify, Best Buy CA. Notes agreed by Superdrug, Proshop, Parfumo (EDP), Best Buy (top/heart). Scent 2023: Proshop + Parfumo. Long-lasting not claimed. Men.",
      of=["Fresh", "Aromatic", "Citrus"], fr=["Fresh", "Citrus", "Lavender", "Woody"])

# 6 Armaf Odyssey Candee Body Spray 200ml
spray("6295199800294", "Armaf Odyssey Candee Body Spray 200ml", "Women", "13.99", 5,
      ["Armaf", "Women", "Bath & Body", "Body Spray", "Odyssey", "Odyssey Candee", "Fruity Gourmand"],
      ("Armaf Odyssey Candee Body Spray 200ml – Women's Fruity Gourmand",
       "Shop Armaf Odyssey Candee Body Spray 200ml for women. A sweet fruity gourmand of strawberry, raspberry, peach and caramel over soft musk and amber."),
      "A playful, sugary fruity gourmand – strawberry and raspberry candy over golden caramel and soft amber musk.",
      "Armaf Odyssey Candee Body Spray 200ml is a women's perfumed body spray carrying Odyssey Candee, the sweet treat Armaf added to the Odyssey line in 2024. "
      "As the name promises, it smells like a bag of berry sweets: a juicy burst of strawberry, raspberry and peach, brightened with bergamot and geranium, "
      "melts into a heart of buttery caramel, jasmine and passionfruit. It settles into a soft, warm base of musk, patchouli and amber that keeps all that sugar cosy rather than cloying.",
      [("Top", "Strawberry, Raspberry, Peach, Bergamot, Geranium"), ("Heart", "Caramel, Jasmine, Passionfruit"), ("Base", "Musk, Patchouli, Amber")],
      [("Brand", "Armaf"), ("Product Name", "Odyssey Candee"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Women"), ("Fragrance Family", "Fruity · Gourmand · Sweet"), ("Best For", "Everyday wear, weekends and parties; autumn and winter")],
      [("Sweet-shop fun", "berry candy and caramel make it cheerful, playful and easy to love."),
       ("Soft, warm finish", "musk and amber round off the sweetness so it feels cosy, not sticky."),
       ("Everyday treat", "a 200ml all-over spray to refresh whenever you fancy something sweet."),
       ("Great little gift", "a fun pick for teens-at-heart and anyone who loves gourmand scents.")],
      [("What does Odyssey Candee smell like?", "Like berry hard candy and caramel – juicy strawberry and raspberry up front, a sweet, buttery middle and a soft, warm musky finish."),
       ("Who would enjoy Odyssey Candee?", "Anyone who loves sweet, fruity gourmand scents – it's playful and uplifting rather than heavy or formal."),
       ("Is it too sweet for daytime?", "It is a sweet scent, but as a body spray it wears lighter than a perfume, so a few sprays work well for everyday wear.")],
      "done",
      "EAN 6295199800294 matched on Superdrug, Bjutip and The Perfume Spot (UPC 06295199800294, 6.8 oz body spray for women); also Cosmetify, FragranceNet ('Special Edition' 6.7 oz). Full pyramid agreed by Superdrug, Bjutip, Perfume Spot (all body-spray pages). 2024: Bjutip + Parfumo. Family fruity gourmand (Bjutip, Perfume Spot). Long-lasting 3 sources but not claimed. Women.",
      of=["Fruity", "Gourmand"], fr=["Fruity", "Jasmine", "Floral"])

# 7 Armaf Odyssey Limoni Fresh Body Spray 200ml
spray("6295199800317", "Armaf Odyssey Limoni Fresh Body Spray 200ml", "Unisex", "13.99", 5,
      ["Armaf", "Unisex", "Bath & Body", "Body Spray", "Odyssey", "Odyssey Limoni Fresh", "Citrus Aromatic"],
      ("Armaf Odyssey Limoni Fresh Body Spray 200ml – Unisex Citrus Aromatic",
       "Shop Armaf Odyssey Limoni Fresh Body Spray 200ml, unisex. A zesty citrus aromatic with lemon, mandarin, ginger, orange blossom, tea and soft musk."),
      "A zesty, sun-bright citrus – lemon and mandarin with a spark of ginger over soft tea and musk.",
      "Armaf Odyssey Limoni Fresh Body Spray 200ml is a unisex perfumed body spray carrying Odyssey Limoni Fresh, Armaf's lemon-led Odyssey scent. "
      "Living up to its name, it opens with a big squeeze of lemon, sweet orange, mandarin and bergamot, then a dash of ginger and orange blossom adds warmth and lift, with marine notes keeping it airy. "
      "It finishes soft and clean on tea, musk and amber – a cheerful, energising freshness that's easy to wear any time.",
      [("Top", "Lemon, Sweet Orange, Mandarin, Bergamot"), ("Heart", "Ginger, Orange Blossom, Marine Notes"), ("Base", "Amber, Musk, Tea")],
      [("Brand", "Armaf"), ("Product Name", "Odyssey Limoni Fresh"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Unisex"), ("Fragrance Family", "Citrus · Aromatic · Fresh"), ("Best For", "Mornings, work and hot days; spring and summer")],
      [("Pure citrus energy", "a sparkling mix of lemon, orange and mandarin that wakes you up."),
       ("A gentle twist", "ginger and orange blossom add warmth so it is more than just lemonade."),
       ("Clean, soft finish", "tea and musk leave a light, fresh trail that suits the office."),
       ("Shareable freshness", "a unisex 200ml spray the whole household can reach for.")],
      [("What does Odyssey Limoni Fresh smell like?", "Like freshly zested lemons and juicy mandarins, with a little ginger warmth and a clean, soft tea-and-musk finish."),
       ("Can men and women both wear it?", "Yes. We list it as unisex, and its bright citrus character suits anyone – though some shops place it in their men's range."),
       ("When is it best to wear?", "It shines on warm days and in the morning, when a crisp citrus lift feels most refreshing.")],
      "done",
      "EAN 6295199800317 matched on Superdrug (men's body sprays) and Bjutip; also Cosmetify, Intense Oud ('Deodorant Spray 200ml'). Notes agreed by Superdrug, Bjutip, Intense Oud (Superdrug 'blue tea' – written as tea). Family citrus aromatic (Bjutip) / fresh citrus (Intense Oud). Launch 2024 weakly sourced – not stated. GENDER: supplier Unisex kept (Bjutip, Cosmetify, Intense Oud unisex; Superdrug men's) – flagged. Unisex.",
      of=["Citrus", "Aromatic", "Fresh"], fr=["Citrus", "Fresh", "Floral"])

# 8 Armaf Odyssey Mega Body Spray 200ml
spray("6294015190670", "Armaf Odyssey Mega Body Spray 200ml", "Men", "13.99", 5,
      ["Armaf", "Men", "Bath & Body", "Body Spray", "Odyssey", "Odyssey Mega", "Aromatic Fougere"],
      ("Armaf Odyssey Mega Body Spray 200ml – Men's Aromatic Fougère",
       "Shop Armaf Odyssey Mega Body Spray 200ml for men. An aromatic fougère with ginger, bergamot, mint, pineapple, sage and juniper on cedar and tonka."),
      "A lively aromatic fougère – ginger, citrus and mint, a juicy pineapple-and-herb heart, and a smooth woody tonka base.",
      "Armaf Odyssey Mega Body Spray 200ml is a men's perfumed body spray carrying Odyssey Mega, one of the boldest scents in Armaf's Odyssey range. "
      "It opens with a fizz of ginger, bergamot, orange and lemon cooled by mint, then turns herbal and fruity as pineapple meets sage, juniper and geranium. "
      "The dry-down brings musk, cedar, vetiver and a soft sweetness of tonka bean – a classic barbershop-style fougère given a fresh, modern spin.",
      [("Top", "Ginger, Bergamot, Orange, Lemon, Mint"), ("Heart", "Pineapple, Sage, Juniper, Geranium"), ("Base", "Musk, Cedar, Vetiver, Tonka Bean")],
      [("Brand", "Armaf"), ("Product Name", "Odyssey Mega"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fougère · Woody"), ("Best For", "Daytime, work and weekends; spring and summer")],
      [("Fresh and full of character", "ginger, mint and pineapple give it a bright, energetic start."),
       ("Classic fougère backbone", "sage, juniper and geranium over cedar and tonka feel clean and masculine."),
       ("Light, all-over scent", "a body spray that wears lighter than a perfume – ideal for topping up through the day."),
       ("Everyday value", "a 200ml spray to keep in the bathroom, gym bag or car.")],
      [("What does Odyssey Mega smell like?", "Fresh and aromatic – spicy ginger and citrus with cool mint, a juicy pineapple and herb heart, and a smooth woody, slightly sweet finish."),
       ("What does 'fougère' mean?", "It's a classic men's fragrance family built around herbs, lavender-like aromatics and woods – the fresh, clean 'barbershop' style Mega updates with fruit."),
       ("How long does a body spray last?", "Body sprays are lighter than an Eau de Parfum, so expect a fresh burst that softens over a few hours – reapply whenever you like.")],
      "done",
      "EAN 6294015190670 matched on Bjutip and The Perfume Spot (UPC 06294015190670, 6.8 oz body spray for men); also Cosmetify, Intense Oud, FragranceNet. Notes agreed by Cosmetify, Perfume Spot, Intense Oud (body sprays) + Parfumo EDP; 'berries' 2 weaker sources – left out. Bjutip's Mega notes are the Tyrant pyramid (copied wrongly) – not used. Family aromatic fougère (Perfume Spot, Cosmetify). Perfume Spot says light, short-lasting wear – no longevity claim. Men (Cosmetify unisex).",
      of=["Aromatic", "Fougere", "Woody"], fr=["Citrus", "Fruity", "Woody", "Fresh"])

# 9 Armaf Odyssey Spectra Body Spray 200ml
spray("6295199800300", "Armaf Odyssey Spectra Body Spray 200ml", "Unisex", "13.99", 5,
      ["Armaf", "Unisex", "Bath & Body", "Body Spray", "Odyssey", "Odyssey Spectra", "Warm Spicy"],
      ("Armaf Odyssey Spectra Body Spray 200ml – Unisex Warm Spicy Amber",
       "Shop Armaf Odyssey Spectra Body Spray 200ml, unisex. A warm spicy scent with apple, cinnamon, orange blossom, lavender, vanilla, tobacco and amber."),
      "A warm, spiced scent – crisp apple and cinnamon over orange blossom and lavender, melting into vanilla, tobacco and amber.",
      "Armaf Odyssey Spectra Body Spray 200ml is a unisex perfumed body spray carrying Odyssey Spectra, one of the warmer, spicier scents in Armaf's Odyssey line. "
      "It opens with crisp apple and bergamot dusted with cinnamon, then softens into a floral heart of orange blossom, lily of the valley and lavender with a little more spice. "
      "The base is rich and comforting – vanilla, tonka bean, patchouli, tobacco and amber – like a spiced apple dessert with a smoky, grown-up edge.",
      [("Top", "Apple, Bergamot, Cinnamon"), ("Heart", "Orange Blossom, Lily of the Valley, Lavender, Cinnamon"),
       ("Base", "Vanilla, Tonka Bean, Patchouli, Tobacco, Amber")],
      [("Brand", "Armaf"), ("Product Name", "Odyssey Spectra"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Unisex"), ("Fragrance Family", "Amber · Spicy · Gourmand"), ("Best For", "Evenings out and cosy days; autumn and winter")],
      [("Cosy spice", "apple and cinnamon give it an inviting, festive warmth."),
       ("Rich, smooth base", "vanilla, tonka and tobacco make the dry-down warm and comforting."),
       ("Unisex appeal", "sweet-spicy and woody enough for anyone who likes warmer scents."),
       ("Great for gifting", "an affordable 200ml spray that makes an easy stocking filler in the colder months.")],
      [("What does Odyssey Spectra smell like?", "Like warm spiced apple – crisp fruit and cinnamon first, a soft floral-lavender middle, then sweet vanilla and tobacco wrapped in amber."),
       ("Is it a good winter scent?", "Yes. Its spice, vanilla and tobacco feel especially cosy on cool evenings and around the festive season."),
       ("Is this the Spectra Blu edition?", "No. This is the original Odyssey Spectra body spray; the Spectra Blu (blue edition) is sold separately.")],
      "done",
      "EAN 6295199800300 matched on Superdrug (men's body sprays) and Bjutip (named 'Spectra Rainbow Body Spray'); also Rackhams, Cosmetify, Intense Oud. Notes agreed by Superdrug, Rackhams, Bjutip, Intense Oud (cinnamon in heart 3 of 4) + Scento/Notino EDP. Family varies (amber spicy / gourmand floral) – written as Amber · Spicy · Gourmand. Spectra Blu has identical notes – CHECK PHOTOS show this barcode, not Blu. No launch year stated. GENDER: supplier Unisex kept (Bjutip/Notino unisex; Superdrug + Intense Oud men) – flagged. Unisex.",
      of=["Oriental", "Spicy", "Gourmand"], fr=["Spicy", "Vanilla", "Fruity", "Lavender"])

# 10 Armaf Odyssey Tyrant Body Spray 200ml
spray("6294015190687", "Armaf Odyssey Tyrant Body Spray 200ml", "Men", "13.99", 5,
      ["Armaf", "Men", "Bath & Body", "Body Spray", "Odyssey", "Odyssey Tyrant", "Woody Aromatic"],
      ("Armaf Odyssey Tyrant Body Spray 200ml – Men's Woody Aromatic",
       "Shop Armaf Odyssey Tyrant Body Spray 200ml for men. A bold woody aromatic with grapefruit, pepper, lavender, elemi, vetiver, cedar and Ambroxan."),
      "A bold, peppery woody aromatic – sharp grapefruit and pepper over lavender and elemi, ending on vetiver, cedar and Ambroxan.",
      "Armaf Odyssey Tyrant Body Spray 200ml is a men's perfumed body spray carrying Odyssey Tyrant, one of the most commanding scents in Armaf's Odyssey line. "
      "It opens with a sharp, juicy hit of grapefruit and citrus, then turns spicy and herbal as pepper, lavender, geranium and resinous elemi take over. "
      "The base is dry and confident – vetiver, cedar, woods and Ambroxan – giving the 'tyrant' name its strong, masculine presence without feeling heavy.",
      [("Top", "Grapefruit, Citrus Notes"), ("Heart", "Pepper, Lavender, Geranium, Elemi"), ("Base", "Vetiver, Cedar, Woody Notes, Ambroxan")],
      [("Brand", "Armaf"), ("Product Name", "Odyssey Tyrant"), ("Product Type", "Perfumed body spray"), ("Volume", "200ml / 6.8 fl oz"),
       ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic · Spicy"), ("Best For", "Everyday wear, work and nights out; all year")],
      [("Bold first impression", "grapefruit and pepper make a sharp, confident start."),
       ("Clean, masculine heart", "lavender and geranium keep it fresh and well-groomed."),
       ("Dry woody finish", "vetiver, cedar and Ambroxan leave a smooth, modern trail."),
       ("Everyday go-to", "a 200ml all-over spray that works from the morning commute to the evening.")],
      [("What does Odyssey Tyrant smell like?", "Fresh and assertive – zesty grapefruit and cracked pepper, a herbal lavender middle, and a dry, clean woody base."),
       ("Is it suitable for everyday wear?", "Yes. It's fresh enough for the office and has enough spice and woods for evenings, so it works all year."),
       ("Is it the same as the Tyrant 'Special Edition' spray?", "Some sellers add 'Special Edition' to the name of this 200ml Odyssey Tyrant body spray; it carries the same Odyssey Tyrant scent.")],
      "done",
      "EAN 6294015190687 matched on Superdrug only ('Armaf Odyssey Tyrant Perfumed Body Spray 200ml', men's); product confirmed by Rackhams, Cosmetify, Sharaf DG + Intense Oud ('Special Edition' 200ml). Notes agreed by Superdrug, Rackhams, Intense Oud + Parfumo EDP. Family citrus/lavender/woody (Rackhams), woody (Intense Oud). Long-lasting 2 sources – not claimed. No launch year. Men.",
      of=["Woody", "Aromatic", "Spicy"], fr=["Citrus", "Woody", "Spicy", "Lavender"])

write_outputs()
