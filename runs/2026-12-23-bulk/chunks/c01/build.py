import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EM, EL = "Embark", "Estée Lauder"

# ---------------------------------------------------------------- 1 My Passion For Her EDP 100ml
frag(bc="8906096161996", vendor=EM, title="Embark My Passion For Her Eau de Parfum 100ml", gender="Women", size="100", price="19.99", qty=5,
     pyr=[("Top", "Cassis Buds, Neroli"), ("Heart", "Jasmine"), ("Base", "Sandalwood, Musk")],
     family="Floral · Woody · Musky", best_for="Daytime, dinners and special occasions – spring and summer especially",
     hook="A soft, confident floral – juicy cassis and honeyed neroli opening onto jasmine, then a warm sandalwood and musk finish.",
     opening="Embark My Passion For Her Eau de Parfum 100ml is a feminine floral fragrance for women from the Indian perfume house Embark. "
             "It opens with a fresh, slightly fruity burst of cassis buds brightened by sweet neroli. "
             "The heart turns fully floral around jasmine, giving the scent its graceful, romantic character. "
             "It settles on smooth sandalwood and soft musk, which keep the flowers close to the skin and give the dry-down a gentle warmth. "
             "As an eau de parfum, it is made to last comfortably through the day.",
     love=[("Fruity meets floral", "the blackcurrant-and-neroli opening gives the jasmine heart a bright, modern lift."),
           ("Soft, skin-close finish", "sandalwood and musk leave a warm, polished trail rather than a heavy one."),
           ("Great value 100ml", "a full-size eau de parfum at an easy everyday price."),
           ("A pretty gift", "a feminine, crowd-pleasing floral for birthdays, Christmas or a little treat.")],
     faqs=[("What does My Passion For Her smell like?", "Fresh and floral: tangy cassis and neroli first, a jasmine bouquet at the heart, and a creamy, musky sandalwood base."),
           ("Is it a light or a strong fragrance?", "It sits in the middle – bright and wearable in the daytime, with enough sandalwood-musk warmth to carry into the evening."),
           ("Is there a matching men's fragrance?", "Yes, Embark also makes My Passion For Him, a separate men's eau de parfum with a fresher, woody character.")],
     note="Notes = embarkperfumes.com product page (cassis buds, neroli / jasmine / sandalwood, musk; description also mentions lily and ylang – left out, not in note list) + Red Label Outlet UK (same pyramid). "
          "Floral woody = brand (Floral, Woody, Musky) + Red Label (Floral, Woody). EDP 100ml = brand + Red Label + Tira Beauty. EAN not shown on any page found. Women = supplier + sources.",
     seo_t="Embark My Passion For Her Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Embark My Passion For Her 100ml Eau de Parfum for women. A soft floral with cassis, neroli, jasmine and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Jasmine", "Sandalwood", "Fruity"], pname="My Passion For Her Eau de Parfum")

# ---------------------------------------------------------------- 2 My Passion For Him EDP 100ml (no confirmed notes)
frag(bc="8906096160241", vendor=EM, title="Embark My Passion For Him Eau de Parfum 100ml", gender="Men", size="100", price="19.99", qty=5,
     pyr=[], status="needs-review",
     family="Fougère · Citrus · Woody", best_for="Office days and evenings out – all year round",
     hook="A bright, intense men's fougère – a clean citrus opening, an aromatic herbal heart and a warm woody base.",
     opening="Embark My Passion For Him Eau de Parfum 100ml is an intense but easy-to-wear fragrance for men from the Indian perfume house Embark. "
             "It opens bright and clean with a citrus lift that feels fresh and energising. "
             "The heart is a classic fougère accord of aromatic herbs with an earthy depth, giving it a confident, considered character. "
             "It dries down to a warm woody base that lingers on the skin – this is where the 'Passion' comes through, turning the fresh start into something deeper and more magnetic. "
             "As an eau de parfum, it is made for lasting wear from day into night.",
     love=[("Fresh but grown-up", "the citrus and herbal fougère style feels clean and refined rather than sporty."),
           ("Works day to night", "polished enough for the office, warm enough for an evening out."),
           ("Generous 100ml", "a full-size eau de parfum for everyday signature wear."),
           ("An easy gift", "a versatile men's scent that suits most tastes at a friendly price.")],
     faqs=[("What kind of fragrance is My Passion For Him?", "A citrus woody fougère: a fresh citrus opening, an aromatic herbal heart and a warm woody dry-down."),
           ("Is it suitable for everyday wear?", "Yes. It is intense without being aggressive, so it works for business days as well as evenings."),
           ("Is it related to My Passion For Her?", "It shares the name, but it is a separate men's fragrance with its own fresher, woody character.")],
     note="NEEDS REVIEW: no individual notes found on any source (brand product page not found; Tira/Flipkart/Red Label give none) – no notes pyramid, general wording only. "
          "Family: Fougère Citrus Woody = embarkperfumes.com blog 'My Passion For Him: an intense fragrance' (citrus top, fougère herbal heart, woody base; 'intense but not aggressive', day business + evenings) + Flipkart (Fougere, Citrus, Woody). "
          "Red Label Outlet UK says 'spicy, woody and oriental' / Amber & Spicy, Woody – conflict noted, majority used. EDP 100ml = Flipkart + Tira + Red Label. EAN not found online. Men = supplier + sources.",
     seo_t="Embark My Passion For Him Eau de Parfum 100ml – Men's Fougère",
     seo_d="Shop Embark My Passion For Him 100ml Eau de Parfum for men. An intense citrus woody fougère for day and evening wear. Free UK delivery over £40.",
     of=["Fougere", "Citrus", "Woody"], fr=["Citrus", "Woody", "Fresh"], pname="My Passion For Him Eau de Parfum")

# ---------------------------------------------------------------- 3 My Story For Her EDP 100ml
frag(bc="8906096162009", vendor=EM, title="Embark My Story For Her Eau de Parfum 100ml", gender="Women", size="100", price="19.99", qty=5,
     pyr=[("Top", "Bergamot, Apple"), ("Heart", "Tuberose"), ("Base", "Ambroxan, Patchouli")],
     family="Floral · Oriental · Fruity", best_for="Everyday wear from day to night – all year round",
     hook="A bright, fearless floral – crisp apple and bergamot, a creamy tuberose heart and an earthy ambroxan-patchouli trail.",
     opening="Embark My Story For Her Eau de Parfum 100ml is an oriental floral fragrance for women from the Indian perfume house Embark. "
             "It opens fresh and fruity with sparkling bergamot and crisp apple. "
             "The heart is built around tuberose, a creamy white flower that gives the scent its rich, elegant femininity. "
             "It dries down on ambroxan and patchouli, adding a smooth, slightly earthy warmth that keeps the trail modern and long-lasting. "
             "As an eau de parfum, it carries comfortably from morning to evening.",
     love=[("Creamy white florals", "tuberose gives the scent a lush, confident heart that feels quietly glamorous."),
           ("Fresh start", "apple and bergamot keep the opening bright and easy to wear in the daytime."),
           ("Modern earthy finish", "ambroxan and patchouli leave a smooth, grown-up trail."),
           ("Thoughtful gift", "a polished floral for anyone who loves white flowers with a little warmth.")],
     faqs=[("What does My Story For Her smell like?", "Bright and floral: a fresh apple-bergamot opening, a creamy tuberose heart and a warm, earthy base of ambroxan and patchouli."),
           ("Is tuberose overpowering in this fragrance?", "No. The fresh fruit opening and the smooth ambroxan base balance it, so it wears as a bright, elegant floral rather than a heavy one."),
           ("Can I wear it every day?", "Yes. It is designed for day-to-night wear, from the office to evenings out.")],
     note="Notes = embarkperfumes.com product page (bergamot, apple / tuberose / ambroxan, patchouli) + Rackhams UK (same pyramid). "
          "Oriental floral = brand; 'Fruity, Patchouli' = Rackhams spec; white flowers with woody earthy notes = brand. Day-to-night = Rackhams. EDP 100ml = brand + Rackhams. EAN not shown. Women = supplier + sources.",
     seo_t="Embark My Story For Her Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Embark My Story For Her 100ml Eau de Parfum for women. A bright oriental floral with apple, tuberose and patchouli. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Fruity", "Oriental"], pname="My Story For Her Eau de Parfum")

# ---------------------------------------------------------------- 4 My Time For Him EDP 100ml (no confirmed notes)
frag(bc="8906096161453", vendor=EM, title="Embark My Time For Him Eau de Parfum 100ml", gender="Men", size="100", price="19.99", qty=5,
     pyr=[], status="needs-review",
     family="Fresh · Woody", best_for="Daytime and evening wear – spring and summer especially",
     hook="A warm yet refreshing men's scent – a lively fresh opening settling into a confident woody base.",
     opening="Embark My Time For Him Eau de Parfum 100ml is a fresh, woody fragrance for men from the Indian perfume house Embark, made to express strength, confidence and timeless elegance. "
             "It opens with vibrant, refreshing top notes that feel clean and uplifting. "
             "As it settles, deeper woody accords come through, giving the scent warmth and a steady, self-assured character. "
             "The result is a versatile fragrance that feels just as right in the daytime as it does in the evening. "
             "As an eau de parfum, it is made for lasting everyday wear.",
     love=[("Fresh meets warm", "a refreshing start with a woody depth that keeps it from feeling too light."),
           ("Easy versatility", "smart enough for work, relaxed enough for weekends and evenings."),
           ("Full-size 100ml", "plenty of fragrance for everyday signature wear."),
           ("Simple gifting", "a confident, approachable men's scent at an easy price.")],
     faqs=[("What kind of fragrance is My Time For Him?", "A fresh woody men's eau de parfum: a bright, refreshing opening followed by a warmer woody base."),
           ("When is it best to wear?", "It is designed for both daytime and evening, and its fresh character makes it especially easy to wear in warmer weather."),
           ("Is it a heavy fragrance?", "No. Its fresh, clean style keeps it light on the skin, while the woody base gives it staying power.")],
     note="NEEDS REVIEW: no individual notes found (brand product page not found; Tira Beauty, Red Label Outlet, The Beauty Store give none) – no notes pyramid, general wording only. "
          "Fresh + woody = Red Label Outlet UK (Fresh & Aquatic, Woody; 'strength, confidence and timeless elegance') + The Beauty Store (citrus and woody accords, warm yet refreshing, day and evening). "
          "EDP 100ml = Red Label + Tira. EAN not found online. Men = supplier + sources.",
     seo_t="Embark My Time For Him Eau de Parfum 100ml – Men's Fresh Woody",
     seo_d="Shop Embark My Time For Him 100ml Eau de Parfum for men. A warm yet refreshing fresh woody scent for day and evening wear. Free UK delivery over £40.",
     of=["Fresh", "Woody"], fr=["Fresh", "Woody"], pname="My Time For Him Eau de Parfum")

# ---------------------------------------------------------------- 5 Wood Oud EDP 50ml (pyramid single-source)
frag(bc="8906096162375", vendor=EM, title="Embark Wood Oud Eau de Parfum 50ml", gender="Unisex", size="50", price="18.99", qty=5,
     pyr=[], status="needs-review",
     family="Woody · Amber · Spicy", best_for="Evenings and formal occasions – autumn and winter especially",
     hook="A deep, smoky woody scent – earthy oud wrapped in warm amber with a spicy edge, like a walk through a deep forest.",
     opening="Embark Wood Oud Eau de Parfum 50ml is a unisex woody fragrance from the Indian perfume house Embark's oud range. "
             "It opens with a warm, spicy character before smoky, earthy woods take over. "
             "Oud sits at the centre of the scent – rich, resinous and slightly smoky – exactly what the name promises, layered with other woody elements for a robust, forest-like depth. "
             "Warm amber softens the dry-down, leaving a lingering, comforting trail. "
             "As an eau de parfum, it gives the oud a lasting presence on the skin.",
     love=[("Oud made approachable", "smoky, earthy oud balanced by amber warmth, so it feels rich rather than harsh."),
           ("Made for everyone", "a unisex woody scent that suits anyone who loves deep, warm fragrances."),
           ("Evening character", "spicy and smoky enough for dinners, events and cooler nights."),
           ("Handy 50ml", "a compact bottle that is easy to carry or give as a gift.")],
     faqs=[("What does Wood Oud smell like?", "Warm, smoky and woody: a spicy opening, an earthy oud and woods heart, and a soft amber finish."),
           ("Is Wood Oud a men's or women's fragrance?", "It is unisex – its woody, amber character is designed to be worn by anyone."),
           ("Is it a good choice for a first oud fragrance?", "Yes. The amber and spice smooth out the oud, making it an accessible introduction to the style.")],
     note="NEEDS REVIEW: full pyramid only on Glow Empire UK (EAN 8906096162375 match; pink pepper, saffron / cedarwood, vetiver / oud, amber) – not confirmed by a 2nd source, so no notes section. "
          "Oud + amber = Glow Empire + Welzo (oud, amber, musk; 100ml GTIN 8906096162368). Woody spicy = Glow Empire; Woody, Amber & Spicy = Red Label Outlet UK; earthy smoky oud, deep forest = Elle India + Welzo (forest-inspired). "
          "Evening/formal/cooler seasons = Glow Empire. EDP 50ml unisex = Glow Empire + Red Label + Tira + Nykaa. Unisex = supplier + sources.",
     seo_t="Embark Wood Oud Eau de Parfum 50ml – Unisex Woody Oud",
     seo_d="Shop Embark Wood Oud 50ml Eau de Parfum, a unisex woody fragrance. Smoky, earthy oud with warm amber and a spicy edge. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Oriental"], fr=["Woody", "Spicy", "Oriental"], pname="Wood Oud Eau de Parfum")

# ---------------------------------------------------------------- 6 Bronze Goddess EDP 50ml
frag(bc="0887167824812", vendor=EL, title="Estée Lauder Bronze Goddess Eau de Parfum 50ml", gender="Women", size="50", price="43.49", qty=5,
     pyr=[("Top", "Bergamot, Lemon, Mandarin"), ("Heart", "Jasmine, Lavender, Magnolia Petals, Neroli, Tiare Flower, Coconut"),
          ("Base", "Myrrh, Sandalwood, Vetiver, Amber, Vanilla")],
     family="Solar Floral · Woody & Earthy", best_for="Holidays, summer days and sunny weekends – or a taste of summer all year",
     hook="The beach-in-a-bottle scent, more concentrated – sparkling citrus, creamy coconut and tiare flower, and a warm amber-vanilla glow.",
     opening="Estée Lauder Bronze Goddess Eau de Parfum 50ml is a more concentrated, more intense version of the much-loved Bronze Goddess summer scent for women. "
             "It opens with bright bergamot, lemon and mandarin, like sunlight on the skin. "
             "The heart is a solar floral of jasmine, magnolia petals, neroli and tiare flower with creamy coconut and a touch of lavender – the tropical, sun-kissed mood the name promises. "
             "It dries down on myrrh, sandalwood, vetiver, amber and vanilla for a warm, radiant, resinous finish. "
             "As an eau de parfum, it has a higher concentration of fragrance oils than the eau de toilette, for more warmth and staying power.",
     love=[("Summer, intensified", "all the sun-and-sand character of Bronze Goddess, richer and warmer in eau de parfum strength."),
           ("Holiday mood any day", "creamy coconut and tiare bring the feeling of a beach break, even in winter."),
           ("Sunset bottle", "faceted magenta glass with a wave-rippled cap and a turquoise accent."),
           ("Perfect for gifting", "an iconic Estée Lauder scent in a 50ml size that is easy to give.")],
     faqs=[("How is the Eau de Parfum different from Bronze Goddess Eau Fraîche?", "The Eau de Parfum is more concentrated, with more warmth and radiance from its amber, myrrh and vanilla base, while the Eau Fraîche is a lighter, breezier summer spritz."),
           ("Does Bronze Goddess smell of coconut?", "Yes – coconut sits in the heart alongside tiare flower and white florals, giving the creamy, tropical 'beach' feel without being sugary."),
           ("Is it only for summer?", "It is made to evoke summer, but the warm amber-vanilla base means many people wear it year round as a mood-lifting reminder of holidays.")],
     note="Notes = esteelauder.co.uk EDP 50ml page + Lookfantastic UK 17660624 + M&S UK (identical pyramid). Woody & Earthy family, Solar Floral type = brand + M&S + LF. "
          "'Beach-in-a-bottle, now more concentrated', higher oil concentration than EDT = brand + M&S. Magenta faceted bottle, wave cap with turquoise accent = brand + LF + M&S. "
          "EAN 0887167824812 not confirmed online (no page shows it) – identity from supplier name. Not the Eau Fraîche or Nuit (separate drafts/listings). Women = supplier + sources.",
     seo_t="Estée Lauder Bronze Goddess Eau de Parfum 50ml – Women's Solar Floral",
     seo_d="Shop Estée Lauder Bronze Goddess 50ml Eau de Parfum for women. A warm solar floral with coconut, tiare flower and amber. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Citrus", "Jasmine", "Vanilla", "Sandalwood"], pname="Bronze Goddess Eau de Parfum")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c01")
