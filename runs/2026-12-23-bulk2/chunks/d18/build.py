import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
IZ = "Izod"
NOSG = " No EU Safety Gate / UK recall found for Izod (checked gov.uk recall 2605-0070 list and web search)."

# ---------------------------------------------------------------- 1 Legacy Blue EDT 100ml
frag(bc="0849017010615", vendor=IZ, title="Izod Legacy Blue Eau de Toilette 100ml", gender="Men", size="100", price="19.99", qty=1,
     pyr=[("Top", "Bergamot, Marine Notes"), ("Heart", "Lavender"), ("Base", "Cedarwood, Amber, Musk")],
     family="Aquatic · Aromatic · Woody", best_for="Daytime, the office and weekends – spring and summer especially",
     hook="A breezy, clean-cut aquatic for men – sparkling bergamot and sea air over lavender and a soft cedar-musk finish.",
     opening="Izod Legacy Blue Eau de Toilette 100ml is a fresh men's fragrance from the American sportswear label, part of its colour-coded Legacy collection. "
             "It opens with a bright splash of bergamot carried on a cool, watery marine accord, like a sea breeze on a summer morning. "
             "As it settles, an aromatic lavender heart gives the freshness a smart, well-groomed edge. "
             "The dry-down is relaxed and comfortable, with cedarwood, amber and musk keeping it clean but grounded on the skin. "
             "As an eau de toilette it wears light and easy, ideal for spraying on before work or the gym.",
     love=[("Effortless freshness", "a crisp, watery scent that feels instantly clean and never overpowering."),
           ("Easy everyday wear", "smart enough for the office, relaxed enough for weekends and sport."),
           ("Generous 100ml bottle", "plenty to wear as a daily signature through the warmer months."),
           ("Great value gift", "an affordable present for anyone who likes a fresh, sporty aftershave.")],
     faqs=[("What does Izod Legacy Blue smell like?", "Fresh and aquatic: bright citrus and sea-air notes up front, a touch of aromatic lavender, then a soft woody, musky trail."),
           ("Is Legacy Blue the same as the original Izod fragrance?", "No. The original Izod eau de toilette is a citrus-cucumber scent with a smoky tobacco and incense base, while Legacy Blue is a lighter marine-lavender fragrance from the newer Legacy collection."),
           ("Is it a good fragrance for hot weather?", "Yes. Its watery, citrus character is at its best in spring and summer and on warm days when heavier scents feel too much.")],
     note="EAN 0849017010615 = The Perfume Spot UPC 849017010615 (Izod Legacy Blue 3.4oz EDT); supplier name 'Izod Blue' = Legacy Blue (UPC match), titled with retail name Legacy Blue. "
          "100ml EDT = Superdrug + TJ Hughes + Perfume.com. Notes = overlap of Superdrug (citrus, sea-breeze / lavender, neroli, cardamom / sandalwood, amber, musk, cedarwood), TJ Hughes (bergamot, mandarin, marine / lavender, geranium / cedarwood, musk, amber), "
          "Perfume.com (citrus, bergamot, lemon / aquatic, herbal, lavender / cedar, musk, amber); Perfume Spot gives a different pyramid (marine, ginger, elemi / mandarin, lavender, cedar / vetiver, styrax, musk). Only notes in 2+ sources used. "
          "Aquatic/aromatic family = TJ Hughes + Superdrug + Perfume Spot. Men = supplier + sources." + NOSG,
     seo_t="Izod Legacy Blue Eau de Toilette 100ml – Men's Fresh Aquatic",
     seo_d="Shop Izod Legacy Blue 100ml Eau de Toilette for men. A fresh aquatic scent with bergamot, lavender, cedarwood and musk. Free UK delivery over £40.",
     of=["Aquatic", "Fresh", "Aromatic"], fr=["Aquatic", "Fresh", "Lavender"], pname="Legacy Blue Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Legacy Blue Gift Set
frag(bc="0849017013340", vendor=IZ, title="Izod Legacy Blue Eau de Toilette 100ml Gift Set with Body Spray", gender="Men", size="100", price="24.49", qty=1,
     pyr=[("Top", "Bergamot, Marine Notes"), ("Heart", "Lavender"), ("Base", "Cedarwood, Amber, Musk")],
     family="Aquatic · Aromatic · Woody", best_for="Gifting, travel and everyday wear – spring and summer especially",
     hook="A complete sea-fresh grooming trio – Izod Legacy Blue's bergamot, marine and lavender freshness in a full bottle, a travel spray and a body spray.",
     opening="The Izod Legacy Blue Gift Set for men brings together a 100ml Eau de Toilette, a 15ml Eau de Toilette travel spray and a 200ml body spray in the same cool, aquatic scent. "
             "The fragrance starts with zesty bergamot and a breezy marine accord, moves into a clean aromatic lavender heart, and settles on relaxed cedarwood, amber and musk. "
             "The body spray is perfect for a quick all-over refresh after the gym, while the 15ml spray slips into a bag or pocket for top-ups during the day. "
             "Layering the body spray under the eau de toilette helps the fresh character feel fuller from morning to evening.",
     extra_blocks=[("What's Inside", ul(["Izod Legacy Blue Eau de Toilette spray, 100ml",
                                         "Izod Legacy Blue Eau de Toilette travel spray, 15ml",
                                         "Izod Legacy Blue body spray, 200ml"]))],
     love=[("Three ways to wear it", "a full-size bottle at home, a travel spray on the go and a body spray for a quick refresh."),
           ("Clean, sporty freshness", "an easy aquatic scent that suits work, the gym and weekends alike."),
           ("Ready to give", "a boxed trio that makes a simple, generous present for birthdays or Christmas."),
           ("Excellent value", "a full 100ml eau de toilette plus two extras in one set.")],
     faqs=[("What is in the Izod Legacy Blue Gift Set?", "A 100ml Legacy Blue Eau de Toilette, a 15ml Eau de Toilette travel spray and a 200ml body spray."),
           ("How should I use the body spray with the eau de toilette?", "Mist the body spray over the body after showering, then apply the eau de toilette to pulse points – the two share the same scent, so they layer naturally."),
           ("Can I take the 15ml spray on a plane?", "Yes, 15ml is well under the usual 100ml hand-luggage limit for liquids, so it is a handy travel size.")],
     note="EAN 0849017013340 not found online – set identity/contents from supplier stockfile name (Izod Blue Gift Set 100ml EDT + 15ml EDT + 200ml Body Spray); Izod 100ml/15ml/200ml 3-piece sets exist at Superdrug + Welzo + The Range, "
          "and Izod Blue 15ml + 200ml body spray sets at Cosmetify + The Range + Red Label Outlet, so the format is consistent. 'Izod Blue' = Legacy Blue (EDT UPC 849017010615 = Perfume Spot Legacy Blue). "
          "Notes = Legacy Blue EDT research (overlap of Superdrug, TJ Hughes, Perfume.com; see Legacy Blue EDT row). Needs review: set barcode and exact contents not confirmed by a retailer. Men = supplier." + NOSG,
     seo_t="Izod Legacy Blue Eau de Toilette 100ml Gift Set – Men's Aquatic",
     seo_d="Shop the Izod Legacy Blue gift set for men: 100ml and 15ml Eau de Toilette plus 200ml body spray. A fresh aquatic scent. Free UK delivery over £40.",
     of=["Aquatic", "Fresh", "Aromatic"], fr=["Aquatic", "Fresh", "Lavender"], pname="Legacy Blue Eau de Toilette Gift Set",
     volume="100ml / 3.4 fl oz Eau de Toilette + 15ml Eau de Toilette + 200ml Body Spray", status="needs-review", **EDT)

# ---------------------------------------------------------------- 3 Breeze EDT 100ml
frag(bc="0849017013609", vendor=IZ, title="Izod Breeze Eau de Toilette 100ml", gender="Men", size="100", price="19.99", qty=1,
     pyr=[("Top", "Bergamot, Citrus"), ("Base", "Cedarwood, Amber")],
     family="Fresh · Aromatic · Aquatic", best_for="Casual daytime wear and warm-weather weekends – spring and summer",
     hook="An airy, uplifting citrus-aromatic – bright bergamot, a herbal heart and a warm cedarwood and amber base.",
     opening="Izod Breeze Eau de Toilette 100ml is a light, fresh men's fragrance made for relaxed days and warm weather. "
             "True to its name, it opens like a gust of clean air, with bright bergamot and zesty citrus. "
             "A green, herbal heart keeps it brisk and aromatic rather than sweet. "
             "It dries down softly on cedarwood and amber, giving the freshness a gentle warmth that sits close to the skin. "
             "As an eau de toilette it is easy to reapply through the day.",
     love=[("Lives up to its name", "an open-air, breezy freshness that feels clean and energising."),
           ("No-fuss signature", "a simple, versatile scent for casual days, commuting and weekends away."),
           ("Warm finish", "cedarwood and amber stop it from feeling thin once the citrus fades."),
           ("Budget-friendly", "a full 100ml bottle that is easy on the wallet – great as a gift or a holiday scent.")],
     faqs=[("What kind of scent is Izod Breeze?", "A fresh, aromatic citrus fragrance: zesty bergamot first, a herbal middle, and a soft woody-amber base."),
           ("Is Izod Breeze the same as Izod Classic Breeze?", "Yes – UK retailers list this fragrance as Izod Classic Breeze; it is the same Izod Breeze eau de toilette."),
           ("Is it strong?", "No. It is a light, easy-going eau de toilette that stays fairly close to the skin, so it suits the office and daytime wear.")],
     note="EAN 0849017013609 = The Perfume Spot UPC 849017013609 (Izod Breeze 3.4oz EDT). Called 'Izod Classic Breeze' at Superdrug + TJ Hughes + Cosmetify; title kept as supplier 'Izod Breeze' (Perfume Spot + Parfumo name). 100ml EDT = Superdrug + TJ Hughes + Perfume Spot. "
          "Notes: pyramids conflict – Superdrug (citrus / herbaceous / clean warm base), TJ Hughes (lemon, bergamot / lavender, green notes / cedarwood, musk, amber), Perfume Spot (mandarin, bergamot, aquozone / petitgrain, rosemary, cedarwood / oakmoss, amber). "
          "Only bergamot + citrus (top) and cedarwood + amber (base) agree in 2+ sources; heart described only as herbal (Superdrug + Perfume Spot rosemary) and not listed. Needs review: weak, conflicting note data. Fresh/aromatic/aquatic = TJ Hughes + Superdrug + Perfume Spot. Men = supplier + sources." + NOSG,
     seo_t="Izod Breeze Eau de Toilette 100ml – Men's Fresh Aromatic",
     seo_d="Shop Izod Breeze 100ml Eau de Toilette for men. A light, fresh citrus-aromatic scent with bergamot, cedarwood and amber. Free UK delivery over £40.",
     of=["Fresh", "Citrus", "Aromatic"], fr=["Fresh", "Citrus"], pname="Breeze Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 4 4 x 15ml coffret
frag(bc="0849017013838", vendor=IZ, title="Izod Eau de Toilette Miniature Gift Set 4 x 15ml", gender="Men", size="15", price="21.99", qty=1,
     pyr=[],
     family="Fresh · Aquatic · Aromatic · Woody (varies by scent)", best_for="Gifting, travel and discovering a new signature – all year round",
     hook="Four fresh Izod eau de toilettes in one box – a colour-coded discovery set for trying a different mood every day.",
     opening="The Izod Eau de Toilette Miniature Gift Set for men contains four 15ml Eau de Toilette sprays, giving you a taste of the Izod Legacy collection in one compact coffret. "
             "Blue is the cool, aquatic one, with bergamot and sea air over lavender; Red brings a warmer, spicier, fruit-tinged woody character; "
             "White is clean and fresh with a soft floral-woody feel; and Green leans crisp, citrusy and herbal. "
             "Each spray is pocket-sized, so you can match the scent to the day, the weather or the occasion. "
             "As eau de toilettes they wear light and fresh, easy to reapply on the go.",
     extra_blocks=[("What's Inside", ul(["Izod Legacy Blue Eau de Toilette spray, 15ml",
                                         "Izod Legacy Red Eau de Toilette spray, 15ml",
                                         "Izod Legacy White Eau de Toilette spray, 15ml",
                                         "Izod Legacy Green Eau de Toilette spray, 15ml"]))],
     love=[("Four scents, one gift", "a varied wardrobe of fresh and warm fragrances to rotate through the week."),
           ("Perfect for travel", "15ml sprays fit easily into a wash bag, gym kit or hand luggage."),
           ("Find your favourite", "a low-cost way to discover which Izod scent suits you before buying a full bottle."),
           ("Ready-made present", "a neat boxed set that works as a stocking filler or Secret Santa gift.")],
     faqs=[("Which fragrances are in this Izod miniature set?", "Four 15ml Izod eau de toilettes: Blue, Red, White and Green from the Legacy collection."),
           ("Which one should I wear in the evening?", "Red is the warmest and spiciest of the four, so it suits cooler evenings best; Blue and Green are the freshest choices for hot days."),
           ("Are the minis spray bottles?", "Yes, each 15ml eau de toilette is a spray, so they are easy to apply and carry.")],
     note="EAN 0849017013838 = The Perfume Spot UPC 849017013838 (Izod 4-piece variety set, 4 x 0.5oz EDT) – but Perfume Spot lists contents as Original, White, Green, Red. "
          "Contents Blue + Red + White + Green = supplier stockfile name + Cosmetify 'Izod Gift Set' (4 x 15ml Blue, Red, White, Green). Contents conflict on the fourth scent (Blue vs Original). "
          "No pyramid listed (four different scents); one-line characters from the Legacy EDT research (Blue/Red/White/Green rows) and Cosmetify. Needs review: confirm whether the 4th mini is Legacy Blue or the original Izod. Men = supplier + sources." + NOSG,
     seo_t="Izod Eau de Toilette Miniature Gift Set 4 x 15ml – Men's",
     seo_d="Shop the Izod miniature gift set for men: four 15ml Eau de Toilette sprays – Blue, Red, White and Green. Ideal for travel. Free UK delivery over £40.",
     of=["Fresh", "Aquatic", "Woody"], fr=["Fresh", "Aquatic", "Woody"], pname="Eau de Toilette Miniature Gift Set",
     volume="4 x 15ml / 0.5 fl oz Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 5 Legacy Green EDT 100ml
frag(bc="0849017010592", vendor=IZ, title="Izod Legacy Green Eau de Toilette 100ml", gender="Men", size="100", price="19.99", qty=1,
     pyr=[("Top", "Bergamot"), ("Heart", "Lavender, Basil, Geranium"), ("Base", "Cedarwood, Musk, Amber")],
     family="Aromatic · Green · Woody", best_for="Daytime, the office and casual weekends – spring through autumn",
     hook="A crisp, green aromatic for men – zesty bergamot, herbal lavender and basil, and a clean cedarwood-musk base.",
     opening="Izod Legacy Green Eau de Toilette 100ml is a fresh, herbal men's fragrance from Izod's colour-coded Legacy collection. "
             "It opens with a bright lift of bergamot, then turns green and aromatic as lavender, basil and geranium come through, giving it the outdoorsy, just-cut freshness its name suggests. "
             "Underneath, cedarwood, musk and amber add a smooth, gently warm finish that keeps it from feeling sharp. "
             "As an eau de toilette it is light and versatile, made for easy everyday wear.",
     love=[("Green in every sense", "herbal basil and lavender give it a fresh, garden-like character that stands apart from typical aquatics."),
           ("Polished but relaxed", "clean enough for the office and casual enough for weekends."),
           ("Comfortable dry-down", "soft cedar and musk keep it pleasant and close to the skin."),
           ("Affordable 100ml", "a full-size bottle that is ideal as an everyday scent or a thoughtful small gift.")],
     faqs=[("What does Izod Legacy Green smell like?", "Fresh and herbal: citrusy bergamot first, an aromatic heart of lavender, basil and geranium, then a clean woody-musky base."),
           ("How is Legacy Green different from Legacy Blue?", "Blue is built around watery marine freshness, while Green is more herbal and aromatic, with basil and geranium giving it a greener, garden-fresh feel."),
           ("Can I wear it in autumn?", "Yes. It is brightest in spring and summer, but its woody, musky base also makes it comfortable on milder autumn days.")],
     note="EAN 0849017010592 = The Perfume Spot UPC 849017010592 (Izod Legacy Green 3.4oz EDT); supplier 'Izod Green' = Legacy Green (UPC match). 100ml EDT = Superdrug + TJ Hughes + Perfume.com. "
          "Pyramids conflict: Superdrug (citrus / lavender, basil / woody-musk), TJ Hughes (lime, bergamot / basil, green leaves / cedarwood, musk, amber), Perfume.com (bergamot, galbanum, lemon / geranium, violet leaf, green / cedar, musk, woody amber), "
          "Perfume Spot (juniper, nutmeg, aldehydes, Sichuan pepper / cypress, lavender, geranium / copaiba, vetiver, ambrox, patchouli). Used only notes in 2+ sources: bergamot (TJH+PC); lavender (SD+PS), basil (SD+TJH), geranium (PC+PS); cedarwood (TJH+PC), musk (SD+TJH+PC), amber (TJH+PC). "
          "Needs review: retailer pyramids differ a lot. Aromatic/green = TJ Hughes + Perfume.com + Perfume Spot. Men = supplier + sources." + NOSG,
     seo_t="Izod Legacy Green Eau de Toilette 100ml – Men's Aromatic Green",
     seo_d="Shop Izod Legacy Green 100ml Eau de Toilette for men. A crisp aromatic scent with bergamot, lavender, basil, cedarwood and musk. Free UK delivery over £40.",
     of=["Aromatic", "Fresh", "Woody"], fr=["Fresh", "Lavender", "Woody"], pname="Legacy Green Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 6 Izod (original) EDT 100ml
frag(bc="0849017008254", vendor=IZ, title="Izod Eau de Toilette 100ml", gender="Men", size="100", price="19.49", qty=1,
     pyr=[("Top", "Grapefruit, Lime, Tangerine, Mint, Cucumber"), ("Heart", "Lavender, Juniper, Cyclamen, Cotton"), ("Base", "Tobacco, Saffron, Incense")],
     family="Citrus · Aromatic · Aquatic", best_for="Relaxed daytime wear and summer weekends – spring and summer especially",
     hook="Izod's original men's fragrance – cool cucumber, lime and mint over lavender and cotton, with an unexpected smoky trail of tobacco and incense.",
     opening="Izod Eau de Toilette 100ml is the debut men's fragrance from the American sportswear brand, launched in 2008. "
             "It opens cool and invigorating, with grapefruit, lime, tangerine, mint and crisp cucumber creating a watery, air-fresh first impression. "
             "The heart brings aromatic lavender and juniper with a soft floral touch of cyclamen and a clean, cotton-like feel. "
             "It then settles into a surprisingly characterful base of tobacco, saffron and incense, which gives the fresh opening a gentle, slightly smoky depth. "
             "As an eau de toilette it is easy to wear day to day.",
     love=[("Fresh with a twist", "a citrus-cucumber freshness that dries down to a subtle smoky warmth, so it is more interesting than a basic sport scent."),
           ("The one that started it", "Izod's original signature fragrance, still a favourite for its easy, clean character."),
           ("Laid-back sophistication", "suits polo shirts and weekends as much as smart-casual workdays."),
           ("Great-value 100ml", "a full-size bottle at a price that makes it an easy gift.")],
     faqs=[("What does the original Izod fragrance smell like?", "Cool and fresh at first – citrus, mint and cucumber – then aromatic lavender and clean cotton, drying down to soft tobacco, saffron and incense."),
           ("Is the smoky base heavy?", "No. The tobacco and incense are soft and sit underneath the freshness, adding depth rather than making it feel dark or heavy."),
           ("Is this the same as the Izod Legacy fragrances?", "No. This is the original Izod eau de toilette from 2008; the colour-named Legacy fragrances (Blue, Red, White, Green) are separate, newer scents.")],
     note="EAN 0849017008254 = The Perfume Spot UPC 849017008254 (Izod by Izod 3.4oz EDT). 100ml EDT = Perfume Spot + FragranceX + Cosmetify + NST (50/100ml). "
          "Notes = FragranceX + NST Perfume (2008 launch post) + Perfume Spot 'key notes' (identical; Perfume Spot meta description gives a different list – ignored). 'Fresh air' / 'air accord' note left out of the list. "
          "2008 = FragranceX + NST. Citrus/aromatic = Perfume Spot + FragranceX; citrus-marine = NST. Perfumers (Raymond Matts, Annie Buzantian) only in NST – left out. Men = supplier + sources." + NOSG,
     seo_t="Izod Eau de Toilette 100ml – Men's Fresh Citrus Aromatic",
     seo_d="Shop Izod Eau de Toilette 100ml for men, the original Izod scent. Citrus, mint and cucumber over lavender and soft tobacco. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Fresh"], fr=["Citrus", "Fresh", "Lavender"], pname="Izod Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Izod 125ml gift set
frag(bc="0849017008971", vendor=IZ, title="Izod Eau de Toilette 125ml Gift Set with 15ml EDT and Body Spray", gender="Men", size="125", price="20.49", qty=1,
     pyr=[],
     family="Fresh · Citrus · Woody", best_for="Gifting, travel and everyday wear – all year round",
     hook="A generous Izod grooming trio – a large eau de toilette, a travel spray and a body spray in one fresh, citrus-woody scent.",
     opening="The Izod Eau de Toilette Gift Set for men combines a 125ml Eau de Toilette, a 15ml Eau de Toilette travel spray and a 200ml body spray. "
             "The scent is fresh and sporty, with a bright citrus opening that settles onto a clean, warm woody base, making it an easy choice for daily wear. "
             "Use the body spray for an all-over refresh after a shower or the gym, keep the 15ml spray in a bag for top-ups, and reach for the large bottle every morning. "
             "Wearing the body spray and eau de toilette together lets the fragrance feel fuller and fresher for longer.",
     extra_blocks=[("What's Inside", ul(["Izod Eau de Toilette spray, 125ml",
                                         "Izod Eau de Toilette travel spray, 15ml",
                                         "Izod body spray, 200ml"]))],
     love=[("Big on value", "a large 125ml eau de toilette plus a travel spray and body spray in one box."),
           ("Clean, sporty scent", "fresh citrus and soft woods that work for the office, the gym and weekends."),
           ("Layer it up", "the body spray and eau de toilette share one scent, so they build naturally."),
           ("An easy present", "a ready-boxed set that takes the guesswork out of buying for him.")],
     faqs=[("What is in this Izod gift set?", "A 125ml Izod Eau de Toilette, a 15ml Eau de Toilette travel spray and a 200ml body spray."),
           ("What kind of scent is it?", "A fresh, sporty fragrance with a bright citrus opening and a clean, softly warm woody base – light enough for everyday wear."),
           ("Is it a good gift for someone who goes to the gym?", "Yes. The body spray is ideal for a quick refresh after training, and the 15ml travel spray fits easily into a gym bag.")],
     note="EAN 0849017008971 = Welzo GTIN 849017008971 (Izod 3 Piece Gift Set) – but Welzo lists 100ml EDT + 15ml EDT + 200ml body spray. 125ml + 15ml + 200ml body spray = supplier stockfile name + Cosmetify 'Izod Gift Set 125ml EDT + 15ml EDT + 200ml Body Spray'. "
          "Size conflict (125ml vs 100ml) – supplier size used. Neither source names which Izod scent is inside (probably the original Izod, not confirmed). Scent described only generally: citrus + woody = Cosmetify (citrus, woody, fresh, aqua) + Welzo (bergamot, cedarwood, amber); no pyramid listed. "
          "Needs review: confirm EDT size and which fragrance. Men = supplier + sources." + NOSG,
     seo_t="Izod Eau de Toilette 125ml Gift Set with Body Spray – Men's",
     seo_d="Shop the Izod gift set for men: 125ml and 15ml Eau de Toilette plus 200ml body spray. A fresh, sporty citrus-woody scent. Free UK delivery over £40.",
     of=["Fresh", "Citrus", "Woody"], fr=["Fresh", "Citrus", "Woody"], pname="Eau de Toilette Gift Set",
     volume="125ml / 4.2 fl oz Eau de Toilette + 15ml Eau de Toilette + 200ml Body Spray", status="needs-review", **EDT)

# ---------------------------------------------------------------- 8 Legacy Red EDT 100ml
frag(bc="0849017010622", vendor=IZ, title="Izod Legacy Red Eau de Toilette 100ml", gender="Men", size="100", price="19.99", qty=1,
     pyr=[("Top", "Bergamot, Grapefruit, Apple"), ("Heart", "Geranium, Cardamom"), ("Base", "Amber, Sandalwood, Cedarwood, Musk")],
     family="Woody · Spicy · Fruity", best_for="Evenings out and cooler days – autumn and winter especially",
     hook="The warm one of the Legacy collection – juicy apple and bergamot, a spicy cardamom heart and a cosy amber-sandalwood base.",
     opening="Izod Legacy Red Eau de Toilette 100ml is a warm, spicy men's fragrance from Izod's colour-coded Legacy collection, and its bold red bottle hints at its character. "
             "It opens bright and fruity with bergamot, grapefruit and crisp apple. "
             "The heart turns warmer, with aromatic geranium and a spicy glow of cardamom. "
             "It dries down on amber, sandalwood, cedarwood and musk, giving a smooth, gently sweet woody trail that feels richer than the fresher Legacy scents. "
             "As an eau de toilette it is still easy to wear every day.",
     love=[("Warmth without weight", "spicy and woody, yet light enough to wear in the daytime."),
           ("Made for cooler months", "the amber and sandalwood base feels especially good in autumn and winter."),
           ("Stand-out red bottle", "a bold colour that looks great on a shelf or in a gift bag."),
           ("Easy, affordable gift", "a full 100ml bottle for anyone who prefers a warmer aftershave.")],
     faqs=[("What does Izod Legacy Red smell like?", "Fruity-fresh at first with apple, bergamot and grapefruit, then warmly spicy with cardamom, settling into a smooth amber, sandalwood and cedar base."),
           ("Is Legacy Red suitable for evenings?", "Yes. It is the warmest and spiciest of the Legacy collection, so it works well for evenings, dinners and cooler weather."),
           ("Is it a sweet fragrance?", "Only slightly. The apple and amber add a soft sweetness, but the spice and woods keep it balanced and masculine.")],
     note="EAN 0849017010622 = The Perfume Spot UPC 849017010622 (Izod Legacy Red 3.4oz EDT); supplier 'Izod Red' = Legacy Red (UPC match). 100ml EDT = Superdrug + TJ Hughes + Perfume.com. "
          "Pyramids conflict: Superdrug (bergamot, grapefruit / cinnamon, cardamom / cedarwood, amber, sandalwood), TJ Hughes (apple, grapefruit, pink pepper / lavender, geranium / cedarwood, amber, musk), Perfume.com (bergamot, pepper, lemon / geranium, cardamom, cedar / amber, musk, sandalwood), "
          "Perfume Spot (red apple, bergamot, cinnamon / geranium, plum, oakmoss / amberwoods, vanilla, sandalwood, cedarwood). Used only notes in 2+ sources in the same tier (pepper, cinnamon left out – tiers differ). "
          "Parfumo page ignored (contains nonsense note names – unreliable). Needs review: retailer pyramids differ a lot. Woody/spicy = TJ Hughes + Perfume.com + Superdrug + Perfume Spot; red bottle = TJ Hughes + Superdrug. Men = supplier + sources." + NOSG,
     seo_t="Izod Legacy Red Eau de Toilette 100ml – Men's Woody Spicy",
     seo_d="Shop Izod Legacy Red 100ml Eau de Toilette for men. A warm woody-spicy scent with apple, cardamom, amber and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Fruity"], fr=["Woody", "Spicy", "Fruity"], pname="Legacy Red Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 9 Legacy White EDT 100ml
frag(bc="0849017010608", vendor=IZ, title="Izod Legacy White Eau de Toilette 100ml", gender="Men", size="100", price="19.99", qty=1,
     pyr=[("Top", "Bergamot"), ("Heart", "White Florals, Green Notes"), ("Base", "Cedarwood, Musk")],
     family="Fresh · Aromatic · Woody", best_for="Everyday wear, the office and daytime – spring and summer especially",
     hook="Crisp and understated – bright bergamot, a clean white-floral and green heart, and a soft cedarwood-musk finish.",
     opening="Izod Legacy White Eau de Toilette 100ml is a clean, fresh men's fragrance from Izod's colour-coded Legacy collection, made for easy, everyday freshness. "
             "It opens with a bright, citrusy lift of bergamot. "
             "The heart is airy and fresh, with soft white florals and green, slightly herbal notes. "
             "It settles on a gentle base of cedarwood and musk that keeps it smooth, subtle and comfortable all day. "
             "As an eau de toilette it is light and easy to wear, never overpowering.",
     love=[("Clean and understated", "a quietly fresh scent that suits people who prefer subtle fragrance."),
           ("Office-friendly", "light projection and a soft musky base make it ideal for workdays."),
           ("Versatile all-rounder", "works from morning meetings to relaxed weekends."),
           ("Simple gift idea", "a full 100ml bottle that is easy to give to almost anyone.")],
     faqs=[("What does Izod Legacy White smell like?", "Fresh and clean: bright bergamot, a soft heart of white flowers and green notes, and a smooth cedarwood-musk base."),
           ("Is a floral heart too feminine for men?", "Not here. The florals are light and fresh, balanced by green notes, cedarwood and musk, so the overall feel is clean and masculine."),
           ("Which Legacy scent is the most subtle?", "White is the softest and most understated of the Legacy collection – a good choice if you want something fresh that stays close to the skin.")],
     note="EAN 0849017010608 not found online; supplier 'Izod White' = Legacy White (EAN sits in the Legacy run: Green 0592, Blue 0615, Red 0622 confirmed by Perfume Spot UPCs). 100ml EDT = Superdrug + TJ Hughes + Perfume.com. "
          "Pyramids differ: Superdrug (citrus, mint / white floral / cedarwood, sandalwood, musk), Perfume.com (bergamot, lemon, green notes / white florals, herbal / woody, musk), TJ Hughes (grapefruit, bergamot / lavender, sage, green notes / cedarwood, musk, amber). "
          "Used only notes in 2+ sources: bergamot (PC+TJH); white florals (SD+PC), green notes (TJH mid + PC); cedarwood (SD+TJH), musk (all). "
          "Needs review: EAN not confirmed and retailer pyramids differ. Fresh/aromatic = TJ Hughes + Perfume.com + Superdrug. Men = supplier + sources." + NOSG,
     seo_t="Izod Legacy White Eau de Toilette 100ml – Men's Fresh Aromatic",
     seo_d="Shop Izod Legacy White 100ml Eau de Toilette for men. A clean, fresh scent with bergamot, white florals, cedarwood and musk. Free UK delivery over £40.",
     of=["Fresh", "Aromatic", "Woody"], fr=["Fresh", "Floral", "Woody"], pname="Legacy White Eau de Toilette", status="needs-review", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d18")
