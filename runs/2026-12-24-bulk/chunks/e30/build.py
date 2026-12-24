import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e30"
OL = "The Olphactory"
CAT = "Bath & Body"   # precedent (12/13 b4, 12/23 c13, e25-e29): home fragrance listed under Bath & Body

# runtime additions (reported in result.json)
GPC["home-fragrance"] = 592            # Google: Home & Garden > Decor > Home Fragrances (as e25-e29)
TAXON["air-freshener"] = "hg-3-40-1"   # Home Fragrances > Air Fresheners (as e26/e28) – home spray

def item(bc, title, price, qty, form, size, unit, cat, gpc, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name=CAT, bc=bc, title=title, vendor=OL, type=CAT, gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf={},
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*pairs): return ("Fragrance Notes", kd(list(pairs)))

REED_HOW = lambda extra: how("Remove the stopper and place the reeds in the bottle.",
                             "Give the reeds a little time to soak up the fragrance before the scent starts to fill the room.",
                             extra,
                             "Stand it on a stable, protected surface away from direct sunlight and heat.",
                             "Keep out of reach of children and pets; avoid contact with skin and eyes, and check the label for allergy information.")
CANDLE_HOW = how("On each burn, let the wax melt across the whole surface so the candle burns evenly without tunnelling.",
                 "Trim the wick regularly and do not burn for more than 4 hours at a time.",
                 "Never leave a burning candle unattended; place it on a heat-resistant surface away from draughts and anything flammable.",
                 "Stop burning when only a thin layer of wax is left in the glass, and keep out of reach of children and pets.")
LARGE_HOW = how("Open the bottle and set it up as shown on the pack.",
                "Keep it on a stable, protected surface away from direct sunlight and heat.",
                "Keep out of reach of children and pets; avoid contact with skin and eyes, and check the label for allergy information.")
SPRAY_HOW = how("Spray into the air towards the centre of the room, away from your face.",
                "Do not spray directly onto furniture, fabrics, polished surfaces or skin.",
                "Use in a well-ventilated room and keep out of reach of children and pets.")
SAFE = "No Safety Gate alert/recall found. Unisex = supplier. Supplier category Fragrance; listed as Bath & Body like e25-e29."

# ---------------------------------------------------------------- 1 Relax White Musk Reed Diffuser 100ml
item("8435474410055", "The Olphactory Relax White Musk Reed Diffuser 100ml", "20.49", 1, "Reed Diffuser", "100", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Relax White Musk", "Musk"],
     ("The Olphactory Relax White Musk Reed Diffuser 100ml – Soft Musk",
      "Shop The Olphactory Relax White Musk Reed Diffuser 100ml, an airy, clean white musk home scent for calm bedrooms and bathrooms. Free UK delivery over £40."),
     "A soft, airy reed diffuser – clean white musk for a calm, peaceful room.",
     "The Olphactory Relax White Musk Reed Diffuser 100ml is a compact unisex home fragrance from Ambientair's Spanish The Olphactory range, created to bring a quiet, restful mood to smaller rooms. "
     "Its scent is built around white musk, which gives the air a delicate, freshly laundered softness rather than a strong perfume. "
     "That gentle, skin-like character is exactly what the Relax name promises: a fragrance that sits in the background and helps a room feel tranquil. "
     "The alcohol-free oil travels up the reeds and is released slowly, so the scent stays subtle and even.",
     [notes(("Key note", "White Musk")),
      REED_HOW("Turn the soaked reeds now and then to refresh the scent; use fewer reeds for an even softer effect.")],
     [("Brand", OL), ("Product Name", "Relax White Musk Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Musky · Clean · Soft"),
      ("Made In", "Spain"), ("Best For", "Bedrooms, bathrooms and reading corners – all year round")],
     [("Quietly calming", "a soft white musk that makes a bedroom or bathroom feel peaceful without overpowering it."),
      ("Clean and versatile", "an airy scent that suits almost any interior and works in every season."),
      ("Alcohol-free formula", "the fragrance oil is drawn up the reeds for a steady, flame-free scent."),
      ("Easy gift", "a safe choice for anyone who prefers gentle, understated home fragrance.")],
     [("Is white musk a strong scent?", "No. White musk is soft and clean, often compared to fresh laundry or warm skin, so this diffuser gives a light, discreet fragrance."),
      ("Where works best for a 100ml diffuser?", "Smaller spaces such as a bedroom, bathroom, landing or home office, where a gentle scent can build up without being overwhelming."),
      ("Can I make the scent stronger?", "Yes. Turn the reeds over so the soaked ends are at the top, or add an extra reed or two, and the fragrance becomes more noticeable.")],
     "done",
     "Reed diffuser 100ml with white musk scent = makeup.uk (Ambientair The Olphactory Relax White Musk reed diffuser, 100/250ml, bamboo sticks, alcohol-free, made in Spain, unisex, delicate soft scent; family 'Amber') + Notino IE (Olphactory White Musk aroma diffuser 100ml, reed, white musk, airy clean fragrance, alcohol-free; image EAN 8435474418693 – older/different code). "
     "No fuller notes pyramid published by either source – only white musk listed. EAN 8435474410055 not found online. Supplier form 'Room Spray' corrected to Reed Diffuser (both sources reed). " + SAFE)

# ---------------------------------------------------------------- 2 Silken Tobacco Candle 310g
item("8435474429873", "The Olphactory Silken Tobacco Scented Candle 310g", "21.99", 1, "Candle", "310", "g", "candle",
     GPC["candle"], [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "White Insignia", "Silken Tobacco", "Leather"],
     ("The Olphactory Silken Tobacco Scented Candle 310g – Tobacco Leather",
      "Shop The Olphactory Silken Tobacco Scented Candle 310g, a vegetable wax candle with tobacco, clove, vetiver and leather for cosy, nostalgic evenings."),
     "A smoky, nostalgic candle – soft tobacco and clove over vetiver and supple leather.",
     "The Olphactory Silken Tobacco Scented Candle 310g is a unisex candle from the brand's White Insignia Collection, handmade in Spain with a vegetable wax blend. "
     "As it warms, tobacco leads with a dry, gently sweet richness, lifted by the spicy edge of clove. "
     "Vetiver adds an earthy, smoky depth, and leather settles underneath to give the blend its polished, armchair-and-library feel. "
     "The Silken name is apt: the tobacco is smooth and rounded rather than harsh, leaving a cosy, nostalgic warmth in the room.",
     [notes(("Key notes", "Tobacco, Clove, Vetiver, Leather")), CANDLE_HOW],
     [("Brand", OL), ("Collection", "White Insignia"), ("Product Name", "Silken Tobacco Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "310g / 10.9 oz"), ("Wax", "Vegetable wax blend, paraffin-free"), ("Gender", "Unisex"),
      ("Scent Family", "Leather · Spicy · Woody"), ("Made In", "Spain"),
      ("Best For", "Evenings in, studies and dinner parties – autumn and winter")],
     [("Gentleman's-club mood", "tobacco and leather give a room a warm, lived-in sophistication."),
      ("Paraffin-free wax", "a vegetable wax blend for a clean, even burn."),
      ("Smooth, not smoky-harsh", "clove and vetiver keep the tobacco rounded and inviting."),
      ("Gift for the hard-to-buy-for", "a handsome candle for lovers of leathery, spiced perfumes.")],
     [("Does it smell of cigarette smoke?", "No. Tobacco in fragrance is the dried leaf – warm, slightly sweet and hay-like – and here it is softened by clove, vetiver and leather."),
      ("What wax is it made with?", "A blend of soy and other vegetable waxes, free from paraffin, with a cotton wick."),
      ("How do I care for the candle?", "Let the whole surface melt each time, trim the wick to about 5mm, burn for no more than 4 hours at a time and stop when about 5mm of wax remains.")],
     "done",
     "Candle 310g = Notino UK (The Olphactory White Insignia Silken Tobacco scented candle 310g; EAN 8435474429873 in image filenames = match; tobacco / clove / leather; Leather family; vegetable wax, 1 cotton wick, essential oils) + Brown Thomas IE (White Insignia Silken Tobacco 310g: tobacco, clove, vetiver, Russian leather; soy/vegetable wax, paraffin-free; handmade, made in Spain by Sevenreeds; burn care 4h max, wick 5mm, leave 5mm wax) + Arnotts IE (same: tobacco, clove, vetiver; soy wax, made in Spain). "
     "Notes listed without tiers (Notino gives tobacco top/clove heart/leather base; vetiver from BT + Arnotts). Burn time not stated – left out. " + SAFE)

# ---------------------------------------------------------------- 3 Timeless Green Field Diffuser 500ml
item("8435474429965", "The Olphactory Timeless Green Field Diffuser 500ml", "31.99", 4, "Diffuser", "500", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Diffuser", "Timeless Green Field", "Green", "Fresh"],
     ("The Olphactory Timeless Green Field Diffuser 500ml – Green Scent",
      "Shop The Olphactory Timeless Green Field Diffuser 500ml, a large green home fragrance of fresh leaves, soft florals and cedar. Free UK delivery over £40."),
     "A wide-open green scent for big rooms – fresh leafy notes, a soft floral touch and calm woods.",
     "The Olphactory Timeless Green Field Diffuser 500ml is a large unisex home fragrance from Ambientair's Spanish The Olphactory range, inspired by open countryside. "
     "Crisp green notes come first, giving the air the feel of cut grass and leaves after rain. "
     "A delicate floral heart, with lily of the valley, keeps it gentle and bright. "
     "Cedar then gives the scent a calm, woody grounding, so the room feels fresh and natural rather than sharp – a scent made to stay easy to live with, as the Timeless name suggests. "
     "The generous 500ml bottle is designed for larger spaces and long use.",
     [notes(("Key notes", "Green Notes, Lily of the Valley, Cedar")), LARGE_HOW],
     [("Brand", OL), ("Product Name", "Timeless Green Field Diffuser"), ("Product Type", "Home fragrance diffuser"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Green · Floral · Woody"),
      ("Made In", "Spain"), ("Best For", "Open-plan living spaces, hallways and kitchens – spring and summer especially")],
     [("Fresh-air feeling", "green, leafy notes make a big room feel airy and clean."),
      ("Large 500ml bottle", "plenty of fragrance for larger spaces and long-term use."),
      ("Gently floral", "lily of the valley softens the greenery so it never feels sharp."),
      ("Natural mood", "a countryside-style scent that suits modern and rustic homes alike.")],
     [("What does Timeless Green Field smell like?", "Fresh and green first, like leaves and grass, with a soft floral heart of lily of the valley and a calm cedar finish."),
      ("Is the 500ml size right for my room?", "It is designed for larger spaces such as an open-plan lounge or a busy hallway, or for anyone who wants a long-lasting supply."),
      ("Is there a smaller version?", "Yes, Timeless Green Field is also made as a 100ml and a 250ml reed diffuser for smaller rooms.")],
     "needs-review",
     "NEEDS REVIEW: 500ml size/format not found online (no retailer lists a 500ml Green Field diffuser; EAN 8435474429965 not found) – probably reeds like the 100ml/250ml (EAN sequence), please check the pack; no reed instructions given. "
     "Notes: green notes, lily of the valley, cedar = Notino UK/IE Timeless Green Field reed diffuser 250ml (EAN 8435474429941: green notes, grapefruit, galbanum / lily of the valley, geranium, spices / patchouli, vetiver, cedar; Green family) + TJ Hughes 250ml (green leaves, lemon, mandarin / lily of the valley, jasmine, green tea / white musk, cedarwood, amber); TJ 100ml: green notes, soft florals, woody, musk. Pyramids disagree, so only shared notes listed, no tiers. "
     "Supplier form 'Atomiser' not used. Listed as Bath & Body / Reed Diffusers taxonomy. " + SAFE)

# ---------------------------------------------------------------- 4 Timeless Green Field Reed Diffuser 100ml
item("8435474429927", "The Olphactory Timeless Green Field Reed Diffuser 100ml", "20.49", 5, "Reed Diffuser", "100", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Timeless Green Field", "Green"],
     ("The Olphactory Timeless Green Field Reed Diffuser 100ml – Green",
      "Shop The Olphactory Timeless Green Field Reed Diffuser 100ml: a compact reed diffuser with dewy green notes, soft florals and woods for smaller rooms."),
     "A little breath of countryside – dewy green notes, a hint of flowers and soft woods.",
     "The Olphactory Timeless Green Field Reed Diffuser 100ml is a compact unisex reed diffuser from Ambientair's Spanish The Olphactory range. "
     "It opens with crisp green notes that recall grass, leaves and morning dew, instantly freshening a small room. "
     "Soft florals, including lily of the valley, unfold as it settles, before a warm woody base of cedar rounds it off. "
     "The natural reeds draw the oil up and release it steadily, giving a flame-free scent that suits a bedroom, office or entrance.",
     [notes(("Key notes", "Green Notes, Lily of the Valley, Cedar")),
      REED_HOW("Flip the reeds every so often to refresh the scent.")],
     [("Brand", OL), ("Product Name", "Timeless Green Field Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Green · Floral · Woody"),
      ("Made In", "Spain"), ("Best For", "Bedrooms, home offices and entryways – all year round")],
     [("Instant freshness", "dewy green notes lift a small room straight away."),
      ("Soft and balanced", "a floral heart and woody base keep the greenery smooth."),
      ("Minimal design", "a simple bottle that sits neatly on a shelf, desk or sill."),
      ("Low maintenance", "no flame or plug – just flip the reeds when you want more scent.")],
     [("Will it suit a home office?", "Yes. Its clean, green character feels fresh and uncluttered, which many people find helps a workspace feel calm."),
      ("Is it a sweet fragrance?", "Not really. It is mainly green and fresh, with soft florals and woods rather than sugary notes."),
      ("How long before I notice the scent?", "Allow the reeds an hour or two to soak up the oil; after that the scent builds, and flipping the reeds gives it a boost.")],
     "done",
     "Reed diffuser 100ml = TJ Hughes UK (The Olphactory Timeless Green Field Reed Diffuser 100ml, SKU 6149062: crisp green notes (grass, leaves, dew), soft florals, warm woods and musk; natural reeds; flip reeds; living room/bedroom/office/entryway; minimalist design) + Notino UK/IE (Timeless Green Field reed diffuser 250ml, Green family; green notes / lily of the valley / cedar among notes) + TJ Hughes 250ml (green leaves / lily of the valley / cedarwood). Shared notes listed without tiers. "
     "EAN 8435474429927 not found online. Supplier form 'Room Spray' corrected to Reed Diffuser (TJ Hughes reed). " + SAFE)

UT_SRC = ("Utopia Leather notes: Notino UK reed diffuser 100ml (EAN 8435474426377 in image filenames: Sicilian lemon, bergamot, davana, rose centifolia, jasmine, black patchouli, leather, frankincense; oriental/green) + Notino IE Utopia catalytic refill 500ml (lime, bergamot / rose, jasmine / black patchouli, leather; oriental) + makeup.uk Utopia Leather oil (tonic citrus, wormwood, floral, incense, leather). "
          "Listed: bergamot, rose, jasmine, frankincense, leather (citrus/floral/incense/leather in all three; named florals and bergamot in both Notino pages), no tiers. ")
UT_NOTES = notes(("Key notes", "Bergamot, Rose, Jasmine, Frankincense, Leather"))
UT_FAM = "Leather · Oriental · Floral"

# ---------------------------------------------------------------- 5 Utopia Leather Diffuser 500ml
item("8435474426452", "The Olphactory Utopia Leather Diffuser 500ml", "31.99", 4, "Diffuser", "500", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Diffuser", "Utopia Leather", "Leather", "Oriental"],
     ("The Olphactory Utopia Leather Diffuser 500ml – Leather Oriental",
      "Shop The Olphactory Utopia Leather Diffuser 500ml, a large leather oriental home fragrance with bergamot, rose, jasmine and incense for spacious rooms."),
     "A refined, statement home fragrance – bright bergamot, rose and jasmine resting on incense and soft leather.",
     "The Olphactory Utopia Leather Diffuser 500ml is a large unisex home fragrance from Ambientair's Spanish The Olphactory range, made for rooms that call for something more sophisticated. "
     "A sparkle of bergamot opens the blend and keeps it lively. "
     "Rose and jasmine bring a smooth floral heart, before frankincense adds a resinous, slightly smoky glow. "
     "Leather is the soul of the scent, giving the room the warm, polished feel of a well-worn armchair – the Utopia name hinting at an idealised, elegant retreat. "
     "The 500ml bottle is sized for large rooms and long use.",
     [UT_NOTES, LARGE_HOW],
     [("Brand", OL), ("Product Name", "Utopia Leather Diffuser"), ("Product Type", "Home fragrance diffuser"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", UT_FAM),
      ("Made In", "Spain"), ("Best For", "Large living rooms, studies and entrance halls – autumn and winter especially")],
     [("Boutique-hotel feel", "leather and incense give a large room a polished, grown-up atmosphere."),
      ("Big 500ml supply", "plenty of fragrance for spacious rooms and months of use."),
      ("Balanced, not heavy", "citrus and florals keep the leather fresh and wearable at home."),
      ("Statement gift", "a generous present for lovers of leather and incense perfumes.")],
     [("Does Utopia Leather smell like a leather sofa?", "It has that warm, supple leather character, but bergamot, rose and jasmine make it feel more like a fine perfume than a raw material."),
      ("Is it suitable for a large room?", "Yes. The 500ml size is intended for bigger spaces such as an open-plan lounge or a wide hallway."),
      ("What other formats come in Utopia Leather?", "The scent is also made as 100ml and 250ml reed diffusers, a 500ml home spray and a 135g candle, so you can layer it around the home.")],
     "needs-review",
     "NEEDS REVIEW: 500ml diffuser size/format not found online (EAN 8435474426452 not found; Notino's only 500ml Utopia is a catalytic lamp refill, EAN 8435474429606 – not ours). Probably reeds like other 500ml range diffusers – please check the pack; no reed instructions given. "
     + UT_SRC + "Supplier form 'Atomiser' not used. Listed as Bath & Body / Reed Diffusers taxonomy. " + SAFE)

# ---------------------------------------------------------------- 6 Utopia Leather Home Spray 500ml
item("8435474426650", "The Olphactory Utopia Leather Home Spray 500ml", "21.99", 1, "Room Spray", "500", "ml", "air-freshener",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Room Spray", "Home Spray", "Utopia Leather", "Leather"],
     ("The Olphactory Utopia Leather Home Spray 500ml – Room Spray",
      "Shop The Olphactory Utopia Leather Home Spray 500ml, an instant leather room scent with bergamot, rose, jasmine and incense. Free UK delivery over £40."),
     "A quick spritz of sophistication – leather and incense brightened by bergamot and florals.",
     "The Olphactory Utopia Leather Home Spray 500ml is a unisex room spray in a large bottle, made to give a space an instant, elegant lift. "
     "Each spray starts fresh with bergamot, then softens into rose and jasmine. "
     "Frankincense and leather follow, leaving a warm, refined trail that turns an everyday room into something more luxurious – the leather the name promises, delivered in seconds. "
     "It is ideal for refreshing a living room before guests arrive or a hallway after a busy day.",
     [UT_NOTES, SPRAY_HOW],
     [("Brand", OL), ("Product Name", "Utopia Leather Home Spray"), ("Product Type", "Home / room spray"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", UT_FAM),
      ("Best For", "A fast refresh before guests arrive – autumn and winter especially")],
     [("Instant atmosphere", "a few sprays bring an elegant leather scent to any room."),
      ("Generous 500ml", "a large bottle for regular use around the home."),
      ("Layer it", "pair it with a Utopia Leather diffuser for a consistent scent with an on-demand boost."),
      ("Refined character", "citrus and florals keep the leather and incense smooth.")],
     [("When should I use a home spray rather than a diffuser?", "Use the spray when you want an immediate burst of fragrance – before visitors, after cooking or in a room you use only occasionally. A diffuser gives a constant background scent."),
      ("Can I spray it on curtains or cushions?", "It is designed to be sprayed into the air, so avoid spraying directly onto fabrics, furniture or polished surfaces."),
      ("Is it a dark, heavy scent?", "No. The leather and incense are lifted by bergamot, rose and jasmine, so it feels warm and polished rather than heavy.")],
     "needs-review",
     "NEEDS REVIEW: EAN 8435474426650 and the Utopia Leather Home Spray 500ml not found at a UK retailer; Centrepoint/Home Centre UAE lists 'Olphactory Spray Leather Home Perfume 500 ml' (home spray, no notes) – assumed same scent line, please check the pack. "
     + UT_SRC + "How to use is general room-spray guidance (no brand instructions found). Listed as Bath & Body / Air Fresheners taxonomy (as e26/e28 home sprays). " + SAFE)

# ---------------------------------------------------------------- 7 Utopia Leather Reed Diffuser 100ml
item("8435474426377", "The Olphactory Utopia Leather Reed Diffuser 100ml", "20.49", 5, "Reed Diffuser", "100", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Utopia Leather", "Leather"],
     ("The Olphactory Utopia Leather Reed Diffuser 100ml – Leather Scent",
      "Shop The Olphactory Utopia Leather Reed Diffuser 100ml, a compact reed diffuser with lemon, bergamot, rose, frankincense and leather for smaller rooms."),
     "A small reed diffuser with a big personality – citrus, rose and frankincense over smooth leather.",
     "The Olphactory Utopia Leather Reed Diffuser 100ml is a compact unisex home fragrance from Ambientair's Spanish The Olphactory range. "
     "It opens with bright lemon and bergamot, a crisp start that keeps the blend from feeling heavy. "
     "Rose and jasmine form an elegant floral centre, while frankincense brings a soft, resinous haze. "
     "Leather anchors the scent with the warm, refined depth the name promises, giving a study or bedroom a cosseting, luxurious feel. "
     "The reeds release the fragrance gradually for a steady, flame-free scent.",
     [UT_NOTES, REED_HOW("Turn the soaked reeds occasionally to increase the intensity.")],
     [("Brand", OL), ("Product Name", "Utopia Leather Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", UT_FAM),
      ("Made In", "Spain"), ("Best For", "Studies, bedrooms and dressing rooms – autumn and winter especially")],
     [("Luxury in a small space", "brings a perfume-like leather scent to a desk, dresser or bedside table."),
      ("Fresh start, warm finish", "citrus opens it up before leather and incense settle in."),
      ("Always on", "reeds give continuous fragrance with no flame or plug."),
      ("Thoughtful gift", "ideal for someone who wears leather or incense perfumes.")],
     [("Is Utopia Leather more masculine or feminine?", "It is unisex. Leather and frankincense give warmth and depth, while rose and jasmine add softness, so it suits any home."),
      ("Is 100ml enough for a living room?", "It works best in smaller rooms. For a large space, the 250ml reed diffuser or the 500ml diffuser is a better match."),
      ("Why does a leather scent open with citrus?", "Lemon and bergamot give a bright first impression that lifts the leather, so the room smells fresh as you walk in rather than smoky or heavy.")],
     "done",
     "Reed diffuser 100ml = Notino UK (The Olphactory Leather Utopia aroma diffuser 100ml, reed; EAN 8435474426377 in image filenames = match; discontinued) + makeup.uk Utopia Leather (citrus, floral, incense, leather; made in Spain; unisex). "
     + UT_SRC + "Lemon only Notino reed (named in opening as part of citrus). Supplier form 'Atomiser' corrected to Reed Diffuser (Notino: reed). " + SAFE)

# ---------------------------------------------------------------- 8 Utopia Leather Reed Diffuser 250ml
item("8435474426414", "The Olphactory Utopia Leather Reed Diffuser 250ml", "23.49", 1, "Reed Diffuser", "250", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Utopia Leather", "Leather", "Oriental"],
     ("The Olphactory Utopia Leather Reed Diffuser 250ml – Leather Oriental",
      "Shop The Olphactory Utopia Leather Reed Diffuser 250ml: leather, frankincense, rose and bergamot in a mid-size reed diffuser. Free UK delivery over £40."),
     "A polished, warm-hearted reed diffuser – leather and frankincense softened by rose, jasmine and bergamot.",
     "The Olphactory Utopia Leather Reed Diffuser 250ml is a mid-size unisex home fragrance from Ambientair's Spanish The Olphactory range, ideal for a living room or larger bedroom. "
     "Bergamot gives the first impression a clean, bright edge. "
     "Jasmine and rose then add a gentle, elegant floral layer, and frankincense brings a warm, resinous glow. "
     "Leather is the signature, lending the room a smooth, sophisticated depth that lingers in the background. "
     "With 250ml of fragrance, it keeps a medium-sized room scented for longer than the 100ml size.",
     [UT_NOTES, REED_HOW("Use more reeds in a bigger room or fewer for a softer scent, and turn them from time to time.")],
     [("Brand", OL), ("Product Name", "Utopia Leather Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", UT_FAM),
      ("Made In", "Spain"), ("Best For", "Living rooms, master bedrooms and studies – autumn and winter")],
     [("The right size for living rooms", "250ml gives enough scent for a medium-sized room."),
      ("Sophisticated warmth", "leather and incense create a calm, elegant mood."),
      ("Adjustable strength", "add or remove reeds to tune the intensity."),
      ("Co-ordinates with the range", "match it with the Utopia Leather candle or home spray.")],
     [("How is the 250ml different from the 100ml?", "It is the same scent with more fragrance oil, so it suits a larger room and lasts longer between replacements."),
      ("Will the leather note feel overpowering?", "Not usually – the reeds release it gradually, and bergamot and florals keep it smooth. Use fewer reeds if you prefer it lighter."),
      ("Which rooms suit Utopia Leather best?", "Its warm, refined character is especially good in a lounge, study or bedroom, particularly in the colder months.")],
     "needs-review",
     "NEEDS REVIEW: 250ml size and EAN 8435474426414 not found online (only the 100ml Utopia reed diffuser is listed at Notino with EAN match) – reed format taken from supplier name + 100ml; please check the pack. "
     + UT_SRC + "Supplier form 'Atomiser' corrected to Reed Diffuser (supplier name + range 100ml is reed). " + SAFE)

# ---------------------------------------------------------------- 9 Utopia Leather Candle 135g
item("8435474426575", "The Olphactory Utopia Leather Scented Candle 135g", "19.49", 4, "Candle", "135", "g", "candle",
     GPC["candle"], [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Utopia Leather", "Leather"],
     ("The Olphactory Utopia Leather Scented Candle 135g – Leather Candle",
      "Shop The Olphactory Utopia Leather Scented Candle 135g, a small leather candle with bergamot, rose, jasmine and frankincense for cosy evenings in."),
     "A petite, glowing candle – soft leather and frankincense with a bright touch of bergamot and florals.",
     "The Olphactory Utopia Leather Scented Candle 135g is a small unisex candle from Ambientair's Spanish The Olphactory range. "
     "When lit, bergamot gives a fresh first impression, followed by a soft floral heart of rose and jasmine. "
     "Frankincense adds a warm, slightly smoky glow that suits candlelight perfectly, and leather sits beneath it all with smooth, refined depth. "
     "Its compact 135g size makes it ideal for a bathroom, bedside or desk, or as an easy gift.",
     [UT_NOTES, CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Utopia Leather Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "135g / 4.8 oz"), ("Gender", "Unisex"), ("Scent Family", UT_FAM),
      ("Made In", "Spain"), ("Best For", "Bath time, bedside reading and quiet evenings – autumn and winter")],
     [("Candlelight and incense", "frankincense and leather feel especially warm in the glow of a flame."),
      ("Compact size", "135g suits smaller rooms and shelves."),
      ("Matches the range", "pairs with the Utopia Leather diffusers and home spray."),
      ("Stocking-filler friendly", "a stylish small gift for leather-scent lovers.")],
     [("Is a 135g candle enough for a large room?", "It is best in smaller rooms. For a big living space, combine it with a Utopia Leather reed diffuser."),
      ("Does it smell smoky?", "Slightly, from the frankincense, but bergamot and florals keep it bright and smooth rather than smoky."),
      ("How do I stop it tunnelling?", "On every burn, let the wax melt right to the edge of the glass before blowing it out, and keep each burn under 4 hours.")],
     "needs-review",
     "NEEDS REVIEW: Utopia Leather candle (any size) and EAN 8435474426575 not found online; wax and burn time unknown – left out. Scent assumed same as the Utopia reed diffuser/refill; please check the pack. "
     + UT_SRC + "Burn guidance = general/range candle care (Brown Thomas Olphactory candle). Listed as Bath & Body / Candles; no target-gender metafield. " + SAFE)

# ---------------------------------------------------------------- 10 Wandering Goji Black Tea Diffuser 100ml
item("8435474415982", "The Olphactory Wandering Goji Black Tea Diffuser 100ml", "20.49", 5, "Reed Diffuser", "100", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Wandering Goji Black Tea", "Fruity", "Floral"],
     ("The Olphactory Wandering Goji Black Tea Diffuser 100ml – Fruity",
      "Shop The Olphactory Wandering Goji Black Tea Diffuser 100ml, a fruity reed diffuser of goji berries, black tea, apple, jasmine and soft vanilla."),
     "A juicy, tea-time reed diffuser – goji berries and black tea with apple, jasmine and soft vanilla.",
     "The Olphactory Wandering Goji Black Tea Diffuser 100ml is a compact unisex reed diffuser from Ambientair's Spanish The Olphactory range. "
     "It opens with the two notes in its name: tart, red goji berries and the brisk, slightly smoky warmth of black tea, brightened by crisp apple. "
     "Jasmine and gardenia then add a creamy floral heart. "
     "As it settles, vanilla and raspberry leave a soft, sweet finish that feels fresh rather than sugary. "
     "The reeds release the alcohol-free oil gradually, so a bedroom or living space stays gently scented.",
     [("Fragrance Notes", kd([("Top", "Apple, Black Tea, Goji Berries"), ("Heart", "Jasmine, Gardenia"), ("Base", "Vanilla, Raspberry")])),
      REED_HOW("After a few hours turn the reeds over and fan them out; invert them about once a week to keep the scent going.")],
     [("Brand", OL), ("Product Name", "Wandering Goji Black Tea Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Floral · Gourmand"),
      ("Made In", "Spain"), ("Best For", "Bedrooms, kitchens and living spaces – spring and summer especially")],
     [("Fruity with a twist", "black tea gives the berry and apple notes a sophisticated, slightly dry edge."),
      ("Soft floral heart", "jasmine and gardenia make it feel elegant rather than candy-sweet."),
      ("Strength you control", "the number of reeds, room size and temperature all tune the intensity."),
      ("Cheerful gift", "an easy-to-love scent for anyone who enjoys fresh, fruity fragrances.")],
     [("What does goji berry smell like?", "Goji gives a bright, slightly tart red-berry note; here it is paired with black tea and apple for a fresh, juicy opening."),
      ("Is it very sweet?", "It has a sweet vanilla and raspberry finish, but black tea and the tart berries keep it balanced and fresh."),
      ("How do I keep it smelling strong?", "Turn the reeds over every week or so. A warmer room will make the scent more noticeable, a larger one will dilute it.")],
     "done",
     "Reed diffuser 100ml = TJ Hughes UK (The Olphactory Wandering Goji Black Tea Reed Diffuser 100ml, SKU 6149406: apple, black tea, goji / jasmine, gardenia / vanilla, raspberry, gourmand; fruity floral; reed use: turn & fan after a few hours, invert weekly; strength depends on reeds/temperature/room size) + Notino UK (Wandering Goji Black Tea reed diffuser 500ml, EAN 8435474425776 – same pyramid incl. creamy accord; Fruity) + makeup.uk (Wandering Goji Black Tea 100/250ml diffuser sticks, goji + black tea, alcohol-free, made in Spain, unisex). "
     "Pyramid agreed by TJ Hughes + Notino (gourmand / creamy accord left out). EAN 8435474415982 not found online. Title keeps supplier 'Diffuser'; supplier form 'Atomiser' corrected to Reed Diffuser (all sources reed). " + SAFE)


write_outputs(OUT)
