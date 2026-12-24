import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e25"

# runtime additions (reported in result.json)
GPC["home-fragrance"] = 592   # Google: Home & Garden > Decor > Home Fragrances (tip in WORKER_BRIEF; c13 precedent)

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def how(*steps): return ("How to Use", ul(list(steps)))
def scent(*pairs): return ("Scent Profile", kd(list(pairs)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
OL = "The Olphactory"
BB = "Bath & Body"   # precedent (c13/d26): home fragrance listed under Bath & Body, supplier category Fragrance
FLOZ_H = {"100": "100ml / 3.38 fl oz", "250": "250ml / 8.45 fl oz", "500": "500ml / 16.9 fl oz"}

def diff(bc, title, pname, size, price, qty, tags_extra, seo, hook, opening, blocks, family, best, love, faqs, status, note, form="Reed Diffuser"):
    item(BB, bc, title, OL, "Unisex", price, qty, form, size, "ml", "reed-diffuser", GPC["home-fragrance"], {},
         [OL, "Unisex", BB, "Home Fragrance", "Reed Diffuser"] + tags_extra, seo, hook, opening, blocks,
         [("Brand", f"{OL} (Ambientair, Spain)"), ("Product Name", pname), ("Product Type", "Reed diffuser (home fragrance)"),
          ("Volume", FLOZ_H[size]), ("Gender", "Unisex"), ("Scent Family", family), ("Best For", best)],
         love, faqs, status, note, ptype=BB)

# ---------------------------------------------------------------- 1 Ted Baker Floralicious Isla EDT 100ml
frag(bc="5060412679398", vendor="Ted Baker", title="Ted Baker Floralicious Isla Eau de Toilette 100ml", gender="Women", size="100",
     price="34.49", qty=3, **EDT,
     pyr=[("Top", "Orange Blossom, Bamboo"), ("Heart", "Sea Spray, Lotus, White Flowers"), ("Base", "Amber, Vetiver, Cedar")],
     family="Aquatic · Floral · Woody", best_for="Daytime, office and weekends away – spring and summer especially",
     hook="A breezy coastal floral for her – orange blossom and sea spray drifting over lotus and soft cedar.",
     opening="Ted Baker Floralicious Isla Eau de Toilette 100ml is a light, fresh aquatic floral for women from the Floralicious collection, inspired by the calm of the coast. "
             "It opens brightly, with orange blossom and green bamboo giving a clean, citrus-tinged lift. "
             "As it settles, a salty sea-spray accord meets watery lotus and white flowers, so the scent feels like a walk along the shore on a warm day. "
             "The dry-down is gentle and grounded – amber, vetiver and cedar add a soft woody warmth that keeps the freshness from fading too quickly.",
     love=[("Seaside freshness", "the sea-spray and lotus heart gives an airy, just-showered clarity that never feels heavy."),
           ("Easy everyday wear", "as a light eau de toilette it is simple to reapply through the day, from desk to weekend."),
           ("Soft woody finish", "amber, vetiver and cedar leave a quietly warm trail once the brighter notes settle."),
           ("A thoughtful gift", "a cheerful, wearable Ted Baker scent for anyone who loves clean, summery florals.")],
     faqs=[("Is Isla a sweet perfume?", "No. It is a fresh aquatic floral rather than a sweet or gourmand scent – the sweetness is limited to a soft touch of orange blossom, balanced by sea spray and woods."),
           ("Is it suitable for the office?", "Yes. Its clean, watery character and eau de toilette strength make it easy to wear in close quarters, and it is light enough to reapply at lunchtime."),
           ("Is Isla part of a collection?", "Yes. It belongs to Ted Baker's Floralicious range of women's eaux de toilette, each built around a different floral theme – Isla is the coastal, aquatic one.")],
     note="Notes, aquatic floral character, 'inspired by the coast', 100ml EDT and women = Superdrug (EAN 5060412679398 match, sold by Ted Baker Beauty) + JustMyLook; Cosmetify lists the same notes untiered. "
          "Top 'citrus/cologne' wording differs between sources, so only orange blossom and bamboo shown. Retail name is 'Floralicious Isla' (all 3 sources) – used in the title; supplier name 'Isla'. Longevity described generally.",
     seo_t="Ted Baker Floralicious Isla Eau de Toilette 100ml – Women's Aquatic",
     seo_d="Shop Ted Baker Floralicious Isla 100ml Eau de Toilette for women. A fresh aquatic floral with orange blossom, sea spray, lotus and soft cedar.",
     of=["Aquatic", "Floral", "Fresh"], fr=["Aquatic", "Floral", "Fresh"], pname="Floralicious Isla")

# ---------------------------------------------------------------- 2-3 Acqua Bergamota 250ml / 500ml
diff("8435474429729", "The Olphactory Acqua Bergamota Reed Diffuser 250ml", "White Insignia Acqua Bergamota Reed Diffuser", "250", "31.99", 1,
     ["Bergamot", "Citrus", "White Insignia"],
     ("The Olphactory Acqua Bergamota Reed Diffuser 250ml – Citrus Home Scent",
      "Shop The Olphactory Acqua Bergamota Reed Diffuser 250ml. A sunny citrus home scent of bergamot, white peach and cedar. Free UK delivery over £40."),
     "A sun-washed Italian citrus for your home – zesty bergamot, soft white peach and a clean cedar finish.",
     "The Olphactory Acqua Bergamota Reed Diffuser 250ml is a unisex home fragrance from the White Insignia collection by Spanish house Ambientair, inspired by a sunny day in Reggio Calabria, the home of bergamot. "
     "Bergamot leads, bright and sparkling, bringing the fresh lift its name promises. "
     "A soft white peach rounds off the citrus with a gentle, juicy smoothness, and cedar underneath gives the blend a dry, clean backbone so it stays elegant rather than sharp. "
     "The reeds draw the oil up from the glass bottle and release it into the room without flame or electricity.",
     [scent(("Character", "Fresh · Citrus · Fruity · Woody"), ("Notes", "Bergamot, white peach, cedar")),
      how("Remove the stopper and place the reeds in the bottle.",
          "Turn the reeds over from time to time to refresh the scent; use more reeds for a stronger effect.",
          "Stand on a stable surface away from heat, and keep oil off furniture and fabrics.",
          "Keep out of reach of children and pets; if oil touches skin or eyes, rinse with water.")],
     "Citrus · Fruity · Woody", "Kitchens, hallways and living rooms – lovely all year, brightest in spring and summer",
     [("Mediterranean sunshine", "bergamot and white peach bring an uplifting, holiday feel to everyday rooms."),
      ("Clean, never sharp", "a cedar base softens the citrus so it stays polished."),
      ("Flame-free fragrance", "scents the room continuously with no candle or plug to watch."),
      ("Mid-size bottle", "250ml suits a living room or open-plan kitchen without dominating it.")],
     [("What is Reggio Calabria to do with the scent?", "Reggio Calabria in southern Italy is famous for its bergamot groves, and The Olphactory uses it as the inspiration: the scent is built around bergamot, with white peach and cedar."),
      ("Is it good for a kitchen?", "Yes. Fresh citrus scents like bergamot work well in kitchens and dining spaces, where they feel clean and bright rather than heavy."),
      ("How is it different from the 500ml?", "It is the same Acqua Bergamota fragrance in a smaller 250ml bottle, better suited to a single room; the 500ml is a large-format bottle for bigger spaces.")],
     "done",
     "Notes bergamot, white peach, cedar + 'Reggio Calabria' inspiration + White Insignia collection + 250ml + made in Spain = Brown Thomas (The Olphactory White Insignia Aqua Bergamota Diffuser 250ml) + TJ Hughes 500ml page and Notino 500ml (same notes). "
     "TJ Hughes' own 250ml page lists different notes (bergamot, lemon, lavender, rosemary, green tea, musk, cedarwood, amber) – looks generic, not used. EAN 8435474429729 not found online. "
     "Supplier form 'Room Spray' corrected to reed diffuser (retailers). Reed count not stated by sources – not claimed. Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.")

diff("8435474429798", "The Olphactory Acqua Bergamota Reed Diffuser 500ml", "White Insignia Acqua Bergamota Reed Diffuser", "500", "31.99", 1,
     ["Bergamot", "Citrus", "White Insignia"],
     ("The Olphactory Acqua Bergamota Reed Diffuser 500ml – Large Citrus",
      "Shop The Olphactory Acqua Bergamota Reed Diffuser 500ml, a large-format citrus diffuser with bergamot, white peach and cedarwood. Free UK delivery."),
     "Big, bright and breezy – a large bottle of Calabrian bergamot and white peach over cedarwood.",
     "The Olphactory Acqua Bergamota Reed Diffuser 500ml is a large-format unisex home fragrance from Ambientair's White Insignia line, designed to bring the feel of southern Italy's bergamot coast into generous spaces. "
     "The first impression is pure citrus: bergamot, crisp and luminous, freshens the air the moment the reeds are in. "
     "Soft white peach then adds a rounded fruitiness, and a base of cedarwood keeps everything clean, dry and grown-up. "
     "Natural rattan reeds carry the oil up from the glass bottle, giving continuous fragrance with no flame, heat or electricity.",
     [scent(("Character", "Citrus · Fruity · Woody"), ("Notes", "Bergamot, white peach, cedarwood")),
      how("Take out the stopper and stand the rattan reeds in the oil.",
          "Flip the reeds now and then for a fresh burst of scent.",
          "Place on a flat, protected surface out of direct sunlight; oil can mark wood and fabric.",
          "Keep away from children and pets, and rinse well if oil gets on skin or in eyes.")],
     "Citrus · Fruity · Woody", "Large living areas, open-plan spaces, hallways and offices – all year round",
     [("Made for big rooms", "the 500ml bottle has the reach and staying power for open-plan living."),
      ("Uplifting citrus", "bergamot and white peach make a space feel fresh and welcoming."),
      ("No flame, no plug", "rattan reeds diffuse the scent continuously and safely."),
      ("Statement piece", "a generous glass bottle that looks good on a console or sideboard.")],
     [("Is 500ml too strong for a small room?", "It can be. The large bottle suits big or open-plan spaces; for a small room use fewer reeds, or choose the 250ml version."),
      ("Does it smell like a cologne?", "It shares bergamot with many classic colognes, but here the citrus is softened by white peach and cedarwood, so it reads as a clean home fragrance."),
      ("Are reeds included?", "Yes. Retailers describe it as a reed diffuser with natural rattan reeds in a glass bottle.")],
     "done",
     "Notes bergamot, white peach, cedar(wood) + reed diffuser + 500ml = TJ Hughes (500ml, rattan reeds, glass bottle, Reggio Calabria) + Notino UK (White Insignia Acqua Bergamota, 500ml, glass, reed; EAN 8435474429798 in image path); Brown Thomas 250ml agrees on notes. "
     "Supplier form 'Room Spray' corrected to reed diffuser. Reed count not stated – not claimed. Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.")

# ---------------------------------------------------------------- 4-5 Amber Whisper 250 / 500 (needs-review)
AW_NOTE = ("NEEDS REVIEW: notes not confirmed. Only TJ Hughes lists Amber Whisper, and its two pages contradict each other "
           "(250ml: bergamot, pink pepper / jasmine, rose, clove / amber, sandalwood, musk; 500ml: cedarwood, moss, golden amber). "
           "No second source (Notino, Brown Thomas, Makeup, brand catalogue) or EAN match found, so description kept general (amber from the name only). ")
diff("8435474429743", "The Olphactory Amber Whisper Reed Diffuser 250ml", "Amber Whisper Reed Diffuser", "250", "31.99", 1,
     ["Amber", "Warm"],
     ("The Olphactory Amber Whisper Reed Diffuser 250ml – Warm Amber",
      "Shop The Olphactory Amber Whisper Reed Diffuser 250ml, a warm, softly glowing amber home fragrance for cosy rooms. Free UK delivery over £40."),
     "A soft, glowing amber for your home – warm, comforting and quietly refined.",
     "The Olphactory Amber Whisper Reed Diffuser 250ml is a unisex home fragrance from Spanish house Ambientair, created to bring a warm, cocooning mood into a room. "
     "As the name suggests, amber is at its heart – a rich, golden and slightly resinous warmth – and the 'whisper' is in its delivery: a gentle, steady diffusion rather than a loud burst of scent. "
     "It is the kind of fragrance that makes a living room or bedroom feel settled and inviting on darker evenings. "
     "The reeds draw the oil up from the bottle and release it without flame or electricity.",
     [how("Remove the stopper and place the reeds in the oil.",
          "Turn the reeds occasionally to refresh the fragrance; add or remove reeds to adjust strength.",
          "Keep the bottle upright on a stable, protected surface away from heat sources.",
          "Keep out of reach of children and pets; rinse with water if oil touches skin or eyes.")],
     "Amber · Warm", "Living rooms and bedrooms – autumn and winter evenings especially",
     [("Cosy atmosphere", "a warm amber mood that makes a room feel calm and welcoming."),
      ("Gentle diffusion", "soft, continuous scent rather than an overpowering hit."),
      ("Flame-free", "no candle to watch, so it can be left to scent the room all day."),
      ("Easy gift", "a warm, crowd-pleasing home scent for Christmas or a housewarming.")],
     [("What does amber smell like in a home fragrance?", "Amber is a warm, golden, softly resinous accord – cosy and enveloping rather than fresh or floral."),
      ("Which room suits Amber Whisper?", "Its warm character suits living rooms and bedrooms, especially in the colder months and for relaxed evenings."),
      ("Can I make the scent stronger?", "Yes. Use more reeds and turn them more often; use fewer reeds for a lighter effect in a smaller room.")],
     "needs-review",
     AW_NOTE + "TJ Hughes 250ml page calls it a reed diffuser (reeds into oil); supplier form 'Room Spray' corrected. EAN 8435474429743 not found online. "
     "Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.")

diff("8435474429811", "The Olphactory Amber Whisper Diffuser 500ml", "Amber Whisper Diffuser", "500", "31.99", 1,
     ["Amber", "Warm", "Large Format"],
     ("The Olphactory Amber Whisper Diffuser 500ml – Large Amber Diffuser",
      "Shop The Olphactory Amber Whisper Diffuser 500ml, a large-format diffuser with a warm amber character for cosy evenings. Free UK delivery over £40."),
     "A generous bottle of golden warmth – amber that settles softly over a whole room.",
     "The Olphactory Amber Whisper Diffuser 500ml is a large-format unisex home fragrance from Ambientair in Spain, made to fill bigger spaces with a cosy, sophisticated evening feel. "
     "Amber gives the scent its identity: warm, golden and gently resinous, the kind of note that makes a room feel lived-in and relaxed. "
     "True to the 'whisper' in its name, it diffuses quietly and steadily, building a comforting background warmth rather than a strong first hit. "
     "The 500ml size is intended for open-plan living areas, hallways or larger rooms.",
     [how("Open the bottle and insert the reeds into the fragrance oil.",
          "Turn the reeds every few days to lift the scent; fewer reeds give a lighter effect.",
          "Stand on a flat, protected surface out of direct sun – oil can mark furniture.",
          "Keep away from children and pets; rinse with plenty of water after skin or eye contact.")],
     "Amber · Warm", "Large living areas, hallways and open-plan spaces – cosy autumn and winter evenings",
     [("Sized for big spaces", "500ml gives generous coverage for open-plan rooms."),
      ("Warm and relaxing", "golden amber sets a calm, end-of-day mood."),
      ("Low-effort fragrance", "no flame or electricity, just steady scent day after day."),
      ("Good value for size", "a large bottle that keeps a big room scented.")],
     [("Is it a reed diffuser or a spray?", "It is a diffuser that releases fragrance passively through reeds placed in the oil – it is not sprayed."),
      ("Is 500ml right for my room?", "It is designed for larger rooms or open-plan spaces; in a small room, use only a few reeds or choose the 250ml size."),
      ("Is Amber Whisper a winter scent?", "Its warm amber character is especially comforting in autumn and winter, though many people enjoy warm scents all year round in living rooms and bedrooms.")],
     "needs-review",
     AW_NOTE + "TJ Hughes 500ml page calls it a 'diffuser' (format not stated; 250ml page = reed diffuser); supplier form 'Atomiser' treated as diffuser – please check the box. EAN 8435474429811 not found online. "
     "Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.",
     form="Diffuser")

# ---------------------------------------------------------------- 6 Better Half Groom Cologne 500ml
diff("8435474425769", "The Olphactory Better Half Groom Cologne Reed Diffuser 500ml", "Better Half Groom Cologne Reed Diffuser", "500", "31.99", 3,
     ["Cologne", "Citrus", "Woody", "Better Half"],
     ("The Olphactory Better Half Groom Cologne Reed Diffuser 500ml",
      "Shop The Olphactory Better Half Groom Cologne Reed Diffuser 500ml – a fresh barbershop-style scent of lemon, basil, geranium and cedar for your home."),
     "A classic barbershop freshness for your home – zesty lemon and basil over clove, geranium and smooth sandalwood.",
     "The Olphactory Better Half Groom Cologne Reed Diffuser 500ml is a large-format unisex home fragrance from Ambientair, inspired by the clean, well-groomed scent of a traditional barbershop. "
     "Its 'cologne' promise comes through in the opening: sharp lemon, crisp green apple and aromatic basil, the same bright freshness as a splash of classic cologne. "
     "At the heart, clove adds a gentle spice while geranium and lily of the valley bring a soft, clean floral note. "
     "Cedar, amber and sandalwood settle underneath, giving the freshness a smooth, woody warmth that lingers in the room.",
     [("Fragrance Notes", kd([("Top", "Lemon, Green Apple, Basil"), ("Heart", "Clove, Geranium, Lily of the Valley"), ("Base", "Cedar, Amber, Sandalwood")])),
      how("Remove the stopper and slide the reeds into the bottle.",
          "Turn the reeds from time to time to boost the scent.",
          "Place on a stable, protected surface away from radiators and direct sunlight.",
          "Keep out of reach of children and pets; rinse with water if oil touches skin or eyes.")],
     "Citrus · Aromatic · Woody", "Offices, hallways, studies and living areas – all year round",
     [("Barbershop character", "a crisp, cologne-like freshness that feels clean and put-together."),
      ("Not too sweet", "basil, clove and cedar keep it aromatic rather than sugary – ideal for those who dislike floral-heavy scents."),
      ("Big-room coverage", "the 500ml bottle suits offices, hallways and open living spaces."),
      ("Great gift for him or her", "a smart home scent for a new home, a study or a groom-to-be.")],
     [("Does it smell like men's cologne?", "It is inspired by a classic barbershop, so it has a cologne-style opening of lemon, apple and basil, but the geranium and lily of the valley heart keep it balanced enough for any home."),
      ("Where works best for this scent?", "Its fresh, tidy character suits offices, studies, hallways and living rooms – anywhere you want a clean, welcoming feel."),
      ("Is there a smaller size?", "Yes. Better Half Groom Cologne is also sold as a 100ml reed diffuser, which suits a single smaller room.")],
     "done",
     "Full pyramid (lemon, green apple, basil / clove, geranium, lily of the valley / cedar, amber, sandalwood) = TJ Hughes (500ml, reed diffuser, barbershop inspiration, offices/hallways) + Notino UK 100ml (same 9 notes, citrus/woody, reed). "
     "100ml version = Notino + TJ Hughes 100ml URL. Barbershop inspiration only on TJ Hughes, but the 'Groom Cologne' name supports it. EAN 8435474425769 not found online. "
     "Supplier form 'Room Spray' corrected to reed diffuser. Reed count not stated – not claimed. Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.")

# ---------------------------------------------------------------- 7-9 Bliss Green Leaves diffusers 500 / 100 / 250
BGL_SRC = ("Notes grapefruit zest, vetiver, rhubarb, cedar, patchouli (citrus/spicy/woody) = TJ Hughes (100ml, 500ml and candle pages) + Makeup (makeup.jp diffuser 100/250ml, makeup.uk candle); Spanish brand Ambientair = both. "
           "Notino UK 100ml (EAN 8435474426391 in image path) lists a different composition (grapefruit peel, lapsang souchong, frankincense, labdanum, cedar, sandalwood, white patchouli) – the agreed notes grapefruit, cedar and patchouli are in all three; please check the box. ")
BGL_HOW = lambda a, b: how(a, b, "Stand on a stable surface away from heat and direct sunlight; oil can mark furniture.",
                           "Keep out of reach of children and pets; rinse with water if oil touches skin or eyes.")
diff("8435474426476", "The Olphactory Bliss Green Leaves Reed Diffuser 500ml", "Bliss Green Leaves Reed Diffuser", "500", "31.99", 3,
     ["Green", "Citrus", "Woody", "Bliss"],
     ("The Olphactory Bliss Green Leaves Reed Diffuser 500ml – Fresh Woody",
      "Shop The Olphactory Bliss Green Leaves Reed Diffuser 500ml: a calming, large-size diffuser of grapefruit zest, rhubarb, vetiver and cedar wood."),
     "A calming green retreat in a large bottle – zesty grapefruit and tangy rhubarb over earthy vetiver and cedar.",
     "The Olphactory Bliss Green Leaves Reed Diffuser 500ml is a large-format unisex home fragrance from Spanish house Ambientair, created for relaxation, meditation and spa-like moments at home. "
     "The 'green leaves' idea comes through as a fresh, outdoorsy brightness: grapefruit zest and rhubarb give a crisp, slightly tart lift. "
     "Vetiver adds an earthy, rooty depth, and cedar with patchouli ground the blend in a soft, woody calm – fresh enough for daytime, restful enough for winding down. "
     "The 500ml bottle is sized for larger rooms and open spaces.",
     [scent(("Character", "Citrus · Spicy · Woody"), ("Notes", "Grapefruit zest, rhubarb, vetiver, cedar, patchouli")),
      BGL_HOW("Take out the stopper and stand the reeds in the fragrance oil.", "Turn the reeds every few days to refresh the scent in a large room.")],
     "Citrus · Green · Woody", "Living rooms, open-plan spaces and home spas – all year round",
     [("Spa at home", "a fresh, grounding blend made for relaxing and switching off."),
      ("Tart and earthy", "rhubarb and grapefruit meet vetiver for a scent that is fresh without being sweet."),
      ("Large-room reach", "the 500ml size has the presence for open-plan living."),
      ("Gift-ready", "an easy present for anyone who loves natural, green home scents.")],
     [("Does it smell of actual leaves?", "It is more of a fresh, green impression than a literal leaf note: grapefruit and rhubarb give the crispness, while vetiver and cedar add an earthy, woody depth."),
      ("Is it relaxing?", "Yes. The Olphactory presents Bliss as a scent for relaxation, meditation and spa moments, and its calm woody base suits winding down."),
      ("Are there matching products?", "Yes. Bliss Green Leaves also comes as 100ml and 250ml reed diffusers and a 135g scented candle, so you can match rooms.")],
     "done",
     BGL_SRC + "500ml = TJ Hughes (500ml reed diffuser) + supplier. EAN 8435474426476 not found online. Supplier form 'Atomiser' corrected to reed diffuser. Reed count not stated – not claimed. "
     "Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.")

diff("8435474426391", "The Olphactory Bliss Green Leaves Reed Diffuser 100ml", "Bliss Green Leaves Reed Diffuser", "100", "20.49", 5,
     ["Green", "Citrus", "Woody", "Bliss"],
     ("The Olphactory Bliss Green Leaves Reed Diffuser 100ml – Green Citrus",
      "Shop The Olphactory Bliss Green Leaves Reed Diffuser 100ml, a compact green-citrus diffuser with grapefruit, rhubarb and vetiver. Free UK delivery."),
     "A little breath of fresh air – grapefruit, rhubarb and vetiver in a compact diffuser for small spaces.",
     "The Olphactory Bliss Green Leaves Reed Diffuser 100ml is a compact unisex home fragrance from Ambientair in Spain, designed to bring a cosy, restful feel to smaller rooms. "
     "It opens with sparkling grapefruit zest and a juicy, tangy note of rhubarb that feels like freshly crushed greenery. "
     "Beneath, vetiver gives an earthy warmth while cedar and patchouli settle it into a smooth, woody finish. "
     "Its small size makes it ideal for a bathroom, desk, bedside or guest room.",
     [scent(("Character", "Citrus · Spicy · Woody"), ("Notes", "Grapefruit zest, rhubarb, vetiver, cedar, patchouli")),
      BGL_HOW("Remove the stopper and place the reeds in the bottle.", "For a softer scent in a tiny room, use just a few reeds.")],
     "Citrus · Green · Woody", "Bathrooms, bedrooms, desks and guest rooms – all year round",
     [("Perfect for small spaces", "100ml is just right for a bathroom, desk or bedside table."),
      ("Fresh and calming", "zesty citrus and earthy vetiver create a quiet, spa-like mood."),
      ("Simple to use", "no flame or plug – the reeds do the work."),
      ("Lovely stocking filler", "a small, affordable gift for anyone who likes green scents.")],
     [("Is 100ml enough for a living room?", "It is best for smaller rooms such as bathrooms, bedrooms or a home office; for a large living area the 250ml or 500ml size will have more presence."),
      ("Is the scent sweet?", "No. Rhubarb and grapefruit give it a tart freshness, and vetiver, cedar and patchouli keep the finish dry and woody."),
      ("Would it suit a bathroom?", "Yes. Its clean, fresh character suits bathrooms well, and the compact bottle fits easily on a shelf or windowsill.")],
     "done",
     BGL_SRC + "100ml = TJ Hughes 100ml + Notino 100ml (EAN match) + makeup.jp. Supplier form 'Atomiser' corrected to reed diffuser. Reed count not stated – not claimed. "
     "Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.")

diff("8435474426438", "The Olphactory Bliss Green Leaves Reed Diffuser 250ml", "Bliss Green Leaves Reed Diffuser", "250", "23.49", 3,
     ["Green", "Citrus", "Woody", "Bliss"],
     ("The Olphactory Bliss Green Leaves Reed Diffuser 250ml – Fresh Green",
      "Shop The Olphactory Bliss Green Leaves Reed Diffuser 250ml. A relaxing citrus, spicy and woody home scent of grapefruit, rhubarb, cedar and patchouli."),
     "Fresh greenery meets soft woods – grapefruit and rhubarb brightening a calm base of cedar and patchouli.",
     "The Olphactory Bliss Green Leaves Reed Diffuser 250ml is a mid-size unisex home fragrance by Spanish house Ambientair, made to create a relaxed, cosy atmosphere for everyday living. "
     "Grapefruit zest leads with a clean, invigorating sparkle, joined by rhubarb for a crisp, faintly tart green edge. "
     "As the scent fills the room, vetiver brings an earthy, slightly spicy depth, and cedar and patchouli wrap it in a soft woody calm. "
     "The 250ml bottle is a versatile size for a bedroom, living room or kitchen.",
     [scent(("Character", "Citrus · Spicy · Woody"), ("Notes", "Grapefruit zest, rhubarb, vetiver, cedar, patchouli")),
      BGL_HOW("Open the bottle and insert the reeds into the oil.", "Flip the reeds now and then – more reeds give a stronger scent.")],
     "Citrus · Green · Woody", "Bedrooms, living rooms and kitchens – all year round",
     [("The all-rounder size", "250ml scents an average room nicely and lasts well."),
      ("Fresh but grounded", "bright citrus up top, calming woods beneath."),
      ("Relaxing mood", "made for unwinding, meditation and spa-style evenings in."),
      ("Matches the range", "pair it with the Bliss Green Leaves candle for a layered scent.")],
     [("Which size should I choose?", "The 250ml suits a typical bedroom or living room; choose 100ml for a small space or 500ml for open-plan areas."),
      ("What are the main notes?", "Grapefruit zest and rhubarb give the freshness, with vetiver, cedar and patchouli giving it an earthy, woody depth."),
      ("Can I use it with the matching candle?", "Yes. The Bliss Green Leaves candle shares the same fragrance, so you can use the diffuser by day and light the candle for evenings.")],
     "done",
     BGL_SRC + "250ml = makeup.jp (100ml and 250ml) + supplier. EAN 8435474426438 not found online. Supplier form 'Atomiser' corrected to reed diffuser. Reed count not stated – not claimed. "
     "Listed as Bath & Body / Reed Diffusers like earlier diffusers; supplier category Fragrance. Unisex = supplier. No Safety Gate/recall found.")

# ---------------------------------------------------------------- 10 Bliss Green Leaves Candle 135g
item(BB, "8435474426599", "The Olphactory Bliss Green Leaves Scented Candle 135g", OL, "Unisex", "19.49", 4,
     "Candle", "135", "g", "candle", GPC["candle"], {},
     [OL, "Unisex", BB, "Candle", "Scented Candle", "Home Fragrance", "Green", "Citrus", "Woody"],
     ("The Olphactory Bliss Green Leaves Scented Candle 135g – Fresh Woody",
      "Shop The Olphactory Bliss Green Leaves Scented Candle 135g, a relaxing glass candle of grapefruit zest, rhubarb, vetiver, cedar and patchouli."),
     "Candlelight with a fresh, green soul – zesty grapefruit and rhubarb softened by vetiver, cedar and patchouli.",
     "The Olphactory Bliss Green Leaves Scented Candle 135g is a unisex scented candle in glass from Spanish home fragrance house Ambientair, made for meditation, relaxation, spa moments and romantic evenings. "
     "Once lit, grapefruit zest and rhubarb release a bright, slightly tart freshness that keeps the room feeling clean. "
     "As the wax pool builds, vetiver adds an earthy warmth and cedar and patchouli settle the scent into a calm, woody glow. "
     "The glass container keeps the wax neatly in place as it burns.",
     [scent(("Character", "Citrus · Spicy · Woody"), ("Notes", "Grapefruit zest, rhubarb, vetiver, cedar, patchouli")),
      ("Candle Care", ul(["Trim the wick short before each lighting.",
                          "Burn away from draughts, on a heat-resistant surface.",
                          "Never leave a burning candle unattended; keep away from children, pets and anything flammable.",
                          "If the candle drips or smokes, put it out, let the wax set and trim the wick before relighting."]))],
     [("Brand", f"{OL} (Ambientair, Spain)"), ("Product Name", "Bliss Green Leaves Scented Candle"), ("Product Type", "Scented candle in glass"),
      ("Weight", "135g / 4.76 oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Green · Woody"),
      ("Best For", "Baths, reading corners and relaxed evenings – all year round")],
     [("Instant calm", "a fresh, woody scent made for switching off after a long day."),
      ("Fresh, not sugary", "grapefruit and rhubarb keep it bright, perfect if you avoid sweet candles."),
      ("Tidy glass jar", "the wax stays neatly in its container as it burns."),
      ("Match your diffuser", "the same scent as the Bliss Green Leaves reed diffusers.")],
     [("Is this a good bath-time candle?", "Yes. The Olphactory suggests it for relaxation and spa-style moments, and its fresh, woody scent suits a calm soak or a quiet evening in."),
      ("Does it smell the same as the diffuser?", "Retailers list the same notes – grapefruit zest, rhubarb, vetiver, cedar and patchouli – for the candle and the Bliss Green Leaves diffusers."),
      ("Is 135g a small candle?", "It is a compact size, ideal for a bathroom, bedside table or desk, and a nice gift alongside a matching diffuser.")],
     "done",
     BGL_SRC + "Candle in glass, made in Spain, meditation/relaxation/spa/romantic use, care tips = makeup.uk (lists 200g) + TJ Hughes 135g candle page (same notes and uses). "
     "135g = TJ Hughes + supplier + brand catalogue (135g jar candle in the range); makeup.uk's 200g and 40h burn time not used. Wax type not specified by sources – not claimed. EAN 8435474426599 not found online. "
     "Listed as Bath & Body / Candles like earlier candles; supplier category Fragrance. Candle category: no target-gender metafield; mf empty. Unisex = supplier. No Safety Gate/recall found.")

write_outputs(OUT)
