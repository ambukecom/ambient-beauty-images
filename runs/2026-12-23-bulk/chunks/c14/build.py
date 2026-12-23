import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c14"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

MB, MT = "Mont Blanc", "Montale"

# ---------------------------------------------------------------- 1 Legend Red Gift Set (100ml EDP + 100ml SG + 7.5ml EDP)
frag(bc="3386460132237", vendor=MB, title="Mont Blanc Legend Red Eau de Parfum 100ml Gift Set with 100ml Shower Gel and 7.5ml Eau de Parfum",
     gender="Men", size="100", price="44.49", qty=5,
     pyr=[("Top", "Blood Orange, Grapefruit, Cardamom"), ("Heart", "Cedar, Clary Sage, Juniper Berries"), ("Base", "Atlas Cedar, Mahogany, Tonka Bean")],
     family="Woody · Fruity · Citrus", best_for="Everyday wear, evenings out and gifting – autumn and winter especially",
     hook="A vibrant, woody men's set – juicy blood orange and grapefruit warmed by cardamom, cedar and tonka, with a matching shower gel and travel spray.",
     opening="The Mont Blanc Legend Red Gift Set for men brings together a 100ml Legend Red Eau de Parfum spray, a 100ml Legend Red shower gel and a 7.5ml Eau de Parfum travel spray. "
             "The fragrance opens with a bright, fruity burst of blood orange and grapefruit, lifted by the warm spice of cardamom. "
             "At the heart, cedar, clary sage and juniper berries add an aromatic, woody backbone. "
             "It dries down on Atlas cedar, mahogany and tonka bean, giving a smooth, warm finish – the 'Red' shows in that energetic citrus-and-spice character set against the deeper woods. "
             "Starting with the shower gel builds a light layer of the same scent before you spray.",
     extra_blocks=[("What's Inside", ul(["Mont Blanc Legend Red Eau de Parfum spray, 100ml",
                                         "Mont Blanc Legend Red shower gel, 100ml",
                                         "Mont Blanc Legend Red Eau de Parfum travel spray, 7.5ml"]))],
     love=[("Three pieces, one scent", "shower gel, full-size spray and travel spray all share the Legend Red fragrance, so it is easy to layer."),
           ("Full 100ml bottle", "the main spray is a full-size eau de parfum, not a miniature."),
           ("Take it with you", "the 7.5ml travel spray slips into a bag or gym kit for a top-up on the go."),
           ("Ready-made present", "a generous boxed set that suits birthdays, Father's Day or Christmas.")],
     faqs=[("What is in the Legend Red Gift Set?", "A 100ml Legend Red Eau de Parfum spray, a 100ml Legend Red shower gel and a 7.5ml Legend Red Eau de Parfum travel spray."),
           ("How does Legend Red differ from the original Legend?", "Legend Red is warmer and fruitier, built on blood orange, cardamom and cedar woods with tonka in the base, while the original Legend is a fresher, aromatic fougère."),
           ("Is the travel spray the same fragrance?", "Yes. The 7.5ml spray is Legend Red Eau de Parfum, the same scent as the large bottle, in a pocket size.")],
     note="EAN 3386460132237 not found on any retailer page (stockfile also lists 3386460139311, 3386460145220, 3386460147989 – likely yearly set codes); identified by supplier name. "
          "Contents 100ml EDP + 100ml shower gel + 7.5ml EDP = FirstCry UAE + Kmart AU + Tendance Parfums. Not the 50ml set (store has that separately) nor the deodorant set. "
          "Notes = FirstCry + Kmart AU + eBay 325694396690 (identical pyramid); Allbeauty agrees on main notes. Woody fruity = Allbeauty + Tendance; citrus woody = FirstCry. Launch year/perfumer left out. Men = supplier + sources.",
     seo_t="Mont Blanc Legend Red Eau de Parfum 100ml Gift Set – Men's Woody",
     seo_d="Shop the Mont Blanc Legend Red gift set for men: 100ml Eau de Parfum, 100ml shower gel and 7.5ml travel spray. Warm and woody. Free UK delivery over £40.",
     of=["Woody", "Fruity", "Citrus"], fr=["Woody", "Citrus", "Fruity"], pname="Legend Red Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz Eau de Parfum + 100ml Shower Gel + 7.5ml Eau de Parfum")

# ---------------------------------------------------------------- 2 Vetiver Glacier EDP 125ml
frag(bc="3386460143295", vendor=MB, title="Mont Blanc Vetiver Glacier Eau de Parfum 125ml", gender="Men", size="125", price="55.49", qty=5,
     pyr=[("Top", "Vetiver"), ("Heart", "Juniper Berries"), ("Base", "Sandalwood")],
     family="Woody · Aromatic · Spicy", best_for="Daytime, the office and fresh-air weekends – spring and summer especially",
     hook="A cool, alpine woody scent – crisp vetiver and juniper berries over smooth sandalwood, inspired by the snowy peaks of Mont Blanc.",
     opening="Mont Blanc Vetiver Glacier Eau de Parfum 125ml is a fresh, woody men's fragrance from The Montblanc Collection, inspired by the summit that gives the house its name. "
             "It opens on vetiver, slightly bitter and earthy, with a cool, clean edge that sets the 'glacier' mood. "
             "Juniper berries at the heart bring an aromatic, gin-like crispness that keeps the scent bright. "
             "It settles on sandalwood, softened by hints of cedarwood and white musk, so the cold freshness warms gently on the skin. "
             "As an eau de parfum, it has more depth and staying power than a typical fresh cologne.",
     love=[("Freshness with depth", "a cool, invigorating opening that settles into a polished, woody finish rather than fading away."),
           ("Easy, versatile wear", "clean enough for the office, refined enough for dinner."),
           ("An ink-bottle flacon", "the glass bottle recalls a Montblanc ink bottle, with a metal strip echoing the Meisterstück pen clip."),
           ("Generous 125ml", "a large bottle for anyone who makes it their everyday signature.")],
     faqs=[("What does Vetiver Glacier smell like?", "Cool, clean and woody: earthy vetiver and crisp juniper up front, drying down to a soft sandalwood with a light musky warmth."),
           ("Is it a heavy vetiver?", "No. It is a fresh, airy take on vetiver, designed to feel bright and invigorating rather than smoky or dense."),
           ("Is it part of a collection?", "Yes. It belongs to The Montblanc Collection, a range of eaux de parfum built around a single signature ingredient.")],
     note="EAN 3386460143295 = The Perfume Shop IE (Vetiver Glacier EDP 125ml) + Harvey Nichols (UPC). EDP 125ml = Montblanc UK site (MB133458) + TPS + Harvey Nichols + Escentual + Flannels. "
          "Notes = TPS + Escentual + Interparfums (top vetiver / heart juniper berries / base sandalwood); Montblanc site: main note vetiver + juniper, sandalwood, styrax; cedarwood + white musk = Montblanc + Harvey Nichols + TPS description. "
          "Woody spicy = Interparfums; woody aromatic = Escentual; aromatic = Flannels. Ink-bottle flacon with Meisterstück clip strip = Harvey Nichols + TPS. "
          "'Collection built around a signature ingredient' is general wording from the range name. Perfumer (Nathalie Lorson) only on Interparfums – left out. Men = supplier + TPS + Flannels (Escentual calls it unisex).",
     seo_t="Mont Blanc Vetiver Glacier Eau de Parfum 125ml – Men's Woody",
     seo_d="Shop Mont Blanc Vetiver Glacier 125ml Eau de Parfum for men. A cool, fresh woody fragrance with vetiver, juniper and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fresh"], fr=["Woody", "Fresh", "Sandalwood"], pname="Vetiver Glacier Eau de Parfum")

# ---------------------------------------------------------------- 3 Aoud Lime EDP 100ml
frag(bc="3760260450812", vendor=MT, title="Montale Aoud Lime Eau de Parfum 100ml", gender="Unisex", size="100", price="69.99", qty=5,
     pyr=[("Top", "Lime"), ("Heart", "Rose, Orris, Patchouli"), ("Base", "Amber")],
     family="Woody · Oriental · Spicy", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A bright twist on oud – zesty lime cutting through rose, orris and patchouli, with saffron, sandalwood and amber in the trail.",
     opening="Montale Aoud Lime Eau de Parfum 100ml is a unisex oud fragrance from the Paris house, launched in 2005, that pairs the richness of oud with a sharp citrus edge. "
             "It opens with a flash of lime that lifts the dark, resinous oud underneath. "
             "Rose and orris bring floral softness to the heart, while patchouli keeps it earthy, and a touch of saffron adds spice. "
             "It dries down to amber and sandalwood, warm and enveloping – the lime gives way, but the oud stays at the core from first spray to last. "
             "As an eau de parfum, it is made to last and project.",
     love=[("Oud with a fresh twist", "the lime opening makes a rich oriental oud feel lighter and more wearable."),
           ("Floral depth", "rose and orris soften the woods for a rounded, elegant character."),
           ("Made for everyone", "a unisex scent that suits anyone who loves rich, woody-spicy fragrances."),
           ("A niche favourite", "a long-standing Montale oud that makes a thoughtful gift for oud lovers.")],
     faqs=[("What does Aoud Lime smell like?", "Bright and zesty at first, then a smooth blend of oud, rose and orris with earthy patchouli, settling into a warm, spicy amber-wood finish."),
           ("Is the lime strong?", "The lime is most noticeable in the opening. As it settles, the oud, rose and woods take over, so it wears as a rich oud with a fresh lift rather than a citrus scent."),
           ("Who is Aoud Lime suited to?", "It is unisex and suits anyone who likes oud but wants something a little brighter – especially for evenings and cooler months.")],
     note="EAN 3760260450812 not found on any retailer page (Montale 376026045xxxx range; identified by name). EDP 100ml = OnBuy + Bluesalon + Perfume.com + MyPerfumeShop UK. "
          "Sources disagree on tiers: lime top = MyPerfumeShop + Perfume.com; rose heart = Montale site + Perfume.com; orris + patchouli heart = Montale site + MyPerfumeShop; amber base = Montale site + Perfume.com. "
          "Oud, saffron, sandalwood confirmed by 3+ sources (Montale site, Ramfa, Bluesalon) but in conflicting tiers – mentioned in text only. Montale site itself omits lime and lists black pepper (1 source – left out). "
          "Woody spicy = Bluesalon + Ramfa; oriental woody = Perfume.com + MyPerfumeShop. 2005 = Bluesalon + Ramfa. Unisex = supplier + sources. Montale site shows it temporarily unavailable.",
     seo_t="Montale Aoud Lime Eau de Parfum 100ml – Unisex Woody Oud",
     seo_d="Shop Montale Aoud Lime 100ml Eau de Parfum, a unisex woody oriental with zesty lime over oud, rose, orris and amber. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Citrus", "Rose", "Oriental"], pname="Aoud Lime Eau de Parfum")

# ---------------------------------------------------------------- 4 Chocolate Greedy EDP 100ml
frag(bc="3760260451642", vendor=MT, title="Montale Chocolate Greedy Eau de Parfum 100ml", gender="Unisex", size="100", price="60.99", qty=3,
     pyr=[("Top", "Mocha Bean, Bitter Orange"), ("Heart", "Cacao Cream"), ("Base", "Vanilla Pods")],
     family="Gourmand", best_for="Cosy days, evenings and the festive season – autumn and winter especially",
     hook="An indulgent chocolate gourmand – mocha and bitter orange melting into creamy cacao and soft vanilla.",
     opening="Montale Chocolate Greedy Eau de Parfum 100ml is a unisex gourmand that delivers exactly what its name promises: a rich, edible chocolate scent. "
             "It opens with roasted mocha bean and a tangy twist of bitter orange, like the zest on a chocolate orange. "
             "The heart is all cacao cream, smooth and ganache-like, with a slightly powdery cocoa feel. "
             "It dries down on vanilla pods, sweet and soft, leaving a warm, close-to-the-skin finish. "
             "As an eau de parfum, the sweetness lingers well through the day.",
     love=[("Pure chocolate indulgence", "a dessert-like scent for anyone with a sweet tooth."),
           ("A zesty edge", "bitter orange keeps the chocolate from feeling too heavy or sugary."),
           ("Cosy and comforting", "creamy cacao and vanilla make it perfect for cold days and festive evenings."),
           ("Fun to gift", "a playful, memorable present for gourmand lovers.")],
     faqs=[("What does Chocolate Greedy smell like?", "Like a rich chocolate truffle with a hint of orange: roasted mocha and bitter orange first, then creamy cacao, finishing on soft vanilla."),
           ("Is it very sweet?", "It is a proper gourmand, so it is sweet and creamy, but the bitter orange and mocha add contrast that keeps it from becoming sugary."),
           ("Can men wear it?", "Yes. It is a unisex fragrance, and the mocha and cocoa notes wear well on anyone who enjoys warm, edible scents.")],
     note="EAN 3760260451642 not found on a retailer page (identified by name; Montale range code). EDP 100ml = Escentual + Harrods + Superdrug + Selfridges + Justmylook. "
          "Notes = Escentual + Harrods (identical: moka bean, bitter orange / cacao cream / vanilla pods; 'moka' written as mocha). Gourmand = Escentual + Harrods; ganache/truffle description = Escentual + Harrods. "
          "Parfumo page gave an unrelated pyramid – ignored. Launch year left out (only Parfumo). Unisex = supplier + Escentual.",
     seo_t="Montale Chocolate Greedy Eau de Parfum 100ml – Unisex Gourmand",
     seo_d="Shop Montale Chocolate Greedy 100ml Eau de Parfum, a unisex chocolate gourmand with mocha, bitter orange, cacao and vanilla. Free UK delivery over £40.",
     of=["Gourmand"], fr=["Vanilla", "Citrus"], pname="Chocolate Greedy Eau de Parfum")

# ---------------------------------------------------------------- 5 Intense Pepper EDP 100ml
frag(bc="3760260453820", vendor=MT, title="Montale Intense Pepper Eau de Parfum 100ml", gender="Unisex", size="100", price="70.99", qty=5,
     pyr=[("Top", "Lemon, Pink Pepper, Black Pepper"), ("Heart", "Floral Notes"), ("Base", "Oud, Cedarwood, Amber, Oakmoss, White Musk")],
     family="Spicy · Woody", best_for="Evenings, nights out and statement wear – autumn and winter especially",
     hook="A bold, peppery woody scent – sparkling pink and black pepper over a floral heart and a dark base of oud, cedar and amber.",
     opening="Montale Intense Pepper Eau de Parfum 100ml is a unisex spicy-woody fragrance from the house's spice collection, and it puts pepper firmly centre stage. "
             "It opens with a crackle of pink and black pepper, brightened by lemon, for a sharp, energetic start. "
             "A soft floral heart smooths out the heat. "
             "The base is deep and grounding, with oud, cedarwood, amber, oakmoss and white musk – this is where the 'Intense' comes in, as the spice settles into a dark, resinous trail. "
             "As an eau de parfum, it is designed for a strong presence.",
     love=[("Pepper, front and centre", "a fragrance for anyone who loves a spicy, attention-grabbing opening."),
           ("Dark, woody depth", "oud, cedar and amber give it a rich trail that lasts."),
           ("Unisex character", "spicy and woody without being overtly masculine or feminine."),
           ("For the bold", "a distinctive niche gift for someone who likes to stand out.")],
     faqs=[("What does Intense Pepper smell like?", "Sharp and spicy at first, with pink and black pepper and a twist of lemon, then softer and floral, drying down to dark woods, oud and amber."),
           ("Is Intense Pepper an oud fragrance?", "Oud is part of the base, but the scent is led by pepper. Think spicy woody first, with oud adding depth in the dry-down."),
           ("When is it best worn?", "Its bold, warm character suits evenings and cooler months, when the spice and woods really come through.")],
     note="EAN 3760260453820 not found on a retailer page (identified by name; Montale range code). EDP 100ml = Montale site (100/50ml) + Selfridges + Perfume.com. "
          "Notes = Montale site + Selfridges (identical: lemon, pink pepper, black pepper / floral notes / oud, cedarwood, amber, oakmoss, white musk); Perfume.com agrees on peppers, cedar, amber, oakmoss, musk (adds patchouli – left out). "
          "Spicy = Montale site category + Selfridges; woody = Montale meta + Perfume.com. 'Sicilian/Madagascan' origin words left out. Unisex = supplier + Perfume.com Q&A (Selfridges files under women).",
     seo_t="Montale Intense Pepper Eau de Parfum 100ml – Unisex Spicy Woody",
     seo_d="Shop Montale Intense Pepper 100ml Eau de Parfum, a unisex spicy woody scent with pink and black pepper, oud, cedar and amber. Free UK delivery over £40.",
     of=["Spicy", "Woody"], fr=["Spicy", "Woody"], pname="Intense Pepper Eau de Parfum")

# ---------------------------------------------------------------- 6 Intense Tiare EDP 50ml
frag(bc="3760260452564", vendor=MT, title="Montale Intense Tiare Eau de Parfum 50ml", gender="Unisex", size="50", price="48.49", qty=4,
     pyr=[("Heart", "Tiare Flower, Jasmine"), ("Base", "Vanilla, Musk")],
     family="Floral · Amber", best_for="Holidays, summer days and warm evenings – spring and summer especially",
     hook="A sunlit tropical floral – creamy tiare flower and jasmine with coconut, ylang-ylang and a soft vanilla-musk glow.",
     opening="Montale Intense Tiare Eau de Parfum 50ml is a unisex white floral, launched in 2005, that captures the lush, creamy scent of the Tahitian tiare flower. "
             "It opens bright and radiant, with ylang-ylang and rose adding a sunny floral lift. "
             "The heart is tiare and jasmine, rich and heady, wrapped in a creamy touch of coconut that brings the lagoon to mind. "
             "It dries down to warm vanilla and musk for a soft, skin-like finish. "
             "The 'Intense' lives up to its name: this is a full, enveloping floral rather than a light splash.",
     love=[("A holiday in a bottle", "creamy tiare and coconut evoke sun, sea and warm skin."),
           ("Lush white florals", "tiare and jasmine give it a rich, heady bloom."),
           ("Soft, warm finish", "vanilla and musk leave a comforting trail."),
           ("Handy 50ml size", "a practical size for travel or for trying a Montale floral.")],
     faqs=[("What does Intense Tiare smell like?", "Creamy and tropical: a bright floral opening, then a rich heart of tiare flower and jasmine with coconut, finishing on warm vanilla and musk."),
           ("Does it smell of coconut?", "Yes, softly. Coconut runs through the heart and gives the white florals their creamy, sun-kissed feel."),
           ("Is it only for women?", "No. It is a unisex fragrance, though its creamy floral style is especially loved by fans of white flowers.")],
     note="EAN 3760260452564 = Superdrug UK (Intense Tiare EDP 50ml spray). EDP = Superdrug + Niche Beauty + FragranceNet + Carrefour UAE. "
          "Sources disagree on tiers: only the agreed tiers are shown – heart tiare + jasmine and base vanilla + musk = Niche Beauty + Carrefour UAE. Top notes differ (ylang/black pepper vs tiare) – left out. "
          "Coconut = Superdrug + FragranceNet + Carrefour + Niche Beauty description; ylang-ylang = Niche Beauty + FragranceNet + Carrefour; rose = FragranceNet + Carrefour (mentioned in text only). "
          "Amber floral = FragranceNet + Carrefour; white floral = Superdrug. 2005 = FragranceNet + Carrefour. Tahitian tiare = Carrefour + Niche Beauty (lagoon). Unisex = supplier + Superdrug + Niche Beauty.",
     seo_t="Montale Intense Tiare Eau de Parfum 50ml – Unisex Floral",
     seo_d="Shop Montale Intense Tiare 50ml Eau de Parfum, a unisex tropical white floral with tiare, jasmine, coconut and vanilla musk. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Jasmine", "Vanilla"], pname="Intense Tiare Eau de Parfum")

# ---------------------------------------------------------------- 7 Musk to Musk EDP 100ml (needs-review)
frag(bc="3760260452755", vendor=MT, title="Montale Musk to Musk Eau de Parfum 100ml", gender="Unisex", size="100", price="64.49", qty=5,
     pyr=[("Base", "White Musk, Amber")],
     family="Musky · Woody · Oriental", best_for="Everyday wear and evenings – all year round, especially cooler months",
     hook="A smooth, sensual musk – soft white musk and amber wrapped around precious woods.",
     opening="Montale Musk to Musk Eau de Parfum 100ml is a unisex musk fragrance from the Paris house, built to celebrate musk in all its softness. "
             "It opens gently and airily, with a hint of spice. "
             "As it develops, warm woods come through, adding depth and a slightly oriental character. "
             "It settles into a skin-close veil of white musk and amber – the 'musk to musk' idea carries from start to finish, so the scent stays soft, warm and enveloping. "
             "As an eau de parfum, it gives a lasting, intimate trail.",
     love=[("Musk lovers' musk", "a scent that puts soft, sensual musk at the centre."),
           ("Warm and close", "amber and woods give it a comforting, skin-like finish."),
           ("Wear it anywhere", "subtle enough for the day, warm enough for the evening."),
           ("Unisex appeal", "an easy gift for anyone who likes clean, cosy fragrances.")],
     faqs=[("What does Musk to Musk smell like?", "Soft, warm and skin-like: an airy start that develops into gentle woods, settling into a smooth blend of white musk and amber."),
           ("Is it a clean musk or a warm musk?", "It sits between the two: the white musk gives it softness, while amber and woods add warmth and depth."),
           ("Is Musk to Musk long-lasting?", "As an eau de parfum it is made for good staying power, and musk scents tend to sit close to the skin for a long time.")],
     note="NEEDS REVIEW: sources give very different pyramids. Montale site: nutmeg, lavender / lotus, oud, sandalwood / white musk, amber; Perfume.com: aldehydes, bergamot / rose, jasmine, iris / musk, white musk, amber, sandalwood; "
          "makeup.ie: agarwood, ambergris / woody notes / musk nut; Parfumaweb: musk / oriental, powdery / white musk, woody. Only base white musk + amber (Montale site + Perfume.com) shown; woods/spice kept general. Please check the box pyramid. "
          "EAN 3760260452755 not found on a retailer page (identified by name). EDP 100ml = Montale site (100/50ml) + Perfume.com + Parfumaweb. Woody = Montale site + makeup.ie; oriental = makeup.ie + Parfumaweb; musky = Perfume.com. Unisex = supplier + sources.",
     seo_t="Montale Musk to Musk Eau de Parfum 100ml – Unisex Musky Woody",
     seo_d="Shop Montale Musk to Musk 100ml Eau de Parfum, a unisex musky woody scent with soft white musk, warm amber and precious woods. Free UK delivery over £40.",
     of=["Musky", "Woody", "Oriental"], fr=["Woody", "Oriental"], pname="Musk to Musk Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 8 Oud Dream EDP 50ml
frag(bc="3760260456876", vendor=MT, title="Montale Oud Dream Eau de Parfum 50ml", gender="Unisex", size="50", price="54.49", qty=4,
     pyr=[("Top", "Bergamot, Cardamom, Coriander, Black Pepper, Honey"), ("Heart", "Rose, Oud, Patchouli"), ("Base", "Cedarwood, Leather, Amber, Musk")],
     family="Oriental · Woody · Spicy", best_for="Evenings, dinners and special occasions – autumn and winter especially",
     hook="A honeyed, spicy oud – sweet honey and cardamom over rose and oud, with a leathery, amber-musk trail.",
     opening="Montale Oud Dream Eau de Parfum 50ml is a unisex oriental oud from the Paris house, described by the brand as a honeyed oud, soft and mysterious. "
             "It opens with a warm, spicy mix of bergamot, cardamom, coriander and black pepper, rounded by sweet honey. "
             "Rose, oud and patchouli form the heart, giving it a rich, sensual depth. "
             "It dries down on cedarwood, leather and amber musk – the 'dream' is in that softness, where the oud feels smooth and enveloping rather than sharp. "
             "As an eau de parfum, it leaves a lasting, leathery trail.",
     love=[("Oud made soft", "honey and rose round out the oud for a smooth, dreamy feel."),
           ("Warm spice", "cardamom, coriander and pepper give the opening a lively glow."),
           ("Leathery trail", "cedar, leather and amber musk linger beautifully."),
           ("A compact 50ml", "an ideal size to discover Montale's oud collection.")],
     faqs=[("What does Oud Dream smell like?", "Sweet and spicy at first, with honey, cardamom and pepper, then a rich heart of rose and oud, settling into warm leather, cedar and amber musk."),
           ("Is Oud Dream a sweet oud?", "Yes, gently. Honey adds sweetness, but the spices, patchouli and leather keep it balanced and grown-up."),
           ("Is it suitable for beginners to oud?", "It is one of the softer, more rounded Montale ouds, so it can be a good introduction for anyone curious about oud.")],
     note="EAN 3760260456876 not found on a retailer page (identified by name; Montale range code). EDP = Montale site (100/50ml) + Escentual + Harrods. "
          "Notes = Escentual + Harrods (identical pyramid; 'Bulgarian' origin word left out); Montale site agrees on honey, cardamom, rose, oud, patchouli, cedarwood, amber, leather (gives a longer pyramid). "
          "Oriental = Montale site; spicy + honeyed = Escentual + Harrods. 'Honeyed oud, soft and mysterious' = Montale site. 'Softer Montale oud' FAQ is general wording from that description. Unisex = supplier (Montale line is unisex).",
     seo_t="Montale Oud Dream Eau de Parfum 50ml – Unisex Oriental Oud",
     seo_d="Shop Montale Oud Dream 50ml Eau de Parfum, a unisex honeyed oriental oud with cardamom, rose, patchouli and leather. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Woody", "Spicy", "Rose", "Oriental"], pname="Oud Dream Eau de Parfum")

# ---------------------------------------------------------------- 9 Oud Tobacco EDP 50ml
frag(bc="3760260457903", vendor=MT, title="Montale Oud Tobacco Eau de Parfum 50ml", gender="Unisex", size="50", price="54.49", qty=3,
     pyr=[("Top", "Lemon, Black Pepper"), ("Heart", "Tobacco, Orange Blossom, Patchouli"), ("Base", "Oud, Amber, Sandalwood, Musk, Tonka Bean")],
     family="Woody · Amber · Spicy", best_for="Evenings and cooler weather – autumn and winter especially",
     hook="A resinous, warming oud – tobacco and orange blossom over oud, tonka and amber, with a bright peppery opening.",
     opening="Montale Oud Tobacco Eau de Parfum 50ml is a unisex woody-amber fragrance inspired by Pierre Montale's travels in Saudi Arabia. "
             "It opens with lemon and black pepper, fresh and spicy. "
             "The heart is where tobacco comes through, warm and slightly sweet, paired with orange blossom and earthy patchouli. "
             "It dries down to oud, amber, sandalwood, musk and tonka bean – the tobacco and tonka blend into the oud for a rich, hypnotic finish that delivers both sides of its name. "
             "As an eau de parfum, it wears with depth and lasting warmth.",
     love=[("Two classics in one", "warm tobacco and deep oud meet in a rich, resinous blend."),
           ("Bright start, rich finish", "lemon and pepper lift the opening before the woods take over."),
           ("Cosy and refined", "tonka and amber make it comforting for cold evenings."),
           ("Great for gifting", "a 50ml bottle that suits anyone who loves warm, woody scents.")],
     faqs=[("What does Oud Tobacco smell like?", "Fresh and peppery at first, then warm tobacco and orange blossom, drying down to a deep, sweet blend of oud, tonka, amber and sandalwood."),
           ("Is the tobacco smoky?", "It is warm and slightly sweet rather than ashy; the tonka and amber give the tobacco a smooth, cosy feel."),
           ("Is it better for day or evening?", "Its rich, resinous character makes it best for evenings and the colder months, though a light spray works in the daytime too.")],
     note="EAN 3760260457903 not found on a retailer page (identified by name; Montale range code). EDP = Escentual + Harrods + makeup.ie + Notino UK listing. "
          "Notes = Escentual + Harrods (lemon, black pepper / tobacco, orange blossom, patchouli / oud, amber, sandalwood, musk, tonka); makeup.ie agrees on orange blossom, oud, tobacco, tonka. "
          "Sumac (Escentual + makeup.ie), clove/cumin/cedar/incense (Harrods ± makeup.ie) left out of the pyramid. Saudi Arabia travels inspiration + 'hypnotic' = Escentual + Harrods. "
          "Amber spicy = Escentual; woody = makeup.ie; 'Cambodian' origin left out. Unisex = supplier + makeup.ie + Notino.",
     seo_t="Montale Oud Tobacco Eau de Parfum 50ml – Unisex Woody Amber",
     seo_d="Shop Montale Oud Tobacco 50ml Eau de Parfum, a unisex woody amber fragrance with tobacco, orange blossom, oud and tonka bean. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Spicy", "Oriental"], pname="Oud Tobacco Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
