import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c60"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
Y = "Yardley"

# 1 Almond & Aloe Vera Hair Cream 150g
item("Haircare", "6297000442013", "Yardley Almond & Aloe Vera Hair Cream 150g", Y, "Unisex", "17.99", 1,
     "Hair Cream", "150", "g", "hair-cream", GPC["hair-care"], {"product-form": ["Cream"]},
     [Y, "Unisex", "Haircare", "Hair Cream", "Almond", "Aloe Vera", "Anti-Frizz", "Leave-In"],
     ("Yardley Almond & Aloe Vera Hair Cream 150g – Leave-In Styling Cream",
      "Shop Yardley Almond & Aloe Vera Hair Cream 150g, a leave-in styling cream with almond oil and aloe vera that softens, adds shine and tames frizz."),
     "A soft, everyday leave-in hair cream that pairs nourishing almond oil with soothing aloe vera to smooth frizz and bring back shine.",
     "Yardley Almond & Aloe Vera Hair Cream 150g is a unisex leave-in styling cream from the British house Yardley of London, made for everyday use. "
     "It is designed to restore softness and moisture, leaving hair smoother, shinier and easier to manage. "
     "Almond oil and aloe vera sit at the heart of the formula, helping to tame frizz and unruly strands while keeping the feel light rather than greasy, "
     "so it can work as both a styling cream and a leave-in conditioner.",
     [keys(("Almond oil", "a nourishing oil that helps soften hair and add shine."),
           ("Aloe vera", "helps hydrate and keep hair feeling soft and comfortable.")),
      how("Take a small amount and warm it between your palms.",
          "Smooth through the hair, concentrating on the lengths, ends and any frizzy areas.",
          "Style as usual and leave in – no need to rinse. Add a little more if hair still feels dry.")],
     [("Brand", "Yardley London"), ("Product Name", "Almond & Aloe Vera Hair Cream"), ("Product Type", "Leave-in styling hair cream"),
      ("Size", "150g"), ("Gender", "Unisex"), ("Hair Type", "Ideal for dry, frizzy or unruly hair"),
      ("Best For", "Daily smoothing, softness and shine")],
     [("Frizz under control", "helps calm flyaways and unruly strands for a neater, smoother finish."),
      ("Softness you can feel", "almond oil and aloe vera leave hair feeling nourished and touchably soft."),
      ("Light, not greasy", "a lightweight cream that gives shine without a heavy, oily feel."),
      ("Two jobs in one jar", "use it as a styling cream or as a leave-in conditioner between washes.")],
     [("Is this hair cream greasy?", "It is described as lightweight and non-greasy, so start with a small amount and build up – it softens and adds shine without leaving hair oily."),
      ("Can I use it every day?", "Yes. It is intended for daily use as a leave-in cream to keep hair soft, shiny and manageable."),
      ("Will it help with frizzy hair?", "Yes. Taming frizz and unruly strands is one of its main purposes, which makes it a good choice for dry or frizz-prone hair.")],
     "done",
     "EAN 6297000442013 = Superdrug marketplace (150g, 'rich leave-in styling cream from Yardley of London') + Welzo (GTIN 6297000442013, 150g). "
     "Almond oil + aloe vera = Welzo + Red Label Outlet + Cosmetify. Frizz/shine/softness = Welzo + Red Label + Cosmetify. Daily use + leave-in = Welzo + Red Label (+ Superdrug 'leave-in'). "
     "Lightweight/non-greasy = Red Label + Cosmetify. Welzo-only extras (coconut oil, soy protein, vitamins A/C/E) left out; Cosmetify 'oily hair' claim left out (contradictory). "
     "No brand directions found – How to Use kept general for a leave-in cream.")

# 2 English Lavender Brilliantine 80g
item("Haircare", "5017101009356", "Yardley English Lavender Brilliantine 80g", Y, "Women", "14.99", 5,
     "Hair Wax", "80", "g", "hair-wax", GPC["hair-care"], {"product-form": ["Cream"]},
     [Y, "Women", "Haircare", "Hair Pomade", "Brilliantine", "English Lavender", "Shine"],
     ("Yardley English Lavender Brilliantine 80g – Classic Hair Pomade",
      "Shop Yardley English Lavender Brilliantine 80g, a traditional pomade that holds, shapes and adds shine to hair, scented with Yardley's classic lavender."),
     "A heritage grooming classic – a glossy, lavender-scented pomade that holds, shapes and adds a polished shine.",
     "Yardley English Lavender Brilliantine 80g is a traditional pomade-style hair cream from Yardley London for women. "
     "It holds and shapes the hair while adding shine, for a smooth, glossy, well-groomed finish in the vintage brilliantine style. "
     "As the name promises, it carries Yardley London's Original English Lavender fragrance, and it is versatile enough to use on hair, on body or both, "
     "where it helps relieve dry, chapped patches of skin.",
     [("What's Inside", kd([("Traditional pomade base", "a rich, petrolatum-based formula that gives hold and a glossy shine."),
                            ("Yardley Original English Lavender fragrance", "the house's signature lavender scent.")])),
      how("Warm a small amount between your fingertips.",
          "Work through dry hair and comb or shape into place for hold and shine.",
          "It can also be applied sparingly to dry, chapped areas of skin. For external use only.")],
     [("Brand", "Yardley London"), ("Product Name", "English Lavender Brilliantine"), ("Product Type", "Traditional hair pomade / brilliantine"),
      ("Size", "80g / 2.7 oz"), ("Gender", "Women"), ("Finish", "Shine with hold"),
      ("Scent", "Yardley Original English Lavender"), ("Best For", "Sleek, polished and vintage-inspired styles")],
     [("Polished, glossy finish", "adds a classic brilliantine shine that makes styles look neat and groomed."),
      ("Hold and shape", "keeps hair in place, ideal for sleek, smoothed-back or vintage looks."),
      ("Hair and body", "doubles as a soothing balm for dry, chapped patches of skin."),
      ("A British classic", "Yardley's famous English Lavender scent in a heritage jar – a charming gift.")],
     [("What is brilliantine?", "Brilliantine is a traditional pomade-style hair product that gives hold and a glossy shine. This one is scented with Yardley's Original English Lavender."),
      ("Can I use it on my skin as well as my hair?", "Yes. Yardley says it can be used on hair, on body or both, and it helps relieve dry, chapped skin. It is for external use only."),
      ("How much should I use?", "A little goes a long way – start with a small amount warmed between your fingers and add more only if you need extra hold or shine.")],
     "needs-review",
     "Pomade that holds/shapes/adds shine, relieves dry chapped skin, hair/body use, Original Lavender fragrance = Yardley London UK site + Superdrug (EAN 5017101009356, 80g/2.7oz) + The Razor Company (80g). "
     "Petrolatum base + 'for external use only' = Superdrug INCI/warnings only. REVIEW: supplier gender 'Women' kept per brief, but Yardley UK site lists it under 'For Men' and The Razor Company calls it a men's grooming product – check gender. "
     "No brand usage directions beyond 'apply on hair or body' – How to Use kept general.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
