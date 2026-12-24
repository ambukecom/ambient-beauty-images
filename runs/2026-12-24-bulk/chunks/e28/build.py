import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e28"
OL = "The Olphactory"

# runtime additions (reported in result.json)
TAXON["air-freshener"] = "hg-3-40-1"   # Home & Garden > Decor > Home Fragrances > Air Fresheners (taxonomy search; room spray)
GPC["home-fragrance"] = 592             # Google: Home & Garden > Decor > Home Fragrances (as c13)
CAT = "Bath & Body"                     # precedent (12/13 b4, c13, d26): home fragrance listed under Bath & Body

def item(bc, title, price, qty, form, size, unit, cat, gpc, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name=CAT, bc=bc, title=title, vendor=OL, type=CAT, gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=[OL, "Unisex", CAT, "Home Fragrance"] + tags,
        seo=seo, mf={}, desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*pairs): return ("The Scent", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def care(*steps): return ("Safety & Care", ul(list(steps)))
NOT_SRC = "notino (product page)"

# ---------------------------------------------------------------- 1 Further Verbena Home Spray 500ml
item("8435474418495", "The Olphactory Further Verbena Home Spray 500ml", "21.99", 1, "Room Spray", "500", "ml", "air-freshener", GPC["home-fragrance"],
     ["Room Spray", "Home Spray", "Verbena", "Citrus"],
     ("The Olphactory Further Verbena Home Spray 500ml – Citrus Room Spray",
      "Shop The Olphactory Further Verbena Home Spray 500ml, a fresh citrus verbena room spray from Spain for an instant lift at home. Free UK delivery over £40."),
     "A bright, zesty burst for the home – fresh verbena with a clean citrus sparkle, ready whenever a room needs reviving.",
     "The Olphactory Further Verbena Home Spray 500ml is a unisex room fragrance from the Spanish home-scent house The Olphactory, part of its Further verbena collection. "
     "Its character is fresh and citrus: the green, lemony lift of verbena gives a room an airy, just-cleaned feel within seconds of spraying. "
     "Where a reed diffuser works quietly in the background, this spray is for on-demand freshness – before guests arrive, after cooking, or simply to change the mood of a room – and the large 500ml bottle keeps it going for a long time.",
     [notes(("Key note", "Verbena"), ("Character", "Fresh, citrus")),
      how("Spray a few times into the air of the room, away from your face, and repeat as needed.",
          "Do not spray directly onto skin, polished or painted surfaces; always follow the directions on the bottle."),
      care("Keep out of reach of children and pets.", "If the liquid touches your skin, wash with plenty of soap and water; if it gets in your eyes, rinse with water for several minutes.")],
     [("Brand", OL), ("Product Name", "Further Verbena Home Spray"), ("Product Type", "Home / room spray"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Fresh"),
      ("Best For", "Living rooms, kitchens and hallways – especially spring and summer")],
     [("Instant freshness", "a few sprays bring a crisp, green-citrus feel to a room straight away."),
      ("Big 500ml bottle", "generous enough for regular use around the whole home."),
      ("Matches the Further range", "pair it with the Further Verbena reed diffuser or candle for a consistent scent."),
      ("Easy gift", "a fresh, uncomplicated scent that suits almost any home.")],
     [("What does Further Verbena smell like?", "Fresh and citrusy – verbena gives it a green, lemony brightness rather than a sweet or heavy scent."),
      ("When is a home spray better than a diffuser?", "A spray gives freshness on demand – before visitors arrive or after cooking – whereas a diffuser scents a room slowly and continuously."),
      ("How much should I spray?", "A few sprays into the middle of the room are usually enough; add one or two more in a larger space or when you want a stronger effect.")],
     "needs-review",
     "NEEDS REVIEW: EAN 8435474418495 not found online. 500ml Further Verbena room spray, verbena composition, citrus/fresh category, safety text = notino.ie (code ABI01614); "
     "same-range 500ml 'Home Spray' format (spray into the air of a room, not onto surfaces) = Brown Thomas (Majestic Symphony Home Spray 500ml). "
     "Rackhams lists a 'Further Verbena Laundry Spray 500ml' – unclear whether this barcode is the room spray or the laundry spray, so please check the bottle. No notes pyramid confirmed – key note verbena only. "
     "Supplier form 'Room Spray' kept. Supplier category Fragrance; listed as Bath & Body / Air Fresheners taxonomy (home fragrance precedent). No metafields (target-gender not set for home fragrance). Unisex = supplier.")

# ---------------------------------------------------------------- 2 Further Verbena Reed Diffuser 100ml
item("8435474410048", "The Olphactory Further Verbena Reed Diffuser 100ml", "20.49", 5, "Reed Diffuser", "100", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "Verbena", "Lemon", "Citrus"],
     ("The Olphactory Further Verbena Reed Diffuser 100ml – Citrus Diffuser",
      "Shop The Olphactory Further Verbena Reed Diffuser 100ml, a fresh lemon and verbena reed diffuser that scents any room gently and flame-free."),
     "A sunny, citrus-fresh reed diffuser – zesty lemon and green verbena drifting softly through the room.",
     "The Olphactory Further Verbena Reed Diffuser 100ml is a unisex home fragrance from Spanish brand The Olphactory, with a glass bottle, fragrance refill and reeds. "
     "Verbena and lemon give it a bright, citrus-clean character that feels uplifting rather than sweet – the kind of scent that makes a room feel freshly aired. "
     "The reeds draw the fragrance up from the bottle and release it steadily, with no flame or electricity, and the compact 100ml size fits easily on a shelf, desk or bathroom windowsill.",
     [notes(("Key notes", "Verbena, Lemon"), ("Character", "Citrus, fresh")),
      how("Open the bottle and stand the reeds in the fragrance so they soak it up.",
          "Turn the reeds every few days to refresh the scent.",
          "Place on a stable surface away from direct sunlight and heat."),
      care("Keep out of reach of children.", "If the fragrance touches your skin, wash it off straight away with soap and water; rinse eyes with water for several minutes if splashed.")],
     [("Brand", OL), ("Product Name", "Further Verbena Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Fresh"),
      ("Best For", "Bathrooms, desks and small rooms – all year, especially spring and summer")],
     [("Feel-good freshness", "lemon and verbena keep a room smelling bright and clean."),
      ("Flame-free", "no candle to watch, so it can work while you are out or asleep."),
      ("Small-space size", "the 100ml bottle suits a bathroom, home office or bedside table."),
      ("Simple to adjust", "turning the reeds more often gives a stronger burst of scent.")],
     [("Is it a strong scent?", "It is a gentle, continuous fragrance. For more intensity, turn the reeds more often; for a lighter feel, turn them less."),
      ("Which room is it best for?", "Its fresh citrus character is lovely in a bathroom, kitchen or study, where a clean scent is most welcome."),
      ("Does it come with reeds?", "Yes, it is a complete reed diffuser: glass bottle, fragrance and reeds.")],
     "done",
     "EAN 8435474410048 matches notino.co.uk (Verbena reed diffuser with refill 100ml, ABI02039: lemon, citrus, fresh notes, orange; citrus/floral; turn reeds; safety text). "
     "TJ Hughes (Further Verbena Reed Diffuser 100ml): top verbena, lemon zest; middle green tea, basil; base musk, light woods; turn reeds every few days, keep away from sunlight/heat. "
     "Only verbena + lemon agreed, so only those are listed. Supplier form 'Room Spray' corrected to Reed Diffuser. Supplier category Fragrance; listed as Bath & Body / Reed Diffusers taxonomy (precedent). Unisex = supplier.")

# ---------------------------------------------------------------- 3 Further Verbena Scented Candle 135g
item("8435474425189", "The Olphactory Further Verbena Scented Candle 135g", "19.49", 1, "Candle", "135", "g", "candle", GPC["candle"],
     ["Candle", "Scented Candle", "Verbena", "Citrus"],
     ("The Olphactory Further Verbena Scented Candle 135g – Citrus Candle",
      "Shop The Olphactory Further Verbena Scented Candle 135g, a fresh candle of verbena and lemon over soft musk for calm evenings. Free UK delivery over £40."),
     "A fresh, softly glowing candle – lemon and verbena brightness settling onto a clean, gentle musk.",
     "The Olphactory Further Verbena Scented Candle 135g is a unisex candle from The Olphactory's Further collection, the Spanish brand's verbena home-scent range. "
     "Once lit, it opens with the zesty sparkle of lemon and verbena, giving the room a light, sunny feel. "
     "As it burns, the citrus softens onto a smooth musk, so the scent stays fresh but becomes cosier and calmer – lovely for winding down or welcoming friends. "
     "The 135g size makes it an easy candle for a bedside table, bathroom or small living space.",
     [notes(("Key notes", "Verbena, Lemon, Musk"), ("Character", "Citrus, fresh")),
      how("On the first burn, let the wax melt across the whole surface before blowing it out.",
          "Trim the wick before each burn so it burns evenly.",
          "Light it in a well-ventilated room on a heat-resistant surface."),
      care("Never leave a burning candle unattended.", "Keep away from children, pets, draughts and anything flammable.")],
     [("Brand", OL), ("Product Name", "Further Verbena Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "135g"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Musky"),
      ("Best For", "Relaxing evenings and hosting – all year round")],
     [("Bright but soothing", "the citrus top keeps it fresh while the musk makes it calm and cosy."),
      ("Compact size", "135g fits a bathroom shelf, bedside table or small room."),
      ("Completes the set", "matches the Further Verbena reed diffuser and home spray."),
      ("Thoughtful little gift", "a fresh, easy-to-like scent for a host or a stocking.")],
     [("Is it a sweet candle?", "No. Verbena and lemon give it a fresh, citrus character, with musk adding softness rather than sweetness."),
      ("How do I get an even burn?", "Let the wax melt right to the edges on the first burn and trim the wick each time before lighting."),
      ("Is there a matching diffuser?", "Yes, the Further Verbena scent is also available as a reed diffuser and a home spray from The Olphactory.")],
     "needs-review",
     "NEEDS REVIEW: EAN 8435474425189 not found online; 135g size only from TJ Hughes (Further Verbena Scented Candle 135g: top lemon, verbena; heart lavender, green herbs; base cedarwood, white musk; trim wick, let wax pool, never unattended). "
     "notino.fr lists the 360g Further Verbena candle (ABI01908) with top lemon, citrus; heart flowers, fruit, orange; base musk – different size, so not an exact match. "
     "Only verbena, lemon and musk agreed, so pyramid kept general. Wax/wick not confirmed for 135g – left out. Supplier category Fragrance; listed as Bath & Body / Candles (precedent d26). No metafields. Unisex = supplier.")

# ---------------------------------------------------------------- 4 Grace Mint Tea Basil Diffuser 500ml
item("8435474425790", "The Olphactory Grace Mint Tea Basil Diffuser 500ml", "31.99", 1, "Reed Diffuser", "500", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "Mint", "Basil", "Tea", "Aromatic"],
     ("The Olphactory Grace Mint Tea Basil Diffuser 500ml – Reed Diffuser",
      "Shop The Olphactory Grace Mint Tea Basil Diffuser 500ml, a large reed diffuser of mint tea and basil for fresh, herbal rooms. Free UK delivery over £40."),
     "A big, fresh-herbal statement for the home – cool mint tea and green basil filling a room with calm.",
     "The Olphactory Grace Mint Tea Basil Diffuser 500ml is a large unisex reed diffuser from The Olphactory's Grace collection. "
     "Its scent is built around tea leaves, mint and basil: a cooling, aromatic freshness like a pot of mint tea next to a pot of herbs on a sunny kitchen windowsill. "
     "The generous 500ml bottle is made for bigger spaces – an open-plan living room, a hallway or a kitchen-diner – and gives long, flame-free fragrance from a single bottle.",
     [notes(("Key notes", "Mint Tea, Basil"), ("Character", "Fresh, aromatic, green")),
      how("Put the reeds into the bottle and leave them to soak up the fragrance.",
          "For more scent in a large room, turn the soaked reeds from time to time.",
          "Stand it on a level surface out of direct sun and away from radiators."),
      care("Keep out of reach of children.", "Wash skin with soap and water after contact with the fragrance; rinse eyes with water if splashed.")],
     [("Brand", OL), ("Product Name", "Grace Mint Tea Basil Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Aromatic · Green · Fresh"),
      ("Best For", "Large living spaces, kitchens and hallways – all year round")],
     [("Made for big rooms", "the 500ml size has the presence to scent open-plan spaces."),
      ("Clean, herbal mood", "mint tea and basil feel calm and refreshing rather than sweet."),
      ("Long-lasting value", "one large bottle keeps going far longer than a standard diffuser."),
      ("Statement piece", "a generous bottle that looks at home on a console table or kitchen counter.")],
     [("What does Grace smell like?", "Fresh and aromatic – cooling mint and tea leaves with the green, slightly peppery note of basil."),
      ("Is 500ml too much for a small room?", "It is designed for larger spaces. In a small room, use fewer reeds or turn them less often to keep the scent subtle."),
      ("Is it good for a kitchen?", "Yes, its herbal, fresh character suits a kitchen or dining area particularly well.")],
     "done",
     "EAN 8435474425790 matches aio.lv (The Olphactory Grace reed diffuser ('zapach domowy z patyczkami'), mint and basil, 500ml, code MK500MTTO). "
     "notino.co.uk Grace Mint Tea & Basil reed diffuser (100ml, ABI01637): tea leaves, mint, basil; turn reeds; safety text. makeup.uk (250ml): fresh, heart basil & mint. "
     "TJ Hughes 100ml gives a fuller pyramid (mint, eucalyptus, ginger, fig leaf, clove) not confirmed elsewhere – only mint tea + basil listed. "
     "Supplier form 'Atomiser' corrected to Reed Diffuser (aio.lv). Supplier category Fragrance; listed as Bath & Body / Reed Diffusers (precedent). Unisex = supplier.")

# ---------------------------------------------------------------- 5 Grace Mint Tea Basil Reed Diffuser 100ml
item("8435474419768", "The Olphactory Grace Mint Tea Basil Reed Diffuser 100ml", "20.49", 1, "Reed Diffuser", "100", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "Mint", "Basil", "Green Tea", "Herbal"],
     ("The Olphactory Grace Mint Tea Basil Reed Diffuser 100ml – Herbal",
      "Shop The Olphactory Grace Mint Tea Basil Reed Diffuser 100ml, a fresh herbal diffuser of mint, tea leaves and basil for small rooms and desks."),
     "A crisp little herbal pick-me-up – tea leaves, mint and basil for a room that feels clear and refreshed.",
     "The Olphactory Grace Mint Tea Basil Reed Diffuser 100ml is a compact, unisex reed diffuser from the Grace collection by Spanish home-fragrance brand The Olphactory. "
     "It captures the clean aroma of fresh mint and tea leaves, lifted by green basil, for an uplifting scent that feels revitalising rather than perfumed. "
     "At 100ml it is sized for smaller spaces – a desk, a bathroom or a bedside table – where it releases fragrance continuously through its reeds.",
     [notes(("Key notes", "Mint, Tea Leaves, Basil"), ("Character", "Fresh, herbal")),
      how("Place the reeds in the bottle of fragrance oil.",
          "Flip the reeds occasionally to boost the scent.",
          "Keep it away from direct sunlight and heat so the fragrance lasts longer."),
      care("Store out of children's reach.", "Avoid contact with skin and eyes; wash skin with soap and water or rinse eyes with water if contact occurs.")],
     [("Brand", OL), ("Product Name", "Grace Mint Tea Basil Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Aromatic · Herbal · Fresh"),
      ("Best For", "Home offices, bathrooms and bedrooms – all year round")],
     [("Clear-headed scent", "mint and tea leaves bring a focused, fresh feel to a workspace."),
      ("Gentle and fresh", "a soft, herbal way to scent a small room without anything heavy."),
      ("Compact footprint", "the 100ml bottle fits a desk or windowsill."),
      ("Try-me size", "a good way to discover the Grace scent before going bigger.")],
     [("Is Grace good for a home office?", "Yes, its fresh mint and tea character feels clean and uplifting, which many people like while working."),
      ("Does the 100ml size scent a big room?", "It is best for smaller rooms; for open-plan spaces the 250ml or 500ml Grace diffusers are a better fit."),
      ("Is it a good gift?", "Yes – it is a compact, fresh herbal scent that suits almost any home, and an easy way for someone to try the Grace range.")],
     "done",
     "notino.co.uk Grace Mint Tea & Basil reed diffuser 100ml (ABI01637): tea leaves, mint, basil; alcohol-free; turn reeds; safety text. "
     "TJ Hughes Grace Mint Tea & Basil Reed Diffuser 100ml: top fresh notes, mint, tropical leaves; middle green, eucalyptus; base ginger, fig leaf, clove; flip reeds; away from sun/heat. "
     "Only mint, tea leaves (notino) and basil (name + makeup.uk) listed – TJ Hughes pyramid not confirmed. Notino says alcohol-free (one source – not used). EAN 8435474419768 not found online (notino images show 8435474420603). "
     "Supplier form 'Atomiser' corrected to Reed Diffuser. Supplier category Fragrance; Bath & Body / Reed Diffusers (precedent). Unisex = supplier.")

# ---------------------------------------------------------------- 6 Grace Mint Tea Basil Reed Diffuser 250ml
item("8435474419775", "The Olphactory Grace Mint Tea Basil Reed Diffuser 250ml", "23.49", 1, "Reed Diffuser", "250", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "Mint Tea", "Basil", "Fresh", "Aromatic"],
     ("The Olphactory Grace Mint Tea Basil Reed Diffuser 250ml – Fresh",
      "Shop The Olphactory Grace Mint Tea Basil Reed Diffuser 250ml. Fresh mint tea and basil for lounges and bedrooms, flame-free. Free UK delivery over £40."),
     "A fresh, green breath of air – soothing mint tea with a sprig of basil, spread gently through the room.",
     "The Olphactory Grace Mint Tea Basil Reed Diffuser 250ml is a unisex, mid-size reed diffuser from The Olphactory's Grace line. "
     "Basil and mint sit at its heart, wrapped in a soft tea-leaf freshness, so the scent comes across as calm and herbal – more garden and teapot than air freshener. "
     "The 250ml bottle is the all-rounder of the range: enough presence for a living room or bedroom, yet neat enough for a shelf, and the more reeds you use, the stronger the scent.",
     [notes(("Key notes", "Mint Tea, Basil"), ("Character", "Fresh, green")),
      how("Insert the reeds into the bottle; the oil travels up them and releases the scent.",
          "Use more reeds for a stronger fragrance, fewer for a lighter one.",
          "Once the reeds are saturated, they can be turned to refresh the scent."),
      care("Keep out of reach of children; avoid contact with eyes and skin.",
           "The liquid is flammable – keep it away from open flames and heat sources.")],
     [("Brand", OL), ("Product Name", "Grace Mint Tea Basil Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fresh · Aromatic · Green"),
      ("Best For", "Living rooms and bedrooms – all year round")],
     [("Calm, herbal atmosphere", "mint tea and basil feel soothing and natural."),
      ("Adjustable intensity", "simply add or remove reeds to suit the room."),
      ("Versatile size", "250ml suits most medium-sized rooms."),
      ("Gift for tea lovers", "a fresh, gentle scent with a sense of a herb garden.")],
     [("How can I make the scent stronger?", "Add more reeds to the bottle, or turn the soaked reeds to release a fresh burst of fragrance."),
      ("Will it suit a bedroom?", "Yes, its fresh, herbal character is gentle enough for a bedroom; use fewer reeds if you prefer a softer scent."),
      ("Is the liquid flammable?", "Yes, the fragrance liquid should be kept away from candles, open flames and heat sources.")],
     "done",
     "makeup.uk (Ambientair The Olphactory Grace Mint Tea & Basil reed diffuser 250ml): fresh family, heart basil & mint; more sticks = stronger; flammable, keep from flames, avoid eye/skin contact, out of children's reach. "
     "notino.co.uk Grace Mint Tea & Basil reed diffuser (100ml): tea leaves, mint, basil; turn reeds. EAN 8435474419775 not found online; 250ml size = makeup.uk + supplier. "
     "Supplier form 'Room Spray' corrected to Reed Diffuser. Supplier category Fragrance; Bath & Body / Reed Diffusers (precedent). Unisex = supplier.")

# ---------------------------------------------------------------- 7 Heaven White Lotus Diffuser 500ml
item("8435474425868", "The Olphactory Heaven White Lotus Diffuser 500ml", "31.99", 1, "Reed Diffuser", "500", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "White Lotus", "Floral", "Fresh"],
     ("The Olphactory Heaven White Lotus Diffuser 500ml – Floral Diffuser",
      "Shop The Olphactory Heaven White Lotus Diffuser 500ml, a large reed diffuser with a fresh, floral white lotus scent for large, spacious rooms."),
     "A serene, airy floral for the whole room – the soft freshness of white lotus in a generous 500ml diffuser.",
     "The Olphactory Heaven White Lotus Diffuser 500ml is a large unisex reed diffuser from The Olphactory's Heaven collection. "
     "Its scent centres on white lotus, a fresh, delicate floral with a clean, watery softness, creating a tranquil, spa-like atmosphere. "
     "The name Heaven suits it: the fragrance is light and peaceful rather than heady, and the big 500ml bottle gives a large room steady, flame-free fragrance for a long time.",
     [notes(("Key note", "White Lotus"), ("Character", "Fresh, floral")),
      how("Remove the cap and set the reeds in the fragrance.",
          "The more reeds you use, the stronger the room will smell.",
          "Turn the soaked reeds now and then to lift the intensity."),
      care("Keep out of reach of children.", "If the fragrance gets on your skin, wash with plenty of soap and water; if in the eyes, rinse with water for several minutes.")],
     [("Brand", OL), ("Product Name", "Heaven White Lotus Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Fresh"),
      ("Best For", "Large living rooms, bedrooms and hallways – spring and summer especially")],
     [("Spa-like calm", "a clean, gentle floral that makes a room feel restful."),
      ("Large-room coverage", "the 500ml bottle has the presence to scent bigger spaces."),
      ("Long-lasting", "one generous bottle lasts much longer than a standard-size diffuser."),
      ("Easy to love", "a soft, fresh floral that suits almost any home.")],
     [("What does white lotus smell like?", "White lotus is a fresh, delicate floral with a clean, slightly watery feel – calming rather than heavy or sweet."),
      ("Is it a reed diffuser?", "Yes, it is a reed diffuser: the fragrance rises through the reeds, with no flame, heat or electricity needed."),
      ("Which rooms suit it best?", "Its gentle floral character is lovely in a bedroom or a large living room, where it creates a calm, airy atmosphere.")],
     "done",
     "EAN 8435474425868 matches aio.lv (The Olphactory Heaven reed diffuser, white lotus scent, 500ml, code MK500WLTO). "
     "notino.ie Olphactory White Lotus reed diffuser Heaven (250ml, ABI01603): lotus, fresh + floral; more reeds = stronger; turn reeds; safety text. "
     "TJ Hughes Heaven White Lotus 100ml: floral-green, ozonic; top green, almond; heart anise, jasmine, white florals; base soft gourmand – not confirmed elsewhere, so only white lotus listed. "
     "Supplier form 'Atomiser' corrected to Reed Diffuser (aio.lv). Supplier category Fragrance; Bath & Body / Reed Diffusers (precedent). Unisex = supplier.")

# ---------------------------------------------------------------- 8 Hilarious Cannabis Diffuser 500ml
item("8435474428470", "The Olphactory Hilarious Cannabis Diffuser 500ml", "31.99", 4, "Reed Diffuser", "500", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "Cannabis Scent", "Green", "Aromatic"],
     ("The Olphactory Hilarious Cannabis Diffuser 500ml – Green Aromatic",
      "Shop The Olphactory Hilarious Cannabis Diffuser 500ml, a large reed diffuser with a green, aromatic cannabis-inspired scent. Free UK delivery over £40."),
     "A bold, green and herbaceous home scent – an earthy, cannabis-inspired accord in a big 500ml diffuser.",
     "The Olphactory Hilarious Cannabis Diffuser 500ml is a large unisex home fragrance from The Olphactory's playful Hilarious collection. "
     "Its scent is a cannabis-inspired accord: green, aromatic and herbaceous, with an earthy freshness that feels botanical and a little unexpected. "
     "It is a fragrance with personality, and the generous 500ml size lets it fill a larger room continuously without any flame.",
     [notes(("Key note", "Cannabis accord"), ("Character", "Green, aromatic")),
      how("Stand the reeds in the bottle and let them absorb the fragrance.",
          "Rotate the reeds occasionally to strengthen the scent.",
          "Keep the diffuser upright on a stable surface, away from heat."),
      care("Keep out of reach of children.", "Wash skin with soap and water after contact; rinse eyes with water if any liquid gets in them.")],
     [("Brand", OL), ("Product Name", "Hilarious Cannabis Diffuser"), ("Product Type", "Diffuser (home fragrance)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Green · Aromatic"),
      ("Best For", "Large living spaces and lounges – all year round")],
     [("Something different", "an earthy, green scent for anyone bored of florals and vanilla."),
      ("Big presence", "the 500ml size suits open-plan rooms."),
      ("Conversation starter", "the Hilarious name and unusual scent make it a fun gift."),
      ("Flame-free", "fragrance that keeps working without a candle to watch.")],
     [("What does Hilarious Cannabis smell like?", "It has a green, aromatic, herbaceous character with an earthy freshness – inspired by the cannabis plant."),
      ("Is the scent overpowering?", "It is a distinctive scent, so in a smaller room turn the reeds less often to keep it subtle."),
      ("Who is it for?", "Anyone who likes green, herbal and earthy home scents – and it makes a fun, unexpected present.")],
     "needs-review",
     "NEEDS REVIEW: EAN 8435474428470 and the 500ml size not found online – format assumed to be the 500ml reed diffuser like other Olphactory 500ml 'Diffusers' (aio.lv Grace/Heaven 500ml EAN matches are reed diffusers), please check. "
     "Scent: notino.co.uk Hilarious Cannabis reed diffuser (250ml, ABI02082): cannabis, aromatic/green; turn reeds; safety text. TJ Hughes Hilarious Cannabis Reed Diffuser 100ml: cypress, cannabis, white musk; 250ml page: herbaceous, green, earthy. "
     "Only cannabis + green/aromatic agreed. Supplier form 'Room Spray' changed to Reed Diffuser. Supplier category Fragrance; Bath & Body / Reed Diffusers (precedent). Unisex = supplier.")

# ---------------------------------------------------------------- 9 Hilarious Cannabis Reed Diffuser 100ml
item("8435474428531", "The Olphactory Hilarious Cannabis Reed Diffuser 100ml", "20.49", 4, "Reed Diffuser", "100", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "Cannabis Scent", "Herbal", "Green"],
     ("The Olphactory Hilarious Cannabis Reed Diffuser 100ml – Herbal",
      "Shop The Olphactory Hilarious Cannabis Reed Diffuser 100ml, a compact rattan reed diffuser with an aromatic, green cannabis-inspired home scent."),
     "Small bottle, big character – a herbaceous, cannabis-inspired green scent released slowly through rattan reeds.",
     "The Olphactory Hilarious Cannabis Reed Diffuser 100ml is a compact unisex reed diffuser from the Hilarious collection by The Olphactory, the home-fragrance line of Spanish company Ambientair. "
     "It delivers exactly what the name promises: an aromatic, green cannabis accord with an earthy, herbal edge, giving a room a relaxed, botanical feel. "
     "Rattan reeds carry the fragrance oil up from the glass bottle, and the 100ml size makes it ideal for a smaller room or a quirky gift.",
     [notes(("Key note", "Cannabis accord"), ("Character", "Aromatic, green, herbal")),
      how("Slide the rattan reeds into the bottle.",
          "Once they have soaked up the oil, flip them now and then for a fresh lift of scent.",
          "Avoid placing it in direct sun or next to a heat source."),
      care("Keep out of the reach of children.", "If the oil touches skin, wash with soap and water; rinse eyes for several minutes if splashed.")],
     [("Brand", OL), ("Product Name", "Hilarious Cannabis Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Aromatic · Green"),
      ("Best For", "Bedrooms, studies and small rooms – all year round")],
     [("Quirky gift", "a playful name and an unusual scent that stands out from the usual florals."),
      ("Rattan reeds", "natural reeds that draw the fragrance up steadily."),
      ("Small-room size", "100ml is just right for a study, bedroom or cloakroom."),
      ("No flame needed", "scents the room around the clock without a candle.")],
     [("Is it a real cannabis product?", "It is a home fragrance with a cannabis-inspired scent – a reed diffuser for scenting rooms, not for any other use."),
      ("How long does it take to smell?", "Give the reeds a little time to soak up the oil; flipping them speeds up and refreshes the scent."),
      ("Is there a larger size?", "Yes, Hilarious Cannabis is also available as a 250ml reed diffuser and a 500ml diffuser.")],
     "done",
     "TJ Hughes Hilarious Cannabis Reed Diffuser 100ml: notes cypress, cannabis, white musk; natural oils and rattan sticks; made by Spanish brand Ambientair. "
     "notino.co.uk Hilarious Cannabis reed diffuser (250ml, ABI02082): cannabis, aromatic/green; turn reeds; safety text. Only cannabis + aromatic/green listed (cypress/white musk one source). "
     "EAN 8435474428531 not found online. Supplier form 'Room Spray' corrected to Reed Diffuser. Supplier category Fragrance; Bath & Body / Reed Diffusers (precedent). Unisex = supplier.")

# ---------------------------------------------------------------- 10 Hilarious Cannabis Reed Diffuser 250ml
item("8435474428500", "The Olphactory Hilarious Cannabis Reed Diffuser 250ml", "23.49", 1, "Reed Diffuser", "250", "ml", "reed-diffuser", GPC["home-fragrance"],
     ["Reed Diffuser", "Cannabis Scent", "Earthy", "Botanical"],
     ("The Olphactory Hilarious Cannabis Reed Diffuser 250ml – Green Scent",
      "Shop The Olphactory Hilarious Cannabis Reed Diffuser 250ml. An earthy, green cannabis-inspired scent in a minimal glass bottle. Free UK delivery over £40."),
     "Earthy, green and full of attitude – a botanical cannabis-inspired scent in a clean, minimalist glass bottle.",
     "The Olphactory Hilarious Cannabis Reed Diffuser 250ml is a unisex reed diffuser from The Olphactory's Hilarious range, presented in a clear, minimalist glass bottle. "
     "The fragrance is herbaceous and botanical, with green, aromatic facets and an earthy freshness that interprets the cannabis plant as a home scent. "
     "It works with no heat or flame: the reeds simply wick the oil into the air, and the 250ml size has enough presence for a living room or bedroom.",
     [notes(("Key note", "Cannabis accord"), ("Character", "Earthy, green, botanical")),
      how("Place the reeds in the bottle and allow them to soak up the fragrance oil.",
          "Flip the reeds about once a week to strengthen the scent.",
          "Choose a level spot away from direct sunlight."),
      care("Keep away from children.", "Wash off any spills on skin with plenty of soap and water; rinse eyes with water for several minutes if needed.")],
     [("Brand", OL), ("Product Name", "Hilarious Cannabis Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Green · Aromatic · Earthy"),
      ("Best For", "Living rooms and bedrooms – all year round")],
     [("Minimalist look", "a clean glass bottle that suits modern interiors."),
      ("Distinctive scent", "earthy and green – a welcome change from sweet home fragrances."),
      ("Room-sized", "250ml is ideal for a lounge or a bedroom."),
      ("Weekly refresh", "a quick flip of the reeds brings the scent back to life.")],
     [("Does it smell like the plant?", "It is inspired by it: a herbaceous, green, earthy accord, styled as a home fragrance rather than a literal copy."),
      ("Is it safe around the house?", "It needs no heat or flame. Keep the bottle away from children and wipe up any spills, as the fragrance oil should not stay on skin or surfaces."),
      ("100ml or 250ml – which should I choose?", "The 250ml suits a living room or bedroom; the 100ml is better for a smaller room such as a study or cloakroom.")],
     "done",
     "TJ Hughes Hilarious Cannabis Reed Diffuser 250ml: herbaceous, green, botanical, earthy; minimalist glass bottle; rattan reeds; no heat/flame; flip weekly. "
     "notino.co.uk Hilarious Cannabis reed diffuser 250ml (ABI02082): cannabis, aromatic/green, reed diffuser with refill; turn reeds; safety text. "
     "EAN 8435474428500 not found online. Supplier form 'Room Spray' corrected to Reed Diffuser. Supplier category Fragrance; Bath & Body / Reed Diffusers (precedent). Unisex = supplier.")

write_outputs(OUT)
