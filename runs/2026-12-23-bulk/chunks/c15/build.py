import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
M = "Montale"

# ---------------------------------------------------------------- 1 Oudmazing EDP 50ml
frag(bc="3760260450232", vendor=M, title="Montale Oudmazing Eau de Parfum 50ml", gender="Unisex", size="50", price="54.99", qty=5,
     pyr=[("Top", "Oud, Fig, Pear, Orange, Bergamot, Saffron"), ("Heart", "Iris, Jasmine, Patchouli"),
          ("Base", "Leather, Vanilla, Grape, Guaiac Wood, White Musk")],
     family="Oriental · Woody · Fruity", best_for="Evenings, dinners and special occasions – autumn and winter especially",
     hook="A smoky, fruit-sweetened oud – deep agarwood lifted by juicy pear and fig, resting on soft leather and vanilla.",
     opening="Montale Oudmazing Eau de Parfum 50ml is a unisex oud fragrance from the Paris house famous for its oud compositions. "
             "It opens with oud straight away, but softened and brightened by fig, pear, orange and bergamot, with a warm thread of saffron. "
             "The heart turns floral and earthy as iris and jasmine meet patchouli. "
             "The dry-down settles into leather, vanilla, grape, guaiac wood and white musk, so the smoky oud never feels harsh – it is wrapped in sweetness and warmth instead. "
             "As an eau de parfum, it gives a rich, lasting presence.",
     love=[("Oud for beginners and fans alike", "the fruit and vanilla round off the oud's smoky edge, making it approachable yet still unmistakably oud."),
           ("Unexpectedly juicy", "pear, fig and grape give a modern, gourmand-leaning twist to a traditional ingredient."),
           ("Made to share", "a unisex scent that works equally well on anyone who enjoys deep, warm fragrances."),
           ("A handy 50ml", "a smaller size that is ideal for trying a Montale oud or giving as a gift.")],
     faqs=[("Is Oudmazing a strong oud fragrance?", "The oud is present from the first spray, but fig, pear and vanilla soften it, so it reads as smooth and smoky-sweet rather than medicinal or harsh."),
           ("Can I wear it in the daytime?", "It is a deep, warm scent that shines most in the evening and in cooler months; a light application can work for daytime in winter."),
           ("Is Oudmazing for men or women?", "It is a unisex fragrance, designed to be worn by anyone.")],
     note="EAN 3760260450232 = Superdrug (Oudmazing EDP 50ml spray, unisex). EDP 50ml = Superdrug + montaleparfums.com (50/100ml) + TJ Hughes 50ml listing. "
          "Notes = montaleparfums.com + Escentual + Parfumo + Notino (fig, oud, pear, orange, bergamot / iris, jasmine, patchouli / leather, vanilla, grape, guaiac wood); saffron = brand + Parfumo; white musk = brand + Parfumo + Notino. "
          "Origin words ('Malaysian', 'Sicilian', 'Egyptian') left out. Oriental = brand breadcrumb; woody = Notino; fruity = Parfumo. Launch year (Parfumo 2016 only) left out. "
          "Superdrug's short copy mentions rose and amber (not in other pyramids) – not used. Unisex = supplier + Superdrug.",
     seo_t="Montale Oudmazing Eau de Parfum 50ml – Unisex Oriental Oud",
     seo_d="Shop Montale Oudmazing 50ml Eau de Parfum, unisex. A smoky oriental oud with fig, pear, iris, leather and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Fruity"], fr=["Woody", "Fruity", "Vanilla"], pname="Oudmazing Eau de Parfum")

# ---------------------------------------------------------------- 2 Pure Love EDP 100ml
PL_PYR = [("Top", "Lemon, Mandarin, Cardamom, Black Pepper"), ("Heart", "Rose, Violet, Sandalwood, Vetiver"),
          ("Base", "Amber Wood, Vanilla, Leather, Powdery Musks")]
PL_NOTE = ("Notes = Escentual + Harrods (identical pyramid, likely shared brand copy); Superdrug short copy (rose, amber, vanilla, musk) overlaps. "
           "Spicy/woody/aromatic character = Escentual; rose and violet with cardamom and pepper, tribute to romance = Harrods. Launch year not confirmed – left out. ")
frag(bc="3760260457118", vendor=M, title="Montale Pure Love Eau de Parfum 100ml", gender="Unisex", size="100", price="68.99", qty=3,
     pyr=PL_PYR, family="Woody · Spicy · Floral", best_for="Date nights, evenings and celebrations – autumn through spring",
     hook="A luminous, romantic rose wrapped in spice – cardamom and black pepper over rose and violet, softened by vanilla and leather.",
     opening="Montale Pure Love Eau de Parfum 100ml is a unisex fragrance that Montale presents as a tribute to romance. "
             "It opens bright and zesty with lemon and mandarin, quickly warmed by aromatic cardamom and a crack of black pepper. "
             "At its heart, rose and violet bloom over creamy sandalwood and earthy vetiver. "
             "The base is where the 'love' comes through most clearly: amber wood, vanilla, soft tanned leather and powdery musks make the finish tender and close to the skin. "
             "As an eau de parfum, it is rich enough to carry from evening into night.",
     love=[("Romance with an edge", "the spices and leather stop the rose from feeling sweet or old-fashioned."),
           ("Warm, skin-close finish", "vanilla and powdery musks give a soft, inviting trail."),
           ("Generous 100ml", "a full-size bottle for anyone who wants Pure Love as a signature scent."),
           ("A natural gift", "a meaningful choice for anniversaries, Valentine's Day or a partner who loves niche perfume.")],
     faqs=[("Is Pure Love a rose fragrance?", "Rose is at its heart, alongside violet, but it is framed by cardamom, pepper, woods and leather, so it wears as a spicy, woody rose rather than a simple floral."),
           ("Can men wear Pure Love?", "Yes. It is a unisex fragrance, and its pepper, vetiver and leather give it a balance that suits anyone."),
           ("Is it suitable for the office?", "It is a rich eau de parfum, so one or two sprays are best for daytime; it really comes into its own in the evening.")],
     note="EAN 3760260457118 = Superdrug (Pure Love EDP 100ml spray, unisex). EDP 100ml = Superdrug + Harrods + Escentual + Selfridges. " + PL_NOTE +
          "Origin/adjective words ('tanned', 'pods') simplified. Unisex = supplier + Superdrug.",
     seo_t="Montale Pure Love Eau de Parfum 100ml – Unisex Spicy Rose",
     seo_d="Shop Montale Pure Love 100ml Eau de Parfum, unisex. A romantic spicy-woody rose with cardamom, violet, vanilla and leather. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Floral"], fr=["Rose", "Spicy", "Woody", "Vanilla"], pname="Pure Love Eau de Parfum")

# ---------------------------------------------------------------- 3 Pure Love EDP 50ml
frag(bc="3760260457125", vendor=M, title="Montale Pure Love Eau de Parfum 50ml", gender="Unisex", size="50", price="50.49", qty=5,
     pyr=PL_PYR, family="Woody · Spicy · Floral", best_for="Romantic evenings, dinners out and gifting – best in cooler months",
     hook="Rose and violet given a warm, peppery glow – a tender niche love-letter finished with vanilla, amber wood and soft leather.",
     opening="Montale Pure Love Eau de Parfum 50ml is the compact size of Montale's unisex ode to romance. "
             "The first spray is citrus-bright – lemon and mandarin – before cardamom and black pepper add a warm, aromatic spark. "
             "Rose and violet then take centre stage, grounded by sandalwood and vetiver. "
             "Over time it melts into amber wood, vanilla, leather and powdery musks, a soft, intimate finish that suits the name. "
             "The eau de parfum concentration keeps it lingering through an evening.",
     love=[("Try a niche favourite", "the 50ml size is an easy way to discover Montale's spicy rose."),
           ("Travel-friendly", "a smaller bottle that slips into a bag for dinners and weekends away."),
           ("Floral, not fussy", "pepper, vetiver and leather keep the flowers modern and wearable by anyone."),
           ("Thoughtful present", "a romantic scent that makes a lovely anniversary or Valentine's gift.")],
     faqs=[("What does Montale Pure Love smell like?", "Fresh citrus and spice at first, then a rose-and-violet heart over soft woods, ending warm and powdery with vanilla, amber and a touch of leather."),
           ("Is the 50ml the same fragrance as the 100ml?", "Yes – it is the same Pure Love Eau de Parfum, simply in a smaller bottle."),
           ("Is Pure Love sweet?", "It has a soft vanilla-musk sweetness in the dry-down, but the cardamom, pepper and woods keep it balanced rather than sugary.")],
     note="EAN 3760260457125 = Superdrug (Pure Love EDP 50ml spray, unisex). 50ml EDP = Superdrug + Cosmetify listing. " + PL_NOTE + "Unisex = supplier + Superdrug.",
     seo_t="Montale Pure Love Eau de Parfum 50ml – Unisex Woody Floral",
     seo_d="Shop Montale Pure Love 50ml Eau de Parfum, a unisex woody floral of rose and violet warmed by pepper, amber and vanilla. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Floral"], fr=["Rose", "Floral", "Spicy", "Vanilla"], pname="Pure Love Eau de Parfum")

# ---------------------------------------------------------------- 4 Starry Nights EDP 50ml
frag(bc="3760260452076", vendor=M, title="Montale Starry Nights Eau de Parfum 50ml", gender="Unisex", size="50", price="54.99", qty=5,
     pyr=[("Top", "Lemon, Bergamot, Apple"), ("Heart", "Rose, Jasmine, Patchouli"), ("Base", "Amber, White Musk, Powdery Notes")],
     family="Floral · Oriental", best_for="Evenings out and night-time occasions – all year round",
     hook="A glowing night-time floral – crisp bergamot and apple, a rose-jasmine heart with patchouli, and a powdery musk trail.",
     opening="Montale Starry Nights Eau de Parfum 50ml is a unisex floral fragrance inspired by an Eastern night sky. "
             "It opens fresh and sparkling with lemon, bergamot and a delicate touch of apple. "
             "The heart blooms with rose and jasmine, deepened by earthy patchouli that gives the flowers warmth and shadow. "
             "It dries down to amber, white musk and soft powdery notes – a velvety, glowing finish that suits its after-dark name. "
             "As an eau de parfum, it has a lasting, elegant presence.",
     love=[("Floral with depth", "patchouli and amber give the rose and jasmine a warm, mysterious edge."),
           ("Soft, powdery finish", "white musk leaves a smooth, comforting trail on skin and clothes."),
           ("For everyone", "a unisex floral that is easy to wear for anyone who loves rose."),
           ("Night-out ready", "a 50ml bottle sized for your bag on evenings out.")],
     faqs=[("What does Starry Nights smell like?", "It starts bright and citrusy with a hint of apple, becomes a rich rose-and-jasmine floral with earthy patchouli, and settles into a soft, powdery amber-musk."),
           ("Is it a heavy fragrance?", "It is warm rather than heavy: the citrus opening keeps it lively, while the patchouli and amber add depth for evening wear."),
           ("Is Starry Nights only for night-time?", "Its name and warmth suit evenings best, but a light spray of this floral also works for special daytime occasions.")],
     note="EAN 3760260452076 not found in any retailer page (searched) – identity from supplier name; 50ml EDP = Notino (50/100ml) + Montale range. "
          "Notes = Escentual + Notino (lemon, bergamot, apple / patchouli, rose, jasmine / white musk, powdery notes, amber); montaleparfums.com agrees except no apple and adds vanilla in base. "
          "Origin words (Calabrian, Sumatra) left out. Floral = brand + Escentual + Notino; oriental = Notino. Eastern night inspiration = brand. Unisex = supplier + Escentual + Notino.",
     seo_t="Montale Starry Nights Eau de Parfum 50ml – Unisex Floral",
     seo_d="Shop Montale Starry Nights 50ml Eau de Parfum, unisex. A warm floral with bergamot, rose, jasmine, patchouli and white musk. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Powdery"], fr=["Floral", "Rose", "Jasmine", "Citrus"], pname="Starry Nights Eau de Parfum")

# ---------------------------------------------------------------- 5 Vanille Absolu EDP 50ml
frag(bc="3760260453554", vendor=M, title="Montale Vanille Absolu Eau de Parfum 50ml", gender="Women", size="50", price="48.49", qty=1,
     pyr=[("Top", "Plum, Cherry"), ("Heart", "Vanilla, Caramel")],
     family="Gourmand · Sweet", best_for="Cosy evenings, dates and cold-weather days – autumn and winter especially",
     hook="A rich, boozy vanilla – ripe plum and cherry melting into caramel-kissed vanilla for an indulgent, comforting glow.",
     opening="Montale Vanille Absolu Eau de Parfum 50ml is a gourmand women's fragrance and the house's signature take on vanilla. "
             "It opens with dark, juicy plum and cherry that give the scent a fruity, almost liqueur-like richness. "
             "The heart is pure indulgence: vanilla with a hint of caramel, deep, warm and slightly boozy rather than sugary-light. "
             "This is how it earns the 'Absolu' in its name – vanilla is the star from start to finish, finishing in a soft, cosy trail. "
             "As an eau de parfum, it gives a long-lasting, enveloping wear.",
     love=[("Vanilla, done properly", "a deep, warm vanilla that feels luxurious rather than like a sweet body spray."),
           ("Fruity, boozy richness", "plum and cherry add a dark, liqueur-like twist to the gourmand heart."),
           ("Winter comfort", "a cosy, cocooning scent made for cold days and candlelit evenings."),
           ("A sweet gift", "a 50ml bottle that is perfect for anyone who loves vanilla perfumes.")],
     faqs=[("Is Vanille Absolu very sweet?", "It is a gourmand, so it is sweet, but the plum, cherry and caramel give it a deep, boozy warmth rather than a sugary, candy-like sweetness."),
           ("Is it suitable for summer?", "It is richest and most comforting in cooler weather; in summer, one light spray in the evening is plenty."),
           ("Can men wear Vanille Absolu?", "It is listed here for women, but warm vanilla gourmands are widely enjoyed by everyone, and some retailers describe it as unisex.")],
     note="EAN 3760260453554 = McGrocer (Vanille Absolu EDP 50ml spray). 50ml EDP = McGrocer + Notino (50/100ml). "
          "Top/heart = montaleparfums.com + Escentual (plum, cherry / vanilla, caramel). Base disagrees (brand: white musk; Escentual: powdery notes) – base tier left out. "
          "Notino lists a different composition (vanilla, cinnamon, clove, sandalwood) – not used. Gourmand = brand + Escentual; boozy/sweet = brand + Escentual. "
          "Gender: supplier Women, Notino title 'for women'; Escentual and Notino text call it unisex – kept Women as supplier.",
     seo_t="Montale Vanille Absolu Eau de Parfum 50ml – Women's Gourmand",
     seo_d="Shop Montale Vanille Absolu 50ml Eau de Parfum for women. A rich, boozy gourmand vanilla with plum, cherry and caramel. Free UK delivery over £40.",
     of=["Gourmand"], fr=["Vanilla", "Fruity"], pname="Vanille Absolu Eau de Parfum")

# ---------------------------------------------------------------- 6 Moschino Uomo EDT 125ml
frag(bc="8011003064106", vendor="Moschino", title="Moschino Uomo Eau de Toilette 125ml", gender="Men", size="125", price="27.99", qty=2,
     pyr=[("Top", "Coriander, Kumquat, Rosewood"), ("Heart", "Cyclamen, Cinnamon, Clary Sage"), ("Base", "Cedarwood, Amber, Musk, Mugwort")],
     family="Woody · Floral · Aromatic", best_for="Everyday wear, the office and daytime outings – all year round",
     hook="A dry, aromatic woody scent – coriander and kumquat over cinnamon and clary sage, settling on warm cedarwood and amber.",
     opening="Moschino Uomo Eau de Toilette 125ml is a men's floral-woody fragrance with a fresh, aromatic character. "
             "It opens with sheer coriander, a bright touch of kumquat and smooth rosewood. "
             "The heart brings an unexpected softness of cyclamen, warmed by cinnamon leaf and herbal clary sage. "
             "It dries down on cedarwood, amber, musk and mugwort, a clean, dry and quietly masculine finish. "
             "As an eau de toilette, it is light enough to wear every day and easy to reapply.",
     love=[("Dry and refined", "a clean cedar-and-amber base gives a polished, grown-up feel."),
           ("Spice with lightness", "cinnamon and sage add warmth without making it heavy."),
           ("Big 125ml bottle", "a generous size for a daily signature scent – excellent value."),
           ("Easy gift", "a versatile, crowd-pleasing men's fragrance from an iconic Italian fashion house.")],
     faqs=[("What does Moschino Uomo smell like?", "Fresh and aromatic at first with coriander and citrusy kumquat, then softly spicy with cinnamon and sage, finishing dry and woody with cedar and amber."),
           ("Is Moschino Uomo good for the office?", "Yes. It is a light, clean eau de toilette that stays understated, making it ideal for work and everyday wear."),
           ("Is Moschino Uomo sweet or fresh?", "It leans fresh and dry: citrusy kumquat and herbal clary sage keep it crisp, while cinnamon and amber add only a gentle warmth.")],
     note="EAN 8011003064106 = The Perfume Shop (Uomo EDT spray 125ml) + Sharaf DG UAE (Uomo EDT men 125ml). EDT 125ml = TPS + Escentual + Lookfantastic + Galaxus. "
          "Tiers = TPS + Sharaf DG (coriander top; cyclamen, cinnamon, sage heart; cedar, amber, mugwort/artemisia base); kumquat + rosewood + musk = TPS + Escentual. "
          "Escentual swaps top and heart (cinnamon/sage/cyclamen on top) – TPS + Sharaf tiers used. Solar accord (TPS + Sharaf) left out of pyramid. "
          "Floral-woody = Escentual + Sharaf; aromatic = Escentual. Launch year not confirmed (Parfumo page unclear) – left out. Supplier name 'UOMO' written as 'Uomo'. Men = supplier + sources.",
     seo_t="Moschino Uomo Eau de Toilette 125ml – Men's Woody Floral",
     seo_d="Shop Moschino Uomo 125ml Eau de Toilette for men. A dry, aromatic woody floral with coriander, cinnamon, sage and cedarwood. Free UK delivery over £40.",
     of=["Woody", "Floral", "Aromatic"], fr=["Woody", "Spicy", "Floral"], pname="Uomo Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c15")
