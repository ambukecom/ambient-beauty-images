import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e29"

# runtime additions (reported in result.json)
GPC["home-fragrance"] = 592   # Google: Home & Garden > Decor > Home Fragrances (as 2026-12-23-bulk c13)
# TAXON reed-diffuser hg-3-40-7 and candle hg-3-40-2 already in lib; BRAND_COL The Olphactory 742254707028 in lib (verified).

OL = "The Olphactory"
CAT = "Bath & Body"   # home fragrance precedent (12/13 b4 candles, 12/23 c13 reed diffusers)

def item(bc, title, form, size, unit, cat, gpc, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name=CAT, bc=bc, title=title, vendor=OL, type=CAT, gender="Unisex", cat=TAXON[cat],
        price=None, cmp=None, qty=None, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf={},
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))

REED_HOW = how("Remove the stopper and place the reeds in the bottle so they can soak up the fragrance oil.",
               "After a few hours, turn the reeds over; turn them again whenever you want to refresh the scent.",
               "Use more reeds for a stronger fragrance and fewer for a lighter one – room size and temperature also play a part.",
               "Stand it on a stable surface away from direct sunlight and heat, and keep it out of reach of children and pets. Wipe up any spills straight away.")

CANDLE_HOW = how("On first use, let the candle burn until the whole top surface has melted, so it burns evenly without tunnelling.",
                 "Trim the wick before each use and do not burn the candle for more than 4 hours at a time.",
                 "Place on a heat-resistant surface, away from draughts, and never leave a lit candle unattended or within reach of children and pets.")

def reed(bc, title, size, vol, tags, seo, hook, opening, notes, specs, love, faqs, status, note):
    item(bc, title, "Reed Diffuser", size, "ml", "reed-diffuser", GPC["home-fragrance"],
         [OL, "Unisex", "Bath & Body", "Home Fragrance", "Reed Diffuser"] + tags, seo, hook, opening,
         ([("Fragrance Notes", kd(notes))] if notes else []) + [REED_HOW],
         [("Brand", OL)] + specs[:1] + [("Product Type", "Reed diffuser (home fragrance)"), ("Volume", vol), ("Gender", "Unisex")] + specs[1:],
         love, faqs, status, note)

# ---------------------------------------------------------------- 1 Hilarious Cannabis Scented Candle 135g
item("8435474428654", "The Olphactory Hilarious Cannabis Scented Candle 135g", "Candle", "135", "g", "candle", GPC["candle"],
     [OL, "Unisex", "Bath & Body", "Home Fragrance", "Scented Candle", "Candle", "Hilarious", "Herbal"],
     ("The Olphactory Hilarious Cannabis Scented Candle 135g – Herbal Candle",
      "Shop The Olphactory Hilarious Cannabis Scented Candle 135g, a green, herbal candle in natural vegetable wax with a cotton wick. Free UK delivery over £40."),
     "A playful, green and herbal candle that brings a cannabis-inspired scent into the room in a compact 135g size.",
     "The Olphactory Hilarious Cannabis Scented Candle 135g is a unisex home fragrance from the Hilarious range, made with natural vegetable wax and a cotton wick. "
     "Once lit, it releases a leafy, herbal cannabis-inspired aroma that gives a room a relaxed, slightly offbeat character – very much in keeping with the Hilarious name. "
     "The smaller 135g size makes it easy to place on a bedside table, bookshelf or desk, or to enjoy as a first introduction to the scent.",
     [("Scent", kd([("Character", "Green · Herbal · Earthy"), ("Signature scent", "Cannabis-inspired herbal accord")])), CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Hilarious Cannabis Scented Candle"), ("Product Type", "Scented candle"),
      ("Weight", "135g / 4.8 oz"), ("Gender", "Unisex"), ("Wax & Wick", "Natural vegetable wax, cotton wick"),
      ("Scent Family", "Green · Herbal"), ("Best For", "Bedrooms, desks and small spaces – relaxed evenings all year round")],
     [("A scent with a sense of humour", "the Hilarious range is a fun, unexpected choice for anyone tired of the usual vanilla and floral candles."),
      ("Natural vegetable wax", "poured with vegetable wax and a cotton wick for a clean, steady burn."),
      ("Compact and easy to place", "the 135g size suits smaller rooms, shelves and bedside tables."),
      ("Quirky gift", "a light-hearted present for friends with an unconventional taste in home fragrance.")],
     [("What does the Hilarious Cannabis candle smell like?", "It has a green, leafy and herbal cannabis-inspired scent, with a slightly earthy feel once it fills the room."),
      ("Is this a cannabis product?", "No. It is a scented candle: the cannabis name describes the fragrance it creates, not an ingredient you consume."),
      ("How is the 135g size different from the 360g?", "It is the same Hilarious Cannabis scent in a smaller candle, ideal for compact spaces or for trying the fragrance before choosing the larger 360g version.")],
     "needs-review",
     "NEEDS REVIEW: no EAN match online and no reliable note list. 135g candle, natural vegetable wax + cotton wick, burn ≤3–4h: TJ Hughes (SKU 6164270); cannabis scent, vegetable wax, ≤4h burns: Notino UK/FR (360g sibling ABI02131, EAN 8435474428593). "
     "TJ Hughes note lists differ between its 135g and 360g pages (look auto-generated) – not used; scent kept general (green/herbal cannabis accord). Wick count, burn time and vessel not confirmed for 135g – not stated. "
     "Category Bath & Body / Candles taxonomy like earlier candles; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 2 Hilarious Cannabis Scented Candle 360g
item("8435474428593", "The Olphactory Hilarious Cannabis Scented Candle 360g", "Candle", "360", "g", "candle", GPC["candle"],
     [OL, "Unisex", "Bath & Body", "Home Fragrance", "Scented Candle", "Candle", "Hilarious", "Two Wick"],
     ("The Olphactory Hilarious Cannabis Scented Candle 360g – Two Wick",
      "Shop The Olphactory Hilarious Cannabis Scented Candle 360g, a large two-wick vegetable wax candle with a green, herbal cannabis-inspired scent."),
     "A generous two-wick candle with a bold, green cannabis-inspired scent and a warm, cosy glow.",
     "The Olphactory Hilarious Cannabis Scented Candle 360g is a unisex scented candle from the playful Hilarious range, in a large size with two cotton wicks and vegetable wax. "
     "The two wicks help the candle melt evenly across its wide surface, so the herbal, leafy cannabis-inspired fragrance spreads well through a living room or open-plan space. "
     "As it burns, the green character settles into a softer, earthier warmth that suits long, relaxed evenings in.",
     [("Scent", kd([("Character", "Green · Herbal · Earthy"), ("Signature scent", "Cannabis-inspired herbal accord")])), CANDLE_HOW],
     [("Brand", OL), ("Product Name", "Hilarious Cannabis Scented Candle"), ("Product Type", "Scented candle, two wicks"),
      ("Weight", "360g / 12.7 oz"), ("Gender", "Unisex"), ("Wax & Wick", "Vegetable wax, two cotton wicks"),
      ("Scent Family", "Green · Herbal"), ("Best For", "Living rooms and larger spaces – evenings in and get-togethers")],
     [("Two wicks, bigger presence", "a wider melt pool spreads the fragrance further than a single-wick candle."),
      ("Made for larger rooms", "the 360g size is a statement piece for a lounge, kitchen-diner or open-plan space."),
      ("A talking point", "the Hilarious name and unconventional cannabis scent make it a fun centrepiece when friends come over."),
      ("Vegetable wax", "a clean-burning vegetable wax blend with cotton wicks.")],
     [("Why does this candle have two wicks?", "The two cotton wicks melt the wide surface of the 360g candle evenly, which helps prevent tunnelling and releases more fragrance into the room."),
      ("Will it make my home smell like cannabis smoke?", "It gives a green, herbal cannabis-inspired fragrance rather than a smoky one, so the effect is leafy and earthy rather than heavy."),
      ("How long should I burn it each time?", "Burn it long enough for the whole top to melt on first use, but no longer than 4 hours at a time, trimming the wicks between uses.")],
     "needs-review",
     "NEEDS REVIEW: no reliable note list (TJ Hughes 360g and 135g pages give different pyramids – not used), scent kept general. EAN 8435474428593 = Notino UK/FR image (Hilarious Cannabis scented candle, brown, 360g, code ABI02131, vegetable wax, 2 cotton wicks, ≤4h burns, discontinued). "
     "360g + cannabis scent + clean-burning wax also on TJ Hughes (SKU 6149130). Burn time not confirmed – not stated. Category Bath & Body / Candles taxonomy like earlier candles; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 3 Hygge Palo Santo Reed Diffuser 500ml
reed("8435474425820", "The Olphactory Hygge Palo Santo Diffuser 500ml", "500", "500ml / 16.9 fl oz",
     ["Hygge", "Palo Santo", "Woody"],
     ("The Olphactory Hygge Palo Santo Reed Diffuser 500ml – Woody Diffuser",
      "Shop The Olphactory Hygge Palo Santo Reed Diffuser 500ml, a warm woody home fragrance with rose, cinnamon, palo santo, cedar and amber. Free UK delivery."),
     "A warm, woody reed diffuser where sacred palo santo meets rose and cinnamon over cedar, amber and styrax.",
     "The Olphactory Hygge Palo Santo Reed Diffuser 500ml is a unisex home fragrance from the Hygge collection by Spanish home-fragrance house Ambientair, made in Spain. "
     "True to the Danish idea of hygge – cosiness and contentment – it opens with a soft, spiced warmth of rose and cinnamon wrapped around the gently smoky, resinous wood of palo santo. "
     "As the scent settles, Atlas cedar, amber and balsamic styrax give it depth, leaving a calm, woody atmosphere that makes a room feel snug and welcoming. "
     "The large 500ml bottle keeps the fragrance going for a long time without any flame.",
     [("Top", "Rose, Cinnamon, Palo Santo"), ("Heart", "Atlas Cedar, Amber, Styrax")],
     [("Product Name", "Hygge Palo Santo Reed Diffuser"), ("Scent Family", "Woody · Oriental · Spicy"),
      ("Made In", "Spain"), ("Best For", "Living rooms and reading corners – cosy autumn and winter evenings")],
     [("Hygge in a bottle", "a warm, enveloping scent made for blankets, books and slow evenings."),
      ("Palo santo with a soft edge", "rose and cinnamon round off the smoky wood so it never feels harsh."),
      ("Flame-free and long-running", "the generous 500ml bottle scents the room continuously, with nothing to light or watch."),
      ("A thoughtful housewarming gift", "an elegant, calming present for a new home.")],
     [("What is palo santo?", "Palo santo is a fragrant South American wood traditionally burned for its sweet, smoky, resinous aroma. Here it gives the diffuser its warm, woody heart without any smoke."),
      ("Is the scent sweet or woody?", "Mainly woody and warm. Rose and cinnamon add a soft, spiced sweetness at first, but cedar, amber and styrax keep it grounded and calm."),
      ("Which room suits it best?", "Its cosy character is lovely in a living room, snug or bedroom, and the 500ml size has the capacity for a larger space.")],
     "done",
     "EAN 8435474425820 = Notino UK image (Ambientair The Olphactory Palo Santo reed diffuser 500ml, code ABI02036): top rose, cinnamon, palo santo / middle Atlas cedar, amber, styrax / base moss, musk, sandalwood; woody. "
     "makeup.uk (Ambientair The Olphactory Mikado Hygge Palo Santo 500ml): rose + cinnamon, palo santo, Atlas cedar, amber, styrax, woody/floral, made in Spain. Notino 250ml version gives base sandalwood, patchouli, juniper – base tiers disagree, so only top + heart shown. "
     "'Up to 4 months' (makeup.uk only) not stated. Supplier form 'Room Spray' corrected to reed diffuser (EAN match). Category Bath & Body / Reed Diffusers taxonomy like 12/23 c13; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 4 Majestic Symphony Reed Diffuser 500ml
reed("8435474429835", "The Olphactory Majestic Symphony Diffuser 500ml", "500", "500ml / 16.9 fl oz",
     ["White Insignia", "Leather", "Woody"],
     ("The Olphactory Majestic Symphony Reed Diffuser 500ml – Leather Woody",
      "Shop The Olphactory Majestic Symphony Reed Diffuser 500ml, from the White Insignia range: a refined leather scent with white woods and patchouli."),
     "A rich, refined reed diffuser – supple leather and smooth white woods deepened by earthy patchouli.",
     "The Olphactory Majestic Symphony Reed Diffuser 500ml is a unisex home fragrance from The Olphactory's White Insignia collection. "
     "Its character is built on leather: a warm, polished note that gives a room the feel of a well-loved library or a tailored lounge. "
     "Smooth white woods soften and brighten the leather, while patchouli adds an earthy depth that lingers in the air. "
     "The result lives up to its grand name – a full, harmonious scent with real presence, released steadily through the reeds from a generous 500ml bottle.",
     [("Key notes", "Leather, White Woods, Patchouli")],
     [("Product Name", "White Insignia Majestic Symphony Reed Diffuser"), ("Scent Family", "Leather · Woody"),
      ("Best For", "Studies, lounges and hallways – all year round, especially cooler months")],
     [("Leather-and-wood luxury", "a sophisticated, grown-up scent that makes a space feel considered and tailored."),
      ("Earthy depth", "patchouli gives the leather a lasting, rounded warmth."),
      ("Big 500ml bottle", "plenty of fragrance oil for a larger room or a long-lasting display."),
      ("Gift for scent connoisseurs", "a refined choice for anyone who loves leather and woody fragrances.")],
     [("Does Majestic Symphony smell like real leather?", "It has a smooth, polished leather note softened by white woods, so it feels warm and luxurious rather than sharp or animalic."),
      ("Is there a matching room spray?", "Yes – the same Majestic Symphony scent of leather, white woods and patchouli is also made as a White Insignia room spray, ideal for an instant boost alongside the diffuser."),
      ("Is it suitable for an office or study?", "Yes. Its leather and woody character is especially well suited to a study, home office or reading room.")],
     "done",
     "EAN 8435474429835 = Notino UK image (The Olphactory White Insignia Majestic Symphony reed diffuser 500ml, code ABI02176): leather, patchouli, white woods; family leather, woody. "
     "Same notes on Brown Thomas (Majestic Symphony home spray 500ml: leather, white woods, patchouli) + Notino room spray ABI02272 (EAN 8435474432507). Room-spray EANs differ (84354744325xx), so this barcode is the reed diffuser. "
     "Supplier form 'Room Spray' corrected to reed diffuser. Reed count not stated (not confirmed). Category Bath & Body / Reed Diffusers taxonomy like 12/23 c13; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 5 Mystique Boughs Reed Diffuser 500ml
reed("8435474429828", "The Olphactory Mystique Boughs Diffuser 500ml", "500", "500ml / 16.9 fl oz",
     ["White Insignia", "Green", "Fig"],
     ("The Olphactory Mystique Boughs Reed Diffuser 500ml – Green Woody",
      "Shop The Olphactory Mystique Boughs Reed Diffuser 500ml, a fresh green woody home scent of fig leaves and woods. From the White Insignia range."),
     "A fresh, green reed diffuser that brings the feel of leafy branches indoors – fig leaves and soft woods over green notes.",
     "The Olphactory Mystique Boughs Reed Diffuser 500ml is a unisex home fragrance from the White Insignia collection. "
     "As the name suggests, it evokes sunlit boughs: the scent opens on gentle woods, moves into the crisp, slightly milky greenness of fig leaves, and settles on fresh green notes. "
     "The effect is natural and airy rather than sweet, giving a room a calm, garden-like freshness. "
     "The reeds release the fragrance steadily from the large 500ml bottle, with no flame or power needed.",
     [("Top", "Wood"), ("Heart", "Fig Leaves"), ("Base", "Green Notes")],
     [("Product Name", "White Insignia Mystique Boughs Reed Diffuser"), ("Scent Family", "Green · Woody"),
      ("Best For", "Kitchens, bathrooms and living rooms – spring and summer freshness all year")],
     [("The outdoors, indoors", "fig leaves and green notes give a room a fresh, leafy calm."),
      ("Clean, not sugary", "a natural green-woody scent for anyone who finds sweet home fragrances too much."),
      ("Large 500ml size", "ample fragrance oil for a big room or a long-running display."),
      ("Easy gift", "a fresh, universally likeable scent that suits almost any home.")],
     [("What does Mystique Boughs smell like?", "Fresh and green: soft woods first, then the leafy, slightly creamy scent of fig leaves, finishing with crisp green notes."),
      ("Is it a fruity fig scent?", "No. It focuses on fig leaves rather than the ripe fruit, so it is green and woody instead of sweet."),
      ("Which rooms does it suit?", "Its clean, natural character works well in kitchens, bathrooms and hallways, as well as living rooms in warmer months.")],
     "needs-review",
     "NEEDS REVIEW: 500ml reed format not confirmed by any retailer and EAN 8435474429828 not found online – format taken from supplier name 'Diffuser 500ml' + EAN sequence next to Majestic Symphony reed 500ml (8435474429835, Notino); supplier form 'Room Spray' corrected (room-spray EANs are 84354744324xx/5xx). "
     "Notes wood / fig leaves / green notes: Arnotts (White Insignia Mystique Boughs diffuser 100ml) + Notino (Mystique Boughs room spray 500ml, EAN 8435474432491); green woody = Notino. Arnotts' text about bergamot/white peach/Reggio Calabria contradicts its own notes – ignored. "
     "Supplier spelling 'Mistique Boughts' corrected to 'Mystique Boughs' (Arnotts, Notino, TJ Hughes). TJ Hughes 250ml note list (eucalyptus, lavender…) disagrees – not used. Category Bath & Body / Reed Diffusers; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 6 Musk Silhouette Reed Diffuser 250ml
MUSK_NOTE = ("Notes orange / mimosa / musk: Brown Thomas (White Insignia Musk Silhouette candle 310g: 'Chinese orange', mimosa, musk) + Notino (Musk Silhouette room spray 500ml, EAN 8435474432514: orange, mimosa, musk). "
             "Notino reed 500ml (ABI02177) lists a longer pyramid (bergamot, citron, sweet orange / iris, moss, rose, white flowers / vanilla, white musk) – only orange + musk agree, so the simple 3-note list is used. Origin word 'Chinese' not used. ")
reed("8435474429774", "The Olphactory Musk Silhouette Diffuser 250ml", "250", "250ml / 8.5 fl oz",
     ["White Insignia", "Musk", "Floral"],
     ("The Olphactory Musk Silhouette Reed Diffuser 250ml – Musky Floral",
      "Shop The Olphactory Musk Silhouette Reed Diffuser 250ml, a soft, golden home scent of orange, mimosa and musk from the White Insignia range."),
     "A soft, golden reed diffuser – bright orange and powdery mimosa melting into a clean, gentle musk.",
     "The Olphactory Musk Silhouette Reed Diffuser 250ml is a unisex home fragrance from the White Insignia collection, sized for bedrooms, studies and smaller living spaces. "
     "It begins with a sunny touch of orange, then turns soft and powdery as mimosa blooms in the heart. "
     "Musk – the 'silhouette' of the name – shapes the finish, leaving a clean, skin-like warmth that hangs quietly in the air. "
     "The 250ml bottle gives a steady, flame-free fragrance that is noticeable without ever being overpowering.",
     [("Top", "Orange"), ("Heart", "Mimosa"), ("Base", "Musk")],
     [("Product Name", "White Insignia Musk Silhouette Reed Diffuser"), ("Scent Family", "Musky · Floral · Citrus"),
      ("Best For", "Bedrooms, bathrooms and studies – everyday wear all year round")],
     [("Soft and calming", "a gentle musk that makes a bedroom or bathroom feel serene and clean."),
      ("A touch of sunshine", "orange and mimosa lift the musk with a light, golden brightness."),
      ("Right-sized", "the 250ml bottle suits smaller rooms where a big diffuser would be too much."),
      ("Universally easy", "a subtle, likeable scent that makes a safe, elegant gift.")],
     [("Is Musk Silhouette a strong scent?", "It is soft and diffusive rather than heavy. Use fewer reeds for a whisper of scent or add more for a fuller effect."),
      ("Does it smell floral?", "Lightly. Mimosa gives a powdery floral heart, but the overall impression is of clean, warm musk brightened by orange."),
      ("Should I choose the 250ml or 500ml size?", "The 250ml suits bedrooms, bathrooms and studies; the 500ml version has more oil for larger rooms or longer use.")],
     "needs-review",
     "NEEDS REVIEW: 250ml reed format not found at any retailer and EAN 8435474429774 not found online – supplier name 'Diffuser 250ml' used; supplier form 'Atomiser' corrected to reed diffuser. " + MUSK_NOTE +
     "Category Bath & Body / Reed Diffusers; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 7 Musk Silhouette Reed Diffuser 500ml
reed("8435474429842", "The Olphactory Musk Silhouette Diffuser 500ml", "500", "500ml / 16.9 fl oz",
     ["White Insignia", "Musk", "Mimosa"],
     ("The Olphactory Musk Silhouette Reed Diffuser 500ml – Musky Floral",
      "Shop The Olphactory Musk Silhouette Reed Diffuser 500ml, a large reed diffuser with a clean musk, orange and mimosa scent. Free UK delivery over £40."),
     "A generous reed diffuser that fills larger rooms with clean musk, sunny orange and soft mimosa.",
     "The Olphactory Musk Silhouette Reed Diffuser 500ml is a unisex home fragrance from the White Insignia collection, in the large size made for living rooms and open spaces. "
     "Its scent starts bright with orange, softens through a powdery, golden mimosa heart and comes to rest on smooth musk. "
     "That musky base is the 'silhouette' – a clean, comforting outline that stays in the background and makes a room feel fresh and lived-in at the same time. "
     "With 500ml of fragrance oil, it keeps scenting a busy room for longer.",
     [("Top", "Orange"), ("Heart", "Mimosa"), ("Base", "Musk")],
     [("Product Name", "White Insignia Musk Silhouette Reed Diffuser"), ("Scent Family", "Musky · Floral · Citrus"),
      ("Best For", "Living rooms, hallways and open-plan spaces – all year round")],
     [("Made for bigger rooms", "the 500ml bottle has the capacity to scent a lounge or open-plan space."),
      ("Clean comfort", "a soft musk that feels like freshly laundered linen in the air."),
      ("Brightened with orange", "a sunny citrus touch keeps the musk light and uplifting."),
      ("Stylish centrepiece", "a substantial bottle that sits well on a console or sideboard.")],
     [("What does Musk Silhouette smell like?", "Clean, soft musk at its core, with a bright touch of orange at first and a powdery mimosa heart."),
      ("How many reeds should I use in a large room?", "Start with most of the reeds for a larger space and remove a few if the scent feels too strong; turn them over to refresh it."),
      ("Is there a matching candle?", "Musk Silhouette is also made as a White Insignia scented candle with the same orange, mimosa and musk scent.")],
     "done",
     "500ml reed diffuser: Notino UK (The Olphactory White Insignia Musk Silhouette reed diffuser 500ml, ABI02177, citrus/floral). " + MUSK_NOTE +
     "Matching candle: Brown Thomas. EAN 8435474429842 not found online (sequence next to Majestic Symphony reed 500ml 8435474429835). Supplier form 'Room Spray' corrected to reed diffuser. Category Bath & Body / Reed Diffusers; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 8 Pause Cashmere Reed Diffuser 250ml
reed("8435474409974", "The Olphactory Pause Cashmere Reed Diffuser 250ml", "250", "250ml / 8.5 fl oz",
     ["Pause", "Cashmere", "Powdery"],
     ("The Olphactory Pause Cashmere Reed Diffuser 250ml – Powdery Diffuser",
      "Shop The Olphactory Pause Cashmere Reed Diffuser 250ml, a soft, clean and powdery cashmere home fragrance for calm, cosy rooms. Free UK delivery."),
     "A soft, clean reed diffuser with the cocooning, powdery feel of cashmere.",
     "The Olphactory Pause Cashmere Reed Diffuser 250ml is a unisex home fragrance from the Pause range, created to help a room feel calm and unhurried. "
     "Its cashmere accord is clean and powdery, with a soft, comforting texture that recalls a favourite knit or freshly washed throw. "
     "Rather than shouting, it creates a gentle background scent that makes a space feel tidy, warm and relaxed – exactly the pause the name promises. "
     "The 250ml bottle is a good size for bedrooms, bathrooms and smaller living spaces.",
     [],
     [("Product Name", "Pause Cashmere Reed Diffuser"), ("Scent Family", "Powdery · Clean · Soft"),
      ("Best For", "Bedrooms, bathrooms and reading nooks – all year round")],
     [("Calm in a bottle", "a soft, unobtrusive scent for winding down at the end of the day."),
      ("Clean and powdery", "a fresh, cosy character that suits almost any decor."),
      ("No flame needed", "continuous fragrance with nothing to light or blow out."),
      ("Gentle gift", "an easy-to-love scent for anyone who prefers subtle home fragrance.")],
     [("What does cashmere smell like as a fragrance?", "Cashmere is a soft, clean and powdery accord – think of the comforting feel of a fine knit rather than a single flower or fruit."),
      ("Is Pause Cashmere a sweet scent?", "No. It is soft and powdery rather than sugary, making it a calm, clean choice for bedrooms and bathrooms."),
      ("How can I make it stronger?", "Add more reeds or turn them over more often. A warmer room will also release the scent more quickly.")],
     "needs-review",
     "NEEDS REVIEW: no reliable note list – TJ Hughes 250ml (grass, lavender, wild flowers / iris, gardenia / musk, amber) and TJ Hughes 100ml (bergamot / cashmere, musk / cedarwood, amber) disagree, so no pyramid shown; scent kept to 'clean, powdery cashmere'. "
     "EAN 8435474409974 = Notino IE image (Olphactory Cashmere (Pause) reed diffuser 250ml, ABI01378: cashmere, 'clean, powdery scent'). 250ml reed diffuser also TJ Hughes (SKU 6149451); soft powdery character TJ Hughes 100ml. "
     "Supplier form 'Atomiser' corrected to reed diffuser. Category Bath & Body / Reed Diffusers; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 9 Radiant Spiced Tangerine Reed Diffuser 100ml
TANG_NOTE = ("NEEDS REVIEW: only one retailer found (TJ Hughes 100ml SKU 6149055 + 500ml SKU 6164225, reed diffuser with reeds); its two pages give different note lists (100ml: tangerine, citrus, warm spice; 500ml: spice, cinnamon, tangerine / amber, leather / green notes, patchouli, rose), "
             "so the scent is kept to tangerine + warm spice (both pages and the name). A Notino UK page for 'The Olphactory Spiced Tangerine aroma diffuser' exists but could not be read. EAN not found online. ")
reed("8435474429934", "The Olphactory Radiant Spiced Tangerine Diffuser 100ml", "100", "100ml / 3.4 fl oz",
     ["Radiant", "Tangerine", "Spicy"],
     ("The Olphactory Radiant Spiced Tangerine Reed Diffuser 100ml – Citrus",
      "Shop The Olphactory Radiant Spiced Tangerine Reed Diffuser 100ml, a bright, juicy tangerine home scent warmed with spice. Free UK delivery over £40."),
     "A small, cheerful reed diffuser – juicy tangerine warmed by a glow of spice.",
     "The Olphactory Radiant Spiced Tangerine Reed Diffuser 100ml is a unisex home fragrance from the Radiant range, in a compact size for desks, shelves and smaller rooms. "
     "It opens with bright, juicy tangerine that instantly lifts the mood, then a warm spiced note develops underneath, giving the citrus a cosy, glowing depth. "
     "That balance of sunny fruit and gentle warmth is what makes it radiant – fresh enough for daytime, comforting enough for darker evenings. "
     "The reeds release the scent steadily with no flame needed.",
     [("Key notes", "Tangerine, Warm Spice")],
     [("Product Name", "Radiant Spiced Tangerine Reed Diffuser"), ("Scent Family", "Citrus · Spicy"),
      ("Best For", "Home offices, kitchens and small rooms – brilliant through autumn and the festive season")],
     [("Instant mood-lifter", "juicy tangerine brings a burst of brightness to a small space."),
      ("Warm, not sharp", "a touch of spice softens the citrus into something cosy."),
      ("Compact 100ml", "fits neatly on a desk, windowsill or bathroom shelf."),
      ("Stocking-filler friendly", "a cheerful, affordable gift with a seasonal feel.")],
     [("Is Spiced Tangerine a festive scent?", "Its mix of tangerine and warm spice feels especially festive in winter, but it is bright and fresh enough to enjoy all year."),
      ("Is the 100ml size enough for a living room?", "It is best suited to smaller spaces such as a desk, bathroom or hallway; for a larger living room, the 500ml version is the better choice."),
      ("Does it smell like real fruit?", "It opens with a juicy, natural-feeling tangerine before the warmer spiced note comes through.")],
     "needs-review",
     TANG_NOTE + "Supplier form 'Room Spray' corrected to reed diffuser (TJ Hughes). Category Bath & Body / Reed Diffusers; supplier category Fragrance. Unisex = supplier.")

# ---------------------------------------------------------------- 10 Radiant Spiced Tangerine Reed Diffuser 500ml
reed("8435474429972", "The Olphactory Radiant Spiced Tangerine Diffuser 500ml", "500", "500ml / 16.9 fl oz",
     ["Radiant", "Tangerine", "Citrus"],
     ("The Olphactory Radiant Spiced Tangerine Reed Diffuser 500ml – Spicy",
      "Shop The Olphactory Radiant Spiced Tangerine Reed Diffuser 500ml, a large reed diffuser that fills a room with warm, spiced tangerine. Free UK delivery."),
     "A large, glowing reed diffuser that fills the home with sunny tangerine and comforting spice.",
     "The Olphactory Radiant Spiced Tangerine Reed Diffuser 500ml is a unisex home fragrance from the Radiant range, in the big size made for living rooms, kitchens and entrance halls. "
     "Sparkling tangerine leads the way with a fresh, sweet-tart brightness, while warm spice builds beneath it to wrap the citrus in a welcoming glow. "
     "In a larger room the effect is uplifting and homely at once – like the scent of a kitchen at the start of the festive season. "
     "With 500ml of fragrance oil, it keeps the room scented for longer between refills.",
     [("Key notes", "Tangerine, Warm Spice")],
     [("Product Name", "Radiant Spiced Tangerine Reed Diffuser"), ("Scent Family", "Citrus · Spicy"),
      ("Best For", "Living rooms, kitchens and hallways – autumn, winter and festive gatherings")],
     [("A warm welcome", "a bright, spiced citrus scent that greets guests in the hallway."),
      ("Sized for big spaces", "500ml of fragrance oil for living rooms and open-plan kitchens."),
      ("Festive without the fuss", "a seasonal, cosy feel with no candles to watch."),
      ("Generous gift", "an impressive, cheerful present for hosts and housewarmings.")],
     [("How is the 500ml different from the 100ml?", "It is the same Radiant Spiced Tangerine scent in a much larger bottle, giving more fragrance oil for bigger rooms and longer use."),
      ("Is it more fresh or more warm?", "Both: tangerine gives a fresh, juicy opening and the warm spice adds depth, so it sits nicely between zesty and cosy."),
      ("Where is the best place to put it?", "A hallway, kitchen or living room works well. Keep it away from direct sunlight and radiators so the oil lasts longer.")],
     "needs-review",
     TANG_NOTE + "Supplier form 'Room Spray' corrected to reed diffuser (TJ Hughes 500ml). Category Bath & Body / Reed Diffusers; supplier category Fragrance. Unisex = supplier.")

# price / qty exactly from items.json
import json as _j
_items = {x["barcode"]: x for x in _j.load(open(OUT + "/items.json"))}
for p in P:
    it = _items[p["bc"]]
    p["price"], p["qty"] = it["price"], it["qty"]
    p["prod_row"], p["ws_row"], p["dp_row"] = it["prod_row"], it["ws_row"], it["dp_row"]
    p["stockfile_name"], p["supplier_stock"], p["supplier_price"], p["folder_link"] = it["stockfile_name"], it["supplier_stock"], it["supplier_price"], it["folder_link"]
assert len(P) == len(_items)
write_outputs(OUT)
