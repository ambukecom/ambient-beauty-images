import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit="ml", gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def feats(*x): return ("Key Features", ul(list(x)))
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
CREAM = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]})
GEL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]})
DEO = ("deodorant", GPC["personal-care"], {})
UM, VW, VS = "Umbro", "Vera Wang", "Victoria's Secret"
MIST_WARN = "Flammable: keep away from heat and naked flames. For external use only; avoid the eyes and do not spray on broken or irritated skin."

# ---------------------------------------------------------------- 1 Umbro Power Deodorant Spray
item("0761828009926", "Umbro Power Deodorant Spray 150ml", UM, "Unisex", "12.49", 3, "Deodorant Spray", "150", *DEO,
     [UM, "Unisex", "Bath & Body", "Deodorant", "Body Spray", "Power"],
     ("Umbro Power Deodorant Spray 150ml – Unisex Citrus Body Spray",
      "Shop Umbro Power Deodorant Spray 150ml, a fast-drying body spray with a lively citrus opening and no sticky residue. Free UK delivery over £40."),
     "A lively citrus-led deodorant spray that dries fast and keeps you feeling fresh between kick-off and the final whistle.",
     "Umbro Power Deodorant Spray 150ml is a deodorant body spray from the sportswear brand, listed by us as unisex. "
     "It opens with a bright burst of citrus that feels instantly energising, then settles into a clean, sporty freshness that sits comfortably under a kit or a work shirt. "
     "The quick-drying mist leaves no sticky residue, so you can spray, wait a moment and get dressed – exactly the no-nonsense routine the Power name suggests.",
     [feats("Deodorant body spray for everyday freshness", "Lively citrus opening", "Fast-drying, no sticky residue", "150ml aerosol can"),
      how("Shake well before use.",
          "Hold about 15cm away and spray in short bursts onto clean, dry underarms or the body.",
          "Let it dry before dressing; use in a well-ventilated area.",
          "Extremely flammable aerosol: keep away from heat and flames and do not pierce or burn, even when empty. Do not apply to broken or irritated skin. Keep out of reach of children.")],
     [("Brand", UM), ("Product Name", "Power Deodorant Spray"), ("Product Type", "Deodorant body spray (aerosol)"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Scent", "Fresh, citrus-led"),
      ("Best For", "Sport, the gym and everyday wear; all year round")],
     [("Instant pick-me-up", "the citrus burst feels genuinely energising after a shower or training session."),
      ("Dress straight away", "dries quickly with no sticky residue on skin or clothes."),
      ("Locker-room favourite", "a compact can that fits a kit bag without taking over."),
      ("Completes the Power range", "Umbro also makes Power as an alcohol-free roll-on and a shower gel.")],
     [("What does Umbro Power smell like?", "Bright and zesty to start, with a citrus lift that feels fresh and sporty rather than heavy or sweet."),
      ("Is Umbro Power Deodorant Spray an anti-perspirant?", "It is sold as a deodorant body spray for freshness and odour. If you want an anti-perspirant for sweat control, look at the Umbro Power roll-on."),
      ("Who is it for?", "We list it as unisex, as our supplier does, although most UK shops place it with men's deodorants – it suits anyone who likes a clean citrus scent.")],
     "needs-review",
     "EAN 0761828009926 matched Qogita, Vita-Point, eBay UK. Deodorant body spray (Superdrug 'Mens Aerosol Deodorants', Vita-Point flammable aerosol). Citrus: Superdrug + eBay UK; aquatic/woody single source – not used. No residue / non-sticky: Superdrug + Bargain Chemist NZ. How-to: Superdrug + Vita-Point. Anti-perspirant claims not confirmed – described as deodorant only. NEEDS REVIEW: GENDER – supplier Unisex kept, but Superdrug and eBay UK market it for MEN (owner to confirm). Ingredients/alcohol not found.")

# ---------------------------------------------------------------- 2 Umbro Power Shower Gel
item("5013692269698", "Umbro Power Shower Gel 300ml", UM, "Men", "12.49", 2, "Shower Gel", "300", *GEL,
     [UM, "Men", "Bath & Body", "Shower Gel", "Body Wash", "Power"],
     ("Umbro Power Shower Gel 300ml – Men's Energising Body Wash",
      "Shop Umbro Power Shower Gel 300ml for men: an energising body wash with a fresh, sporty scent and a lather that lifts sweat. Free UK delivery over £40."),
     "An energising men's shower gel with a fresh, sporty scent – built to wash away a hard session and wake you up for the next one.",
     "Umbro Power Shower Gel 300ml is a men's body wash from the football and sportswear brand, made for the shower after training, a match or a long day. "
     "It works into a rich, generous lather that lifts away sweat and everyday grime, while a fresh, sporty fragrance gives the wash an energising feel. "
     "The result is skin that feels clean and refreshed rather than stripped, and a scent that ties in with the rest of the Umbro Power range.",
     [feats("Energising, fresh sporty fragrance", "Rich lather", "Washes away sweat and impurities", "300ml bottle"),
      how("Apply to wet skin with your hands or a sponge.",
          "Massage into a lather over the body.",
          "Rinse thoroughly.",
          "For external use only. Avoid contact with the eyes; if this happens, rinse well with water. Keep out of reach of children.")],
     [("Brand", UM), ("Product Name", "Power Shower Gel"), ("Product Type", "Shower gel / body wash"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Men"), ("Scent", "Fresh and sporty"),
      ("Best For", "Post-training showers and everyday use")],
     [("Wakes you up", "an energising shower that makes early starts and post-match showers feel easier."),
      ("Rich, satisfying lather", "a little goes a long way over the whole body."),
      ("Match your routine", "pair it with the Umbro Power deodorant spray or roll-on."),
      ("Easy gift", "a practical stocking filler for football fans and gym-goers.")],
     [("Is Umbro Power shower gel for hair as well?", "It is sold as a body wash. For hair, use a dedicated shampoo."),
      ("Is it good after sport?", "Yes – it is designed for active men and lathers up well to wash away sweat after training or a match."),
      ("What does it smell like?", "Fresh and sporty, with an energising feel – clean rather than heavily perfumed.")],
     "done",
     "EAN 5013692269698 matched Beautyol ('Umbro Power Shower Gel 300ml'); INCI Beauty search title also matches. 300ml on Cosmetify. Energising, rich lather, removes sweat/impurities: Cosmetify + Superdrug (400ml Power bodywash); fresh sporty fragrance Superdrug. How-to + warnings Superdrug (standard wording). Men = supplier + Superdrug (men's shower gels) + Parfum-Centrum. Scent notes (citrus/clove/cinnamon) partly from the EDT – not used. Ingredients, pH, skin type not confirmed – not used.")

# ---------------------------------------------------------------- 3 Vera Wang Embrace Periwinkle & Iris
item("3614223460335", "Vera Wang Embrace Periwinkle & Iris Body Mist 240ml", VW, "Women", "14.49", 2, "Body Mist", "240",
     *MIST(["Floral", "Gourmand"], ["Floral", "Vanilla"]),
     [VW, "Women", "Bath & Body", "Body Mist", "Embrace", "Floral", "Vanilla"],
     ("Vera Wang Embrace Periwinkle & Iris Body Mist 240ml – Women's Floral",
      "Shop Vera Wang Embrace Periwinkle & Iris Body Mist 240ml for women: a soft floral gourmand of bergamot, iris, periwinkle and creamy vanilla."),
     "A soft, powdery floral wrapped in sweetness – periwinkle and iris over a creamy vanilla base.",
     "Vera Wang Embrace Periwinkle & Iris Body Mist 240ml is a women's fine fragrance mist from the Embrace collection, which Vera Wang launched in 2015. "
     "It opens with a sparkle of bergamot and mandarin, then softens into a gentle bouquet of periwinkle, iris and jasmine that gives the mist its delicate, slightly powdery character. "
     "As it settles, vanilla, benzoin and a whipped, sugary sweetness come through, turning the florals cosy and comforting – a light veil of scent rather than a heavy perfume.",
     [notes(("Top", "Bergamot, Mandarin"), ("Heart", "Periwinkle, Iris, Jasmine"),
            ("Base", "Vanilla, Benzoin, Whipped Cream, Sugar")),
      how("Spritz all over the body or onto pulse points after showering.",
          "Reapply through the day whenever you want a refresh.",
          MIST_WARN)],
     [("Brand", VW), ("Product Name", "Embrace Periwinkle & Iris Body Mist"), ("Product Type", "Fine fragrance body mist"),
      ("Volume", "240ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Gourmand"),
      ("Best For", "Daytime and relaxed evenings; spring and all year round")],
     [("Soft and comforting", "a gentle floral that leans sweet and cosy as it dries."),
      ("Light enough to layer", "a fine mist you can wear on its own or over a body lotion."),
      ("Generous size", "240ml means you can spritz freely, morning and evening."),
      ("Pretty to gift", "a lovely treat for anyone who prefers soft florals to bold perfumes.")],
     [("What does Embrace Periwinkle & Iris smell like?", "Like a bunch of soft blue and purple flowers dusted with sugar – fresh citrus first, then powdery iris and periwinkle, finishing creamy and vanilla-sweet."),
      ("Is a body mist as long-lasting as perfume?", "No – a body mist is lighter than an eau de toilette, so it gives a softer scent and is made to be reapplied through the day."),
      ("Who would enjoy this mist?", "Anyone who likes delicate, powdery florals with a sweet, gourmand edge, and wants something easy to wear every day.")],
     "done",
     "EAN 3614223460335 matched Jomashop + UPCitemDB. Notes by tier: ASOS + Tesco (identical); Lookfantastic agrees on bergamot / periwinkle, iris / vanilla, benzoin. Violet left out: tier disagrees (heart on ASOS/Tesco, top on Lookfantastic). Floral gourmand (Lookfantastic) / amber floral (Tesco). Embrace launched 2015 (Tesco + NST). Women = supplier + Tesco + Jomashop.")

# ---------------------------------------------------------------- 4 Vera Wang Rock Princess
item("3616304248764", "Vera Wang Rock Princess Hair & Body Mist 250ml", VW, "Women", "15.49", 5, "Body Mist", "250",
     *MIST(["Fruity", "Floral"], ["Fruity", "Floral", "Vanilla"]),
     [VW, "Women", "Bath & Body", "Body Mist", "Hair Mist", "Rock Princess", "Fruity Floral"],
     ("Vera Wang Rock Princess Hair & Body Mist 250ml – Women's Fruity Floral",
      "Shop Vera Wang Rock Princess Hair & Body Mist 250ml for women: a dark fruity floral of juicy peach, night-blooming jasmine and rose over warm vanilla."),
     "A dark fruity floral with a rock-star attitude – juicy peach, night-blooming jasmine and warm vanilla.",
     "Vera Wang Rock Princess Hair & Body Mist 250ml is a women's fragrance mist designed to be sprayed all over the body and through the hair. "
     "Juicy peach gives it a bright, playful start before night-blooming jasmine and rose bring a deeper, darker floral heart. "
     "It dries down to a creamy, warm vanilla with a touch of amber, so the scent stays soft and sensual long after the first spritz – the same rebellious-but-romantic mood as the Rock Princess eau de toilette, in a lighter, all-over format.",
     [("Fragrance Notes", ul(["<strong>Key notes:</strong> Peach, Night-Blooming Jasmine, Rose, Vanilla, Amber"])),
      how("Spray as desired all over the body and through the hair.",
          "Hold the bottle at arm's length for an even veil of scent.",
          MIST_WARN)],
     [("Brand", VW), ("Product Name", "Rock Princess Hair & Body Mist"), ("Product Type", "Hair and body fragrance mist"),
      ("Volume", "250ml / 8.4 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Nights out, festivals and everyday wear; all year round")],
     [("Scents your hair too", "made for hair as well as body, so the fragrance moves with you."),
      ("Sweet with an edge", "juicy fruit and dark florals keep it fun without being sugary."),
      ("Big 250ml bottle", "plenty for daily spritzing and touch-ups."),
      ("Gift-ready", "a fun present for teens and grown-ups who love a bold, fruity scent.")],
     [("Can I spray Rock Princess on my hair?", "Yes – it is a hair and body mist, made to be sprayed all over the body and through the hair."),
      ("What does Rock Princess smell like?", "Juicy and a little rebellious: ripe peach first, then dark jasmine and rose, settling into soft, warm vanilla."),
      ("Is it the same as Rock Princess eau de toilette?", "It shares the Rock Princess fruity-floral character but is a lighter mist, so it feels softer and is ideal for reapplying through the day.")],
     "done",
     "EAN 3616304248764 matched Superdrug ('Hair And Body Mist For Women 250ml'), eBay UK, Jomashop. Boots sells the same item. Description (dark fruity floral; peach, night-blooming jasmine, rose, warm vanilla) Boots + Superdrug; amber also in 2023 relaunch press (Beauty Packaging). Tiers only on ASOS (single source) – shown as key notes, no tiers. Use on hair + body: Boots + Superdrug. Title uses retailers' 'Hair & Body Mist' (supplier: Fragrance Mist). Women = supplier + Boots + Superdrug.")

# ---------------------------------------------------------------- Victoria's Secret helpers
def vs_mist(bc, name, shimmer, price, qty, of, fr, tags, seo, hook, opening, nblock, family, best, love, faqs, note,
            extra_feat=()):
    kind = "Shimmer Body Mist" if shimmer else "Fragrance Mist"
    steps = (["Shake well to mix the shimmer.",
              "Spray from about 20–30cm onto the décolleté, shoulders, arms and legs.",
              "Let it dry before wearing delicate fabrics."] if shimmer else
             ["Spray from about 20–30cm onto skin and clothes – neck, wrists and décolleté.",
              "For a longer-lasting scent, apply to clean, moisturised skin after showering, and reapply as you like."])
    item(bc, f"Victoria's Secret {name} {kind} 250ml", VS, "Women", price, qty, "Body Mist", "250",
         *MIST(of, fr), [VS, "Women", "Bath & Body", "Body Mist", name] + tags, seo, hook, opening,
         [nblock, how(*steps, MIST_WARN)],
         [("Brand", VS), ("Product Name", f"{name} {kind}"),
          ("Product Type", "Shimmer fragrance mist" if shimmer else "Fragrance body mist"),
          ("Volume", "250ml / 8.4 fl oz"), ("Gender", "Women"), ("Fragrance Family", family), ("Best For", best)],
         love, faqs, "done", note)

# 5 Aqua Kiss
vs_mist("0197575027478", "Aqua Kiss", False, "20.99", 5, ["Fresh", "Floral", "Aquatic"], ["Fresh", "Aquatic", "Floral"],
        ["Fresh", "Aquatic"],
        ("Victoria's Secret Aqua Kiss Fragrance Mist 250ml – Women's Aquatic",
         "Shop Victoria's Secret Aqua Kiss Fragrance Mist 250ml for women: a light, fresh aquatic floral with pink grapefruit, freesia and mineral musk."),
        "Cool, clean and light as a sea breeze – pink grapefruit and rain-kissed freesia over soft mineral musk.",
        "Victoria's Secret Aqua Kiss Fragrance Mist 250ml is a women's body mist with a fresh, aquatic floral character. "
        "Pink grapefruit and rain-kissed freesia open with a bright, dewy splash, before a watery heart of water lily and pear drops keeps everything light and airy. "
        "It settles onto white amber and mineral musk for a clean, skin-like finish – the kind of scent that feels like a cool drink on a warm day.",
        notes(("Top", "Pink Grapefruit, Rain-Kissed Freesia"), ("Heart", "Water Lily, Pear Drops"),
              ("Base", "White Amber, Mineral Musk")),
        "Fresh · Aquatic · Floral", "Daytime, the gym bag and holidays; spring and summer",
        [("Instantly refreshing", "a cool, watery spritz that lifts you on hot or busy days."),
         ("Easy to wear", "light and airy, so it never feels overpowering."),
         ("Layer it up", "pair with a matching body lotion for a longer-lasting scent."),
         ("A crowd-pleaser to gift", "fresh and clean, so it suits almost anyone who likes light scents.")],
        [("What does Aqua Kiss smell like?", "Like a splash of cool water with flowers in it – juicy grapefruit, dewy freesia and a clean, musky finish."),
         ("Does this Aqua Kiss mist have shimmer?", "No – this is the classic Aqua Kiss fragrance mist without shimmer, so it leaves no sparkle on skin or clothes."),
         ("When is the best time to wear it?", "It is at its best on warm days, after the gym or on holiday, when you want something light that you can reapply often.")],
        "EAN 0197575027478 matched Superdrug UK + Vanitystock (non-shimmer; shimmer is EAN 0197575132141). Notes grapefruit, freesia, white amber, mineral musk: Superdrug + Vanitystock + VS Aqua Kiss Shimmer page (same scent). Heart water lily, pear drops: Vanitystock + VS shimmer page. Fresh aquatic floral: Superdrug; fragrance type Fresh: Walmart/VS. How-to + warnings Vanitystock + Next VS mist sheet. Women = supplier + retailers.")

# 6 Temptation Shimmer
vs_mist("0197575132165", "Temptation", True, "21.49", 5, ["Fruity", "Floral"], ["Fruity", "Floral"], ["Shimmer", "Fruity Floral"],
        ("Victoria's Secret Temptation Shimmer Body Mist 250ml – Women's Fruity",
         "Shop Victoria's Secret Temptation Shimmer Body Mist 250ml for women: a fruity floral of luscious apple and desert flower with a shimmer finish."),
        "Crisp, juicy and a little irresistible – luscious apple and desert flower with a glowing shimmer finish.",
        "Victoria's Secret Temptation Shimmer Body Mist 250ml is a women's fragrance mist that leaves a soft shimmer on the skin as it scents. "
        "It opens with the crunch of luscious, juicy apple, then blooms into a sunny desert (cactus) flower that keeps the sweetness fresh and floral rather than sugary. "
        "As it settles, the fruit softens into a light, playful floral trail, while the fine shimmer catches the light on shoulders and collarbones – true to the Temptation name.",
        notes(("Key notes", "Luscious Apple, Desert (Cactus) Flower")),
        "Fruity · Floral", "Nights out, parties and summer evenings",
        [("Scent and glow in one", "a fruity floral spritz that also gives skin a subtle shimmer."),
         ("Party-ready", "perfect for shoulders and collarbones on a night out."),
         ("Playful, not cloying", "the apple stays crisp and the floral keeps it fresh."),
         ("Fun to gift", "a bright, cheerful present for anyone who loves fruity scents.")],
        [("What does Temptation smell like?", "Like biting into a crisp, juicy apple in the sunshine – sweet fruit lifted by a soft, fresh floral."),
         ("Will the shimmer transfer to clothes?", "A fine shimmer is part of the formula, so let it dry before dressing and avoid spraying directly onto delicate fabrics."),
         ("When should I wear a shimmer mist?", "It is ideal for evenings out, parties and summer, when a little glow on bare skin looks its best.")],
        "EAN 0197575132165 matched Superdrug UK + Qogita. Shimmer finish: Superdrug + NEX (VS copy). Notes: juicy/luscious apple + desert flower (NEX/VS) / cactus flower (Superdrug) – written 'Desert (Cactus) Flower'. Fruity floral: Superdrug + NEX. No tiers available – key notes only. How-to/warnings generic VS shimmer mist wording (Vanitystock shimmer + Next sheet), not item-specific. Next UK sells same item.")

# 7 Velvet Petals Shimmer
vs_mist("0197575023210", "Velvet Petals", True, "22.49", 5, ["Gourmand", "Floral"], ["Floral"], ["Shimmer", "Gourmand"],
        ("Victoria's Secret Velvet Petals Shimmer Body Mist 250ml – Women's Mist",
         "Shop Victoria's Secret Velvet Petals Shimmer Body Mist 250ml for women: sweet glazed almond and flowering blooms with a luminous shimmer finish."),
        "Sweet, soft and glowing – glazed almond and velvety blooms with a sheer shimmer that catches the light.",
        "Victoria's Secret Velvet Petals Shimmer Body Mist 250ml is a women's fragrance mist that pairs a sweet, gourmand scent with a luminous shimmer. "
        "A candied glazed almond gives it a moreish, dessert-like opening, while flowering blooms bring a soft floral heart that keeps the sweetness light. "
        "As it dries, the scent stays warm and comforting close to the skin, and the fine shimmer leaves a gentle glow on arms, legs and décolleté – as soft as the velvet in its name.",
        notes(("Key notes", "Glazed Almond, Flowering Blooms")),
        "Gourmand · Floral", "Date nights, evenings out and cosy autumn–winter days",
        [("Dessert-sweet comfort", "glazed almond makes it cosy and moreish without feeling heavy."),
         ("A luminous finish", "the shimmer gives bare skin a soft, healthy-looking glow."),
         ("Light and reapplyable", "spritz again whenever you want a top-up."),
         ("Sweet treat to gift", "a lovely present for anyone who loves gourmand scents.")],
        [("What does Velvet Petals smell like?", "Like sugared almonds and a bunch of soft flowers – sweet and nutty, with a gentle floral warmth."),
         ("Is this the shimmer version?", "Yes – this is Velvet Petals Shimmer, which leaves a fine sparkle on the skin. Shake well before each use."),
         ("Can I layer it with a body cream?", "Yes. Spraying it over moisturised skin, such as a matching Velvet Petals body cream, helps the scent last longer.")],
        "EAN 0197575023210 matched Qogita + Vanitystock (shimmer; non-shimmer EAN 0197575027515). Notes agreed: glazed/candied almond + florals (Walmart VS copy 'Flowering blooms. Almond glaze', Perfume.com, Vanitystock). Starfruit, coconut milk, apricot flower, sandalwood single source (Vanitystock) – not used. Shimmer finish: Walmart + Perfume.com + Vanitystock. Fruity gourmand (Walmart). How-to + warnings Vanitystock (single retailer, standard wording). Next UK sells same item.")

# 8 Love Spell
vs_mist("0197575027522", "Love Spell", False, "20.99", 2, ["Fruity", "Floral"], ["Fruity", "Floral"], ["Fruity Floral"],
        ("Victoria's Secret Love Spell Fragrance Mist 250ml – Women's Floral",
         "Shop Victoria's Secret Love Spell Fragrance Mist 250ml for women: the classic fruity floral of cherry blossom and fresh peach, light and flirty."),
        "The flirty classic – cherry blossom and fresh peach in a light, irresistible fruity floral.",
        "Victoria's Secret Love Spell Fragrance Mist 250ml is a women's body mist and one of the brand's best-known scents. "
        "Bright fruity accords give it a sparkling start before the signature pairing of cherry blossom and juicy fresh peach takes over, sweet and romantic in equal measure. "
        "It settles into soft floral nuances with a delicate musky warmth, leaving a light, seductive trail that is easy to wear every day.",
        notes(("Key notes", "Cherry Blossom, Fresh Peach")),
        "Fruity · Floral", "Everyday wear, dates and spring–summer",
        [("A cult favourite", "the much-loved Love Spell character in an easy, all-over mist."),
         ("Light and flirty", "a fine spray that feels fresh rather than heavy."),
         ("Wear it every day", "soft enough for work, sweet enough for date night."),
         ("Effortless gift", "a recognisable scent that makes a safe, happy present.")],
        [("What does Love Spell smell like?", "Sweet and romantic – like peach and cherry blossom on a spring day, with a soft, musky warmth underneath."),
         ("Is this the shimmer version of Love Spell?", "No – this is the classic Love Spell fragrance mist without shimmer."),
         ("How can I make Love Spell last longer?", "Spray it onto clean, moisturised skin straight after a shower and reapply through the day – a body mist is lighter than a perfume, so top-ups are part of the fun.")],
        "EAN 0197575027522 matched Vanitystock + Proshop.se (non-shimmer; Next UK listing is the shimmer – not used). Cherry blossom + peach, fruity floral: Vanitystock + Proshop + Beautinow (older UPC). Fruity top / musky floral base wording from Vanitystock only, written generally; no full tiers. How-to + warnings Vanitystock (standard wording).")

# ---------------------------------------------------------------- lotions
def vs_lotion(bc, name, price, qty, tags, seo, hook, opening, nblock, kblock, skin, best, love, faqs, note):
    item(bc, f"Victoria's Secret {name} Body Lotion 236ml", VS, "Women", price, qty, "Body Lotion", "236", *CREAM,
         [VS, "Women", "Bath & Body", "Body Lotion", name] + tags, seo, hook, opening,
         [nblock] + ([kblock] if kblock else []) + [how("Smooth over clean skin after a bath or shower, massaging in until absorbed.",
                                                        "Use daily; layer under a fragrance mist for a longer-lasting scent.",
                                                        "For external use only; avoid contact with the eyes.")],
         [("Brand", VS), ("Product Name", f"{name} Body Lotion"), ("Product Type", "Fragrance body lotion"),
          ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Skin Type", skin), ("Best For", best)],
         love, faqs, "done", note)

# 9 Rush
vs_lotion("0667557895451", "Rush", "22.99", 4, ["Fruity", "Amber"],
          ("Victoria's Secret Rush Body Lotion 236ml – Women's Fruity Amber",
           "Shop Victoria's Secret Rush Body Lotion 236ml for women: a fast-absorbing lotion scented with juicy clementine and crystal amber for soft skin."),
          "Radiant and seductive – juicy clementine and crystal amber in a fast-absorbing body lotion.",
          "Victoria's Secret Rush Body Lotion 236ml is a women's fragrance lotion that softens skin while leaving behind the radiant Rush scent. "
          "Juicy clementine opens bright and sparkling, then melts into the warm, glowing sweetness of crystal amber for a fruity scent with a sensual edge. "
          "The lotion absorbs quickly with no heavy feel and is made to give lasting hydration, so skin feels soft long after you smooth it on.",
          notes(("Key notes", "Juicy Clementine, Crystal Amber")), None,
          "Everyday body moisture", "Daily after-shower care; all year round",
          [("Soft skin, all day", "made to give long-lasting hydration without a sticky finish."),
           ("Sinks in quickly", "a fast-absorbing lotion, so you can dress straight away."),
           ("A scent with a glow", "bright clementine and warm amber linger softly on the skin."),
           ("Big 236ml bottle", "enough for daily use over the whole body.")],
          [("What does Rush smell like?", "Bright and glowing – sweet, juicy citrus softened by a warm amber that feels radiant and a little seductive."),
           ("Is it greasy?", "No. It is described as a fast-absorbing lotion, so it sinks in quickly rather than sitting on the skin."),
           ("Can I use it with a perfume?", "Yes – a fragranced lotion makes a good base under a mist or perfume and helps the scent last; pick fragrances that complement fruity amber notes.")],
          "Barcode 0667557895451 matched VS India (Rush Body Lotion 236ml/8oz, still listed), Jomashop, eperfumes.gr. Scent clementine + crystal amber: Navy Exchange + Rooyas ('white flowers' single source – not used). Fast-absorbing, 24h hydration: Navy Exchange + Rooyas ('24 hours' not stated in copy). Aloe/oat/vitamins single source – not used. Older barcode prefix; discontinued status not confirmed.")

# 10 Romantic
vs_lotion("0197575133018", "Romantic", "21.99", 5, ["Floral", "Musk"],
          ("Victoria's Secret Romantic Body Lotion 236ml – Women's Floral Musk",
           "Shop Victoria's Secret Romantic Body Lotion 236ml for women: a hydrating, fast-absorbing fragrance lotion scented with pink petals and solar musk."),
          "Sunny and beautiful – pink petals and warm solar musk in a softening fragrance lotion.",
          "Victoria's Secret Romantic Body Lotion 236ml is a women's fragrance lotion that hydrates and softens skin while wrapping it in a gentle floral scent. "
          "Delicate pink petals give it a fresh, pretty start, and a warm, sun-kissed musk rounds it out so the fragrance feels soft and comforting rather than sweet. "
          "It absorbs quickly and leaves skin feeling smooth and moisturised, with the Romantic scent lingering close to the body.",
          notes(("Key notes", "Pink Petals, Solar Musk")),
          ("Key Ingredients", ul(["Glycerin – a humectant that helps skin hold on to moisture",
                                  "Moisturising base that leaves skin soft and smooth"])),
          "Everyday body moisture; patch test first if sensitive", "Daily after-shower care; spring and summer",
          [("Pretty, easy floral", "soft petals and warm musk that suit everyday wear."),
           ("Smooth, soft skin", "hydrates and softens as it absorbs."),
           ("Quick to absorb", "no waiting around before getting dressed."),
           ("A lovely little gift", "an affordable treat for anyone who likes gentle florals.")],
          [("What does Romantic smell like?", "Like a warm, sunny day with fresh flowers – soft pink petals over a clean, sun-warmed musk."),
           ("Is it suitable for sensitive skin?", "It is a fragranced lotion, so if your skin is sensitive, try it on a small area first."),
           ("Can I layer it with a fragrance mist?", "Yes – smoothing the lotion on first gives any mist something to cling to, so the scent lasts longer. Soft florals and light musks pair best with it.")],
          "Barcode 0197575133018 matched VS Peru (official, 236ml/8oz), Dr Zdrowie, Perfumeria-24h, Aroma Heaven. Scent pink/rose petals + solar/sunny musk: Navy Exchange + Dr Zdrowie (VS Peru 'apple and desert flower' copy conflicts – not used). Hydrates/softens: VS Peru + Dr Zdrowie + Navy Exchange (fast-absorbing). Ingredients start Water, Mineral Oil, Glycerin, Fragrance (both Polish barcode pages). Aloe single source – not used. Avoid eyes: Dr Zdrowie.")

write_outputs()
