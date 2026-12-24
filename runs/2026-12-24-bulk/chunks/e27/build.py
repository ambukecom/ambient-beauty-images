import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e27"
OL = "The Olphactory"
CAT = "Bath & Body"   # precedent (12/13 b4 candles, 12/23 c13 diffusers, d26 candles): home fragrance listed under Bath & Body

# runtime additions (reported in result.json)
GPC["home-fragrance"] = 592   # Google: Home & Garden > Decor > Home Fragrances (as c13)

def item(bc, title, price, qty, form, size, unit, cat, gpc, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name=CAT, bc=bc, title=title, vendor=OL, type=CAT, gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf={},
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*pairs): return ("Fragrance Notes", kd(list(pairs)))

REED_HOW = lambda extra: how("Remove the stopper and place the reeds in the bottle.",
                             "Give the reeds a few hours to soak up the fragrance before the scent starts to fill the room.",
                             extra,
                             "Stand it on a stable, protected surface away from direct sunlight and heat.",
                             "Keep out of reach of children and pets; avoid contact with skin and eyes, and check the label for allergy information.")
CANDLE_HOW = how("On each burn, let the wax melt across the whole surface so the candle burns evenly without tunnelling.",
                 "Trim the wick regularly and do not burn for more than 4 hours at a time.",
                 "Never leave a burning candle unattended; place it on a heat-resistant surface away from draughts and anything flammable.",
                 "Keep out of reach of children and pets and do not burn it right down to the very end.")

# ---------------------------------------------------------------- 1 Cedar Oud Reed Diffuser 250ml
item("8435474423611", "The Olphactory Cedar Oud Reed Diffuser 250ml", "23.49", 1, "Reed Diffuser", "250", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Cedar & Oud", "Woody", "Oriental"],
     ("The Olphactory Cedar Oud Reed Diffuser 250ml – Woody Oriental",
      "Shop The Olphactory Cedar Oud Reed Diffuser 250ml. A warm woody oriental home scent of cedar, oud, clove and amber. Free UK delivery over £40."),
     "A warm, spiced woody scent for the home – dry cedar and deep oud wrapped in clove, cinnamon and amber.",
     "The Olphactory Cedar Oud Reed Diffuser 250ml is a unisex home fragrance from Ambientair's Spanish The Olphactory range, made to bring a cosy, enveloping mood to a room. "
     "Spice comes through first, with clove and cinnamon giving the air a gentle warmth. "
     "Cedar then lends a dry, polished woodiness, while amber and patchouli round it out with a soft, resinous depth. "
     "Oud is the anchor of the blend, adding the dark, smoky richness the name promises without the scent ever feeling heavy. "
     "Rattan reeds draw the fragrance up from the bottle and release it steadily, so the room stays scented with no flame or plug needed.",
     [notes(("Key notes", "Cedar, Oud, Clove, Cinnamon, Amber, Patchouli")),
      REED_HOW("Use more reeds for a stronger scent or fewer for a softer one, and turn them every few days to refresh it.")],
     [("Brand", OL), ("Product Name", "Cedar Oud Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Woody · Oriental · Spicy"),
      ("Made In", "Spain"), ("Best For", "Living rooms, studies and hallways – especially autumn and winter")],
     [("Grown-up warmth", "oud and cedar give a room the feel of a calm, wood-panelled retreat."),
      ("Set-and-forget fragrance", "a steady, flame-free scent that needs nothing more than an occasional turn of the reeds."),
      ("Strength you control", "add or remove reeds to suit a small study or an open-plan lounge."),
      ("A considered gift", "a stylish choice for anyone who loves rich, woody perfumes and wants that mood at home.")],
     [("Does Cedar Oud smell smoky?", "Gently. Oud gives the blend a dark, slightly smoky depth, but clove, cinnamon and amber keep it warm and rounded rather than sharp."),
      ("Which room suits a 250ml diffuser?", "It is a good size for a living room, hallway or bedroom. In a larger space use all the reeds; in a small room a few are enough."),
      ("Is there a matching candle?", "Yes, The Olphactory also makes Cedar Oud as a 360g scented candle, so you can pair flame-free fragrance in one room with candlelight in another.")],
     "done",
     "Reed diffuser 250ml = TJ Hughes UK (The Olphactory Cedar & Oud Reed Diffuser 250ml, SKU 5944644) + Centrepoint/Home Centre UAE (Olphactory Cedar and Oud Diffuser 250ml, natural reeds) + makeup.uk (Ambientair The Olphactory Mikado Cedar & Oud, rattan sticks, made in Spain, unisex). "
     "Notes: cedar, oud, clove = all three; cinnamon, amber, patchouli = TJ Hughes + makeup.uk. Tiers disagree between sources (TJ: cloves/cinnamon top, cedar/amber/patchouli heart, oud/musk/sandalwood base; makeup.uk has lemon/apple/basil top), so only agreed notes listed, without tiers. "
     "Woody oriental = makeup.uk + TJ Hughes (candle page). EAN 8435474423611 not found online. Duration ('up to four months') only on makeup.uk – left out. Supplier form 'Room Spray' corrected to reed diffuser. "
     "Supplier category Fragrance; listed as Bath & Body / Reed Diffusers taxonomy like earlier home fragrance drafts. No Safety Gate alert/recall found. Unisex = supplier + makeup.uk.")

# ---------------------------------------------------------------- 2 Cedar Oud Candle 360g
item("8435474425363", "The Olphactory Cedar Oud Scented Candle 360g", "21.99", 1, "Candle", "360", "g", "candle",
     GPC["candle"], [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Cedar & Oud", "Woody"],
     ("The Olphactory Cedar Oud Scented Candle 360g – Woody Oriental",
      "Shop The Olphactory Cedar Oud Scented Candle 360g, a large woody oriental candle with cedar, oud, cinnamon and clove for long, cosy evenings in."),
     "A glowing, fireside-style candle – smoky oud and cedar warmed by cinnamon, clove and soft amber.",
     "The Olphactory Cedar Oud Scented Candle 360g is a generous unisex candle from Ambientair's Spanish The Olphactory home fragrance range. "
     "As the wax warms, clove and cinnamon rise first and give the room an inviting, spiced glow. "
     "Cedar follows with a clean, dry woodiness, softened by amber and earthy patchouli. "
     "Oud sits underneath it all, bringing the deep, resinous character the name suggests and leaving the room with a rich, lingering warmth once the flame is out. "
     "Its large 360g size makes it a candle for long, unhurried evenings rather than a quick burn.",
     [notes(("Key notes", "Cedar, Oud, Clove, Cinnamon, Amber, Patchouli")), CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Cedar Oud Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "360g / 12.7 oz"), ("Gender", "Unisex"), ("Scent Family", "Woody · Oriental · Spicy"),
      ("Made In", "Spain"), ("Best For", "Evenings in, dinner parties and the festive season – autumn and winter")],
     [("Instant cosiness", "spice and smoky woods turn a living room into a warm winter hideaway."),
      ("Big 360g candle", "plenty of wax for many evenings of candlelight."),
      ("Rich, not sweet", "a woody, resinous blend for those who prefer depth over sugary candle scents."),
      ("Easy to gift", "a handsome present for oud lovers, housewarmings or Christmas.")],
     [("What does the Cedar Oud candle smell like?", "Warm and woody: a spiced opening of clove and cinnamon, then dry cedar and amber, settling on a deep, slightly smoky oud."),
      ("How do I get the best burn from a 360g candle?", "Let the wax melt right across the surface every time you light it, trim the wick and keep each burn to a maximum of 4 hours. This keeps it burning evenly to the end."),
      ("Can I use it alongside the Cedar Oud diffuser?", "Yes. The same scent is made as a 250ml reed diffuser, so you can keep the fragrance constant in a hallway and light the candle in the evening.")],
     "done",
     "Candle 360g = TJ Hughes UK (The Olphactory Cedar & Oud Scented Candle 360g, SKU 5944576, woody/oriental) + supplier name. Notes: TJ Hughes candle (cloves, cinnamon, spices / cedar, amber, patchouli / oud, musk, sandalwood) vs makeup.uk Cedar & Oud candle (200g Craft line: lemon, green apple, basil / cedar, clove, cinnamon / amber, patchouli) and Centrepoint Cedar & Oud diffuser (cedar, oud, cloves) – only agreed notes listed, no tiers. "
     "Woody oriental = TJ Hughes + makeup.uk. Made in Spain = makeup.uk + makeupstore (Ambientair). Wax type, wicks and burn time not confirmed for the 360g size – left out (makeup.uk 200g says vegetable wax, ~40h). Burn guidance (melt pool, 4h max, safety) = Notino The Olphactory candles (same range). "
     "EAN 8435474425363 not found online. Supplier category Fragrance; listed as Bath & Body / Candles like earlier candle drafts; no target-gender metafield. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 3 Cottagecore Fig Diffuser 500ml
item("8435474428463", "The Olphactory Cottagecore Fig Diffuser 500ml", "31.99", 1, "Diffuser", "500", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Diffuser", "Cottagecore", "Fig", "Fruity"],
     ("The Olphactory Cottagecore Fig Diffuser 500ml – Fig Home Fragrance",
      "Shop The Olphactory Cottagecore Fig Diffuser 500ml, a large home fragrance diffuser with a fresh, fruity fig scent for relaxed country-style rooms."),
     "A big, easy-going home fragrance – ripe fig with a relaxed, countryside feel.",
     "The Olphactory Cottagecore Fig Diffuser 500ml is a large unisex home fragrance from Ambientair's Spanish The Olphactory range, inspired by the slow, cosy mood of a cottage afternoon. "
     "Fig is the heart of the scent, giving it a soft, fruity and gently green character that feels natural rather than sugary. "
     "The Cottagecore name sets the tone: it is designed to make a home feel calm, lived-in and welcoming. "
     "With 500ml in the bottle, it is made to keep scenting a space for a long time.",
     [how("Open the bottle and set it up as shown on the pack.",
          "Keep it on a stable, protected surface away from direct sunlight and heat.",
          "Keep out of reach of children and pets; avoid contact with skin and eyes, and check the label for allergy information.")],
     [("Brand", OL), ("Product Name", "Cottagecore Fig Diffuser"), ("Product Type", "Home fragrance diffuser"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Green"),
      ("Made In", "Spain"), ("Best For", "Living rooms, kitchens and open-plan spaces – all year round")],
     [("Generous 500ml", "a large bottle for big rooms or anyone who wants a long-lasting supply."),
      ("Country calm", "a relaxed fig scent that gives a room an unfussy, cottage-style warmth."),
      ("Fruity without being sweet", "fig brings a soft, natural fruitiness that suits everyday living spaces."),
      ("Part of a scent family", "the Cottagecore Fig scent is also made as a 100ml reed diffuser and a 360g candle.")],
     [("What does Cottagecore Fig smell like?", "It is a fig-led fragrance with a soft, fruity and slightly green feel – relaxed and homely rather than sharp or perfumey."),
      ("Is the 500ml size good for large rooms?", "Yes. The bigger volume makes it a good choice for open-plan spaces, or simply for longer use before you need a replacement."),
      ("Are there other Cottagecore Fig products?", "Yes, The Olphactory also offers this scent as a 100ml reed diffuser and a 360g scented candle, so you can carry it through the home.")],
     "needs-review",
     "NEEDS REVIEW: format not confirmed – TJ Hughes lists 'The Olphactory Cottagecore Fig Diffuser 500ml' (SKU 6149208, green family) without saying reed diffuser; Notino sells a 500ml Cottagecore Fig catalytic lamp refill (different product, no EAN shown). The range's Breathe Oxygen Diffuser 500ml at TJ Hughes is a reed diffuser, so probably reeds – please check the pack. "
     "Notes only from TJ Hughes (eucalyptus, fig, candied orange / freesia, violet, tobacco / sandalwood, vanilla); Notino confirms fig + fruity family only, so the description names fig only and gives no reed instructions. "
     "EAN 8435474428463 not found online. Supplier form 'Room Spray' not used. Listed as Bath & Body / Reed Diffusers taxonomy. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 4 Cottagecore Fig Reed Diffuser 100ml
item("8435474428524", "The Olphactory Cottagecore Fig Reed Diffuser 100ml", "20.49", 1, "Reed Diffuser", "100", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Cottagecore", "Fig"],
     ("The Olphactory Cottagecore Fig Reed Diffuser 100ml – Fig Scent",
      "Shop The Olphactory Cottagecore Fig Reed Diffuser 100ml: a compact reed diffuser with a soft, fruity fig scent for bedrooms, desks and small rooms."),
     "A small, soothing reed diffuser – soft fig with the gentle charm of a country cottage.",
     "The Olphactory Cottagecore Fig Reed Diffuser 100ml is a compact unisex home fragrance from Ambientair's Spanish The Olphactory range. "
     "Its scent centres on fig, which gives the air a mellow fruitiness with a light green edge. "
     "True to the Cottagecore name, the mood is unhurried and comforting – the kind of fragrance that makes a bedroom or bathroom feel like a quiet retreat. "
     "The reeds draw the fragrance up from the bottle and release it slowly, so the scent stays subtle and continuous.",
     [REED_HOW("Turn the reeds every few days to refresh the fragrance; fewer reeds give a lighter scent.")],
     [("Brand", OL), ("Product Name", "Cottagecore Fig Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Green"),
      ("Made In", "Spain"), ("Best For", "Bedrooms, bathrooms, desks and other small spaces – all year round")],
     [("Perfect for small spaces", "the 100ml size scents a bedroom, bathroom or home office without overwhelming it."),
      ("Soft and natural", "a gentle fig character that feels fresh and homely."),
      ("No flame needed", "fragrance around the clock with just an occasional turn of the reeds."),
      ("A sweet little gift", "an easy present for a friend who loves relaxed, country-style interiors.")],
     [("Is the 100ml diffuser strong enough for a living room?", "It is best in smaller rooms. For a large living area, the 500ml Cottagecore Fig diffuser is the better choice."),
      ("How do I keep the scent going?", "Turn the reeds every few days – the freshly soaked ends release a burst of fragrance."),
      ("Does it smell like fresh figs?", "Fig is the main note, giving a soft, fruity and slightly green scent rather than a sugary, jammy one.")],
     "needs-review",
     "NEEDS REVIEW: product page found only at TJ Hughes UK (The Olphactory Cottagecore Fig Reed Diffuser 100ml, SKU 6149161: eucalyptus, figs, citrus orange / wild flowers, tobacco / sandalwood, vanilla). "
     "Second source (Notino: Cottagecore Fig candle 200g + catalytic refill 500ml) confirms only fig + fruity family, so the description names fig only. EAN 8435474428524 not found online. "
     "Reed use (turn reeds, away from sun/heat) = TJ Hughes; safety = Notino/makeupstore range pages. Supplier form 'Room Spray' corrected to reed diffuser. Listed as Bath & Body / Reed Diffusers taxonomy. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 5 Cottagecore Fig Candle 360g
item("8435474428586", "The Olphactory Cottagecore Fig Scented Candle 360g", "21.99", 3, "Candle", "360", "g", "candle",
     GPC["candle"], [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Cottagecore", "Fig"],
     ("The Olphactory Cottagecore Fig Scented Candle 360g – Fig Candle",
      "Shop The Olphactory Cottagecore Fig Scented Candle 360g, a large fig candle with a soft, fruity scent for calm evenings. Free UK delivery over £40."),
     "A large, comforting candle – mellow fig and a warm glow for slow, golden evenings.",
     "The Olphactory Cottagecore Fig Scented Candle 360g is a generous unisex candle from Ambientair's Spanish The Olphactory range, made to help a room feel calm and relaxed. "
     "Once lit, fig fills the space with a soft, fruity sweetness balanced by a fresh, green note. "
     "The Cottagecore name captures its spirit: a cosy corner, a slow afternoon and the soft light of a candle on the table. "
     "At 360g, there is plenty of candle to enjoy over many evenings.",
     [CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Cottagecore Fig Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "360g / 12.7 oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Green"),
      ("Made In", "Spain"), ("Best For", "Relaxing evenings, reading corners and dinner tables – all year round")],
     [("Made for unwinding", "a gentle fig scent and soft candlelight for winding down at the end of the day."),
      ("Long-lasting 360g", "a large candle that keeps giving, evening after evening."),
      ("Fresh-fruity balance", "fig with a green edge keeps it light enough for any season."),
      ("Gift-ready charm", "a lovely present for anyone drawn to cosy, cottage-style living.")],
     [("Is the Cottagecore Fig candle very sweet?", "No. Fig gives a soft, fruity sweetness, but its green side keeps the scent fresh and natural."),
      ("Why should the first burn be long enough to melt the whole surface?", "Letting the wax melt right to the edge stops the candle tunnelling, so it burns evenly and you get the most from all 360g."),
      ("Is there a flame-free version?", "Yes, the Cottagecore Fig scent also comes as a 100ml reed diffuser and a 500ml diffuser.")],
     "needs-review",
     "NEEDS REVIEW: 360g candle found only at TJ Hughes UK (SKU 5944484: eucalyptus, fig, candied orange / floral notes, freesia, tobacco, violet / sandalwood, vanilla; Green family; vegetable wax + essential oils). "
     "Notino has the Cottagecore Fig candle only in 200g (fig, fruity, vegetable wax, 1 cotton wick, discontinued), so only fig confirmed by 2 sources – description names fig only; wax not stated. "
     "Burn guidance = Notino range candle pages. EAN 8435474428586 not found online. Listed as Bath & Body / Candles; no target-gender metafield. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 6 Forever Citrus Shades Diffuser 500ml
item("8435474428487", "The Olphactory Forever Citrus Shades Diffuser 500ml", "31.99", 3, "Diffuser", "500", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Diffuser", "Forever Citrus & Shades", "Citrus", "Fresh"],
     ("The Olphactory Forever Citrus Shades Diffuser 500ml – Citrus",
      "Shop The Olphactory Forever Citrus Shades Diffuser 500ml, a large citrus home fragrance diffuser with a bright, fresh scent. Free UK delivery over £40."),
     "A bright, sunny home fragrance – sparkling citrus in a large 500ml bottle.",
     "The Olphactory Forever Citrus Shades Diffuser 500ml is a large unisex home fragrance from Ambientair's Spanish The Olphactory range. "
     "Its character is fresh and citrusy, built to bring light and energy to a room. "
     "The 'Shades' of the name hint at the play between that bright citrus and a softer, warmer side that keeps it from feeling sharp. "
     "The big 500ml format is made for generous, long-term use in larger spaces.",
     [how("Open the bottle and set it up as shown on the pack.",
          "Keep it on a stable, protected surface away from direct sunlight and heat.",
          "Keep out of reach of children and pets; avoid contact with skin and eyes, and check the label for allergy information.")],
     [("Brand", OL), ("Product Name", "Forever Citrus Shades Diffuser"), ("Product Type", "Home fragrance diffuser"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Fresh"),
      ("Made In", "Spain"), ("Best For", "Kitchens, open-plan living areas and entrances – spring and summer especially")],
     [("Wake up a room", "fresh citrus gives kitchens and hallways a clean, cheerful lift."),
      ("Big-space size", "500ml for larger rooms and long-lasting use."),
      ("Light and easy", "a fresh scent that suits almost any home and any time of day."),
      ("Matches the range", "Forever Citrus Shades also comes as 100ml and 250ml reed diffusers and a 135g candle.")],
     [("What does Forever Citrus Shades smell like?", "Bright and fresh, with citrus leading the way and a softer, warmer side underneath so it stays smooth rather than sharp."),
      ("Where works best for a citrus diffuser?", "Kitchens, entrances and open-plan living spaces, where a clean, uplifting scent is most welcome."),
      ("Which size should I choose?", "The 500ml suits big rooms or long use; the 100ml and 250ml reed diffusers are better for smaller rooms.")],
     "needs-review",
     "NEEDS REVIEW: format not confirmed – TJ Hughes lists 'The Olphactory Forever Citrus & Shades Diffuser 500ml' (SKU 6149185) without saying reed diffuser; its scent text (grapefruit, orange peel, green leaves, spices / rose, jasmine / cedar, sandalwood, patchouli, amber) matches TJ's 135g candle copy but differs from TJ's reed diffuser copy (citrus accords / floral, green / amber, light woods, musk). "
     "Notino (reed diffuser 250ml, candle 360g) confirms citrus/fresh only, so description is kept to citrus. Range's Breathe Oxygen 500ml at TJ Hughes is a reed diffuser – probably reeds, please check. "
     "EAN 8435474428487 not found online. Supplier form 'Room Spray' not used. Listed as Bath & Body / Reed Diffusers taxonomy. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 7 Forever Citrus Shades Reed Diffuser 100ml
item("8435474428548", "The Olphactory Forever Citrus Shades Reed Diffuser 100ml", "20.49", 5, "Reed Diffuser", "100", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Forever Citrus & Shades", "Citrus"],
     ("The Olphactory Forever Citrus Shades Reed Diffuser 100ml – Citrus",
      "Shop The Olphactory Forever Citrus Shades Reed Diffuser 100ml: a small citrus reed diffuser that brings a fresh, uplifting scent to compact rooms."),
     "A fresh little pick-me-up – zesty citrus quietly scenting a small room.",
     "The Olphactory Forever Citrus Shades Reed Diffuser 100ml is a compact unisex reed diffuser from Ambientair's Spanish The Olphactory range. "
     "It has a clean, citrus character that freshens the air and gives a space a bright, awake feeling. "
     "The citrus is softened underneath, so the scent stays gentle and pleasant to live with rather than sharp. "
     "Reeds draw the fragrance up from the bottle and release it steadily, making it an easy, flame-free way to keep a bathroom, desk or bedroom smelling fresh.",
     [REED_HOW("Flip the reeds now and then to keep the scent lively; use fewer for a softer effect.")],
     [("Brand", OL), ("Product Name", "Forever Citrus Shades Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Fresh"),
      ("Made In", "Spain"), ("Best For", "Bathrooms, home offices and entryways – all year round")],
     [("Freshness on your desk", "a small bottle that keeps a workspace or bathroom smelling clean."),
      ("Gentle, not sharp", "bright citrus with a softer finish that is easy to live with every day."),
      ("Zero effort", "no flame, no plug – just an occasional flip of the reeds."),
      ("Little gift, big lift", "a cheerful stocking filler or thank-you present.")],
     [("Is it good for a bathroom?", "Yes. A fresh citrus scent is a natural fit for bathrooms, and the 100ml size suits smaller rooms."),
      ("How long does the scent take to start?", "Give the reeds a few hours to soak up the fragrance, then the scent starts to diffuse into the room."),
      ("What is the difference between the 100ml and 250ml?", "The scent is the same; the 250ml holds more fragrance, so it suits a bigger room or lasts longer.")],
     "needs-review",
     "NEEDS REVIEW: 100ml = TJ Hughes UK (The Olphactory Forever Citrus & Shades Reed Diffuser 100ml, SKU 6149147: citrus accords / soft floral & green nuances / amber, light woods, musk; use = remove stopper, place reeds, flip occasionally, away from sun/heat). "
     "Notino FR confirms the same scent as a reed diffuser (250ml, EAN 8435474428517 in image path) with citrus/fresh only; full pyramid only from TJ Hughes, so description kept to citrus with a 'softer' finish. "
     "EAN 8435474428548 not found online. Supplier form 'Room Spray' corrected to reed diffuser. Listed as Bath & Body / Reed Diffusers taxonomy. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 8 Forever Citrus Shades Reed Diffuser 250ml
item("8435474428517", "The Olphactory Forever Citrus Shades Reed Diffuser 250ml", "23.49", 5, "Reed Diffuser", "250", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Forever Citrus & Shades", "Citrus", "Fresh"],
     ("The Olphactory Forever Citrus Shades Reed Diffuser 250ml – Citrus",
      "Shop The Olphactory Forever Citrus Shades Reed Diffuser 250ml, a fresh citrus reed diffuser for living rooms and kitchens. Free UK delivery over £40."),
     "Sunshine for the home – a fresh, citrus reed diffuser sized for everyday living spaces.",
     "The Olphactory Forever Citrus Shades Reed Diffuser 250ml is a unisex reed diffuser from Ambientair's Spanish The Olphactory range, designed to fill a room with a delicate, uplifting fragrance. "
     "The scent is led by fresh, hesperidic citrus that brightens the air the moment you walk in. "
     "Beneath the zest it has a calmer, softer side – the 'shades' to the citrus light – so the room feels fresh and relaxed rather than sharp. "
     "The 250ml bottle is a comfortable size for a living room or kitchen, and the reeds let you set the strength you like.",
     [REED_HOW("Turn the reeds from time to time to strengthen the scent; remove a few for a lighter fragrance.")],
     [("Brand", OL), ("Product Name", "Forever Citrus Shades Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Fresh"),
      ("Made In", "Spain"), ("Best For", "Living rooms, kitchens and hallways – spring and summer especially")],
     [("Bright and welcoming", "a fresh citrus scent that makes a hallway or kitchen feel clean and inviting."),
      ("Everyday size", "250ml suits a medium room and keeps going for a good while."),
      ("Decorative too", "a simple bottle designed to sit nicely on a shelf or side table."),
      ("Easy crowd-pleaser", "a fresh, uncomplicated scent that makes a safe housewarming gift.")],
     [("Will it make my kitchen smell fresher?", "Yes. Its clean citrus character is ideal for kitchens and living areas where you want a bright, fresh feel."),
      ("How do I make the scent stronger?", "Turn the reeds more often or add more reeds to the bottle; for a lighter scent, use fewer."),
      ("Is there a candle in the same scent?", "Yes, Forever Citrus Shades is also made as a 135g scented candle.")],
     "needs-review",
     "NEEDS REVIEW (notes): EAN 8435474428517 = Notino FR (Ambientair The Olphactory Citrus & Shades Forever reed diffuser 250ml, EAN in image path; citrus/hesperidic, fresh, 'delicate fragrance', decorative design, turn reeds) + TJ Hughes UK (Forever Citrus & Shades Reed Diffuser 250ml, SKU 6149178: citrus accords / floral, green notes / amber, light woods, musk). "
     "Pyramid only from TJ Hughes, so description kept to citrus with a softer finish. Supplier form 'Room Spray' corrected to reed diffuser. Listed as Bath & Body / Reed Diffusers taxonomy. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 9 Forever Citrus Shades Candle 135g
item("8435474428661", "The Olphactory Forever Citrus Shades Scented Candle 135g", "19.49", 1, "Candle", "135", "g", "candle",
     GPC["candle"], [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Forever Citrus & Shades", "Citrus"],
     ("The Olphactory Forever Citrus Shades Scented Candle 135g – Citrus",
      "Shop The Olphactory Forever Citrus Shades Scented Candle 135g, a petite citrus candle with a bright, fresh scent. Free UK delivery over £40."),
     "A petite, sunny candle – fresh citrus and a soft glow for smaller rooms.",
     "The Olphactory Forever Citrus Shades Scented Candle 135g is a compact unisex candle from Ambientair's Spanish The Olphactory range. "
     "Lit, it releases a fresh citrus fragrance that brightens the room and lifts the mood. "
     "As the wax warms, the scent softens into a gentler, warmer side – the play of light and shade the name refers to. "
     "Its small 135g size makes it ideal for a bathroom, bedside table or desk, or for trying the scent before choosing a diffuser.",
     [CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Forever Citrus Shades Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "135g / 4.8 oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Fresh"),
      ("Made In", "Spain"), ("Best For", "Bathrooms, bedrooms and small spaces – spring and summer especially")],
     [("Small but bright", "a compact candle that suits smaller rooms perfectly."),
      ("Fresh mood", "citrus is a natural choice for a morning bath or a tidy, fresh-feeling room."),
      ("Try the scent", "an easy way to discover Forever Citrus Shades before choosing a reed diffuser."),
      ("Thoughtful little gift", "a neat stocking filler or add-on to a bigger present.")],
     [("Is a 135g candle enough for a living room?", "It is best in smaller spaces such as bathrooms and bedrooms; for a large living room, a reed diffuser in the same scent works well alongside it."),
      ("Is it a sharp, lemony scent?", "It is fresh and citrusy, but it softens as it burns, so it feels bright rather than sharp."),
      ("How can I make it burn evenly?", "Let the whole top layer melt each time, keep the wick trimmed and burn for no more than 4 hours at once.")],
     "needs-review",
     "NEEDS REVIEW: 135g candle found only at TJ Hughes UK (SKU 6149123: grapefruit, orange peel, green leaves, light spices / roses, jasmine / cedarwood, sandalwood, patchouli, amber; suits smaller spaces). "
     "Notino has the Forever Citrus & Shades candle only in 360g (citrus, fresh, vegetable wax, 2 cotton wicks), so only citrus confirmed by 2 sources – description kept to citrus. "
     "Burn guidance = Notino range candle pages. EAN 8435474428661 not found online. Listed as Bath & Body / Candles; no target-gender metafield. No Safety Gate alert/recall found. Unisex = supplier.")

# ---------------------------------------------------------------- 10 Further Verbena Diffuser 500ml
item("8435474425851", "The Olphactory Further Verbena Diffuser 500ml", "31.99", 3, "Diffuser", "500", "ml", "reed-diffuser",
     GPC["home-fragrance"], [OL, "Unisex", CAT, "Home Fragrance", "Diffuser", "Further Verbena", "Verbena", "Citrus"],
     ("The Olphactory Further Verbena Diffuser 500ml – Citrus Floral",
      "Shop The Olphactory Further Verbena Diffuser 500ml, a large citrus floral home fragrance with lemon, verbena and orange. Free UK delivery over £40."),
     "A sparkling, sunlit home fragrance – lemony verbena, bright fruits and a soft floral touch.",
     "The Olphactory Further Verbena Diffuser 500ml is a large unisex home fragrance from Ambientair's Spanish The Olphactory range. "
     "It opens with a burst of lemon and juicy citrus fruits, giving the room an instantly fresh, clean feel. "
     "A light floral heart follows, with a touch of orange adding warmth and roundness. "
     "Verbena gives the scent its name and its lemony-green sparkle, so the room feels crisp and airy rather than heavy. "
     "The generous 500ml size is made for larger spaces and long use.",
     [notes(("Key notes", "Lemon, Citrus Fruits, Flowers, Orange")),
      how("Open the bottle and set it up as shown on the pack.",
          "Keep it on a stable, protected surface away from direct sunlight and heat.",
          "Keep out of reach of children and pets; avoid contact with skin and eyes, and check the label for allergy information.")],
     [("Brand", OL), ("Product Name", "Further Verbena Diffuser"), ("Product Type", "Home fragrance diffuser"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Floral · Fresh"),
      ("Made In", "Spain"), ("Best For", "Kitchens, bathrooms and sunny living spaces – spring and summer especially")],
     [("Crisp and clean", "lemony verbena keeps rooms feeling fresh and airy."),
      ("Large 500ml", "plenty of fragrance for big rooms or long-term use."),
      ("Softened by flowers", "a gentle floral heart and orange keep the citrus smooth rather than sharp."),
      ("Fits any home", "a bright, universal scent that suits most interiors and tastes.")],
     [("What does Further Verbena smell like?", "Fresh and sparkling: lemon and citrus fruits first, then a light floral heart with a warm touch of orange."),
      ("Is verbena a citrus scent?", "Verbena has a naturally lemony, green freshness, so it sits comfortably alongside citrus notes and gives this blend its crisp character."),
      ("Is there a smaller Further Verbena diffuser?", "Yes, The Olphactory also makes Further Verbena as a 100ml reed diffuser for smaller rooms.")],
     "needs-review",
     "NEEDS REVIEW: format not confirmed – TJ Hughes lists 'The Olphactory Further Verbena Diffuser 500ml' (SKU 6149277: lemon, bright fruits / floral & fruity / exotic orange / velvet musk) without saying reed diffuser; Notino's 500ml Further Verbena is a catalytic lamp refill (EAN 8435474429569, not ours) and the 500ml room spray is EAN 8435474418495 (not ours). Probably reeds like the range's Breathe Oxygen 500ml – please check the pack. "
     "Notes lemon, citrus fruits, flowers, orange = TJ Hughes 500ml + Notino Further Verbena (catalytic refill + 100ml aroma diffuser EAN 8435474410048: lemon, citrus fruit, fresh notes, orange; citrus floral). Musk only TJ – left out. "
     "Note: TJ Hughes' 100ml reed diffuser page gives a different pyramid (verbena, lemon zest / green tea, basil / musk, light woods). Verbena = name + makeupstore + Notino. EAN 8435474425851 not found online. Supplier form 'Atomiser' not used. Listed as Bath & Body / Reed Diffusers taxonomy. No Safety Gate alert/recall found. Unisex = supplier.")

write_outputs(OUT)
