import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MB = "Mercedes-Benz"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))

# ---------------------------------------------------------------- 1 Amber Cinnamon Candle 180g
item("Bath & Body", "3595471029232", "Mercedes-Benz Amber Cinnamon Scented Candle 180g", MB, "Unisex", "26.99", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [MB, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Amber", "Spicy"],
     ("Mercedes-Benz Amber Cinnamon Scented Candle 180g – Spiced Amber",
      "Shop Mercedes-Benz Amber Cinnamon Scented Candle 180g. A warm spiced amber candle of cinnamon, rum and vanilla, made in France. Free UK delivery over £40."),
     "A glowing, fireside-warm candle – sweet cinnamon and golden amber deepened by a splash of rum and smoked oak.",
     "Mercedes-Benz Amber Cinnamon Scented Candle 180g is a unisex candle from the Mercedes-Benz home fragrance collection, poured in vegetable wax in the south of France. "
     "Once lit, cinnamon is the first thing you notice, its spice softened by a sweet touch of vanilla. "
     "Amber gives the scent its golden, resinous warmth, while rum and smoked oak add a darker, slightly boozy depth that keeps it from feeling sugary. "
     "The result is a rich, wintry atmosphere – the kind of scent that makes a room feel like an evening by the fire.",
     [("Scent", kd([("Character", "Warm · Spicy · Amber"), ("Olfactory notes", "Cinnamon, rum and amber"),
                    ("Also in the blend", "Vanilla and smoked oak")])),
      how("Trim the wick short before each use.",
          "On the first burn, let the wax melt right across to the edge of the glass to help it burn evenly.",
          "Never leave a burning candle unattended; keep it away from draughts, children, pets and anything flammable.",
          "Contains fragrance allergens that may cause an allergic reaction – see the label before use.")],
     [("Brand", MB), ("Product Name", "Amber Cinnamon Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.3 oz"), ("Wax & Wick", "100% dye-free vegetable wax, pure cotton wick"), ("Gender", "Unisex"),
      ("Scent Family", "Amber · Spicy · Gourmand"), ("Made In", "France"),
      ("Best For", "Living rooms and dining rooms; autumn, winter and the festive season")],
     [("Festive warmth", "cinnamon, vanilla and amber bring a cosy Christmas-evening feel to any room."),
      ("More than sweet spice", "rum and smoked oak add a grown-up, smoky depth to the blend."),
      ("Clean, simple make-up", "dye-free vegetable wax and a pure cotton wick, poured in France."),
      ("A gift for car lovers", "an elegant home present for anyone who admires the Mercedes-Benz name.")],
     [("What does the Amber Cinnamon candle smell like?", "Warm and spiced: cinnamon and a little vanilla at first, then golden amber with a hint of rum and smoky oak – cosy rather than sugary."),
      ("Is it a good Christmas candle?", "Yes. Its cinnamon-and-amber warmth suits the festive season and cold evenings especially, although it is just as welcoming on any cosy night in."),
      ("Is there a matching diffuser?", "Yes, Mercedes-Benz also makes the Amber Cinnamon scent as a 200ml reed diffuser, so you can pair a candle for evenings with flame-free fragrance in another room.")],
     "needs-review",
     "needs-review: EAN 3595471029232 not found online (no EAN match); product identity from brand site only. "
     "Notes cinnamon, rum, amber + vanilla & smoked oak = parfums.mercedes-benz.com candle page + the brand's Amber Cinnamon diffuser page (same text, same brand – not independent, so please check). "
     "180g = brand page + supplier name. Vegetable dye-free wax, cotton wick, made in (south of) France = brand page + accessories.mercedes-benz.ie (same 180g candle line, Leather Woods page). "
     "Burn time conflicts (brand 'up to 35h', accessories store 'up to 30h' for the line) – not stated. Allergen warning = brand composition section. "
     "No EU Safety Gate alert or recall found for Mercedes-Benz candles. Brand e-shop says it is closing. Unisex = supplier. Candle category: no target-gender metafield; mf left empty.")

# ---------------------------------------------------------------- 2 Matcha Tea Candle 180g
item("Bath & Body", "3595471029256", "Mercedes-Benz Matcha Tea Scented Candle 180g", MB, "Unisex", "26.99", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [MB, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Matcha", "Green Tea", "Aromatic"],
     ("Mercedes-Benz Matcha Tea Scented Candle 180g – Green Aromatic",
      "Shop Mercedes-Benz Matcha Tea Scented Candle 180g. An aromatic green candle of matcha, mate and cedar leaves for calm moments, made in France."),
     "A serene, meditative candle – green matcha and mate with cedar leaves, softened by lavender and cardamom.",
     "Mercedes-Benz Matcha Tea Scented Candle 180g is a unisex candle from the Mercedes-Benz home fragrance collection, inspired by Japanese landscapes and designed as a scent for meditation. "
     "When lit, it releases a crisp, aromatic blend of matcha, mate and cedar leaves – green, herbal and quietly invigorating. "
     "Underneath, layers of cardamom and lavender add a gentle spice and calm, while vetiver and cedar give the tea a dry, woody grounding. "
     "It is a fresh, peaceful scent for slowing down, rather than a sweet one.",
     [("Scent", kd([("Character", "Green · Aromatic · Woody"), ("Olfactory notes", "Matcha, cedar and mate"),
                    ("Also in the blend", "Cardamom, lavender, vetiver and cedar leaves")])),
      how("Before lighting, trim the wick neatly.",
          "Allow a full melt pool to form on the first burn so the candle burns evenly each time after.",
          "Always burn within sight, on a heat-resistant surface, away from draughts, children and pets.",
          "Contains fragrance allergens that may cause an allergic reaction – check the label first.")],
     [("Brand", MB), ("Product Name", "Matcha Tea Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.3 oz"), ("Wax & Wick", "100% dye-free vegetable wax, pure cotton wick"), ("Gender", "Unisex"),
      ("Scent Family", "Green · Aromatic · Woody"), ("Made In", "France"),
      ("Best For", "Bedrooms, bathrooms, yoga or reading corners; all year round")],
     [("A moment of calm", "made for meditation, it turns a quiet corner into a peaceful retreat."),
      ("Fresh, not sweet", "green tea and cedar leaves keep the scent clean and herbal – ideal if you dislike sugary candles."),
      ("Thoughtfully made", "poured in the south of France in dye-free vegetable wax with a pure cotton wick."),
      ("Easy gifting", "a calm, modern present for tea lovers and Mercedes-Benz fans alike.")],
     [("Does the Matcha Tea candle smell like actual tea?", "It is built around green matcha and mate, so it has a fresh, leafy tea character, but cedar, vetiver and a touch of lavender make it more of an aromatic, woody home scent than a literal cup of tea."),
      ("Is it a relaxing scent?", "Yes. Mercedes-Benz describes it as a candle for meditation, and its green, herbal blend with lavender suits winding down, yoga or a quiet evening with a book."),
      ("Is it suitable for summer?", "Its fresh, green character makes it a good choice in spring and summer, when heavier spiced candles can feel too much, while the cedar keeps it comforting in cooler months too.")],
     "needs-review",
     "needs-review: EAN 3595471029256 not found online (no EAN match); product identity from brand site only. "
     "Notes matcha, cedar, mate + cardamom, lavender, vetiver, cedar leaves, 'inspired by Japanese landscapes', 'for meditation' = parfums.mercedes-benz.com candle page; matcha/mate/cedar + layers of cardamom, lavender, vetiver = the brand's Matcha Tea diffuser page (same brand – not independent, please check). "
     "180g = brand page + supplier name. Vegetable dye-free wax, cotton wick, made in (south of) France = brand page + accessories.mercedes-benz.ie (same 180g candle line). "
     "Burn time conflicts (brand 'up to 35h', accessories store 'up to 30h') – not stated. Allergen warning = brand composition section. "
     "No EU Safety Gate alert or recall found for Mercedes-Benz candles. Unisex = supplier. Candle category: no target-gender metafield; mf left empty.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d26")
