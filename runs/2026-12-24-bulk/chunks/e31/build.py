import sys, json; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e31"
OL = "The Olphactory"
CAT = "Bath & Body"   # home fragrance listed under Bath & Body (precedent c13/d26/e25–e29)

# runtime additions (reported in result.json)
GPC["home-fragrance"] = 592   # Google: Home & Garden > Decor > Home Fragrances

def item(bc, title, price, qty, form, size, unit, cat, gpc, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name=CAT, bc=bc, title=title, vendor=OL, type=CAT, gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf={},
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*pairs): return ("Fragrance Notes", kd(list(pairs)))

REED_HOW = lambda extra: how("Remove the cap and place the reeds in the bottle so they can soak up the fragrance.",
                             "After a few hours, turn the reeds over and fan them out to start diffusing the scent.",
                             extra,
                             "Stand it on a stable, protected surface away from direct sunlight and heat.",
                             "Keep out of reach of children and pets; avoid contact with skin and eyes, and check the label for allergy information.")
CANDLE_HOW = how("Each time you light it, let the candle burn until the whole surface has melted, so it does not tunnel.",
                 "Trim the wick regularly and do not burn for more than 4 hours at a time.",
                 "Never leave a burning candle unattended; place it on a heat-resistant surface away from draughts and anything flammable.",
                 "Keep out of reach of children and pets.")
GOJI_PYR = notes(("Top", "Apple, Black Tea, Goji Berries"), ("Heart", "Jasmine, Gardenia"), ("Base", "Vanilla, Raspberry"))
GOJI_KEY = notes(("Key notes", "Goji Berries, Black Tea"))
GOJI_SRC = ("Pyramid = Notino UK (The Olphactory Wandering Goji Black Tea reed diffuser 500ml, EAN 8435474425776 in image path: apple, creamy accord, black tea, goji berries / jasmine, gardenia / vanilla, raspberry; fruity) "
            "+ TJ Hughes UK (Wandering Goji Black Tea Reed Diffuser 100ml, SKU 6149406: apple, black tea, goji berries / jasmine, gardenia / vanilla, raspberry, gourmand notes; fruity floral) – 'creamy accord'/'gourmand' only one source each, left out. ")

# ---------------------------------------------------------------- 1 Wandering Goji Black Tea Diffuser 500ml
item("8435474425776", "The Olphactory Wandering Goji Black Tea Diffuser 500ml", "31.99", 1, "Reed Diffuser", "500", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Wandering", "Goji Black Tea", "Fruity"],
     ("The Olphactory Wandering Goji Black Tea Diffuser 500ml – Fruity Floral",
      "Shop The Olphactory Wandering Goji Black Tea Diffuser 500ml, a large reed diffuser with goji berries, black tea, jasmine and vanilla for big rooms."),
     "A big, cheerful home fragrance – juicy goji berries and apple over smooth black tea, softened by jasmine and vanilla.",
     "The Olphactory Wandering Goji Black Tea Diffuser 500ml is a large unisex reed diffuser from Ambientair's Spanish The Olphactory range, part of its Wandering collection. "
     "It opens bright and fruity, with crisp apple and tangy goji berries lifted by the gentle, slightly smoky warmth of black tea. "
     "A floral heart of jasmine and gardenia then gives the room a soft, elegant feel. "
     "It settles on vanilla and raspberry, leaving a sweet, cosy trail that keeps the space feeling welcoming. "
     "With 500ml in the bottle, it is made for open-plan rooms and long-term use.",
     [GOJI_PYR, REED_HOW("Turn the reeds now and then to refresh the fragrance; more reeds give a stronger scent, fewer a softer one.")],
     [("Brand", OL), ("Product Name", "Wandering Goji Black Tea Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Floral"),
      ("Best For", "Living rooms, open-plan spaces and entrance halls – all year round")],
     [("Big-room size", "500ml of fragrance for larger spaces and long, steady use."),
      ("Fruit meets tea", "tangy goji and apple balanced by smooth black tea for a scent that is sweet but never sugary."),
      ("Flame-free", "reeds release the fragrance around the clock with no plug or candle needed."),
      ("A generous gift", "a statement-size diffuser that makes a lovely housewarming present.")],
     [("What does Goji Black Tea smell like?", "Fruity and bright at first – apple, goji berries and black tea – then softly floral with jasmine and gardenia, finishing on vanilla and raspberry."),
      ("Is the 500ml diffuser good for a large room?", "Yes. Its size makes it well suited to open-plan living areas and halls; in a smaller room simply use fewer reeds."),
      ("How do I make the scent stronger?", "Turn the reeds over every so often – the freshly soaked ends release a new wave of fragrance. Adding more reeds also boosts intensity.")],
     "done",
     "500ml reed diffuser: EAN 8435474425776 = Notino UK (reed diffuser 500ml, EAN in image path, type 'reed', discontinued) + aio.lv (Aromika The Olphactory Wandering, reed diffuser, goji berry and black tea, 500ml, EAN 8435474425776). "
     + GOJI_SRC + "Reed use (remove cap, turn after a few hours, turn weekly) = TJ Hughes + Notino. Made in Spain not confirmed for this item – left out. Supplier form 'Atomiser' corrected to reed diffuser; title keeps supplier wording 'Diffuser'. "
     "Supplier category Fragrance; listed as Bath & Body / Reed Diffusers taxonomy (hg-3-40-7) like earlier home fragrance drafts, no target-gender/fragrance metafields. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 2 Wandering Goji Black Tea Reed Diffuser 250ml
item("8435474415999", "The Olphactory Wandering Goji Black Tea Reed Diffuser 250ml", "23.49", 5, "Reed Diffuser", "250", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Wandering", "Goji Black Tea", "Black Tea"],
     ("The Olphactory Wandering Goji Black Tea Reed Diffuser 250ml – Fruity",
      "Shop The Olphactory Wandering Goji Black Tea Reed Diffuser 250ml, a fruity floral home scent of goji, black tea and jasmine. Free UK delivery over £40."),
     "An easy, feel-good reed diffuser – tangy goji berries and black tea with a soft floral, vanilla finish.",
     "The Olphactory Wandering Goji Black Tea Reed Diffuser 250ml is a unisex home fragrance from Ambientair's Spanish The Olphactory range, part of its Wandering collection. "
     "Fresh apple and goji berries give the first impression a lively, juicy brightness, grounded by the mellow depth of black tea. "
     "Jasmine and gardenia bloom in the heart, adding a gentle, polished floral note. "
     "Vanilla and raspberry round it off with a soft sweetness that lingers comfortably in the air. "
     "The 250ml bottle is a good everyday size for a living room, bedroom or kitchen.",
     [GOJI_PYR, REED_HOW("Flip the reeds about once a week to keep the scent lively.")],
     [("Brand", OL), ("Product Name", "Wandering Goji Black Tea Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Floral"),
      ("Best For", "Living rooms, bedrooms and kitchens – all year round")],
     [("Everyday size", "250ml suits a medium-sized room and keeps going for a good while."),
      ("Balanced sweetness", "black tea keeps the berries and vanilla from feeling too sugary."),
      ("Set and forget", "a steady, flame-free fragrance that only needs the occasional flip of the reeds."),
      ("Easy to give", "a cheerful, crowd-pleasing scent for birthdays, thank-yous or a new home.")],
     [("Does Goji Black Tea smell like tea?", "Black tea adds a smooth, slightly dry warmth underneath the fruit, so it smells fruity and fresh first with a gentle tea note keeping it grounded."),
      ("Which rooms suit the 250ml size?", "A living room, bedroom or kitchen of average size. For a large open-plan space, the 500ml diffuser is the better match."),
      ("Why turn the reeds?", "Turning them brings the freshly soaked ends to the top, which releases more fragrance into the room.")],
     "needs-review",
     "NEEDS REVIEW: 250ml size/EAN 8435474415999 not found online (only 100ml at TJ Hughes and 500ml at Notino/aio.lv) – scent and format taken from those same-scent reed diffusers; please check the pack. "
     + GOJI_SRC + "Supplier form 'Atomiser' corrected to reed diffuser. Listed as Bath & Body / Reed Diffusers taxonomy, no target-gender/fragrance metafields. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 3 Wandering Goji Black Tea Candle 135g
item("8435474425219", "The Olphactory Wandering Goji Black Tea Scented Candle 135g", "19.49", 1, "Candle", "135", "g", "candle",
     GPC["candle"], [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Goji Black Tea", "Fruity"],
     ("The Olphactory Wandering Goji Black Tea Scented Candle 135g – Fruity",
      "Shop The Olphactory Wandering Goji Black Tea Scented Candle 135g, a small fruity candle of goji berries and black tea. Free UK delivery over £40."),
     "A petite, mood-lifting candle – tangy goji berries and smooth black tea in a soft, flickering glow.",
     "The Olphactory Wandering Goji Black Tea Scented Candle 135g is a compact unisex candle from Ambientair's Spanish The Olphactory range. "
     "Once lit, goji berries bring a bright, tangy fruitiness to the room, while black tea adds a calm, gently smoky warmth underneath. "
     "Together they give a fruity scent with a grown-up edge – sweet enough to feel cheerful, but never cloying. "
     "Its small 135g size makes it ideal for a bedside table, bathroom or desk, or for trying the scent before choosing a diffuser.",
     [GOJI_KEY, CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Wandering Goji Black Tea Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "135g / 4.8 oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity"),
      ("Best For", "Bedrooms, bathrooms and small spaces – all year round")],
     [("Small and sweet", "a compact candle that is just right for smaller rooms."),
      ("Fruity with depth", "black tea gives the goji berries a smooth, relaxing backdrop."),
      ("Try before you commit", "an easy way to discover Goji Black Tea before choosing a reed diffuser."),
      ("Perfect stocking filler", "a pretty little present for Christmas or a thank-you.")],
     [("What does the Goji Black Tea candle smell like?", "Fruity and gently warm – tangy goji berries over a soft, slightly smoky black tea note."),
      ("Is a 135g candle big enough for a living room?", "It works best in smaller spaces such as a bedroom or bathroom. For a larger room, the 360g candle or a reed diffuser in the same scent is a better choice."),
      ("How do I stop the candle tunnelling?", "Let the wax melt right across the surface each time you light it, keep the wick trimmed and burn it for no more than 4 hours at once.")],
     "needs-review",
     "NEEDS REVIEW: 135g size/EAN 8435474425219 not found online – Goji Black Tea candle found only as 200g (Notino UK, ABI01628: goji berries + black tea, fruity, plant waxes, 1 cotton wick; makeup.ie 516536: goji berries + black tea, berry/fruity, plant-based wax, 40h+) and 360g (Qogita). Description uses only the two notes both candle sources agree on; wax, wick and burn time not stated for this size. "
     "Burn guidance (melt whole surface, trim wick) = Notino; 4h max = earlier range drafts (e27). Listed as Bath & Body / Candles (hg-3-40-2), Google metafields only. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 4 Wandering Goji Black Tea Candle 360g
item("8435474425332", "The Olphactory Wandering Goji Black Tea Scented Candle 360g", "21.99", 1, "Candle", "360", "g", "candle",
     GPC["candle"], [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Wandering", "Goji Black Tea"],
     ("The Olphactory Wandering Goji Black Tea Scented Candle 360g – Fruity",
      "Shop The Olphactory Wandering Goji Black Tea Scented Candle 360g, a large candle with a fruity scent of goji berries and smooth black tea for cosy nights."),
     "A generous, glowing candle – juicy goji berries warmed by the mellow depth of black tea.",
     "The Olphactory Wandering Goji Black Tea Scented Candle 360g is a large unisex candle from Ambientair's Spanish The Olphactory range, part of its Wandering collection. "
     "As the wax warms, goji berries fill the room with a bright, tangy-sweet fruitiness. "
     "Black tea sits beneath it, adding a smooth, slightly smoky warmth that makes the scent feel relaxed and grown-up. "
     "With 360g of wax, it is made for many long evenings rather than a quick burn – perfect for a living room or dining table.",
     [GOJI_KEY, CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Wandering Goji Black Tea Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "360g / 12.7 oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity"),
      ("Best For", "Living rooms, dinner parties and cosy evenings in – all year round")],
     [("Big 360g candle", "plenty of wax for evening after evening of candlelight."),
      ("Cheerful but calm", "fruity goji lifts the mood while black tea keeps it soothing."),
      ("Fills a room", "a large candle suited to living and dining spaces."),
      ("Ready to gift", "a handsome present for housewarmings, birthdays or Christmas.")],
     [("What does the Goji Black Tea candle smell like?", "Bright, fruity goji berries over a smooth, gently smoky black tea – sweet and uplifting without being sugary."),
      ("How long should the first burn be?", "Let it burn until the whole surface has melted to the edge. This sets an even melt pool so the 360g candle burns evenly to the end."),
      ("Is there a matching diffuser?", "Yes. The same Goji Black Tea scent is made as reed diffusers, so you can keep a flame-free fragrance in one room and light the candle in another.")],
     "done",
     "EAN 8435474425332 = Qogita (Ambientair Goji Black Tea Scented Candle 360 g, GTIN 8435474425332) + supplier name. Scent: goji berries + black tea, fruity = Notino UK (Wandering Goji Black Tea candle 200g) + makeup.ie 516536 (200g) – only these two notes listed (diffuser pyramid not assumed for the candle). "
     "Wax, wicks and burn time not confirmed for the 360g size – left out. Burn guidance (melt whole surface, trim wick) = Notino; 4h max = range drafts. Supplier form 'Room Spray' corrected to candle. "
     "Listed as Bath & Body / Candles (hg-3-40-2), Google metafields only. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 5–10 The Woods Collection personal fragrances
exec(open(OUT + "/build_woods.py").read())

order = [x["barcode"] for x in json.load(open(OUT + "/items.json"))]
P.sort(key=lambda p: order.index(p["bc"]))
write_outputs(OUT)
