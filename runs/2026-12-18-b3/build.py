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
BB, CL, YL, YSL = "Bobbi Brown", "Clarins", "Yardley", "Yves Saint Laurent"

BBLW_SRC = ("Formula (older Skin Long-Wear Weightless, not the newer Weightless Skin): up to 16h, sweat/humidity resistant, won't crease or streak, matte, oil/shine control = Boots + Sephora UK; "
            "coverage medium-full buildable (Boots) / full yet natural (Sephora UK, Lyko); normal to oily = Lyko + beautysale.pl; sugar cane algae extract, glycerin = Boots + Sephora UK + Lyko; shea = Boots + Sephora UK; "
            "mineral powders = Sephora UK + Lyko; SPF15 TiO2/octinoxate = Boots + Sephora UK; non-acnegenic = Sephora UK + Lyko. Vegan/free-from claims single-source (Lyko) – not used.")

# ---------------------------------------------------------------- 1 Bobbi Brown Long-Wear Weightless – Warm Porcelain
item("Makeup", "0716170184166", "Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml – Warm Porcelain", BB, "Unisex", "24.49", 2,
     "Foundation", "30", "ml", "foundation", GPC["makeup"], {"product-form": ["Liquid"]},
     [BB, "Unisex", "Makeup", "Foundation", "Liquid Foundation", "Skin Long-Wear Weightless", "Warm Porcelain", "SPF15", "Matte"],
     ("Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 Warm Porcelain",
      "Shop Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml in Warm Porcelain (W-016): a matte liquid foundation for fair skin with warm tones."),
     "A silky, second-skin liquid foundation that keeps shine in check for hours – in Warm Porcelain, a very light shade with a warm undertone.",
     "Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml in Warm Porcelain (W-016) is a long-wearing liquid foundation for light skin with warm, yellow undertones. "
     "The lightweight, ultra-silky emulsion glides on to give flexible medium-to-full coverage that evens out redness and discolouration and softens the look of pores, while still looking like skin. "
     "It sets to a soft, multidimensional matte finish, and Bobbi Brown says it wears for up to 16 hours, resisting sweat and humidity without creasing or streaking. "
     "Natural mineral powders help absorb oil through the day, sugar cane algae extract and glycerin help keep skin hydrated, and SPF15 adds a layer of everyday sun protection.",
     [keys(("Natural mineral powders", "help absorb excess oil to control shine."),
           ("Sugar cane algae extract", "a marine extract that helps hydrate the skin."),
           ("Glycerin and shea butter", "keep the matte formula comfortable on the skin."),
           ("SPF15", "titanium dioxide and octinoxate for everyday sun protection.")),
      how("Smooth onto clean, moisturised skin with a foundation brush or sponge.",
          "Start at the centre of the face and blend outwards towards the hairline and jaw.",
          "Build a second thin layer on areas that need more coverage.")],
     [("Brand", BB), ("Product Name", "Skin Long-Wear Weightless Foundation SPF15"), ("Shade", "Warm Porcelain (W-016) – very light, warm undertone"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Coverage", "Medium to full, buildable"), ("Finish", "Matte"),
      ("Wear", "Up to 16 hours (brand claim)"), ("Skin Type", "Normal to oily"), ("Best For", "Long workdays, events and humid weather, all year round")],
     [("Fair skin, warm tones", "a very light shade with a yellow undertone that avoids a pink or ashy cast."),
      ("Matte that still looks like skin", "a soft, multidimensional finish rather than a flat, powdery one."),
      ("Holds up all day", "made to resist sweat and humidity without creasing or streaking."),
      ("Non-acnegenic", "a long-wear base that is formulated not to clog pores.")],
     [("Is Warm Porcelain right for very fair skin?", "Warm Porcelain (W-016) is one of the lightest shades in the range and has a warm, yellow undertone, so it suits fair skin that looks golden rather than pink."),
      ("Will it control shine on oily skin?", "Yes. It is designed for normal to oily skin: mineral powders absorb oil and the matte finish is made to last through long, humid days."),
      ("Is this the same as Bobbi Brown's Weightless Skin Foundation?", "No. This is the original Skin Long-Wear Weightless Foundation SPF15 with up to 16 hours of matte wear. The newer Weightless Skin Foundation is a different formula with its own claims.")],
     "done",
     "EAN 0716170184166 = eBay (UPC, 30ml) + hinta.fi + beautysale.pl + symphonya.eu, all 'Skin Long-Wear Weightless … W-016 Warm Porcelain'. "
     "Warm = yellow undertone, light/pale group = Bobbi Brown UK shade guide (single-source, consistent with name); former number 0.5 single-source (Lyko) – not used. " + BBLW_SRC + " Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Bobbi Brown Long-Wear Weightless – Golden Natural
item("Makeup", "0716170184234", "Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml – Golden Natural", BB, "Women", "23.49", 2,
     "Foundation", "30", "ml", "foundation", GPC["makeup"], {"product-form": ["Liquid"]},
     [BB, "Women", "Makeup", "Foundation", "Liquid Foundation", "Skin Long-Wear Weightless", "Golden Natural", "SPF15", "Matte"],
     ("Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 Golden Natural",
      "Shop Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml in Golden Natural (W-058), a long-wear matte foundation for medium golden skin."),
     "Shine-controlling, sweat-resistant coverage with a soft matte finish – in Golden Natural, a medium shade with a golden glow.",
     "Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml in Golden Natural (W-058) is a long-wear liquid foundation for women with medium skin and a warm, golden undertone. "
     "Its silky emulsion feels light on the face yet gives flexible, buildable coverage, blurring redness, uneven tone and pores for a polished, natural-looking complexion. "
     "Once set, it leaves a multidimensional matte finish that, according to Bobbi Brown, lasts up to 16 hours and stands up to heat, sweat and humidity without creasing. "
     "Mineral powders keep oil and shine under control, while sugar cane algae extract, glycerin and shea butter stop the skin feeling dry, and SPF15 offers daily sun protection.",
     [keys(("Mineral powders", "soak up oil so the complexion stays matte for longer."),
           ("Sugar cane algae extract and glycerin", "help keep skin hydrated under a long-wear finish."),
           ("Shea butter", "a softening emollient for a comfortable feel."),
           ("SPF15", "everyday protection from titanium dioxide and octinoxate.")),
      how("Prep skin with your usual moisturiser and let it absorb.",
          "Dot foundation over the face and blend with a sponge or brush.",
          "Layer lightly where you want extra coverage rather than applying one thick coat.")],
     [("Brand", BB), ("Product Name", "Skin Long-Wear Weightless Foundation SPF15"), ("Shade", "Golden Natural (W-058) – medium, golden undertone"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Women"), ("Coverage", "Medium to full, buildable"), ("Finish", "Matte"),
      ("Wear", "Up to 16 hours (brand claim)"), ("Skin Type", "Normal to oily"), ("Best For", "Busy days, summer heat and nights out, all year round")],
     [("A golden medium shade", "made for medium skin with warm, golden or olive tones."),
      ("Coverage without heaviness", "a weightless texture that still evens out redness and pores."),
      ("Long-lasting matte", "keeps shine down through long days, heat and humidity."),
      ("SPF in your base", "everyday sun protection built into your foundation.")],
     [("What skin tone suits Golden Natural?", "Golden Natural (W-058) is a medium shade with a warm, golden undertone, and suits medium skin, including olive complexions, that looks golden in daylight."),
      ("Does it feel heavy on the skin?", "No. Despite medium-to-full coverage, the silky emulsion is designed to feel weightless and comfortable, like a second skin."),
      ("Is it suitable for dry skin?", "It is formulated for normal to oily skin and dries to a matte finish. If your skin is dry, apply a rich moisturiser first and use it on the areas that get shiny.")],
     "needs-review",
     "needs-review: supplier gives no size – 30ml / 1oz from two EAN-matched eBay listings (UPC 716170184234) + Amazon snippet (B078VHBF1X, 'Skin Long-Wear Weightless Foundation SPF 15 Golden Natural (W-058)'); please confirm the box says 30ml. "
     "W-058 = eBay + Amazon snippet + John Lewis shade list; golden undertone / medium olive = Bobbi Brown UK shade guide (single-source); former number 4.75 single-source – not used. " + BBLW_SRC + " Supplier gender Women kept (Warm Porcelain in the same range is Unisex in the supplier sheet).")

# ---------------------------------------------------------------- Clarins Lip Milky Mousse (3 shades)
LMM_SRC = ("What it is (tinted whipped lip cream / melt-in balm) = Clarins UK/IE/CA + Superdrug + aio.lv; velvety-satin finish = Clarins IE/CA + Galaxus + Tesco; airy whipped texture = Clarins IE/CA + Lyko + Galaxus; "
           "peach extract/milk = Clarins UK/CA + Superdrug + Lyko; Anti-Pollution complex = Clarins UK/IE/CA + Superdrug; foam-tip applicator = Clarins IE/CA + Superdrug + CTC Health; "
           "hydrates up to 8h = Superdrug + CTC Health (EAN-matched retailers; no Clarins page); apply/reapply = Superdrug + CTC + aio.lv. Range discontinued at Clarins (VIDAL, Lyko) – stock from supplier. Supplier gender Unisex kept.")

item("Makeup", "3380810368857", "Clarins Lip Milky Mousse 10ml – 01 Milky Strawberry", CL, "Unisex", "18.99", 4,
     "Lip Balm", "10", "ml", "lip-balm", GPC["skin-care"], {},
     [CL, "Unisex", "Makeup", "Lip Balm", "Tinted Lip Cream", "Lip Milky Mousse", "Milky Strawberry", "Hydrating"],
     ("Clarins Lip Milky Mousse 10ml – 01 Milky Strawberry Tinted Lip Cream",
      "Shop Clarins Lip Milky Mousse 10ml in 01 Milky Strawberry: a whipped, peach-enriched tinted lip cream with a velvety finish. Free UK delivery over £40."),
     "A whipped, cloud-light lip cream that melts on like a balm and leaves a soft wash of strawberry colour.",
     "Clarins Lip Milky Mousse 10ml in 01 Milky Strawberry is a tinted lip cream that combines the comfort of a balm with a hint of colour, suitable for anyone. "
     "The airy, mousse-like texture has been whipped like cream, so it feels almost weightless as it melts onto the lips and leaves a velvety-satin finish. "
     "01 Milky Strawberry gives a soft, fresh strawberry-pink tint – a natural-looking flush rather than an opaque lipstick colour. "
     "Peach extract helps soften and nourish while Clarins' Anti-Pollution complex helps protect, and retailers state it hydrates for up to 8 hours.",
     [keys(("Peach extract", "softens and nourishes the lips."),
           ("Anti-Pollution complex", "Clarins' plant-based blend that helps protect lips from pollution.")),
      how("Apply directly to clean, dry lips with the foam-tip applicator.",
          "Start at the centre of the lips and blend outwards.",
          "Add another layer for more colour and reapply whenever lips need comfort.")],
     [("Brand", CL), ("Product Name", "Lip Milky Mousse"), ("Shade", "01 Milky Strawberry – soft strawberry pink"),
      ("Volume", "10ml"), ("Gender", "Unisex"), ("Texture", "Whipped mousse, melts like a balm"), ("Finish", "Velvety satin"),
      ("Best For", "Everyday, no-makeup make-up looks, all year round")],
     [("Balm comfort, lipstick colour", "a tinted cream that cares for lips while adding a soft flush."),
      ("Feels like nothing", "the whipped mousse texture is light and airy, never sticky."),
      ("Precise foam tip", "the cushiony applicator lays down just the right amount."),
      ("Fresh, pretty shade", "a sheer strawberry pink that suits an easy, natural look.")],
     [("How much colour does Milky Strawberry give?", "It gives a soft, sheer strawberry tint that looks like a natural flush. Layer it for a little more depth."),
      ("Is it a lipstick or a lip balm?", "Somewhere between the two: a whipped lip cream with the melt-in comfort of a balm and a tint of colour, finishing velvety-satin rather than glossy."),
      ("Will it dry my lips out?", "No. It is designed to hydrate, with peach extract to soften lips; retailers state up to 8 hours of hydration.")],
     "done",
     "EAN 3380810368857 = VIDAL.fr ('01 strawberry', T/10ml) + CTC Health (UPC) + Superdrug 01 page. 10ml = VIDAL + Superdrug title. Shade 'soft strawberry tone' = Superdrug only – described generally as strawberry pink from the shade name. " + LMM_SRC)

item("Makeup", "3380810368888", "Clarins Lip Milky Mousse 10ml – 04 Milky Tea Rose", CL, "Unisex", "18.99", 4,
     "Lip Balm", "10", "ml", "lip-balm", GPC["skin-care"], {},
     [CL, "Unisex", "Makeup", "Lip Balm", "Tinted Lip Cream", "Lip Milky Mousse", "Milky Tea Rose", "Nourishing"],
     ("Clarins Lip Milky Mousse 10ml – 04 Milky Tea Rose Tinted Lip Cream",
      "Shop Clarins Lip Milky Mousse 10ml in 04 Milky Tea Rose, an airy tinted lip cream with peach extract for soft, comfortable lips and a hint of rose colour."),
     "Soft rose colour in a mousse you can barely feel – a velvety, nourishing tint for every day.",
     "Clarins Lip Milky Mousse 10ml in 04 Milky Tea Rose is a unisex tinted lip cream in a gentle tea-rose pink, made for people who want colour and care in one step. "
     "Squeezed from the tube, the formula is light and whipped; on the lips it melts into a balm-like veil that settles to a velvety-satin finish. "
     "The tea-rose shade is understated and wearable, adding a muted pink tint that looks polished at the office and relaxed at the weekend. "
     "Clarins enriches it with peach extract to nourish and soften, plus its Anti-Pollution complex, and the foam-tip applicator spreads it evenly.",
     [keys(("Peach extract", "helps keep lips soft and nourished."),
           ("Anti-Pollution complex", "helps shield lips from everyday pollution.")),
      how("Glide the foam tip over clean, dry lips.",
          "Press lips together to even out the tint.",
          "Build up a second coat for a deeper rose, and top up through the day.")],
     [("Brand", CL), ("Product Name", "Lip Milky Mousse"), ("Shade", "04 Milky Tea Rose – muted rose pink"),
      ("Volume", "10ml"), ("Gender", "Unisex"), ("Texture", "Light whipped cream"), ("Finish", "Velvety satin"),
      ("Best For", "Work, weekends and travel, all year round")],
     [("An easy everyday pink", "a muted tea-rose tint that works with any look."),
      ("Care built in", "peach extract nourishes while the colour goes on."),
      ("Velvety, not sticky", "a soft satin finish that feels comfortable for hours."),
      ("Handbag-friendly", "a slim 10ml tube with a foam tip for quick touch-ups on the go.")],
     [("What colour is Milky Tea Rose?", "A soft, muted rose pink. It is a sheer, natural-looking shade rather than a bright or bold one."),
      ("Can I wear it over lipstick or liner?", "Yes. Many people use it alone, but its light, creamy texture also layers well over a lip liner to soften the edges."),
      ("How do I make the colour stronger?", "Apply a second coat once the first has settled. The tint builds gradually, so you stay in control of the intensity.")],
     "done",
     "EAN 3380810368888 = VIDAL.fr ('04 tea rose') + Superdrug 04 + Galaxus 12566621 (GTIN) + eBay. 10ml = VIDAL + Galaxus + Tesco 04 + Harvey Norman NZ. Shade 'pink' = Superdrug only – described as muted rose pink from the name. " + LMM_SRC)

item("Makeup", "3380810368895", "Clarins Lip Milky Mousse 10ml – 05 Milky Rosewood", CL, "Unisex", "18.99", 4,
     "Lip Balm", "10", "ml", "lip-balm", GPC["skin-care"], {},
     [CL, "Unisex", "Makeup", "Lip Balm", "Tinted Lip Cream", "Lip Milky Mousse", "Milky Rosewood", "Velvet Finish"],
     ("Clarins Lip Milky Mousse 10ml – 05 Milky Rosewood Tinted Lip Cream",
      "Shop Clarins Lip Milky Mousse 10ml in 05 Milky Rosewood, a whipped lip cream with a rosewood tint, peach extract and a velvety finish. Free UK delivery."),
     "A rosewood tint whipped into a melting, mousse-light cream – comfort and colour in one stroke.",
     "Clarins Lip Milky Mousse 10ml in 05 Milky Rosewood is a tinted lip cream for everyone, in a rosewood shade with a little more depth than the softer pinks in the range. "
     "Its texture is whipped until light and airy, then melts into the lips like a balm, so the colour goes on smoothly and wears with a velvety-satin finish. "
     "Rosewood gives a grown-up, rosy tint that flatters with both minimal and more polished make-up. "
     "Peach extract keeps lips soft, the Anti-Pollution complex helps protect them, and the cushiony foam tip makes it easy to apply without a mirror.",
     [keys(("Peach extract", "softens lips and helps nourish them."),
           ("Anti-Pollution complex", "a plant-based blend to help protect lips through the day.")),
      how("Apply to bare lips with the foam-tip applicator.",
          "Use one sheer coat for a hint of rosewood, or two for a fuller colour.",
          "Reapply as often as you like.")],
     [("Brand", CL), ("Product Name", "Lip Milky Mousse"), ("Shade", "05 Milky Rosewood – rosewood pink"),
      ("Volume", "10ml"), ("Gender", "Unisex"), ("Texture", "Airy mousse, melts like a balm"), ("Finish", "Velvety satin"),
      ("Best For", "Autumn and winter, the office and evenings")],
     [("A deeper rosy tint", "rosewood adds more depth than a sheer pink balm."),
      ("Light as air", "the whipped texture never feels heavy or waxy."),
      ("Soft, comfortable lips", "peach extract keeps them nourished as you wear it."),
      ("Easy to apply", "the foam tip spreads an even layer in seconds.")],
     [("Is Milky Rosewood a nude or a pink?", "It is a rosewood shade – a rosy pink with more depth than the lighter shades in the range, so it reads as a soft, natural-looking rose."),
      ("Does it work in colder months?", "Yes. It combines comfortable, balm-like care with a tint, which makes it a practical choice when lips need extra softness in autumn and winter."),
      ("Does it leave a glossy shine?", "No. It finishes velvety-satin: smooth and soft-looking rather than shiny or sticky.")],
     "done",
     "EAN 3380810368895 = aio.lv + Galaxus 12566624 (both EAN-matched). 10ml = aio.lv + Tesco 05 + McElhinneys. Shade descriptions disagree (Tesco: deep pink / 'pink brown'; aio.lv: milky rose with peachy look) – described only as rosewood pink from the shade name. " + LMM_SRC)

# ---------------------------------------------------------------- 6 Clarins Ombre Sparkle 101 Gold Diamond
item("Makeup", "3380810283341", "Clarins Ombre Sparkle Eyeshadow 1.5g – 101 Gold Diamond", CL, "Women", "18.49", 3,
     "Eye Shadow", "1.5", "g", "single-eyeshadow", GPC["makeup"], {},
     [CL, "Women", "Makeup", "Eye Shadow", "Powder Eyeshadow", "Ombre Sparkle", "Gold Diamond", "Shimmer"],
     ("Clarins Ombre Sparkle Eyeshadow 1.5g – 101 Gold Diamond Shimmer",
      "Shop Clarins Ombre Sparkle Eyeshadow 1.5g in 101 Gold Diamond: a long-wearing gold sparkle powder eyeshadow for women. Free UK delivery over £40."),
     "A sparkling gold powder shadow that catches the light – smooth to apply and made not to fall onto the cheeks.",
     "Clarins Ombre Sparkle Eyeshadow 1.5g in 101 Gold Diamond is a single powder eyeshadow for women, packed with light-reflecting pearls for a gold, sparkling finish. "
     "The silky powder applies easily with a fingertip or brush and leaves a smoothing, shimmering layer of colour that you can keep sheer or build up. "
     "It is designed to last and not to flake or drop onto the cheeks, so the sparkle stays where you put it. "
     "Wear it across the lid for a bright, festive look, or dab a touch onto the centre of the lid or the inner corner to add light to everyday make-up.",
     [("Shade &amp; Finish", kd([("Shade", "101 Gold Diamond – gold sparkle"), ("Finish", "Shimmer with light-reflecting pearls"), ("Texture", "Silky powder")])),
      how("Pick up a little shadow with a fingertip or eyeshadow brush.",
          "Pat it over the eyelid and blend the edges.",
          "Layer more for a stronger sparkle, or wear it over another eyeshadow as a topper.")],
     [("Brand", CL), ("Product Name", "Ombre Sparkle Eyeshadow"), ("Shade", "101 Gold Diamond"), ("Weight", "1.5g"),
      ("Gender", "Women"), ("Type", "Single powder eyeshadow"), ("Finish", "Sparkle / shimmer"),
      ("Best For", "Parties, Christmas and New Year, weddings and evenings out")],
     [("Instant glamour", "a gold sparkle that lights up the eyes in one sweep."),
      ("No fallout", "made not to flake or drop onto the cheeks."),
      ("Fingertip-easy", "the silky powder applies and blends without fuss."),
      ("Party-season ready", "a festive gold that also works as a subtle highlight for the inner corners.")],
     [("How do I stop glitter shadow falling onto my face?", "Ombre Sparkle is designed not to flake or shed onto the cheeks. Pressing it on with a fingertip, rather than sweeping, helps it stay put even more."),
      ("Can I wear it on its own?", "Yes. It works alone as a gold wash of shimmer, or over another eyeshadow as a sparkling topper."),
      ("Is it good for evening make-up?", "It is ideal for it: the gold sparkle catches the light at parties, celebrations and festive nights out, and builds up for a more dramatic look.")],
     "done",
     "EAN 3380810283341 = bol.com + Solippy UK (spec table) + eBay. Powder, shimmer/sparkle, gold = bol + Lyko + Macvice + Solippy + eBay; 1.5g = bol title + Solippy + Macvice + eBay specifics (Lyko 1g / bol spec 2.5g contradict – supplier 1.5g used); "
     "long-lasting = Lyko + bol + Macvice + Cosmetify; easy to apply/smoothing = Lyko + bol; no flaking onto cheeks = Lyko + Bloomingdale's; fingertip or brush = Lyko + Bloomingdale's + Solippy; layering = Solippy + Cosmetify. "
     "12h, no-transfer, dermatologically tested, consumer-test figures single-source – not used. Origin sources disagree – not stated. Product looks discontinued at Clarins. Supplier gender Women kept.")

# ---------------------------------------------------------------- Clarins Skin Illusion Velvet (2 shades)
SIV_SRC = ("Not to be confused with Skin Illusion Full Coverage or Skin Illusion SPF15 – their claims not used. Matte, bare-skin finish = Clarins CA/AU + Woolworths + Superdrug; shine control = Clarins AU/CA + Superdrug; "
           "Matte Optimizing Complex (manioc root, bamboo powder, silica) = Clarins AU/CA + news-parfums; plant extracts (organic strawberry tree, leaf of life, white horehound) = Clarins CA + Woolworths + news-parfums; Anti-Pollution complex = Clarins AU/CA + Superdrug; "
           "24h hydration (instrumental test) = Clarins CA + news-parfums; 89% skincare = Clarins CA + news-parfums; skin types = Clarins AU/CA + Superdrug; how to apply = Clarins AU/CA + Printemps + Woolworths + Notino. "
           "Coverage disagrees (light – Notino, Perfumes Club; medium – Superdrug) → 'light to medium, buildable'. No SPF = Notino (no other source mentions one). Wear hours, transfer resistance, % natural not stated. Discontinued at some retailers.")

def siv(bc, shade, shade_desc, gender, price, qty, seo, hook, opening, love, faqs, status, note, tagx):
    item("Makeup", bc, f"Clarins Skin Illusion Velvet Foundation 30ml – {shade}", CL, gender, price, qty,
         "Foundation", "30", "ml", "foundation", GPC["makeup"], {"product-form": ["Liquid"]},
         [CL, gender, "Makeup", "Foundation", "Liquid Foundation", "Skin Illusion Velvet", shade, "Matte"] + tagx, seo, hook, opening,
         [keys(("Matte Optimizing Complex", "manioc root extract, bamboo powder and silica help control shine and blur imperfections."),
               ("Plant extracts", "including organic strawberry tree, leaf of life and white horehound."),
               ("Anti-Pollution complex", "Clarins' blend to help protect the skin from pollution.")),
          how("In the morning, after your skincare, apply a few drops to cleansed skin.",
              "Smooth outwards from the centre of the face towards the hairline, ears and neck with a foundation brush, sponge or fingertips (fingers give a sheerer finish).",
              "Add a second layer where you want more coverage.")],
         [("Brand", CL), ("Product Name", "Skin Illusion Velvet Foundation"), ("Shade", f"{shade} – {shade_desc}"), ("Volume", "30ml / 1 fl oz"),
          ("Gender", gender), ("Coverage", "Light to medium, buildable"), ("Finish", "Natural matte, bare-skin effect"),
          ("Skin Type", "All skin types – normal, dry, combination and oily"), ("Best For", "Everyday wear, the office and warm days, all year round")],
         love, faqs, status, note + " " + SIV_SRC)

siv("3380810482355", "102.5C Porcelain", "very light, cool (rosy) undertone", "Women", "25.49", 4,
    ("Clarins Skin Illusion Velvet Foundation 30ml – 102.5C Porcelain",
     "Shop Clarins Skin Illusion Velvet Foundation 30ml in 102.5C Porcelain: a natural matte, hydrating foundation for fair skin with cool, rosy tones."),
    "A soft-matte, skincare-rich foundation that controls shine without hiding your skin – in 102.5C Porcelain for fair, cool-toned complexions.",
    "Clarins Skin Illusion Velvet Foundation 30ml in 102.5C Porcelain is a natural matte liquid foundation for women with fair skin and a cool, rosy undertone (C stands for cool). "
    "It is built like skincare – Clarins says the formula is 89% skin care – and gives light, buildable coverage with a velvety, bare-skin effect rather than a flat, heavy matte. "
    "A Matte Optimizing Complex of manioc root extract, bamboo powder and silica helps keep shine in check and blur imperfections, while plant extracts help keep skin hydrated, with 24-hour hydration shown in Clarins' instrumental test. "
    "The Anti-Pollution complex adds protection, so the complexion looks fresh, even and comfortable all day.",
    [("Made for fair, cool skin", "a porcelain shade with a rosy undertone that won't look yellow on pale complexions."),
     ("Matte, not flat", "a velvety finish that controls shine but still looks like real skin."),
     ("Skincare in a foundation", "plant extracts and 24-hour hydration in a formula that is 89% skin care."),
     ("Works on every skin type", "from dry to oily, thanks to its hydrating yet mattifying balance.")],
    [("What does 102.5C mean?", "102.5 places the shade among the fairest in the range, and C means a cool undertone – rosy or pink rather than golden. It suits very fair skin that looks pink in daylight."),
     ("Will a matte foundation dry out my skin?", "Skin Illusion Velvet is designed to mattify and hydrate at the same time; Clarins' instrumental test showed 24-hour hydration, and it is suitable for dry as well as oily skin."),
     ("How much coverage does it give?", "Light to medium. It evens the skin while letting it show through, and you can add a second thin layer where you need more.")],
    "needs-review",
    "needs-review: EAN 3380810482355 → 102.5C taken from shade-list order on scandinaviancosmetics.se (order checked against Superdrug 107C = ..416) + esentia.pl search title; no page pairs EAN and shade directly – please check the box says 102.5C. "
    "102.5C Porcelain = Chemco Pharmacy + Better Value Pharmacy titles; C = cool = news-parfums + Clarins shade convention; depth 'very light' from the name/position (not stated by a source). Supplier gender Women kept.",
    ["Cool Undertone"])

siv("3380810482379", "105N Nude", "light-medium, neutral undertone", "Unisex", "28.49", 3,
    ("Clarins Skin Illusion Velvet Foundation 30ml – 105N Nude",
     "Shop Clarins Skin Illusion Velvet Foundation 30ml in 105N Nude, a hydrating natural matte foundation with a neutral undertone. Free UK delivery over £40."),
    "Velvety, natural matte coverage that hydrates as it mattifies – in 105N Nude, a light-medium shade with a neutral undertone.",
    "Clarins Skin Illusion Velvet Foundation 30ml in 105N Nude is a unisex liquid foundation in a light-to-medium shade with a neutral undertone (N stands for neutral), balanced between pink and golden. "
    "The fluid texture blends into a smooth, velvety layer with a natural matte, bare-skin finish, evening out tone and softening the look of imperfections without masking the skin. "
    "Its Matte Optimizing Complex – manioc root, bamboo powder and silica – helps control shine, and seven plant extracts plus a formula that is 89% skin care keep the skin comfortable, with 24-hour hydration in Clarins' testing. "
    "Clarins' Anti-Pollution complex completes a foundation that feels as good as it looks.",
    [("Neutral and easy to match", "a nude shade balanced between cool and warm tones."),
     ("Shine under control", "a mattifying complex that keeps the T-zone fresh."),
     ("Comfortable all day", "hydrating plant extracts stop the matte finish feeling tight."),
     ("Natural, skin-like result", "light, buildable coverage that evens tone without a mask effect.")],
    [("Who is 105N Nude for?", "It is a light-to-medium shade with a neutral undertone, so it suits light-medium skin that is neither noticeably pink nor noticeably golden."),
     ("Is it suitable for oily or combination skin?", "Yes. The Matte Optimizing Complex helps control shine, and Clarins lists it for oily and combination skin as well as normal and dry."),
     ("Does it contain SPF?", "No, Skin Illusion Velvet has no SPF, so use your usual sunscreen underneath during the day.")],
    "done",
    "EAN 3380810482379 = news-parfums.com ('105N Nude') + olila.dk title + scandinaviancosmetics.se list. 105N Nude = news-parfums + Woolworths ZA + Printemps; N = neutral = news-parfums + Clarins convention; light-medium = Notino (single-source, consistent with position). 7 plant extracts = news-parfums + Perfumes Club. Supplier gender Unisex kept.",
    ["Neutral Undertone"])

# ---------------------------------------------------------------- 9 Yardley Yuzu & Orange Blossom Hand Wash 500ml
item("Bath & Body", "5056179303508", "Yardley Yuzu & Orange Blossom Botanical Hand Wash 500ml", YL, "Unisex", "13.99", 5,
     "Hand Wash", "500", "ml", "hand-soap", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [YL, "Unisex", "Bath & Body", "Hand Wash", "Liquid Soap", "Yuzu & Orange Blossom", "Vegan", "Citrus"],
     ("Yardley Yuzu & Orange Blossom Botanical Hand Wash 500ml – Citrus",
      "Shop Yardley Yuzu & Orange Blossom Botanical Hand Wash 500ml: a vegan, 96% naturally derived citrus-floral hand wash. Free UK delivery over £40."),
     "A bright, uplifting hand wash – zesty yuzu and soft orange blossom that leave hands clean, soft and fragrant.",
     "Yardley Yuzu & Orange Blossom Botanical Hand Wash 500ml is a unisex liquid hand wash in a generous pump bottle, made for kitchens and bathrooms. "
     "Its citrus-floral scent pairs the sharp, sparkling zest of yuzu with the softer, sweeter note of orange blossom, so every wash feels fresh and cheerful. "
     "The formula cleanses hands gently and leaves them feeling soft and hydrated rather than tight, and it is suitable for all skin types. "
     "It is vegan and cruelty-free, 96% naturally derived, and made in the UK by the British house of Yardley London.",
     [("Scent", kd([("Character", "Bright, uplifting citrus-floral"), ("Signature", "Yuzu, Orange Blossom")])),
      how("Pump a little onto damp hands.",
          "Work into a lather with water and wash thoroughly.",
          "Rinse well. Avoid contact with the eyes.")],
     [("Brand", YL), ("Product Name", "Yuzu & Orange Blossom Botanical Hand Wash"), ("Product Type", "Liquid hand wash, pump bottle"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Good to Know", "Vegan, cruelty-free, 96% naturally derived, made in the UK"),
      ("Best For", "Kitchen and bathroom sinks, guest cloakrooms, all year round")],
     [("A zesty lift", "yuzu and orange blossom make hand washing feel fresh and bright."),
      ("Soft, comfortable hands", "cleanses without leaving hands feeling dry and tight."),
      ("Kinder formula", "vegan, cruelty-free and 96% naturally derived."),
      ("Big 500ml pump", "a generous size that lasts and looks smart by the sink.")],
     [("What does Yuzu & Orange Blossom smell like?", "Fresh and sunny: a sharp, juicy citrus from the yuzu softened by the sweet, floral note of orange blossom."),
      ("Is it vegan and cruelty-free?", "Yes. It is described as vegan and cruelty-free, with a formula that is 96% naturally derived."),
      ("Is it gentle enough for frequent hand washing?", "Yes. It is suitable for all skin types and is designed to leave hands feeling soft and hydrated, so it works well for everyday family use.")],
     "done",
     "EAN 5056179303508 = Welzo (GTIN, 'Deluxe Yuzu & Orange Blossom Botanical Hand Wash 500ml'). 500ml = Welzo + Glow Empire + McGrocer + Cosmetify; pump = Glow Empire + McGrocer; yuzu + orange blossom citrus-floral = Glow Empire + Cosmetify + Afro Hair Boutique; "
     "soft/hydrated hands = Glow Empire + Welzo + Red Label; 96% naturally derived = Welzo + Afro Hair Boutique; vegan, cruelty-free = Welzo + Afro Hair Boutique (+ Sensa vegan); all skin types = Glow Empire + Red Label; made in UK = Cosmetify + Sensa; lather/rinse = Red Label + Afro Hair Boutique. "
     "Vitamin C, aloe, 30% recycled plastic single-source – not used. No Yardley brand-site page found. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 YSL Y Deodorant Stick 75g
item("Bath & Body", "3614271717092", "Yves Saint Laurent Y Deodorant Stick 75g", YSL, "Men", "25.49", 5,
     "Deodorant Stick", "75", "g", "deodorant", GPC["personal-care"], {},
     [YSL, "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Y", "Alcohol-Free"],
     ("Yves Saint Laurent Y Deodorant Stick 75g – Men's Alcohol-Free",
      "Shop Yves Saint Laurent Y Deodorant Stick 75g for men: an alcohol-free, ultra-gentle stick scented with the Y fragrance. Free UK delivery over £40."),
     "The signature scent of YSL Y in a gentle, alcohol-free stick – all-day freshness for the man who wears Y.",
     "Yves Saint Laurent Y Deodorant Stick 75g is an alcohol-free deodorant for men, generously scented with the fragrance of the Y line. "
     "The ultra-gentle formula glides on smoothly and leaves the skin feeling fresh and comfortable, without the sting that alcohol-based sprays can cause. "
     "It gives all-day freshness and wraps you in the familiar Y scent from the moment you get dressed, so it works on its own or as the first layer of your fragrance. "
     "The solid stick format is mess-free and easy to pack in a gym bag or for travel.",
     [("Scent", kd([("Character", "The signature Y fragrance"), ("Format", "Generously scented, alcohol-free stick")])),
      how("Apply to clean, dry underarms, ideally after showering.",
          "Glide two or three times over each underarm and let it settle before dressing.",
          "Pair with Y Eau de Toilette or Eau de Parfum for a longer-lasting scent trail.")],
     [("Brand", YSL), ("Product Name", "Y Deodorant Stick"), ("Product Type", "Deodorant stick, alcohol-free"),
      ("Weight", "75g"), ("Gender", "Men"), ("Scent", "Y fragrance"),
      ("Best For", "Everyday use, the gym and travel, layering with Y fragrances")],
     [("Your Y scent, all day", "a generously scented stick that matches the Y fragrance."),
      ("Alcohol-free and gentle", "comfortable on the skin, with no sting."),
      ("Layer it up", "pairs naturally with Y Eau de Toilette or Eau de Parfum."),
      ("A smart gift", "a practical designer treat or a stocking filler for Y fans.")],
     [("Does it smell like YSL Y?", "Yes. It is scented with the Y fragrance, so it matches the Y Eau de Toilette and Eau de Parfum and works well layered with either."),
      ("Is it suitable for sensitive underarms?", "It is alcohol-free and described as ultra-gentle, which makes it a more comfortable choice than alcohol-based sprays. As with any fragrance product, avoid broken or freshly shaved irritated skin."),
      ("Is it an antiperspirant?", "No. It is a deodorant: it keeps you smelling fresh throughout the day but is not designed to stop sweating.")],
     "done",
     "EAN 3614271717092 = Galaxus (GTIN, 'Y Stick 75g') + eBay.de titles. Men's Y deodorant stick 75g = Galaxus + Harvey Nichols + Lyko; alcohol-free = Galaxus + Lyko + Harvey Nichols + Sephora FR; all-day = Galaxus + Lyko + Sephora FR (no 24h claim – not used); "
     "scented with Y fragrance = Lyko + Sephora FR + Galaxus; ultra-gentle = Lyko + Sephora FR + Galaxus; fresh/comfortable = Lyko + Sephora FR. Notes (geranium, lavender, vanilla) and 'anti-perspirant' Harvey Nichols only – not used. "
     "Apply after showering = Harvey Nichols (single-source, general). Supplier gender Men kept.")

import sys as _s
if "chk" in _s.argv:
    [print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"]) for p in P]; _s.exit()
write_outputs()
