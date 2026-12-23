import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
GV = "Givenchy"

# ---------------------------------------------------------------- 1 FCUK 3 Her Body Spray 250ml
frag(bc="0085715674050", vendor="FCUK", title="FCUK 3 Her Body Spray 250ml", gender="Women", size="250", price="13.99", qty=5,
     pyr=[], family="Fruity · Floral", best_for="Everyday wear, the gym bag and quick refreshes – all year round",
     conc="Body Spray", concl="Body Spray", abbr="Body Spray", volume="250ml / 8.5 fl oz",
     hook="A light, fruity-floral body spray from FCUK 3 Her, made for a fresh, easy spritz whenever you need a lift.",
     opening="FCUK 3 Her Body Spray 250ml is a women's all-over body spray in the fruity-floral FCUK 3 Her scent from French Connection. "
             "It goes on bright and fruity, with a soft floral character that keeps it feminine and playful. "
             "As it settles, it leaves a gentle, fresh trail on the skin rather than a heavy perfume finish. "
             "As a body spray it is lighter than an eau de toilette, so it is made to be used generously and reapplied through the day.",
     love=[("Big 250ml can", "plenty of scent for daily use, after showers, workouts and nights out."),
           ("Light and wearable", "a fruity-floral freshness that is easy to wear from morning to evening."),
           ("Great value", "an affordable way to wear a French Connection fragrance every day."),
           ("Layer it up", "pairs well with the FCUK 3 Her eau de toilette if you want the scent to feel fuller.")],
     faqs=[("What does FCUK 3 Her Body Spray smell like?", "It is a light fruity-floral scent – fresh and feminine rather than sweet or heavy."),
           ("How should I use it?", "Spray over the body from around 20–30cm after showering or whenever you want to freshen up. Avoid the face and broken skin."),
           ("Will it last as long as a perfume?", "A body spray is lighter than an eau de toilette, so it is best reapplied during the day or layered with a matching fragrance.")],
     note="Supplier name 'FCUK 3 Body Spray 250ml', gender Women -> titled as FCUK 3 Her (UK retailers sell only the 'FCUK 3 Her 250ml Body Mist' in this size: Superdrug mp-00503354, McGrocer, Chemist Warehouse NZ). "
          "Fruity-floral = McGrocer + Cosmetify ('fruity, floral, fresh'). EAN 0085715674050 not found online. Notes not confirmed for the body spray (Parfumo lists the 2010 EDT: mandarin, pink pepper, red berries / gardenia, jasmine, rose / amber, blond woods, vanilla – single source) so no notes pyramid. "
          "NEEDS REVIEW: confirm 'Her' version and spray vs mist wording from the can. Taxonomy set to body mist hb-3-2-8-1. Women = supplier.",
     seo_t="FCUK 3 Her Body Spray 250ml – Women's Fruity Floral",
     seo_d="Shop FCUK 3 Her Body Spray 250ml for women. A light fruity-floral all-over body spray for a fresh lift every day. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral"], pname="FCUK 3 Her Body Spray", status="needs-review")
P[-1]["cat"] = TAXON["body-mist"]
P[-1]["desc"] = P[-1]["desc"].replace("Body Spray (Body Spray)", "Body Spray")

# ---------------------------------------------------------------- 2 Ghost gift set
frag(bc="5050456006076", vendor="Ghost", title="Ghost The Fragrance Eau de Toilette 30ml Gift Set with Scented Candle", gender="Women", size="30", price="33.49", qty=5,
     pyr=[("Top", "Rose"), ("Heart", "Jasmine, Sandalwood"), ("Base", "Vanilla, Amber, Musk")],
     family="Floral · Amber · Musky", best_for="Daytime and evenings all year round – and a cosy Christmas or birthday gift",
     hook="Ghost's original, romantic signature – soft rose and jasmine on a warm vanilla-musk base – paired with a candle in the same dreamy scent.",
     opening="The Ghost The Fragrance Gift Set for women pairs a 30ml Ghost The Fragrance Eau de Toilette, the brand's original scent, with a Ghost The Fragrance scented candle. "
             "The fragrance opens softly on rose, airy and romantic rather than sharp. "
             "Jasmine and creamy sandalwood follow in the heart, giving it a smooth, gently warm floral feel. "
             "It dries down on vanilla, amber and musk for a comforting, skin-close finish. "
             "Lighting the candle lets you carry the same mood from your skin into your home.",
     extra_blocks=[("What's Inside", ul(["Ghost The Fragrance Eau de Toilette spray, 30ml",
                                         "Ghost The Fragrance scented candle"]))],
     love=[("Scent for you and your space", "wear the eau de toilette and fill the room with the matching candle."),
           ("The Ghost original", "the soft, feminine floral that made the brand's name."),
           ("Handbag-friendly 30ml", "a compact bottle that is easy to carry for top-ups."),
           ("Ready to give", "a two-piece set that makes a thoughtful, cosy present.")],
     faqs=[("What is in the Ghost Original Gift Set?", "A 30ml Ghost The Fragrance Eau de Toilette spray and a Ghost The Fragrance scented candle."),
           ("Is Ghost The Fragrance the same as Ghost Original?", "Yes. Ghost The Fragrance is the brand's original scent, often called Ghost Original, in its frosted bottle."),
           ("What does the candle smell like?", "It is scented to match The Fragrance, so it shares its soft floral, musky-vanilla character.")],
     note="Set = 30ml The Fragrance EDT + The Fragrance scented candle per Beauty Bay ('Ghost The Fragrance 30ml Gift Set') + Trolley MWA860 + Cosmetify ('Ghost Original Gift Set EDT + Scented Candle 30ml'); candle size not stated anywhere so left out. "
          "Not the Boots 2024 set (EDT + pillow mist + eye patches). EAN 5050456006076 not found online. "
          "Notes = Lookfantastic + Escentual (hibiscus, rose petals, ambrette / jasmine, sandalwood, frankincense / vanilla, musk, amber, apricot), trimmed to notes also given by Notino + Well (rose, jasmine, sandalwood, vanilla, amber, musk); Notino tiers differ. "
          "Floral amber = Escentual + Notino. Women = supplier + sources.",
     seo_t="Ghost The Fragrance Eau de Toilette 30ml Gift Set with Candle – Women",
     seo_d="Shop the Ghost The Fragrance gift set for women: 30ml Eau de Toilette and a matching scented candle. A soft, romantic rose, jasmine and musk floral.",
     of=["Floral", "Musky"], fr=["Floral", "Rose", "Jasmine", "Vanilla"], pname="The Fragrance Eau de Toilette Gift Set",
     volume="30ml / 1 fl oz Eau de Toilette + scented candle", **EDT)

# ---------------------------------------------------------------- 3 Dahlia Divin EDP 100ml
frag(bc="3274872451148", vendor=GV, title="Givenchy Dahlia Divin Eau de Parfum 100ml", gender="Women", size="100", price="68.49", qty=3,
     pyr=[("Top", "Mirabelle Plum"), ("Heart", "Sambac Jasmine"), ("Base", "Sandalwood")],
     family="Floral · Fruity · Woody", best_for="Evenings, celebrations and elegant occasions – autumn and winter especially",
     hook="A golden, sensual floral – juicy mirabelle plum, radiant sambac jasmine and a creamy sandalwood glow.",
     opening="Givenchy Dahlia Divin Eau de Parfum 100ml is a luminous, powerfully feminine fragrance for women from Givenchy's Les Mythiques heritage collection. "
             "It opens with a ripe, golden mirabelle plum accord that feels sweet and sunny. "
             "The heart is a rich sambac jasmine absolute, lending a sensual, radiant floral fullness. "
             "It dries down on smooth sandalwood, which gives the bouquet warmth and depth. "
             "As an eau de parfum, it has a confident, lasting presence on the skin.",
     love=[("Couture glamour", "a refined Givenchy floral that feels polished and grown-up."),
           ("Simple, striking structure", "three bold accords that blend into a seamless golden trail."),
           ("Redesigned bottle", "the Les Mythiques flacon, with the original scent unchanged inside."),
           ("A luxurious gift", "a generous 100ml for someone who loves warm, elegant florals.")],
     faqs=[("Is the new Dahlia Divin bottle the same fragrance?", "Yes. Givenchy has redesigned the bottle as part of Les Mythiques, but the fragrance itself is unchanged."),
           ("Is Dahlia Divin sweet?", "It has a soft fruity sweetness from the mirabelle plum, balanced by rich jasmine and warm sandalwood, so it reads as elegant rather than sugary."),
           ("Is it suitable for daytime?", "It suits special occasions and evenings best, but a light application works well for dressed-up days, especially in cooler months.")],
     note="Notes = Givenchy UK site + Sephora UK (identical: mirabelle plum accord / sambac jasmine absolute / sandalwood essence; origin words India/China/Sri Lanka left out). "
          "Floral, woody, fruity family = Givenchy site. Les Mythiques + bottle redesigned, scent unchanged = Givenchy + Sephora. 100ml EDP = Sephora UK + Lookfantastic 14187451 + John Lewis. "
          "EAN 3274872451148 not found online (Givenchy 3274872… prefix). Women = supplier + sources.",
     seo_t="Givenchy Dahlia Divin Eau de Parfum 100ml – Women's Floral Woody",
     seo_d="Shop Givenchy Dahlia Divin 100ml Eau de Parfum for women. A golden, sensual floral with mirabelle plum, jasmine and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Jasmine", "Fruity", "Sandalwood"], pname="Dahlia Divin")

# ---------------------------------------------------------------- 4 Eau de Givenchy EDT 100ml
frag(bc="3274872367388", vendor=GV, title="Givenchy Eau de Givenchy Eau de Toilette 100ml", gender="Unisex", size="100", price="49.99", qty=5,
     pyr=[("Top", "Bergamot, Almond, Petitgrain"), ("Heart", "Orange Blossom"), ("Base", "White Musk")],
     family="Citrus · Floral · Musky", best_for="Sunny days, holidays and everyday wear – spring and summer especially",
     hook="A bright, carefree citrus-musk – sparkling bergamot and petitgrain, sunny orange blossom and a clean white-musk finish.",
     opening="Givenchy Eau de Givenchy Eau de Toilette 100ml is a fresh, light-hearted citrus-floral fragrance inspired by summer in the gardens of Clos Fiorentina in the South of France, listed by us as unisex. "
             "It opens with sparkling bergamot, a soft almond nuance and green, zesty petitgrain. "
             "The heart is all orange blossom – sunny, white-floral and gently honeyed. "
             "It dries down on a clean white-musk accord that feels soft and close to the skin. "
             "As an eau de toilette it is airy and easy to reapply, perfect for warm weather.",
     love=[("Summer in a bottle", "an uplifting citrus-and-blossom freshness inspired by the Riviera."),
           ("Easy to share", "a clean, bright character that works for anyone who loves fresh scents."),
           ("Generous 100ml", "a big bottle for spritzing freely through the warmer months."),
           ("A Givenchy heritage", "inspired by a scent Hubert de Givenchy himself cherished.")],
     faqs=[("What does Eau de Givenchy smell like?", "Fresh and sunny: zesty bergamot and petitgrain first, then soft orange blossom, settling into a clean, powdery white musk."),
           ("Is Eau de Givenchy unisex?", "Givenchy presents it in its women's line, but its citrus-musk freshness is light and clean, so many men wear it too."),
           ("Is it good for hot weather?", "Yes. It is a light eau de toilette with bright citrus and blossom notes, which makes it ideal for spring, summer and holidays.")],
     note="Notes = Escentual + Dillard's (identical current pyramid: bergamot, almond, petitgrain / orange blossom absolute / white musks accord; origin words Calabrian/Tunisian/Paraguay left out). "
          "Tendance Parfums shows the older 1980 pyramid (grapefruit, mint… / lily of the valley… / oakmoss…) with 3274872451162 (the other stockfile barcode) in its image names – current version used; check the bottle. "
          "Clos Fiorentina / Hubert de Givenchy inspiration = Escentual + Dillard's. EAN 3274872367388 not found online. "
          "Gender: supplier says Unisex (kept); Escentual, Dillard's and Tendance market it for women.",
     seo_t="Givenchy Eau de Givenchy Eau de Toilette 100ml – Unisex Citrus Musk",
     seo_d="Shop Givenchy Eau de Givenchy 100ml Eau de Toilette, unisex. A fresh citrus musk with bergamot, orange blossom and white musk. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Musky"], fr=["Citrus", "Fresh", "Floral"], pname="Eau de Givenchy", **EDT)

# ---------------------------------------------------------------- 5 Gentleman EDT 100ml
frag(bc="3274872444126", vendor=GV, title="Givenchy Gentleman Eau de Toilette 100ml", gender="Men", size="100", price="46.99", qty=3,
     pyr=[("Top", "Pear"), ("Heart", "Iris, Lavender"), ("Base", "Leather, Patchouli")],
     family="Woody · Floral · Fougère", best_for="The office, daytime and smart-casual evenings – all year round",
     hook="A modern gentleman's scent with a floral twist – crisp pear, powdery iris and lavender over leather and patchouli.",
     opening="Givenchy Gentleman Eau de Toilette 100ml is a woody-floral fragrance for men that reworks classic masculine elegance with an unexpected floral note. "
             "It opens fresh and juicy with pear, giving an immediate, clean lift. "
             "The heart brings powdery iris together with aromatic lavender – the noble flower at the centre of the scent. "
             "It dries down on smooth leather and earthy patchouli for a warm, confident finish. "
             "As an eau de toilette, it is polished yet easy to wear every day.",
     love=[("Masculine, with a twist", "iris and lavender bring a refined floral facet to a woody, leathery base."),
           ("Office to evening", "fresh enough for the day, with enough depth for dinner."),
           ("Generous 100ml", "a large bottle for someone who wears it as a signature."),
           ("A stylish gift", "an easy choice for a man who likes elegant, modern classics.")],
     faqs=[("Is this the same as Gentleman Original?", "No. Gentleman Original is the earlier woody-aromatic Gentleman classic. This Gentleman Givenchy Eau de Toilette is the modern woody-floral version built around iris."),
           ("How does it differ from Gentleman Eau de Parfum?", "The Eau de Toilette is fresher and lighter, with pear, iris and lavender to the fore, while the Eau de Parfum is a deeper, warmer interpretation."),
           ("Is it a good everyday fragrance?", "Yes. Its fresh opening and soft leather finish make it versatile for work, weekends and smart evenings.")],
     note="Notes = Givenchy EE site (pear, violet leaf / orris, lavender / leather, patchouli) + Adore Beauty AU 100ml (pear, cardamom / lavender, iris / leather, patchouli) – only shared notes used. "
          "Woody floral = both; fougère = Givenchy. 100ml EDT = Adore Beauty; Givenchy UK lists EDT (60ml shown). Not Gentleman Original (John Lewis, separate product). "
          "EAN 3274872444126 (also 3274872487376 in stockfile) not found online. Men = supplier + sources.",
     seo_t="Givenchy Gentleman Eau de Toilette 100ml – Men's Woody Floral",
     seo_d="Shop Givenchy Gentleman 100ml Eau de Toilette for men. A modern woody floral with pear, iris, lavender, leather and patchouli. Free UK delivery over £40.",
     of=["Woody", "Floral", "Fougere"], fr=["Woody", "Floral", "Lavender"], pname="Gentleman Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Gentleman Intense EDT 100ml
frag(bc="3274872423008", vendor=GV, title="Givenchy Gentleman Eau de Toilette Intense 100ml", gender="Men", size="100", price="55.49", qty=5,
     pyr=[("Top", "Bergamot, Basil, Cardamom"), ("Heart", "Blue Iris"), ("Base", "Cedarwood, Coumarin")],
     family="Aromatic · Floral · Woody", best_for="Evenings, dates and special occasions – autumn and winter especially",
     hook="Gentleness meets strength – crisp bergamot, basil and cardamom, a cool blue iris and warm cedarwood and coumarin.",
     opening="Givenchy Gentleman Eau de Toilette Intense 100ml is an aromatic floral-woody fragrance for men, launched in 2021 as a deeper take on the Gentleman Givenchy line. "
             "It opens crisp and fresh with bergamot, aromatic basil and a spicy flicker of cardamom. "
             "The heart is blue iris, cool and powdery, giving the scent its refined, softly floral signature. "
             "It dries down on cedarwood and sweet, hay-like coumarin – this is where the 'Intense' shows, with a warmer, more lasting base than the classic eau de toilette. "
             "It wears with a polished, assured presence.",
     love=[("Fresh then warm", "a bright aromatic opening that deepens into a comforting woody base."),
           ("The iris signature", "blue iris gives it a smooth, elegant character that sets it apart."),
           ("Evening-ready", "the intensified base gives more depth for nights out."),
           ("Large 100ml", "a generous size for a favourite fragrance.")],
     faqs=[("How is Gentleman Intense different from Gentleman Eau de Toilette?", "The Intense swaps the pear and leather of the classic for bergamot, basil and cardamom over cedarwood and coumarin, giving a fresher start and a warmer, richer finish."),
           ("Is it an eau de parfum?", "No. It is an Eau de Toilette Intense – a more concentrated, longer-lasting interpretation within the eau de toilette range."),
           ("When is it best worn?", "It works well in the evening and in cooler months, though its fresh opening keeps it wearable during the day too.")],
     note="Notes = John Lewis p5542741 + The Perfume Shop IE 67901EDTJU (bergamot, basil, cardamom / blue iris / cedarwood, coumarin; TPS also lists cypress in heart – left out). 2021 launch = both. "
          "Aromatic floral woody = John Lewis. TPS EAN for 60ml is 3274872422995, so 3274872423008 fits the 100ml (not found online). "
          "Title uses the brand name 'Eau de Toilette Intense' (supplier: Gentleman Intense EDT). Men = supplier + sources.",
     seo_t="Givenchy Gentleman Eau de Toilette Intense 100ml – Men's Woody",
     seo_d="Shop Givenchy Gentleman Eau de Toilette Intense 100ml for men. An aromatic woody floral with bergamot, blue iris and cedarwood. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Floral"], fr=["Woody", "Fresh", "Spicy"], pname="Gentleman Eau de Toilette Intense",
     conc="Eau De Toilette", concl="Eau de Toilette Intense", abbr="EDT")

# ---------------------------------------------------------------- 7 Givenchy III EDT 100ml
frag(bc="3274872428690", vendor=GV, title="Givenchy III Eau de Toilette 100ml", gender="Women", size="100", price="58.49", qty=5,
     pyr=[("Top", "Hyacinth"), ("Heart", "Orris"), ("Base", "Patchouli")],
     family="Chypre · Floral · Green", best_for="Daytime elegance, the office and smart occasions – spring and autumn especially",
     hook="A refined green chypre – dewy hyacinth, elegant orris and a bold, sensual patchouli base.",
     opening="Givenchy III Eau de Toilette 100ml is a women's floral-green chypre from Givenchy's Les Parfums Mythiques heritage collection, the refined floral expression of the house's haute couture. "
             "It opens with a fresh, green hyacinth accord that feels crisp and dewy. "
             "The heart centres on orris, powdery and elegant, giving the scent its polished, couture character. "
             "It dries down on earthy, sensual patchouli – the chypre backbone that makes it feel sophisticated and distinctive. "
             "As an eau de toilette, it is graceful and easy to wear by day.",
     love=[("A true classic chypre", "a timeless green-floral style for lovers of refined, vintage-inspired perfumes."),
           ("Couture character", "iris and patchouli give it a chic, tailored feel."),
           ("Unchanged scent, new bottle", "the original fragrance in the refreshed Les Mythiques flacon."),
           ("Distinctive gift", "a thoughtful choice for someone who prefers elegance over sweetness.")],
     faqs=[("What is a chypre fragrance?", "A chypre pairs a fresh opening with a mossy, earthy base such as patchouli. Givenchy III does this with green hyacinth, powdery orris and patchouli."),
           ("Is this the original Givenchy III?", "Yes. It is part of Les Parfums Mythiques; Givenchy has redesigned the bottle, but the scent is unchanged."),
           ("Is it sweet?", "No. It is green, powdery and earthy rather than sweet, giving a dry, elegant and grown-up feel.")],
     note="Notes = Givenchy CA site (hyacinth accord / orris concrete / patchouli essence; origin words Morocco/Indonesia left out) + Tendance Parfums (hyacinth and orris in heart, patchouli in base, with many more notes) – Givenchy tiering used. "
          "Chypre floral-green = Givenchy + Tendance. Les Mythiques, new bottle, scent unchanged = Givenchy + Tendance. 100ml EDT = Givenchy. Tendance image filenames carry 3274872428690 (EAN match). "
          "Title drops 'Les Parfums Mythiques -' from the supplier name. Women = supplier + sources.",
     seo_t="Givenchy III Eau de Toilette 100ml – Women's Floral Green Chypre",
     seo_d="Shop Givenchy III 100ml Eau de Toilette for women. A refined floral-green chypre with hyacinth, orris and patchouli. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody"], pname="Givenchy III (Les Parfums Mythiques)", **EDT)

# ---------------------------------------------------------------- 8 Ysatis EDT 100ml
frag(bc="3274872432918", vendor=GV, title="Givenchy Ysatis Eau de Toilette 100ml", gender="Women", size="100", price="51.49", qty=5,
     pyr=[("Top", "Mandarin"), ("Heart", "Jasmine, Ylang-Ylang"), ("Base", "Patchouli, Amber, Vanilla")],
     family="Floral · Oriental · Chypre", best_for="Evenings, dinners and special occasions – autumn and winter especially",
     hook="An opulent, mysterious floral – bright mandarin, rich jasmine and ylang-ylang over warm patchouli, amber and vanilla.",
     opening="Givenchy Ysatis Eau de Toilette 100ml is a sensual, seductive women's fragrance whose name blends Yseult and Isis, created as a tribute to femininity. "
             "It opens with a bright, juicy mandarin. "
             "The heart is a lush white-floral bouquet of jasmine and creamy ylang-ylang. "
             "It dries down on earthy patchouli with warm amber and vanilla, giving it depth and a mysterious, enveloping trail. "
             "Despite being an eau de toilette, its rich character gives it a confident, lasting presence.",
     love=[("Bold and glamorous", "a statement floral for those who love rich, characterful perfumes."),
           ("Warm, sensual finish", "patchouli, amber and vanilla give a seductive, lingering base."),
           ("A Givenchy icon", "a much-loved classic, now in a redesigned bottle."),
           ("Memorable gift", "a 100ml bottle for someone who adores opulent florals.")],
     faqs=[("Is Ysatis a strong fragrance?", "It is rich and full-bodied for an eau de toilette, so one or two sprays are usually enough."),
           ("Who is Ysatis for?", "It suits women who love opulent, classic florals with a warm, sensual base rather than light, airy scents."),
           ("Where does the name Ysatis come from?", "Givenchy describes the name as a blend of Yseult and Isis, two legendary feminine figures.")],
     note="Notes = majority of Givenchy UK site (mandarin / white floral bouquet / patchouli), Escentual (tangerine, bergamot, orange blossom / coconut, ylang-ylang, jasmine / patchouli, honey, amber, vanilla) and Boots 10086149 (mandarin, ylang-ylang / jasmine, rose, iris / amber, vanilla): "
          "mandarin, jasmine, ylang-ylang, patchouli, amber, vanilla each in ≥2 sources (Boots puts ylang in top). Family: oriental/amber floral = Boots + Escentual; floral chypre = Givenchy – both shown. "
          "Yseult + Isis, redesigned bottle = Givenchy. 100ml EDT = Boots + Escentual + Givenchy. EAN 3274872432918 not found online. Women = supplier + sources.",
     seo_t="Givenchy Ysatis Eau de Toilette 100ml – Women's Floral Oriental",
     seo_d="Shop Givenchy Ysatis 100ml Eau de Toilette for women. An opulent floral oriental with mandarin, jasmine, ylang-ylang and amber. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Jasmine", "Vanilla", "Oriental"], pname="Ysatis", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c02")
