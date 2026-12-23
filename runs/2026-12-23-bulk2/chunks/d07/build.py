import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
CU = "Cuba"
LILIAL = ("SAFETY: {src} reports EU Safety Gate action ({ref}) because a batch of this product contained the prohibited substance "
          "butylphenyl methylpropional (BMHCA/lilial) – check the batch code and INCI list on the received stock before publishing. ")

# ---------------------------------------------------------------- 1 Prestige Legacy EDT 90ml
frag(bc="5425017735861", vendor=CU, title="Cuba Prestige Legacy Eau de Toilette 90ml", gender="Men", size="90", price="18.49", qty=1,
     pyr=[("Top", "Cardamom, Pepper")],
     family="Woody · Spicy · Amber", best_for="Office days and evenings out – autumn and winter especially",
     hook="A confident, warm men's scent – a peppery cardamom spark settling into a smooth woody-amber trail.",
     opening="Cuba Prestige Legacy Eau de Toilette 90ml for men belongs to the Prestige line from Cuba Paris, a range made for men who like a polished, classic signature. "
             "It opens with a lively, spicy brightness led by cardamom and pepper. "
             "As it settles, the scent turns warmer and rounder, moving towards a woody, amber-tinged character with a soft musky edge. "
             "The name fits: this is a traditional, grown-up style of fragrance with a modern lift. "
             "As an eau de toilette, it sits close enough for daytime and is easy to refresh before an evening plan.",
     love=[("Classic made easy", "a warm, woody men's fragrance that feels smart without any effort."),
           ("Day into night", "fresh enough for the working day and warm enough to carry on into dinner."),
           ("Budget-friendly luxury", "the polished style of the Prestige collection at a very approachable price."),
           ("Simple to gift", "an easy present for a partner, father or brother who likes traditional scents.")],
     faqs=[("What kind of scent is Prestige Legacy?", "It is a warm, spicy-woody men's fragrance: a peppery, cardamom opening that dries down to a soft woody and amber feel."),
           ("Is Prestige Legacy suitable for the office?", "Yes. As an eau de toilette it has a moderate presence, so one or two sprays work well for the working day."),
           ("How does it compare with other Cuba Prestige scents?", "Each Prestige fragrance has its own character; Legacy leans towards the warm, spicy and woody side of the range rather than the fresher, aquatic styles.")],
     note="NEEDS-REVIEW: retailer pyramids conflict – makeup.uk 264539 (cardamom, mandarin, pepper, saffron / cinnamon, neroli, rose / patchouli, sandalwood, violet root; woody-leather), "
          "perfume.com (bergamot, lemon, cardamom, pepper / cedar, vetiver / tonka, amber; woody citrus), FragranceNet (lavender, basil, wood, musk, sandalwood), TJ Hughes (accords only: fruity citrus / aromatic white flowers / earthy woody amber musk), "
          "Cosmetify (citrus, woody, fresh, spicy). Only top 'cardamom, pepper' agree in 2 sources (makeup.uk + perfume.com) – shown as the only tier; family woody/spicy/amber = majority. "
          "EAN 5425017735861 not found on any retailer page; name/size 90ml EDT = TJ Hughes + Cosmetify + makeup.uk. Men = supplier + sources.",
     seo_t="Cuba Prestige Legacy Eau de Toilette 90ml – Men's Woody Spicy",
     seo_d="Shop Cuba Prestige Legacy 90ml Eau de Toilette for men. A warm, spicy woody scent with cardamom, pepper and amber. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Spicy", "Woody"], pname="Prestige Legacy", status="needs-review", **EDT)

# ---------------------------------------------------------------- 2 Prestige Mystic Oud EDT 90ml
frag(bc="5425039223650", vendor=CU, title="Cuba Prestige Mystic Oud Eau de Toilette 90ml", gender="Men", size="90", price="18.49", qty=1,
     pyr=[("Base", "Amber, Musk")],
     family="Oriental · Woody · Oud", best_for="Evenings and special occasions – autumn and winter",
     hook="A deep, mysterious oud for men – a spicy opening that melts into smoky oud, warm amber and soft musk.",
     opening="Cuba Prestige Mystic Oud Eau de Toilette 90ml for men is the oud-led member of the Cuba Prestige collection, made for those who like a darker, more intriguing trail. "
             "It begins with a warm, spicy lift that gives the composition its energy. "
             "The oud then comes forward, bringing a dry, smoky, resinous woodiness that delivers on the 'Mystic Oud' name. "
             "It settles on amber and musk, which soften the oud into a smooth, glowing finish. "
             "As an eau de toilette, it offers an approachable way into oud – rich in character but not overpowering.",
     love=[("Oud without the price tag", "the smoky, resinous feel of an oud fragrance at an everyday price."),
           ("Made for the evening", "its deep, mysterious mood comes into its own after dark and in the colder months."),
           ("Softened by amber", "the warm amber and musk finish keeps the oud smooth rather than harsh."),
           ("A gift with intrigue", "a good choice for someone curious about Middle-Eastern-style woods.")],
     faqs=[("Is Mystic Oud a strong fragrance?", "It has a rich, deep character, but as an eau de toilette it is lighter than an oud eau de parfum, so it is easier to wear for oud newcomers."),
           ("When is the best time to wear Mystic Oud?", "Evenings, dinners and special occasions, especially in autumn and winter when warm, smoky scents feel most at home."),
           ("Is this the same as Cuba Prestige Black or Platinum?", "No. Mystic Oud is a separate fragrance in the Prestige line, built around oud, amber and musk rather than the profiles of the other Prestige scents.")],
     note="NEEDS-REVIEW: EAN 5425039223650 = Qogita (Cuba Prestige Mystic Oud EDT for Men 90ml). Notes: perfume.com (bergamot, pink pepper / oud, rose / musk, amber, sandalwood; oriental woody) "
          "+ ferwer 12986 (accords: warm spicy green / spicy balsamic woody / amber, musky, oud); Parfumo lists different notes (jasmine, leather, lemon, lily, musk) and says discontinued, women & men. "
          "Only base 'amber, musk' agrees in tier (perfume.com + ferwer) – shown alone; oud (both, different tiers) and spicy opening (both) described in text. Men = supplier + perfume.com + ferwer.",
     seo_t="Cuba Prestige Mystic Oud Eau de Toilette 90ml – Men's Oriental Oud",
     seo_d="Shop Cuba Prestige Mystic Oud 90ml Eau de Toilette for men. A deep oriental woody fragrance with smoky oud, warm amber and musk. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Musky"], fr=["Oriental", "Woody"], pname="Prestige Mystic Oud", status="needs-review", **EDT)

# ---------------------------------------------------------------- 3 Red EDT 100ml
frag(bc="5425017734192", vendor=CU, title="Cuba Red Eau de Toilette 100ml", gender="Men", size="100", price="16.99", qty=1,
     pyr=[("Top", "Tobacco"), ("Heart", "Woody Notes"), ("Base", "Oakmoss")],
     family="Chypre · Woody · Spicy", best_for="Evenings and weekends – autumn and winter especially",
     hook="A bold, smoky classic – raw tobacco and spice over rich woods and an earthy oakmoss finish.",
     opening="Cuba Red Eau de Toilette 100ml for men is one of the original Cuba fragrances, inspired by the spirit of Cuban cigar culture. "
             "It opens with the dry, slightly sweet smokiness of tobacco, sharpened by warm spices. "
             "The heart turns to woods, giving the scent a solid, masculine backbone. "
             "It dries down on earthy oakmoss, the hallmark of a woody chypre, for a rugged and lasting finish. "
             "As an eau de toilette, it has a confident but manageable presence for everyday wear.",
     love=[("Tobacco character", "a warm, smoky tobacco opening that gives it real personality."),
           ("Old-school chypre", "the oakmoss base gives it the earthy depth of a traditional men's fragrance."),
           ("Iconic Cuba bottle", "presented in the brand's signature cigar-inspired flacon."),
           ("Excellent value", "a generous 100ml at a price that makes it easy to wear every day.")],
     faqs=[("Does Cuba Red smell of tobacco?", "Yes – tobacco is at the front of the scent, warmed with spice and backed by woods and oakmoss, so it has a smoky, rugged feel."),
           ("Is Cuba Red better for winter or summer?", "Its smoky, woody character suits autumn and winter best, but a light application works on cooler summer evenings too."),
           ("What does 'chypre' mean for Cuba Red?", "A chypre is built on an earthy, mossy base; in Cuba Red, oakmoss gives that grounded, slightly bitter depth under the tobacco and woods.")],
     note="EAN 5425017734192 not found on retailer pages. Notes: makeup.uk 264559 (top tobacco / heart woody notes / base oakmoss, spice; chypre woody) + Alza HU (top tobacco, spices / heart wood, patchouli / base cedar; woody chypre) "
          "+ FragranceNet (tobacco, woods, spices, oakmoss). Top tobacco + heart woods = makeup.uk + Alza; oakmoss = makeup.uk base + FragranceNet; spices in different tiers so described in text only. "
          "perfume.com gives an unrelated lavender/cinnamon/vanilla pyramid (ignored, minority). Cigar-shaped bottle = Alza + ferwer (Cuba brand concept). Launch 1997/1998 conflict – left out. Men = supplier + sources.",
     seo_t="Cuba Red Eau de Toilette 100ml – Men's Woody Chypre Tobacco",
     seo_d="Shop Cuba Red 100ml Eau de Toilette for men. A bold woody chypre with smoky tobacco, warm spices, rich woods and earthy oakmoss. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy"], pname="Red", **EDT)

# ---------------------------------------------------------------- 4 Shadow EDT 100ml
frag(bc="5425039220604", vendor=CU, title="Cuba Shadow Eau de Toilette 100ml", gender="Men", size="100", price="16.99", qty=1,
     pyr=[("Top", "Citrus Notes"), ("Heart", "Geranium"), ("Base", "Cedarwood, Amber, Musk")],
     family="Fresh · Aromatic · Woody", best_for="Everyday wear, work and casual evenings – all year round",
     hook="A crisp, clean everyday scent – sparkling citrus and lavender, aromatic geranium and a warm cedar-musk base.",
     opening="Cuba Shadow Eau de Toilette 100ml for men is a fresh, versatile fragrance from Cuba Paris, presented in the brand's cigar-shaped bottle. "
             "It opens bright and zesty with citrus, given an aromatic edge by lavender. "
             "Geranium forms the heart, adding a green, slightly rosy freshness. "
             "It settles on cedarwood, amber and musk for a clean, warm finish that stays smooth on the skin. "
             "As an eau de toilette, it has a balanced, easy presence that suits the office as well as relaxed evenings.",
     love=[("Effortlessly fresh", "a clean citrus-and-aromatic opening that feels good from the first spray."),
           ("Warm finish", "cedar, amber and musk give the freshness a grown-up, comfortable base."),
           ("Wear it anywhere", "light enough for work and casual enough for weekends."),
           ("Big bottle, small price", "100ml of everyday fragrance at a very accessible price.")],
     faqs=[("Is Cuba Shadow a fresh or a warm fragrance?", "Mostly fresh – citrus, lavender and geranium lead – with a gentle warmth from cedarwood, amber and musk in the drydown."),
           ("Is Cuba Shadow good for everyday wear?", "Yes. It is a versatile eau de toilette with a balanced projection, ideal for the office, the gym bag or casual evenings."),
           ("How should I apply Cuba Shadow for the best wear?", "Spray onto pulse points such as the neck and wrists after showering, and let it dry naturally without rubbing so the citrus and woods unfold as intended.")],
     note="NEEDS-REVIEW (safety): " + LILIAL.format(src="ferwer.com (Cuba Shadow Men 100ml page)", ref="report A12/02123/23, market ban/withdrawal ordered") +
          "EAN 5425039220604 = Superdrug (Cuba Shadow For Men 100ml EDT; 'masculine woody-citrus'). Notes: TJ Hughes 6232382 (bergamot, lemon, green apple / lavender, geranium, cinnamon / cedarwood, sandalwood, amber, musk) "
          "+ perfume.com (lavender, green notes, citrus / geranium, jasmine, sandalwood / amber, musk, cedar; fresh aromatic) + ferwer accords (citrus fruity / spicy white floral / woody musky). "
          "Agreed per tier: citrus top, geranium heart, cedar+amber+musk base; lavender in both but different tiers (text only). Cigar-shaped bottle = ferwer. Men = supplier + sources (Parfumo has an unrelated 2001 women's Shadow).",
     seo_t="Cuba Shadow Eau de Toilette 100ml – Men's Fresh Aromatic Woody",
     seo_d="Shop Cuba Shadow 100ml Eau de Toilette for men. A fresh aromatic with citrus, lavender and geranium over cedar, amber and musk. Free UK delivery over £40.",
     of=["Fresh", "Aromatic", "Woody"], fr=["Fresh", "Citrus", "Woody", "Lavender"], pname="Shadow", status="needs-review", **EDT)

# ---------------------------------------------------------------- 5 Silver EDT 100ml
frag(bc="5425039222141", vendor=CU, title="Cuba Silver Eau de Toilette 100ml", gender="Men", size="100", price="16.99", qty=1,
     pyr=[("Top", "Lemon, Bergamot"), ("Heart", "Lavender, Aromatic Herbs"), ("Base", "Cedarwood, Amber, Musk")],
     family="Fresh · Aromatic · Woody", best_for="Daytime, work and the gym – spring and summer especially",
     hook="A light, crisp aromatic – zesty lemon and bergamot, herbal lavender and a soft woody-musk base.",
     opening="Cuba Silver Eau de Toilette 100ml for men is a clean, easy-going citrus aromatic from Cuba Paris. "
             "It opens with a bright squeeze of lemon and bergamot that feels instantly refreshing. "
             "The heart turns herbal and aromatic, with lavender giving it a classic barbershop-style crispness. "
             "Underneath, cedarwood, amber and musk lend a soft, woody warmth that keeps the freshness from fading too quickly. "
             "As an eau de toilette, it is light and uncomplicated – just right for spraying on before work or a workout.",
     love=[("Instant lift", "a sparkling lemon-bergamot opening that feels like a cool shower."),
           ("Clean and classic", "aromatic lavender gives it a crisp, well-groomed character."),
           ("Easy everyday wear", "light enough for warm days, the office and the gym."),
           ("Great value 100ml", "a full-size bottle you can wear freely every day.")],
     faqs=[("What does Cuba Silver smell like?", "Fresh and clean: zesty citrus first, then herbal lavender, settling on a light woody, amber and musk base."),
           ("Is Cuba Silver suitable for summer?", "Yes – its crisp citrus and aromatic character makes it a natural choice for spring and summer days."),
           ("How long does Cuba Silver last?", "As an eau de toilette it is lighter in strength, so it is ideal for daytime wear and easy to top up during the day.")],
     note="EAN 5425039222141 not found on retailer pages. Notes: TJ Hughes 6232399 (bergamot, lemon, mint / lavender, geranium, cardamom / cedarwood, amber, musk; fresh aromatic woody) "
          "+ perfume.com Cuba Silver (lemon, bergamot, citrus / herbal, aromatic accords / musk, woody notes, amber; fresh aromatic). Top lemon+bergamot and base amber+musk+woods agree; "
          "heart lavender = TJH (+ makeup.ie 'Silver Blue' 264585, possibly a different variant) with perfume.com 'herbal aromatic' – heart worded as lavender + aromatic herbs. Men = supplier + sources.",
     seo_t="Cuba Silver Eau de Toilette 100ml – Men's Fresh Aromatic",
     seo_d="Shop Cuba Silver 100ml Eau de Toilette for men. A crisp aromatic with lemon, bergamot and lavender over soft woods and musk. Free UK delivery over £40.",
     of=["Fresh", "Aromatic", "Citrus"], fr=["Citrus", "Fresh", "Lavender"], pname="Silver", **EDT)

# ---------------------------------------------------------------- 6 Strass Tiger EDP 100ml
frag(bc="5425017733522", vendor=CU, title="Cuba Strass Tiger Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Mandarin, Bergamot"), ("Base", "Vanilla, Sandalwood")],
     family="Floral · Warm · Spicy", best_for="Evenings out and parties – autumn and winter especially",
     hook="A warm, playful floral – bright mandarin and bergamot, exotic ylang-ylang and a creamy vanilla-sandalwood base.",
     opening="Cuba Strass Tiger Eau de Parfum 100ml for women comes in a sparkling special edition of the brand's Jungle Tiger bottle. "
             "It opens with a juicy burst of mandarin and bergamot. "
             "Ylang-ylang then brings a rich, exotic floral heart with a spicy warmth that gives the 'Tiger' its bite. "
             "It dries down on smooth vanilla and sandalwood, leaving a soft, creamy trail. "
             "As an eau de parfum, it has more depth and staying power than a lighter eau de toilette.",
     love=[("Bold and feminine", "a warm floral with a spicy edge for when you want to be noticed."),
           ("Creamy finish", "vanilla and sandalwood leave a soft, cosy trail on the skin."),
           ("Eye-catching bottle", "a collectable special-edition version of Cuba's Jungle Tiger bottle."),
           ("Fun to give", "a playful, affordable present for someone who loves statement scents.")],
     faqs=[("What does Cuba Strass Tiger smell like?", "Bright citrus first, then an exotic, slightly spicy ylang-ylang floral heart, finishing with creamy vanilla and sandalwood."),
           ("What does 'Strass' mean?", "Strass is the French word for rhinestone – a nod to the sparkle of this special-edition Jungle Tiger bottle."),
           ("Is Strass Tiger a day or evening perfume?", "Its warm, sweet floral character makes it especially good for evenings and nights out, though a light spray works in the daytime too.")],
     note="NEEDS-REVIEW (safety): " + LILIAL.format(src="ferwer.com (Strass Tiger EDP 100ml page)", ref="Hungarian authority, batch 2001/23, 19/07/2023 – batch-specific") +
          "EAN 5425017733522 = Superdrug (Cuba Strass Tiger EDP 100ml; top mandarin, bergamot / heart ylang-ylang, spicy floral / base vanilla, sandalwood; warm floral; cigar-shaped case). "
          "TJ Hughes 6197452: mandarin, ylang-ylang, bergamot / orange blossom, ginger, rose / vanilla, sandalwood, musk; floral. Agreed tiers: top mandarin+bergamot, base vanilla+sandalwood (shown); ylang-ylang (both, different tiers) in text. "
          "perfume.com calls it woody spicy and mainly for men (minority, ignored). Strass/collectable Jungle Tiger bottle variant = ferwer. 1995 launch = TJH only, left out. Women = supplier + Superdrug + TJH + ferwer.",
     seo_t="Cuba Strass Tiger Eau de Parfum 100ml – Women's Warm Floral",
     seo_d="Shop Cuba Strass Tiger 100ml Eau de Parfum for women. A warm, spicy floral with mandarin, bergamot, ylang-ylang, creamy vanilla and soft sandalwood.",
     of=["Floral", "Spicy"], fr=["Floral", "Vanilla", "Sandalwood"], pname="Strass Tiger", status="needs-review")

# ---------------------------------------------------------------- 7 Tattoo EDP 100ml
frag(bc="5425017736011", vendor=CU, title="Cuba Tattoo Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Coriander, Lavender"), ("Heart", "Orange Blossom"), ("Base", "Cedarwood, Musk")],
     family="Oriental · Floral · Spicy", best_for="Evenings and everyday wear – autumn and winter especially",
     hook="An expressive oriental floral – herby coriander and lavender, a glowing orange blossom heart and a sensual cedar-musk base.",
     opening="Cuba Tattoo Eau de Parfum 100ml for women is a striking oriental-floral fragrance from Cuba Paris, made to leave a mark just like its name. "
             "It opens warm and gently spicy with coriander, freshened by an herbal touch of lavender. "
             "The heart blooms into orange blossom, with an earthy hint of patchouli adding depth. "
             "It dries down on cedarwood and musk for a smooth, sensual finish. "
             "As an eau de parfum, it is rich and long-wearing for its strength while still easy to wear day to day.",
     love=[("Unexpected opening", "spicy coriander and herbal lavender make it stand out from sweeter florals."),
           ("Radiant heart", "orange blossom gives it a luminous, feminine glow."),
           ("Sensual drydown", "cedar and musk leave a warm, skin-close trail."),
           ("A statement for less", "an expressive eau de parfum at an easy price.")],
     faqs=[("What does Cuba Tattoo smell like?", "A spicy-herbal opening of coriander and lavender, a bright orange blossom heart and a warm, musky cedar base – an oriental floral with character."),
           ("Is Cuba Tattoo sweet?", "Not especially. It is more spicy, floral and woody than sugary, which makes it a good pick if you find gourmand scents too sweet."),
           ("Can I wear Cuba Tattoo in the daytime?", "Yes. It is expressive, but one or two sprays keep it comfortable for everyday wear; add more for evenings.")],
     note="EAN 5425017736011 not found on retailer pages. Notes: makeup.jp 264613 (coriander, lavender / orange blossom, patchouli / cedar, musk; oriental floral, for women) "
          "+ Cosmetify (lavender, green coriander, patchouli / orange blossom / cedarwood, musk; floral woody spicy musk). Agreed: top coriander+lavender, heart orange blossom, base cedar+musk; patchouli tier differs (text only). "
          "perfume.com lists an unrelated grapefruit/pepper/leather pyramid and calls it unisex (minority, ignored). 1998 = makeup.jp only, left out. Women = supplier + makeup.jp + Cosmetify + ferwer.",
     seo_t="Cuba Tattoo Eau de Parfum 100ml – Women's Oriental Floral",
     seo_d="Shop Cuba Tattoo 100ml Eau de Parfum for women. An oriental floral with coriander, lavender, orange blossom, cedarwood and musk. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Spicy"], fr=["Floral", "Oriental", "Lavender"], pname="Tattoo")

# ---------------------------------------------------------------- 8 Victory EDP 100ml
frag(bc="5425039220628", vendor=CU, title="Cuba Victory Eau de Parfum 100ml", gender="Women", size="100", price="16.49", qty=1,
     pyr=[("Top", "Ginger Flower, Water Jasmine, Green Mandarin"), ("Heart", "Vanilla"), ("Base", "Sandalwood, Cashmeran, Amber")],
     family="Oriental · Vanilla · Floral", best_for="Date nights and evenings – autumn and winter especially",
     hook="A warm, sensual vanilla floral – fresh ginger flower and green mandarin melting into creamy vanilla and amber woods.",
     opening="Cuba Victory Eau de Parfum 100ml for women is an oriental vanilla fragrance from Cuba Paris with a fresh, floral start. "
             "It opens with ginger flower, water jasmine and green mandarin, a bright and slightly zesty combination. "
             "The heart softens into sweet, creamy vanilla that gives the scent its comforting warmth. "
             "It finishes on sandalwood, cashmeran and amber for a smooth, woody and lasting base. "
             "As an eau de parfum, it is a good-value way to wear a richer, more enveloping scent.",
     love=[("Fresh then cosy", "a bright floral-citrus opening that turns soft and creamy as it wears."),
           ("Vanilla lovers' pick", "the vanilla heart gives it a sweet, comforting glow."),
           ("Smooth woody base", "sandalwood, cashmeran and amber leave a warm, polished trail."),
           ("Affordable treat", "a full 100ml eau de parfum at an easy price – lovely as a gift.")],
     faqs=[("What does Cuba Victory smell like?", "It starts fresh and floral with ginger flower, jasmine and green mandarin, then turns creamy with vanilla and dries down to warm sandalwood, cashmeran and amber."),
           ("Is Cuba Victory very sweet?", "It is softly sweet thanks to the vanilla heart, but the fresh floral opening and woody base keep it balanced rather than sugary."),
           ("When should I wear Cuba Victory?", "Its warm, sensual character is perfect for evenings and the cooler months, while the fresh opening also lets it work for daytime.")],
     note="EAN 5425039220628 not found on retailer pages. Notes: ferwer 13003/PRFZ726943 + parfum-centrum.com 98364 (identical: ginger flower, water jasmine, green mandarin / vanilla / sandalwood, cashmeran, amber(gris); oriental vanilla; 2018) "
          "– possibly shared supplier copy, supported by makeup.ie 402714 (green mandarin, lily / ginger, jasmine / ambergris, sandalwood, vanilla; floral). perfume.com gives an unrelated bergamot/lavender/cedar pyramid and calls it men's (ignored). "
          "Launch year conflict (2000 vs 2018) – left out. Women = supplier + ferwer + parfum-centrum + makeup.ie.",
     seo_t="Cuba Victory Eau de Parfum 100ml – Women's Oriental Vanilla",
     seo_d="Shop Cuba Victory 100ml Eau de Parfum for women. A sensual oriental vanilla scent with ginger flower, water jasmine, green mandarin, sandalwood and amber.",
     of=["Oriental", "Floral", "Gourmand"], fr=["Vanilla", "Jasmine", "Sandalwood", "Oriental"], pname="Victory")

# ---------------------------------------------------------------- 9 VIP for Women EDP 100ml
frag(bc="5425039220581", vendor=CU, title="Cuba VIP Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Base", "Caramel, Musk, Sandalwood")],
     family="Oriental · Floral · Gourmand", best_for="Nights out and celebrations – all year round",
     hook="A glamorous, sweet-edged scent – a fresh, sparkling opening, a fruity floral heart and a creamy caramel-musk finish.",
     opening="Cuba VIP Eau de Parfum 100ml for women is a playful, party-ready fragrance from Cuba Paris, presented in a pink-toned bottle. "
             "It opens fresh and bright with citrus and a touch of spice. "
             "The heart turns floral and fruity, giving it a feminine, sociable mood. "
             "It dries down on caramel, musk and sandalwood – a sweet, creamy base that lingers softly on the skin and gives the VIP treatment its indulgent finish. "
             "As an eau de parfum, it offers good depth for evenings out.",
     love=[("Sweet but balanced", "caramel and musk add indulgence while the fresh opening keeps it lively."),
           ("Party-ready", "a sociable, glamorous scent made for nights out and celebrations."),
           ("Pretty in pink", "a bottle that looks great on a dressing table."),
           ("Easy gift", "a fun, affordable present for someone who loves sweet fragrances.")],
     faqs=[("What does Cuba VIP smell like?", "Fresh and sparkling at first, then floral and fruity, drying down to a soft, sweet base of caramel, musk and sandalwood."),
           ("Is Cuba VIP a gourmand perfume?", "It has a gourmand touch from the caramel in the base, but its fresh opening and floral heart keep it from feeling heavy."),
           ("When is the best time to wear Cuba VIP?", "Its sweet, glamorous character shines at parties, dinners and evenings out; a single spray keeps it soft enough for daytime.")],
     note="NEEDS-REVIEW: (1) notes conflict – perfume.com (amber, cinnamon / vanilla, tonka, caramel / amber, musk, sandalwood; amber gourmand), Catch AU (bergamot, freesia, rose, tea / coffee, heliotrope, orchid, praline, red berries / benzoin, caramel, iris, musk, patchouli, sandalwood; oriental floral), "
          "ferwer (accords: fresh spicy citrus sweet / balsamic floral fruity / spicy earthy caramel, musk), Cosmetify (peach, pink champagne / peach, orange blossom / amber, white musk). "
          "Only base caramel+musk+sandalwood agrees (ferwer + Catch + perfume.com) – shown alone; citrus/spicy opening and floral-fruity heart = accords from ferwer + Catch. (2) " +
          LILIAL.format(src="ferwer.com (VIP EDP 100ml page)", ref="notification A12/01933/23, batch A7328 – batch-specific") +
          "Pink bottle = ferwer (white/pink) + Catch (pink and silver, pink cap). EAN 5425039220581 not found on retailer pages. Title drops 'for Women' (in gender). Women = supplier + sources.",
     seo_t="Cuba VIP Eau de Parfum 100ml – Women's Oriental Floral Gourmand",
     seo_d="Shop Cuba VIP 100ml Eau de Parfum for women. A glamorous floral fragrance with a fruity heart and a sweet caramel, musk and sandalwood base.",
     of=["Oriental", "Floral", "Gourmand"], fr=["Floral", "Fruity", "Sandalwood"], pname="VIP", status="needs-review")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d07")
