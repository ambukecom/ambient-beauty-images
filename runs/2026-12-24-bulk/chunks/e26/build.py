import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e26"

# runtime additions (reported in result.json)
TAXON["air-freshener"] = "hg-3-40-1"   # Home & Garden > Decor > Home Fragrances > Air Fresheners (taxonomy childrenOf hg-3-40) – for the home spray
GPC["home-fragrance"] = 592             # Google: Home & Garden > Decor > Home Fragrances (tip in brief)

OL = "The Olphactory"
CAT = "Bath & Body"   # precedent 12/13 b4, 23/12 c13 + d26: home fragrance (candles, reed diffusers) listed under Bath & Body; supplier category Fragrance

def item(bc, title, price, qty, form, size, unit, cat, gpc, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name=CAT, bc=bc, title=title, vendor=OL, type=CAT, gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf={},
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*rows): return ("Fragrance Notes", kd(list(rows)))

REED_HOW = how("Remove the cap and place the rattan reeds in the bottle.",
               "Leave them for a few hours to soak up the fragrance, then turn them over to start the scent flowing.",
               "Turn the reeds from time to time to refresh the fragrance; use more reeds for a stronger scent and fewer for a softer one.",
               "Keep away from direct sunlight, heat, children and pets, and protect furniture from drips.")
CANDLE_HOW = how("Trim the wick before each use.",
                 "On the first burn, let the wax melt right across the surface so it burns evenly afterwards.",
                 "Burn on a heat-resistant surface away from draughts and anything flammable, and never leave it unattended.",
                 "Keep out of reach of children and pets.")
SRC = "Identity: TJ Hughes UK product page shows EAN {bc} with this exact name and size. "
FAM_OC = "Oriental · Citrus · Gourmand"
OC_NOTES = notes(("Top", "Lime, Lemon"), ("Heart", "Rose, Cinnamon, Orange, Mint"), ("Base", "Vanilla, Gourmand Notes"))
OC_SRC = ("Notes lime, lemon / rose, cinnamon, orange, mint / vanilla, gourmand = TJ Hughes (100ml, 250ml, 500ml diffusers + 500ml home spray pages, identical) + makeup.uk Ambientair The Olphactory Mikado Bright Orange & Cinnamon page. "
          "Oriental family = makeup.uk ('Oriental – Citrus') + TJ Hughes 250ml ('Oriental OLPHACTORY FAMILY'). Spanish brand Ambientair = TJ Hughes + makeup.uk (made in Spain). 'Several weeks' of scent = makeup.uk + TJ Hughes 250ml ('for weeks'). "
          "No EU Safety Gate / UK recall found. Listed as Bath & Body like earlier home fragrance (supplier category Fragrance); supplier gender Unisex kept.")
BR_NOTES = notes(("Top", "Marine Notes, Bergamot"), ("Heart", "Anise, Spices, Ozonic Notes, Lily of the Valley"), ("Base", "Moss, Cedarwood, Sandalwood, Vetiver"))
BR_SRC = ("Notes marine/sea, bergamot / anise, spices, ozone, lily of the valley / moss, cedar, sandalwood, vetiver = TJ Hughes 500ml page + makeup.uk Ambientair The Olphactory Mikado Breathe Oxygen page (identical pyramid). "
          "Fresh aromatic family = makeup.uk ('Fresh – Aromatic') + TJ Hughes ('classic aromatic'). Spanish brand Ambientair = makeup.uk (made in Spain) + TJ Hughes Olphactory pages. "
          "No EU Safety Gate / UK recall found. Listed as Bath & Body like earlier home fragrance (supplier category Fragrance); supplier gender Unisex kept.")
CO_SRC = ("NEEDS REVIEW – note tiers: TJ Hughes (500ml + 100ml pages, identical text) gives Top cloves, cinnamon, spices / Middle cedar, amber, patchouli / Base oud, musk, sandalwood, but its own text and makeup.uk (Mikado Cedar & Oud) describe a lemon, green apple and basil opening, "
          "then clove, cedar and cinnamon, with amber and patchouli. Listing shows only notes both sources name (lemon, green apple, basil, clove, cinnamon, cedar, amber, patchouli, oud) in makeup.uk's order; musk and sandalwood (TJ only) left out. Please check the pack. "
          "Woody/oriental = TJ Hughes ('Woody OLPHACTORY FAMILY', 'woody and oriental notes') + makeup.uk ('woody and oriental notes'). makeup.uk 'up to four months' (single source) not used. "
          "No EU Safety Gate / UK recall found. Listed as Bath & Body like earlier home fragrance (supplier category Fragrance); supplier gender Unisex kept.")

# ---------------------------------------------------------------- 1 Bliss Green Leaves Candle 360g
item("8435474426636", "The Olphactory Bliss Green Leaves Scented Candle 360g", "21.99", 1, "Candle", "360", "g", "candle", GPC["candle"],
     [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Citrus", "Woody", "Bliss Green Leaves"],
     ("The Olphactory Bliss Green Leaves Scented Candle 360g – Citrus Woody",
      "Shop The Olphactory Bliss Green Leaves Scented Candle 360g, a citrus woody candle of grapefruit, rhubarb, vetiver and cedar. Free UK delivery over £40."),
     "A lively green candle – zesty grapefruit and tart rhubarb grounded by earthy vetiver, cedar and patchouli.",
     "The Olphactory Bliss Green Leaves Scented Candle 360g is a unisex home candle from the Spanish home fragrance house Ambientair, made to bring a calm, cosy mood to any room. "
     "Once lit, the sharp, juicy zest of grapefruit comes through first, given a slightly sour, green edge by rhubarb. "
     "Earthy vetiver then brings out the leafy freshness the name promises, while cedar and patchouli add a warm, resonant depth that keeps the scent rounded rather than sharp. "
     "The result balances citrus, spice and woods, and suits relaxing evenings, bath time or a quiet moment of meditation.",
     [notes(("Key Notes", "Grapefruit Zest, Rhubarb, Vetiver, Cedar, Patchouli")), CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Bliss Green Leaves Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "360g / 12.7 oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Spicy · Woody"),
      ("Best For", "Living rooms, bathrooms and relaxing evenings – all year round")],
     [("Fresh but grounded", "bright grapefruit and rhubarb sit on an earthy base of vetiver, cedar and patchouli, so it never feels sugary."),
      ("Large 360g candle", "a generous size for regular evenings at home."),
      ("Made for unwinding", "a natural match for a bath, a book or a spa-style evening in."),
      ("An easy gift", "a stylish candle for anyone who prefers green, woody scents to sweet ones.")],
     [("What does Bliss Green Leaves smell like?", "Zesty and green at first, with grapefruit and a tart touch of rhubarb, settling into earthy vetiver and warm cedar and patchouli."),
      ("Is it a sweet candle?", "No. It is a fresh, citrus-woody scent; the rhubarb gives a slight tartness rather than sweetness."),
      ("Which room does it suit best?", "Its fresh but warm character works well in a living room or bathroom, and it is lovely for a relaxing evening or bath.")],
     "done",
     SRC.format(bc="8435474426636") + "Notes grapefruit zest, vetiver, rhubarb, cedar, patchouli = TJ Hughes + makeup.uk (Ambientair The Olphactory Bliss Green Leaves candle, 200g page) – neither gives tiers, so listed as key notes. "
     "Citrus/spicy/woody = TJ Hughes + makeup.uk. Meditation/relaxation/spa use = TJ Hughes + makeup.uk. Spanish brand Ambientair = TJ Hughes + makeup.uk (made in Spain). "
     "Burn time only found for the 200g (40h, makeup.uk) – not stated. No EU Safety Gate / UK recall found. Listed as Bath & Body like earlier candles (supplier category Fragrance); supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Breathe Oxygen Diffuser 500ml
item("8435474425813", "The Olphactory Breathe Oxygen Diffuser 500ml", "31.99", 1, "Reed Diffuser", "500", "ml", "reed-diffuser", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Fresh", "Aromatic", "Breathe Oxygen"],
     ("The Olphactory Breathe Oxygen Diffuser 500ml – Fresh Reed Diffuser",
      "Shop The Olphactory Breathe Oxygen Diffuser 500ml, a fresh aromatic reed diffuser with sea notes, bergamot, anise and cedar. Free UK delivery over £40."),
     "A big breath of fresh air for the home – sea notes and bergamot over cool anise and lily of the valley, resting on mossy woods.",
     "The Olphactory Breathe Oxygen Diffuser 500ml is a large-format unisex reed diffuser from the Spanish home fragrance house Ambientair, designed to fill a room with a clean, open-air freshness. "
     "The scent opens with marine notes and bergamot, like a breeze off the sea. "
     "Its heart brings the 'oxygen' feel the name promises: airy ozonic notes and cool anise, softened by a gentle touch of lily of the valley and spice. "
     "Moss, cedarwood, sandalwood and vetiver give it a calm, earthy base, so the freshness feels grounded rather than sharp.",
     [BR_NOTES, REED_HOW],
     [("Brand", OL), ("Product Name", "Breathe Oxygen Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fresh · Aromatic · Marine"),
      ("Best For", "Large living rooms, open-plan spaces and hallways – all year round")],
     [("Sized for big spaces", "the 500ml format is made for open-plan rooms and entrances."),
      ("Clean, airy mood", "sea notes and ozone keep the air feeling fresh and light."),
      ("Flame-free and fuss-free", "the reeds release the scent continuously with no flame, plug or spray."),
      ("A grounded freshness", "mossy woods and vetiver stop it from smelling like a cleaning product.")],
     [("What does Breathe Oxygen smell like?", "Fresh and airy: a marine, bergamot opening, a cool heart of ozone and anise, and a soft, mossy woody finish."),
      ("Is the 500ml size too strong for a small room?", "It is made for larger spaces. In a smaller room simply use fewer reeds for a softer scent."),
      ("Does it need electricity or a flame?", "No. It is a reed diffuser: the rattan reeds draw up the fragrance and release it into the room on their own.")],
     "done",
     SRC.format(bc="8435474425813") + "Reed diffuser (supplier form 'Atomiser' corrected) = TJ Hughes ('insert the included rattan reeds') + makeup.uk ('Mikado', rattan reeds). " + BR_SRC)

# ---------------------------------------------------------------- 3 Breathe Oxygen Reed Diffuser 100ml
item("8435474410017", "The Olphactory Breathe Oxygen Reed Diffuser 100ml", "20.49", 5, "Reed Diffuser", "100", "ml", "reed-diffuser", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Fresh", "Ozonic", "Breathe Oxygen"],
     ("The Olphactory Breathe Oxygen Reed Diffuser 100ml – Fresh Ozonic",
      "Shop The Olphactory Breathe Oxygen Reed Diffuser 100ml, a compact, fresh ozonic home scent with bergamot and soft woods for bedrooms and offices."),
     "A compact reed diffuser that keeps a room feeling clean and airy, with bright bergamot, ozone and a soft woody trail.",
     "The Olphactory Breathe Oxygen Reed Diffuser 100ml is a unisex home fragrance in a smaller bottle, ideal for a bedroom, bathroom, study or desk. "
     "Its crisp, ozonic character is what gives the scent its 'oxygen' name – it smells of clear, open air rather than perfume. "
     "A lift of bergamot and marine freshness comes first, then cooler aromatic touches and a soft floral nuance, before the scent settles on gentle woods and moss. "
     "The reeds release it steadily, so the room stays fresh without any flame or spray.",
     [BR_NOTES, REED_HOW],
     [("Brand", OL), ("Product Name", "Breathe Oxygen Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Fresh · Aromatic · Ozonic"),
      ("Best For", "Bedrooms, bathrooms, offices and smaller rooms – all year round")],
     [("Small-room size", "a 100ml bottle that sits neatly on a shelf, desk or bathroom windowsill."),
      ("Always fresh", "a clean, airy scent that suits every season."),
      ("Set and forget", "no flame, no plug – just turn the reeds now and then."),
      ("Simple gift", "an easy, crowd-pleasing present for someone who likes fresh scents.")],
     [("Where is the 100ml size best used?", "It is ideal for smaller spaces such as a bedroom, bathroom, home office or hallway."),
      ("Will it smell floral?", "Only softly. Breathe Oxygen is mainly fresh and ozonic, with a light floral touch in the heart and soft woods underneath."),
      ("How do I make the fragrance last?", "Keep it out of direct sunlight and away from heat, and turn the reeds only occasionally – turning them often uses the fragrance faster.")],
     "needs-review",
     "NEEDS REVIEW – notes: TJ Hughes 100ml page (EAN 8435474410017, exact name/size) lists different notes (fresh ozonic / green, aquatic / white woods, musk) and Clear Chemist 100ml is vague (ozone, citrus, green, soft floral, clean airy base). "
     "Pyramid shown is the Breathe Oxygen pyramid agreed by TJ Hughes 500ml + makeup.uk Mikado Breathe Oxygen; please check the 100ml pack. Clear Chemist + TJ Hughes 100ml confirm 100ml reed diffuser, fresh/ozonic, rattan reeds. "
     "Supplier form 'Room Spray' corrected to reed diffuser. " + BR_SRC)

# ---------------------------------------------------------------- 4 Bright Orange Cinnamon Diffuser 500ml
item("8435474425806", "The Olphactory Bright Orange Cinnamon Diffuser 500ml", "31.99", 1, "Reed Diffuser", "500", "ml", "reed-diffuser", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Orange", "Cinnamon", "Oriental", "Bright Orange Cinnamon"],
     ("The Olphactory Bright Orange Cinnamon Diffuser 500ml – Reed Diffuser",
      "Shop The Olphactory Bright Orange Cinnamon Diffuser 500ml, a large citrus-spice reed diffuser with lime, orange, cinnamon and vanilla for big rooms."),
     "A joyful, warming home scent – zesty lime and lemon, juicy orange and cinnamon, and a sweet vanilla finish.",
     "The Olphactory Bright Orange Cinnamon Diffuser 500ml is a large unisex reed diffuser from the Spanish home fragrance house Ambientair, made to scent open-plan rooms and entrances. "
     "It starts with a sparkling burst of lime and lemon. "
     "The heart is where the name comes alive: juicy orange and warm cinnamon, with a soft touch of rose and a cool flicker of mint. "
     "It settles into a sweet gourmand base of vanilla that leaves the room feeling warm, welcoming and festive.",
     [OC_NOTES, REED_HOW],
     [("Brand", OL), ("Product Name", "Bright Orange & Cinnamon Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", FAM_OC),
      ("Best For", "Large living rooms, kitchens and entrances – autumn, winter and Christmas especially")],
     [("Big-room format", "the 500ml decanter is designed for open-plan spaces and entrances."),
      ("Festive warmth", "orange, cinnamon and vanilla give the house a cosy, Christmassy welcome."),
      ("Long-lasting and flame-free", "a steady, subtle scent for weeks, with no candle to watch."),
      ("Looks good out on display", "a clean, minimalist bottle that suits modern interiors.")],
     [("Does it smell like Christmas?", "It has a festive feel: juicy orange and cinnamon over sweet vanilla. The lime, lemon and mint keep it bright enough to enjoy all year."),
      ("Is the 500ml size worth it over the smaller bottles?", "If you want to scent a large or open-plan room, yes – the bigger bottle holds more fragrance and suits larger spaces."),
      ("Is there a matching room spray?", "Yes, The Olphactory also makes Bright Orange & Cinnamon as a 500ml home spray, so you can give a room an instant boost alongside the diffuser.")],
     "done",
     SRC.format(bc="8435474425806") + "Reed diffuser (supplier form 'Atomiser' corrected) = makeup.uk Mikado page + TJ Hughes (500ml glass decanter). " + OC_SRC)

# ---------------------------------------------------------------- 5 Bright Orange Cinnamon Home Spray 500ml
item("8435474418471", "The Olphactory Bright Orange Cinnamon Home Spray 500ml", "21.99", 1, "Room Spray", "500", "ml", "air-freshener", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Room Spray", "Home Spray", "Orange", "Cinnamon", "Bright Orange Cinnamon"],
     ("The Olphactory Bright Orange Cinnamon Home Spray 500ml – Room Spray",
      "Shop The Olphactory Bright Orange Cinnamon Home Spray 500ml, an instant citrus-spice room scent with lime, lemon, orange, cinnamon and sweet vanilla."),
     "An instant lift for any room – a spritz of zesty lime and lemon, spicy orange and cinnamon, and soft vanilla.",
     "The Olphactory Bright Orange Cinnamon Home Spray 500ml is a unisex room spray in a generous bottle, made for refreshing a room in seconds. "
     "Each spray opens with the fizzy freshness of lime and lemon, then turns warmer as orange and cinnamon take over – the bright, spicy pairing the name promises – with a little rose and a refreshing hint of mint. "
     "As it settles, vanilla and a gourmand note leave a sweet, comforting trail. "
     "It is ideal before guests arrive or whenever a room needs a quick boost.",
     [OC_NOTES, how("Spray into the air towards the centre of the room, away from your face.",
                    "Do not spray directly onto furniture, fabrics, polished surfaces or skin.",
                    "Use in a well-ventilated room and keep out of reach of children and pets.")],
     [("Brand", OL), ("Product Name", "Bright Orange & Cinnamon Home Spray"), ("Product Type", "Home / room spray"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", FAM_OC),
      ("Best For", "A quick refresh before guests arrive – autumn, winter and the festive season")],
     [("Instant effect", "a few sprays change the feel of a room straight away."),
      ("Generous 500ml bottle", "plenty of fragrance for regular use around the home."),
      ("Mix and match", "layer it with the matching reed diffuser or another home scent to create your own atmosphere."),
      ("Cosy and cheerful", "citrus brightness with spice and vanilla warmth – perfect for winter gatherings.")],
     [("How is a home spray different from a reed diffuser?", "A spray gives an instant burst of fragrance when you want it, while a reed diffuser gives a steady, subtle scent all the time. Many people use both."),
      ("Can I spray it on fabrics?", "It is designed to be sprayed into the air. Avoid spraying directly onto furniture, fabrics or polished surfaces."),
      ("What does it smell like?", "Zesty lime and lemon first, then juicy orange and warm cinnamon with a hint of rose and mint, finishing sweet and soft with vanilla.")],
     "done",
     SRC.format(bc="8435474418471") + "Home spray 500ml = TJ Hughes. Notes on TJ Hughes home spray page identical to the line's diffuser pyramid; second source makeup.uk Mikado (same scent, diffuser format) – no separate retailer page for the spray found. "
     "How to use is general room-spray guidance (no brand instructions found). " + OC_SRC)

# ---------------------------------------------------------------- 6 Bright Orange Cinnamon Reed Diffuser 100ml
item("8435474410024", "The Olphactory Bright Orange Cinnamon Reed Diffuser 100ml", "20.49", 5, "Reed Diffuser", "100", "ml", "reed-diffuser", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Citrus", "Spicy", "Bright Orange Cinnamon"],
     ("The Olphactory Bright Orange Cinnamon Reed Diffuser 100ml – Citrus",
      "Shop The Olphactory Bright Orange Cinnamon Reed Diffuser 100ml, a citrus-spice home scent of lime, orange, cinnamon and vanilla. Free UK delivery over £40."),
     "A cheerful citrus-spice reed diffuser for smaller rooms – lemon and lime, warm cinnamon and orange, and soft vanilla.",
     "The Olphactory Bright Orange Cinnamon Reed Diffuser 100ml is a compact unisex home fragrance, sized for a bedroom, study, bathroom or kitchen worktop. "
     "Lime and lemon give it a fresh, uplifting start. "
     "Then the two notes in its name come through together – sun-bright orange and gently spicy cinnamon – with rose and mint adding a little lift. "
     "Vanilla and a gourmand accord round it off with a soft sweetness that makes a small room feel cosy.",
     [OC_NOTES, REED_HOW],
     [("Brand", OL), ("Product Name", "Bright Orange & Cinnamon Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", FAM_OC),
      ("Best For", "Bedrooms, studies, kitchens and bathrooms – autumn and winter especially")],
     [("Fits anywhere", "a small bottle for a shelf, desk or windowsill."),
      ("Mood-lifting", "bright citrus and warm spice make a room feel cheerful and welcoming."),
      ("Low effort", "no flame or plug – just turn the reeds when you want a stronger burst."),
      ("Stocking filler", "an affordable, festive-feeling gift.")],
     [("Is 100ml enough for a living room?", "It is best for smaller rooms. For a large living room or open-plan space, the 250ml or 500ml versions are a better fit."),
      ("Is it more citrus or more spice?", "Both: it opens fresh with lime and lemon, then warms up with orange and cinnamon, finishing soft and sweet with vanilla."),
      ("Can I use it in the kitchen?", "Yes. Its orange and cinnamon character suits a kitchen well – just keep it away from the hob, ovens and direct sunlight.")],
     "done",
     SRC.format(bc="8435474410024") + "Supplier form 'Room Spray' corrected to reed diffuser (TJ Hughes 'reed diffuser', insert reeds). " + OC_SRC)

# ---------------------------------------------------------------- 7 Bright Orange Cinnamon Reed Diffuser 250ml
item("8435474409967", "The Olphactory Bright Orange Cinnamon Reed Diffuser 250ml", "23.49", 4, "Reed Diffuser", "250", "ml", "reed-diffuser", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Oriental", "Gourmand", "Bright Orange Cinnamon"],
     ("The Olphactory Bright Orange Cinnamon Reed Diffuser 250ml – Oriental",
      "Shop The Olphactory Bright Orange Cinnamon Reed Diffuser 250ml, an oriental citrus home scent with lime, rose, cinnamon and vanilla for weeks of fragrance."),
     "A warm, sunny oriental home scent – lime and lemon zest, a spiced heart of cinnamon, orange and rose, and a vanilla glow.",
     "The Olphactory Bright Orange Cinnamon Reed Diffuser 250ml is a mid-size unisex reed diffuser from the Spanish home fragrance house Ambientair, belonging to the brand's oriental family. "
     "It gives a subtle, continuous scent that suits the cosy, minimalist home. "
     "Fresh lime and lemon open it, before an exotic heart of rose, warm cinnamon and juicy orange, brightened by mint, delivers the orange-and-spice character of its name. "
     "The base melts into vanilla and a smooth gourmand note for a gently sensual warmth.",
     [OC_NOTES, REED_HOW],
     [("Brand", OL), ("Product Name", "Bright Orange & Cinnamon Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Scent Family", FAM_OC),
      ("Best For", "Living rooms, dining rooms and hallways – cosy autumn and winter evenings")],
     [("The in-between size", "more fragrance than the 100ml, for a typical living or dining room."),
      ("Weeks of scent", "a subtle, continuous fragrance with no flame needed."),
      ("Warm, not heavy", "citrus and mint keep the cinnamon and vanilla feeling light and cheerful."),
      ("Gift-ready", "a thoughtful present for a new home or the festive season.")],
     [("Which room size suits the 250ml?", "It suits an average living room, dining room or hallway. Use more reeds in a bigger room and fewer in a smaller one."),
      ("Why is it called an oriental scent?", "The Olphactory places it in its oriental family because the citrus opening rests on warm spice and a sweet vanilla, gourmand base."),
      ("Is it safe to leave unattended?", "Yes, there is no flame. Keep it away from children, pets and direct sunlight, and place it where drips will not mark furniture.")],
     "done",
     SRC.format(bc="8435474409967") + "Supplier form 'Room Spray' corrected to reed diffuser (TJ Hughes 250ml 'reed diffuser'). " + OC_SRC)

# ---------------------------------------------------------------- 8 Bright Orange Cinnamon Candle 135g
item("8435474428371", "The Olphactory Bright Orange Cinnamon Scented Candle 135g", "19.49", 1, "Candle", "135", "g", "candle", GPC["candle"],
     [OL, "Unisex", CAT, "Home Fragrance", "Scented Candle", "Candle", "Orange", "Cinnamon"],
     ("The Olphactory Bright Orange Cinnamon Scented Candle 135g – Citrus",
      "Shop The Olphactory Bright Orange Cinnamon Scented Candle 135g, a small citrus and spice candle for cosy, festive evenings. Free UK delivery over £40."),
     "A cosy little candle that pairs bright, zesty orange with the warm spice of cinnamon.",
     "The Olphactory Bright Orange Cinnamon Scented Candle 135g is a smaller unisex scented candle from the Spanish home fragrance house Ambientair. "
     "As the name suggests, it is built around two classic winter notes: fresh, juicy orange for a cheerful, uplifting start, and cinnamon for a gently spicy warmth. "
     "Together they create a welcoming, festive atmosphere that feels at home on crisp mornings, during the Christmas season or on a quiet evening in. "
     "Its compact size makes it easy to place on a side table, shelf or bathroom windowsill.",
     [("Scent", kd([("Character", "Citrus · Spicy · Warm"), ("Signature notes", "Orange and cinnamon")])), CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Bright Orange & Cinnamon Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "135g / 4.8 oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Spicy"),
      ("Best For", "Smaller rooms and cosy evenings – autumn, winter and Christmas")],
     [("Classic winter pairing", "orange and cinnamon is a timeless, feel-good combination."),
      ("Compact size", "135g fits neatly on a shelf, bedside table or bathroom windowsill."),
      ("Matches the range", "pair it with the Bright Orange & Cinnamon reed diffuser or home spray for one scent through the home."),
      ("Little luxury gift", "a sweet stocking filler or Secret Santa present.")],
     [("Is there a larger size?", "Yes, The Olphactory also makes Bright Orange & Cinnamon as a 360g candle, as well as reed diffusers and a home spray."),
      ("Is it a good candle for Christmas?", "Yes. Orange and cinnamon is a classic festive pairing, though its citrus brightness also makes it cheerful outside the holidays."),
      ("How should I burn it the first time?", "Let the wax melt right across the surface on the first burn – this helps the candle burn evenly every time after.")],
     "needs-review",
     "NEEDS REVIEW – notes: only TJ Hughes describes the candle (EAN 8435474428371, exact name/size) and its 135g and 360g pages give different, generic pyramids (135g: orange zest, citrus peel / cinnamon, clove / vanilla, amber, woods; 360g: orange, mandarin / cinnamon, clove / amber, sandalwood, vanilla) that also differ from the line's diffuser pyramid. "
     "No second source found (makeup.uk/Notino have no page for this candle), so the description uses only orange and cinnamon from the name. Spanish brand Ambientair = TJ Hughes + makeup.uk. Burn time/wax not confirmed – not stated. "
     "360g version + diffusers + home spray exist (TJ Hughes). No EU Safety Gate / UK recall found. Listed as Bath & Body like earlier candles (supplier category Fragrance); supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Cedar Oud Diffuser 500ml
CO_N = notes(("Top", "Lemon, Green Apple, Basil"), ("Heart", "Clove, Cinnamon, Cedar"), ("Base", "Amber, Patchouli, Oud"))
item("8435474425844", "The Olphactory Cedar Oud Diffuser 500ml", "31.99", 1, "Reed Diffuser", "500", "ml", "reed-diffuser", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Woody", "Oud", "Cedar Oud"],
     ("The Olphactory Cedar Oud Diffuser 500ml – Woody Reed Diffuser",
      "Shop The Olphactory Cedar Oud Diffuser 500ml, a large woody oriental reed diffuser with cedar, clove, cinnamon, amber and oud. Free UK delivery over £40."),
     "A warm, enveloping woody home scent – spiced clove and cinnamon over cedar, amber, patchouli and oud.",
     "The Olphactory Cedar Oud Diffuser 500ml is a large unisex reed diffuser from the Spanish home fragrance house Ambientair, part of the brand's woody family. "
     "It begins with a refreshing touch of lemon, green apple and basil, which quickly gives way to a warm, spicy core of clove and cinnamon. "
     "Cedar then brings the dry, polished wood of its name, while amber and patchouli add a sensual, resinous depth and oud gives the blend its dark, exotic richness. "
     "It suits anyone who wants a room to feel calm, cosy and a little luxurious.",
     [CO_N, REED_HOW],
     [("Brand", OL), ("Product Name", "Cedar & Oud Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Woody · Oriental · Spicy"),
      ("Best For", "Large living rooms, studies and entrances – autumn and winter especially")],
     [("Luxury-hotel feel", "rich woods, spice and oud give a room a warm, sophisticated atmosphere."),
      ("Built for big rooms", "the 500ml size suits open-plan spaces and entrance halls."),
      ("Fresh start, deep finish", "a citrus-green opening keeps the woods from feeling heavy."),
      ("A gift for wood lovers", "ideal for anyone who prefers warm, woody scents to florals.")],
     [("What does Cedar & Oud smell like?", "A fresh, slightly green opening of lemon, apple and basil leads into warm clove and cinnamon, finishing on cedar, amber, patchouli and dark oud."),
      ("Is it a strong scent?", "It is a rich, woody blend in a large 500ml bottle. You control the strength with the number of reeds – use fewer for a softer effect."),
      ("Which season suits it best?", "Its warm spice and woods are especially comforting in autumn and winter, but it works all year in a study or living room.")],
     "needs-review",
     SRC.format(bc="8435474425844") + "Reed diffuser (supplier form 'Atomiser' corrected) = makeup.uk Mikado Cedar & Oud (rattan sticks) + TJ Hughes. " + CO_SRC)

# ---------------------------------------------------------------- 10 Cedar Oud Reed Diffuser 100ml
item("8435474423604", "The Olphactory Cedar Oud Reed Diffuser 100ml", "20.49", 1, "Reed Diffuser", "100", "ml", "reed-diffuser", GPC["home-fragrance"],
     [OL, "Unisex", CAT, "Home Fragrance", "Reed Diffuser", "Cedar", "Oud", "Spicy", "Cedar Oud"],
     ("The Olphactory Cedar Oud Reed Diffuser 100ml – Woody Oriental",
      "Shop The Olphactory Cedar Oud Reed Diffuser 100ml, a compact woody oriental home scent with clove, cinnamon, cedar and oud for smaller rooms."),
     "A compact woody diffuser that wraps a small room in spiced cedar, warm amber and a touch of oud.",
     "The Olphactory Cedar Oud Reed Diffuser 100ml is a smaller-format unisex reed diffuser, ideal for a study, bedroom, bathroom or reading corner. "
     "A brief, fresh lift of lemon, green apple and basil leads into the spicy warmth of clove and cinnamon. "
     "Cedarwood and oud deliver the name: dry, refined woods with a deep, slightly mysterious edge, rounded by sensual amber and patchouli. "
     "It brings a cosy, grown-up warmth to a small space without any flame.",
     [CO_N, REED_HOW],
     [("Brand", OL), ("Product Name", "Cedar & Oud Reed Diffuser"), ("Product Type", "Reed diffuser (home fragrance)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Woody · Oriental · Spicy"),
      ("Best For", "Studies, bedrooms and reading corners – cooler months especially")],
     [("Small-space warmth", "a 100ml bottle that brings rich woods into a compact room."),
      ("Cosy study scent", "spice and cedar make a home office or reading nook feel calm and focused."),
      ("No flame needed", "continuous fragrance through rattan reeds."),
      ("Thoughtful little gift", "a stylish present for anyone who loves woody, oud-style scents.")],
     [("Is the 100ml suitable for a bedroom?", "Yes. Its compact size suits bedrooms and other smaller rooms – start with a few reeds and add more if you want it stronger."),
      ("Does it smell like an oud perfume?", "It shares the warm, woody richness of oud fragrances, but it is a home scent blended with cedar, spice, amber and patchouli rather than a wearable perfume."),
      ("Is there a larger version?", "Yes, Cedar & Oud is also available as a 500ml diffuser for larger rooms.")],
     "needs-review",
     SRC.format(bc="8435474423604") + "Supplier form 'Room Spray' corrected to reed diffuser (TJ Hughes 100ml reed diffuser; makeup.uk Mikado). " + CO_SRC)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
