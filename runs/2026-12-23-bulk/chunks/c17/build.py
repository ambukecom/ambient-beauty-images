import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c17"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
NY = "Nylaa"
SD, OA, FWB = "Superdrug", "Oasis", "FilledWithBarakah"

# ---------------------------------------------------------------- 1 Nautica Voyage EDT 200ml
frag(bc="3614228834032", vendor="Nautica", title="Nautica Voyage Eau de Toilette 200ml", gender="Men", size="200", price="30.99", qty=5,
     pyr=[("Top", "Apple, Green Leaves"), ("Heart", "Lotus, Mimosa"), ("Base", "Musk, Cedar, Oakmoss, Amber")],
     family="Aquatic · Woody · Fresh", best_for="Daytime, the office, weekends and holidays – spring and summer especially",
     hook="A clean, breezy aquatic for men – crisp green apple and leaves drifting into watery lotus over a soft cedar and musk base.",
     opening="Nautica Voyage Eau de Toilette 200ml is a fresh aquatic-woody fragrance for men and one of the most recognisable everyday scents from the American sailing-inspired brand. "
             "It opens with a cool, juicy burst of apple and green leaves that feels like a sea breeze on a bright day. "
             "The heart turns softly floral and watery with lotus and mimosa, keeping things light rather than sweet. "
             "It settles on a base of musk, cedar, oakmoss and amber that adds a smooth, gently woody warmth to the freshness. "
             "As an eau de toilette it is light and easy to reapply, and this generous 200ml bottle is made for daily wear.",
     love=[("Effortlessly fresh", "a clean, uncomplicated scent that suits almost any day, from the office to the gym bag."),
           ("Big-bottle value", "the 200ml size means you can wear it as generously as you like without running out."),
           ("Hot-weather friendly", "light aquatic freshness that never feels cloying in summer heat."),
           ("Easy gift", "a safe, crowd-pleasing choice for men who prefer fresh, understated fragrances.")],
     faqs=[("What does Nautica Voyage smell like?", "Fresh and clean: green apple and leaves first, then a watery lotus heart, finishing on soft musk and cedar – often described as a sea-breeze kind of scent."),
           ("Is Nautica Voyage good for everyday wear?", "Yes. Its light, aquatic character is inoffensive and versatile, which makes it a popular office and daytime fragrance."),
           ("Is the 200ml the same fragrance as the 100ml?", "Yes, it is the same Voyage Eau de Toilette, simply in a larger bottle that works out better value for regular wearers.")],
     note="Notes = Notino UK (Voyage EDT for men) + JustMyLook (Voyage EDT 200ml): apple, green leaves / lotus, mimosa / musk, cedar, oakmoss, amber (identical). "
          "Aquatic woody = Notino + JustMyLook. 200ml EDT = JustMyLook + supplier. EAN 3614228834032 not shown on either page (supplier barcode used). "
          "Launch year/perfumer (2006, Maurice Roucel per Notino only) left out. Men = supplier + sources.",
     seo_t="Nautica Voyage Eau de Toilette 200ml – Men's Aquatic Woody",
     seo_d="Shop Nautica Voyage 200ml Eau de Toilette for men. A fresh aquatic woody scent with green apple, lotus, cedar and musk. Free UK delivery over £40.",
     of=["Aquatic", "Woody", "Fresh"], fr=["Aquatic", "Fresh", "Woody"], pname="Voyage Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Nylaa Dark Angel
frag(bc="6290360832401", vendor=NY, title="Nylaa Dark Angel Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Almond, Peach, Coconut"), ("Heart", "Coffee, Chocolate, Mate, Osmanthus"),
          ("Base", "Patchouli, Vetiver, Sandalwood, Caramel, Amber, Guaiac Wood")],
     family="Gourmand · Woody · Sweet", best_for="Evenings, date nights and cosy occasions – autumn and winter especially",
     hook="A dark, indulgent gourmand – creamy almond and coconut melting into roasted coffee and chocolate over caramel woods.",
     opening="Nylaa Dark Angel Eau de Parfum 100ml is a unisex gourmand-woody fragrance from the Nylaa premium collection, made for anyone who loves a rich, sweet scent. "
             "It opens with a soft, almost tropical sweetness of almond, peach and coconut. "
             "The heart deepens into coffee and chocolate, with mate and osmanthus adding a slightly tea-like, floral nuance that keeps it from becoming one-note. "
             "It dries down on patchouli, vetiver, sandalwood, guaiac wood, amber and caramel – this is where the 'Dark' in the name comes through, as the sweetness turns warm, woody and brooding. "
             "As an eau de parfum it has the depth to linger well through an evening.",
     love=[("Dessert with depth", "sweet and edible on the surface, but grounded by real woods so it feels grown-up rather than sugary."),
           ("Made to share", "a unisex scent that works equally well on men and women."),
           ("Cold-weather comfort", "warm coffee-and-caramel character that feels cosy on winter nights."),
           ("Striking black bottle", "a moody presentation that suits the fragrance's name and makes an eye-catching gift.")],
     faqs=[("Is Dark Angel very sweet?", "It is sweet, especially at the start, but the coffee heart and woody, patchouli-rich base keep it balanced and more sophisticated than a pure dessert scent."),
           ("Who is Dark Angel for?", "It is a unisex fragrance, ideal for anyone who enjoys gourmand scents with coffee, chocolate or caramel accents."),
           ("When is the best time to wear it?", "Its warm, rich character shines in the evening and in cooler months, though a light application also works on a mild day.")],
     note="EAN 6290360832401 = Superdrug (Nylaa Dark Angel EDP 100ml, marketplace) + Oasis SKU M6290360832401. "
          "Notes = FilledWithBarakah + Oasis + ArabicParfums (identical: almond, peach, coconut / Brazilian mate abs, chocolate, coffee, osmanthus / patchouli, vetiver, sandalwood, caramel, amber, guaiac wood); origin words (Brazilian, Indonesian) left out. "
          "Gourmand-woody = Superdrug + Oasis + FWB. Black bottle = Oasis. FWB/ArabicParfums say inspired by Black Phantom (Kilian) – not used in listing. "
          "Supplier name says 'Premium' (Nylaa premium collection per FWB); left out of title as retailers do. Unisex = supplier + sources.",
     seo_t="Nylaa Dark Angel Eau de Parfum 100ml – Unisex Gourmand Woody",
     seo_d="Shop Nylaa Dark Angel 100ml Eau de Parfum, unisex. A rich gourmand woody scent with almond, coffee, chocolate and caramel. Free UK delivery over £40.",
     of=["Gourmand", "Woody"], fr=["Woody", "Sandalwood"], pname="Dark Angel Eau de Parfum")

# ---------------------------------------------------------------- 3 Nylaa Hiya Al Wafa (Women)
frag(bc="6290360832449", vendor=NY, title="Nylaa Hiya Al Wafa Eau de Parfum 100ml", gender="Women", size="100", price="24.49", qty=5,
     pyr=[("Top", "Black Pepper, Red Thyme, Orange, Lemon"), ("Heart", "Fig, Nutmeg"), ("Base", "Cedarwood, Patchouli, Amber, Musk")],
     family="Spicy · Citrus · Woody", best_for="Everyday wear, work and evenings out – all year round",
     hook="A confident, sweet-spicy scent – zesty citrus and black pepper meeting soft fig and nutmeg on a warm cedar and musk base.",
     opening="Nylaa Hiya Al Wafa Eau de Parfum 100ml is a sweet, spicy fragrance for women from Nylaa's premium collection, designed as a versatile everyday signature. "
             "It opens bright and lively, with orange and lemon sharpened by black pepper and aromatic red thyme. "
             "The heart softens into fig and nutmeg, a creamy, gently spiced pairing that gives the scent its warmth. "
             "It dries down on cedarwood, patchouli, amber and musk for a smooth, woody finish with quiet presence. "
             "As an eau de parfum, it is built to stay with you from morning into the evening.",
     love=[("Spice with a soft side", "peppery and zesty at first, then warm and creamy thanks to the fig and nutmeg heart."),
           ("A real all-rounder", "easy enough for the office yet characterful enough for dinner plans."),
           ("Polished woody finish", "cedar, amber and musk give a refined, long-wearing base."),
           ("Thoughtful gift", "a distinctive alternative to the usual florals for someone who likes a little spice.")],
     faqs=[("What does Hiya Al Wafa smell like?", "Fresh citrus and black pepper first, then a soft, slightly sweet fig and nutmeg heart, finishing on warm cedar, amber and musk."),
           ("Is it a floral fragrance?", "No. It is more of a spicy-citrus scent with a woody base, so it suits women who prefer warmth and spice to flowers."),
           ("Can men wear Hiya Al Wafa?", "It is listed here as a women's fragrance, but its spicy, woody character is not overly feminine, and some retailers market it as unisex.")],
     note="EAN 6290360832449 = Superdrug (Nylaa Hiya Al Wafaa EDP 100ml; sweet spicy everyday) + Oasis SKU M6290360832449. "
          "Notes = Oasis + FilledWithBarakah (identical: black pepper, red thyme, orange, lemon / fig, nutmeg / Virginian cedarwood, Indonesian patchouli, amber, musk); origin words left out. "
          "Spicy-citrus/woody = Oasis; sweet spicy = Superdrug + FWB. Spelling: Superdrug 'Wafaa', Oasis/FWB 'Wafa' – supplier 'Wafa' kept. "
          "GENDER: supplier = Women (kept); Superdrug/Oasis/Centrepoint market it as unisex – check. FWB says inspired by Womanity – not used.",
     seo_t="Nylaa Hiya Al Wafa Eau de Parfum 100ml – Women's Spicy Citrus",
     seo_d="Shop Nylaa Hiya Al Wafa 100ml Eau de Parfum for women. A sweet spicy scent with black pepper, fig, nutmeg and cedarwood. Free UK delivery over £40.",
     of=["Spicy", "Citrus", "Woody"], fr=["Spicy", "Citrus", "Woody"], pname="Hiya Al Wafa Eau de Parfum")

# ---------------------------------------------------------------- 4 Nylaa Hubb Al Zahab
frag(bc="6290360830292", vendor=NY, title="Nylaa Hubb Al Zahab Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Floral Accord, Rose, Violet, Bergamot"), ("Heart", "Dry Amber, Saffron"),
          ("Base", "Oakmoss, Powdery Accord, Animalic Notes, Dry Woods")],
     family="Floral · Woody · Amber", best_for="Evenings, gatherings and special occasions – autumn, winter and spring",
     hook="A rosy, saffron-spiced amber – violet and bergamot over a golden heart of dry amber, settling into powdery mossy woods.",
     opening="Nylaa Hubb Al Zahab Eau de Parfum 100ml is a unisex floral-woody fragrance with a warm, Middle Eastern amber character. "
             "It opens with a bright floral accord of rose and violet, lifted by a touch of bergamot. "
             "The heart turns golden and exotic with dry amber and saffron – fitting for a name that translates loosely as 'love of gold'. "
             "It dries down on oakmoss, a soft powdery accord, animalic notes and dry woods, giving a rich, slightly vintage depth. "
             "As an eau de parfum it develops slowly on the skin and leaves a lasting, warm trail.",
     love=[("Golden warmth", "saffron and amber give it a glowing, luxurious feel true to its name."),
           ("Rose with an edge", "the florals are wrapped in moss, powder and woods, so it never feels simply sweet."),
           ("For anyone", "a unisex scent that sits comfortably on men and women alike."),
           ("Occasion-ready", "a rich choice for celebrations, evenings out and gifting.")],
     faqs=[("What does Hubb Al Zahab smell like?", "Rose, violet and bergamot first, then a warm saffron and dry amber heart, finishing on powdery oakmoss and dry woods with a subtle animalic depth."),
           ("Is it a heavy fragrance?", "It is warm and rich rather than fresh, so a couple of sprays are enough. It is best suited to cooler weather and evening wear."),
           ("Why is it sometimes listed as Hubb Al Zahad?", "That is a spelling variation of the same fragrance; the bottle and most retailers use Hubb Al Zahab.")],
     note="Supplier name 'Hubb Al Zahad' – correct name Hubb Al Zahab (Oasis + The Perfume Spot; EAN match). "
          "EAN 6290360830292 = The Perfume Spot UPC 06290360830292 + Oasis SKU M6290360830292. "
          "Notes = Oasis + The Perfume Spot (identical: floral accord, rose, violet, bergamot / dry amber, saffron / oakmoss, powdery accord, animalic notes, dry wood). "
          "Floral woody = Oasis; amber/oriental = Perfume Spot. 'Love of gold' meaning is a loose Arabic translation (not sourced; wording kept loose). Unisex = supplier + sources.",
     seo_t="Nylaa Hubb Al Zahab Eau de Parfum 100ml – Unisex Floral Amber",
     seo_d="Shop Nylaa Hubb Al Zahab 100ml Eau de Parfum, unisex. A warm floral woody scent with rose, violet, saffron and dry amber. Free UK delivery over £40.",
     of=["Floral", "Woody", "Oriental"], fr=["Floral", "Rose", "Oriental"], pname="Hubb Al Zahab Eau de Parfum")

# ---------------------------------------------------------------- 5 Nylaa Lamsat Al Tabac
frag(bc="6290360832425", vendor=NY, title="Nylaa Lamsat Al Tabac Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Lemon, Bergamot, Ginger"), ("Heart", "Dried Fruits, Cacao"),
          ("Base", "Tonka Bean, Tobacco, Labdanum, Vanilla")],
     family="Spicy · Oriental · Gourmand", best_for="Evenings and colder days – autumn and winter especially",
     hook="A warm, spicy tobacco scent – zesty ginger and bergamot giving way to dried fruits, cacao and a smooth tobacco-vanilla base.",
     opening="Nylaa Lamsat Al Tabac Eau de Parfum 100ml is a warm, spicy unisex fragrance that blends classic gentlemanly richness with soft, modern elegance. "
             "It opens with a fresh lift of lemon and bergamot sharpened by ginger. "
             "The heart turns rich and slightly sweet with dried fruits and cacao. "
             "It dries down on tonka bean, tobacco, labdanum and vanilla – the 'touch of tobacco' the name promises – a smooth, sweet and resinous tobacco rather than a smoky ashtray note. "
             "As an eau de parfum it has the depth and presence for a long evening.",
     love=[("Tobacco made smooth", "sweetened with vanilla and tonka so it feels cosy and refined rather than harsh."),
           ("A bright start", "ginger and citrus keep the opening lively before the warmth settles in."),
           ("Winter favourite", "rich enough to feel at home on cold nights and festive occasions."),
           ("Unisex appeal", "works equally well for men and women who love warm, ambery scents.")],
     faqs=[("Does Lamsat Al Tabac smell of cigarettes?", "No. The tobacco here is sweet and resinous, softened by vanilla, tonka and cacao, so it smells warm and rich rather than smoky."),
           ("What does the name mean?", "Lamsat Al Tabac loosely means 'a touch of tobacco', which reflects the smooth tobacco base at the heart of the scent."),
           ("Is it suitable for daytime?", "It is best in the evening and cooler months, but one or two sprays can work on a crisp autumn day.")],
     note="EAN 6290360832425 = Superdrug (Nylaa Lamsat Al Tabac EDP 100ml) + Oasis SKU M6290360832425. "
          "Notes = Superdrug + FilledWithBarakah + Oasis (lemon oil, Italian bergamot, ginger / dried fruits, cacao / tonka, tobacco abs, labdanum, vanilla; Superdrug/FWB also list copaiba + cistus, Oasis does not – common notes used; origin words left out). "
          "Warm spicy + gentlemen's virtues/feminine elegance = Superdrug + FWB; tobacco-vanilla, evening/cooler seasons = Oasis. FWB says inspired by Tobacco Vanille – not used. "
          "Name meaning 'touch of tobacco' is a loose translation (not from a source). Unisex = supplier + sources.",
     seo_t="Nylaa Lamsat Al Tabac Eau de Parfum 100ml – Unisex Tobacco Spicy",
     seo_d="Shop Nylaa Lamsat Al Tabac 100ml Eau de Parfum, unisex. A warm spicy scent with ginger, cacao, tobacco and vanilla. Free UK delivery over £40.",
     of=["Spicy", "Oriental", "Gourmand"], fr=["Spicy", "Vanilla", "Oriental"], pname="Lamsat Al Tabac Eau de Parfum")

# ---------------------------------------------------------------- 6 Nylaa Musk Al Thaifi
frag(bc="6290360832456", vendor=NY, title="Nylaa Musk Al Thaifi Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Passion Fruit, Peach, Pear, Raspberry, Cassis"), ("Heart", "Lily of the Valley, Freesia"),
          ("Base", "Musk, Sandalwood, Vanilla, Patchouli, Amber")],
     family="Fruity · Chypre · Musky", best_for="Daytime, weekends and summer evenings – spring and summer especially",
     hook="A joyful, juicy fruity chypre – passion fruit, peach and raspberry over airy florals and a soft musk and sandalwood base.",
     opening="Nylaa Musk Al Thaifi Eau de Parfum 100ml is a unisex fruity chypre fragrance meant to evoke sweet, happy memories. "
             "It opens with a juicy mix of passion fruit, peach, pear, raspberry and cassis. "
             "The heart is soft and fresh, with lily of the valley and freesia bringing a clean floral lift. "
             "The base is where the musk of the name comes through: a smooth, skin-like musk wrapped in sandalwood, vanilla, patchouli and amber. "
             "As an eau de parfum it keeps that soft musky glow close to the skin for hours.",
     love=[("Bright and cheerful", "a fruit-forward opening that feels fun and uplifting."),
           ("Soft musky finish", "the dry-down is clean and comforting, the kind people lean in to notice."),
           ("Wear it anywhere", "light enough for daytime yet warm enough for an evening out."),
           ("For him or her", "a unisex fragrance that suits anyone who likes fruity scents.")],
     faqs=[("What does Musk Al Thaifi smell like?", "Juicy tropical and berry fruits first, then light florals, settling into a soft, warm musk with sandalwood and vanilla."),
           ("Is it a strong musk fragrance?", "No – the musk is soft and smooth rather than heavy, sitting under a bright fruity opening."),
           ("What does 'fruity chypre' mean?", "It is a fragrance built on fruity top notes with a classic chypre-style base of patchouli and warm woods, giving depth beneath the sweetness.")],
     note="EAN 6290360832456 = Superdrug (Nylaa Musk Al Thaifi EDP 100ml; chypre, fruity; sweet joyful memories) + Oasis SKU M6290360832456. "
          "Notes = Oasis + FilledWithBarakah (identical: passion fruit, peach, pear, raspberry, cassis / lily of the valley, freesia / musk, sandalwood, vanilla, patchouli, amber). "
          "Fruity chypre = Superdrug + Oasis + FWB. FWB says inspired by Kirke – not used. No 'Chypre' olfactory-family metaobject in lib: used Fruity + Musky. Unisex = supplier + sources.",
     seo_t="Nylaa Musk Al Thaifi Eau de Parfum 100ml – Unisex Fruity Chypre",
     seo_d="Shop Nylaa Musk Al Thaifi 100ml Eau de Parfum, unisex. A fruity chypre with passion fruit, peach, freesia and soft musk. Free UK delivery over £40.",
     of=["Fruity", "Musky", "Floral"], fr=["Fruity", "Floral", "Sandalwood"], pname="Musk Al Thaifi Eau de Parfum")

# ---------------------------------------------------------------- 7 Nylaa Nectar Of Eternity (Women)
frag(bc="6290360832487", vendor=NY, title="Nylaa Nectar of Eternity Eau de Parfum 100ml", gender="Women", size="100", price="24.49", qty=5,
     pyr=[("Top", "Peach, Apple Blossom"), ("Heart", "Rose, Pineapple Blossom"), ("Base", "Musk, Patchouli, Cedarwood, Amber")],
     family="Fruity · Floral", best_for="Everyday wear, the office and date nights – spring through autumn",
     hook="A charming fruity floral for women – soft peach and apple blossom, a rosy heart and a gentle musky, woody finish.",
     opening="Nylaa Nectar of Eternity Eau de Parfum 100ml is a fruity floral fragrance for women that balances softness with sophistication. "
             "It opens sweet and juicy with peach and delicate apple blossom. "
             "The heart blooms with rose and pineapple blossom, adding a sunny, slightly tropical brightness. "
             "It dries down to musk, patchouli, cedarwood and amber, a warm and gently earthy base that keeps the sweetness elegant – the lingering 'nectar' the name suggests. "
             "As an eau de parfum it is easy to wear all day.",
     love=[("Pretty but polished", "fruity and rosy without being sugary, thanks to its woody musk base."),
           ("Day-to-night", "soft enough for the office, charming enough for a date."),
           ("Easy to love", "a gentle, approachable scent that suits many tastes."),
           ("Lovely gift", "a feminine 100ml eau de parfum that makes a thoughtful present.")],
     faqs=[("What does Nectar of Eternity smell like?", "Juicy peach and apple blossom first, then a rosy heart with pineapple blossom, finishing on soft musk, cedarwood and a hint of patchouli."),
           ("Is it too sweet?", "It is sweet and fruity, but the musk, cedarwood and patchouli base rounds it off, so it feels soft rather than sugary."),
           ("Is it suitable for the office?", "Yes. Its gentle fruity-floral character is easy to wear in shared spaces and works well as an everyday scent.")],
     note="EAN 6290360832487 = Superdrug (Nylaa Nectar of Eternity EDP 100ml, women's) + The Perfume Spot UPC 06290360832487. "
          "Notes = Superdrug + The Perfume Spot (identical: peach, apple blossom / rose, pineapple blossom / musk, Indonesian patchouli, Virginian cedar, amber); origin words left out. "
          "Fruity floral = Superdrug + Perfume Spot; everyday/office/date night, spring-autumn = Perfume Spot. Centrepoint lists it as unisex. Women = supplier + Superdrug + Perfume Spot.",
     seo_t="Nylaa Nectar of Eternity Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Nylaa Nectar of Eternity 100ml Eau de Parfum for women. A charming fruity floral with peach, rose, musk and cedarwood. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Rose"], pname="Nectar of Eternity Eau de Parfum")

# ---------------------------------------------------------------- 8 Nylaa Oud Al Farah
frag(bc="6290360832395", vendor=NY, title="Nylaa Oud Al Farah Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Bergamot, Plum, Black Pepper, Orange"), ("Heart", "Lavender, Clary Sage, Cinnamon"),
          ("Base", "Sandalwood, Oud, Patchouli, Amber, Musk")],
     family="Woody · Oriental · Aromatic", best_for="Day or evening, work and occasions – autumn and winter especially",
     hook="A calm, aromatic oud – juicy plum and black pepper, a lavender and cinnamon heart, and a smooth oud and sandalwood base.",
     opening="Nylaa Oud Al Farah Eau de Parfum 100ml is a unisex woody-oriental fragrance that balances freshness, warmth and depth. "
             "It opens with bergamot and orange, given body by ripe plum and a crack of black pepper. "
             "The heart is aromatic and warm, with lavender and clary sage softened by cinnamon. "
             "It dries down on sandalwood, oud, patchouli, amber and musk – the oud is smooth and well blended rather than smoky or medicinal, giving a gentle woody richness. "
             "As an eau de parfum it wears comfortably from day into evening.",
     love=[("Approachable oud", "a polished, easy-to-wear introduction to oud for anyone new to it."),
           ("Fresh meets warm", "citrus and lavender keep it lively while spice and woods give depth."),
           ("Day or night", "versatile enough for the office and refined enough for an evening out."),
           ("Shared favourite", "a unisex fragrance that couples can happily swap.")],
     faqs=[("Is Oud Al Farah a strong oud fragrance?", "No. The oud sits in the base alongside sandalwood and amber, so it adds smooth woody depth rather than an intense, smoky oud character."),
           ("What does it smell like when you first spray it?", "Bright citrus with juicy plum and a peppery spark, quickly followed by aromatic lavender and a hint of cinnamon."),
           ("Can it be worn in the daytime?", "Yes. Its fresh, aromatic opening makes it suitable for daytime, while the warm woody base carries it into the evening.")],
     note="EAN 6290360832395 = Superdrug (Nylaa Oud Al Farah EDP 100ml) + Oasis SKU M6290360832395. "
          "Notes = Superdrug + Oasis + ArabicParfums (identical: Italian bergamot, plum, black pepper, orange oil / lavender, clary sage, Sri Lankan cinnamon / sandalwood, oud, Indonesian patchouli, amber, musk); origin words left out. "
          "Woody oriental = Superdrug + Oasis + ArabicParfums; day or evening = Oasis + ArabicParfums. ArabicParfums lists it for men; supplier/Superdrug/Oasis = unisex (kept). "
          "Not a duplicate of draft 'Paris Corner Farah Extrait de Parfum 100ml' (different brand/product).",
     seo_t="Nylaa Oud Al Farah Eau de Parfum 100ml – Unisex Woody Oriental",
     seo_d="Shop Nylaa Oud Al Farah 100ml Eau de Parfum, unisex. A woody oriental with plum, lavender, cinnamon, oud and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Aromatic"], fr=["Woody", "Oriental", "Lavender", "Sandalwood"], pname="Oud Al Farah Eau de Parfum")

# ---------------------------------------------------------------- 9 Nylaa Oud Al Hanaan
frag(bc="6290360832418", vendor=NY, title="Nylaa Oud Al Hanaan Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Cardamom, Orange"), ("Heart", "Tobacco, Coffee, Geranium"),
          ("Base", "Oud, Copaiba, Patchouli, Gurjun Balsam, Cedarwood, Cistus")],
     family="Oriental · Woody · Spicy", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A bold, intense oriental woody – spiced cardamom and orange, a dark tobacco and coffee heart, and a deep resinous oud base.",
     opening="Nylaa Oud Al Hanaan Eau de Parfum 100ml is a bold unisex oriental-woody fragrance made for those who love depth and intensity. "
             "It opens with warm cardamom brightened by orange. "
             "The heart turns dark and rich with tobacco and coffee, lifted by a green, rosy touch of geranium. "
             "It dries down on oud, copaiba, patchouli, gurjun balsam, cedarwood and cistus – a resinous, balsamic base that gives the oud of the name real weight and a lasting, smouldering trail. "
             "As an eau de parfum it makes a confident statement.",
     love=[("Deep and daring", "tobacco, coffee and oud combine for a rich scent with real character."),
           ("Resinous warmth", "balsams and cistus give the base a glowing, ambery depth."),
           ("Evening statement", "made for nights out and occasions when you want to be remembered."),
           ("Unisex intensity", "equally striking on men and women who love bold fragrances.")],
     faqs=[("What does Oud Al Hanaan smell like?", "Spicy cardamom and orange to start, then dark tobacco and coffee with a touch of geranium, settling into deep, resinous oud and woods."),
           ("Is it suitable for beginners to oud?", "It is on the bolder side, so it suits people who already enjoy rich, intense fragrances. Start with one or two sprays."),
           ("Is it spelled Hanaan or Hanan?", "Both spellings are used for the same Nylaa fragrance; Hanaan is used on UK listings such as Superdrug.")],
     note="EAN 6290360832418 = Superdrug (Nylaa Oud Al Hanaan EDP 100ml). Centrepoint confirms Oud Al Hanaan 100ml unisex. "
          "Notes = Superdrug + FilledWithBarakah 'Oud Al Hanan' (identical: Guatemalan cardamom, orange oil / tobacco, coffee, Egyptian geranium / oud, Brazilian copaiba, Indonesian patchouli, gurjun balsam, Virginian cedarwood, Spanish cistus); origin words left out. "
          "Bold oriental woody for adventurous people = Superdrug + FWB. FWB says inspired by Madawi – not used. Unisex = supplier + Superdrug + Centrepoint.",
     seo_t="Nylaa Oud Al Hanaan Eau de Parfum 100ml – Unisex Oriental Woody",
     seo_d="Shop Nylaa Oud Al Hanaan 100ml Eau de Parfum, unisex. A bold oriental woody scent with cardamom, tobacco, coffee and oud. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Woody", "Spicy"], pname="Oud Al Hanaan Eau de Parfum")

# ---------------------------------------------------------------- 10 Nylaa Oud Al Qadima
frag(bc="6290360830308", vendor=NY, title="Nylaa Oud Al Qadima Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Saffron, Floral Notes, Citrus"), ("Heart", "Oud, Caramel, Amber"),
          ("Base", "Resins, Woody Notes, Vanilla, Patchouli, Musk")],
     family="Oriental · Amber · Woody", best_for="Evenings, celebrations and cold-weather days – autumn and winter",
     hook="An opulent ambery oud – glowing saffron over a heart of oud, caramel and amber, finished with resins and vanilla.",
     opening="Nylaa Oud Al Qadima Eau de Parfum 100ml is a warm, opulent unisex oriental fragrance with a traditional Arabian character. "
             "It opens with saffron, softened by floral notes and a touch of citrus. "
             "The heart is where the oud arrives, wrapped in sweet caramel and amber so it feels rich and smooth rather than sharp. "
             "It dries down on resins, woods, vanilla, patchouli and musk – a deep, comforting base that gives the 'old oud' of its name a classic, time-honoured feel. "
             "As an eau de parfum it is long-lasting and generous on the skin.",
     love=[("Classic Arabian style", "saffron, oud and amber in a warm, traditional blend."),
           ("Sweetened oud", "caramel and vanilla make the oud smooth and easy to enjoy."),
           ("Rich and lasting", "a resinous, musky base that lingers well."),
           ("Perfect for gifting", "an opulent 100ml bottle for anyone who loves oriental scents.")],
     faqs=[("What does Oud Al Qadima smell like?", "Saffron and soft florals first, then a warm, sweet heart of oud, caramel and amber, finishing on resins, vanilla and musk."),
           ("Is Oud Al Qadima sweet?", "Yes, gently – caramel and vanilla soften the oud and amber, giving a warm, rounded sweetness rather than a sugary one."),
           ("What does the name mean?", "Oud Al Qadima loosely means 'old' or 'ancient oud', reflecting its classic, traditional Arabian style.")],
     note="EAN 6290360830308 = Debenhams IE SKU M6290360830308 (Nylaa Oud Al Qadima 100ml EDP, unisex) + supplier; no second EAN source found. "
          "Notes = Debenhams IE + Orioudh (identical: saffron, floral notes, citrus / agarwood (oud), caramel, amber / resins, woody notes, vanilla, patchouli, musk). "
          "Oriental = Debenhams + Orioudh. Orioudh lists it as men's; supplier + Debenhams = unisex (kept). Name meaning is a loose translation (not sourced).",
     seo_t="Nylaa Oud Al Qadima Eau de Parfum 100ml – Unisex Oriental Amber",
     seo_d="Shop Nylaa Oud Al Qadima 100ml Eau de Parfum, unisex. An opulent oriental with saffron, oud, caramel, amber and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Woody"], fr=["Oriental", "Woody", "Vanilla"], pname="Oud Al Qadima Eau de Parfum")

for p in P:
    print(len(p["seo"][0]), len(p["seo"][1]), p["title"])
write_outputs(OUT)
