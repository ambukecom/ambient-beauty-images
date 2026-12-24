import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
V = "Orchid"
MAKER = ("Maker: sold by UK/Gulf retailers as 'Rotana <name>' (Rotana line); EAN prefix 6291105 is shared with other Orchid items and Splash/Centrepoint "
         "product codes sit in the same block as Orchid Opulent, so the maker is probably Gulf Orchid (UAE) – vendor kept as 'Orchid' per run instruction. ")
RN = "Some retailers sell it simply as Rotana {n} Eau de Parfum."

def frag(**k):
    k["note"] = MAKER + k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Rotana Ateej (Unisex)
frag(bc="6291105874045", vendor=V, title="Orchid Rotana Ateej Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Leather · Spicy", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A bold, Arabian-style leather fragrance with a spicy edge and a deep, lingering dry-down.",
     opening="Orchid Rotana Ateej Eau de Parfum 100ml is a unisex fragrance from the Rotana line, built around a warm, spiced leather character. "
             "It opens with a lively, spicy lift that gives the scent energy from the first spray. "
             "As it settles, it grows richer and more resinous, and the dry-down rests on a smooth leathery accord that keeps it grounded and grown-up. "
             "'Ateej' suggests something aged and treasured, and the scent delivers that with a vintage-feeling, leather-led warmth. "
             "As an eau de parfum, it is made for a lasting presence. " + RN.format(n="Ateej"),
     love=[("Leather with character", "a confident, slightly smoky leather feel that stands out from sweet, sugary scents."),
           ("Shareable", "a unisex blend that suits anyone who enjoys darker, spicier fragrances."),
           ("Cold-weather companion", "its warmth comes into its own on autumn evenings and winter nights."),
           ("Generous 100ml", "a full-size bottle at an approachable price, easy to gift.")],
     faqs=[("Is Rotana Ateej a sweet fragrance?", "No. It leans spicy and leathery rather than sweet, with a warm, resinous finish."),
           ("Is it better for day or night?", "It is happiest in the evening and in cooler months, when its deep leather character feels most at home."),
           ("Is Orchid Rotana Ateej the same as Rotana Ateej?", "Yes. It is the same 100ml eau de parfum; some shops list it under the Rotana name only.")],
     status="needs-review",
     note="EAN 6291105874045 = Welzo (GTIN, Rotana Ateej EDP 100ml). 100ml EDP = Welzo + Splash KSA. Notes NOT confirmed: pyramids conflict – Welzo (saffron, berries, black pepper / rose, jasmine, clove / leather, vetiver, amber, incense) vs Splash (bergamot, juniper, coriander / lavender, clary sage, patchouli / leather accord, woods, tonka, labdanum, oakmoss). "
          "Only leather (base) agreed; notes section left out, general spicy/leather wording (spicy = Welzo, aromatic = Splash, leather = both). Gender conflict: Splash men, Welzo unisex – supplier Unisex kept. ",
     seo_t="Orchid Rotana Ateej Eau de Parfum 100ml – Unisex Spicy Leather",
     seo_d="Shop Orchid Rotana Ateej 100ml Eau de Parfum, unisex. A bold Arabian-style scent with a spicy opening and a warm leather finish. Free UK delivery over £40.",
     of=["Leather", "Spicy"], fr=["Spicy"], pname="Rotana Ateej Eau de Parfum")

# ---------------------------------------------------------------- 2 Rotana Basmah (Unisex)
frag(bc="6291105874342", vendor=V, title="Orchid Rotana Basmah Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Floral · Woody · Oriental · Musky", best_for="Everyday wear through to dinners out – all year round",
     hook="A soft floral-woody scent with an oriental warmth and a comforting musky trail.",
     opening="Orchid Rotana Basmah Eau de Parfum 100ml is a unisex fragrance from the Rotana line with a classic floral, woody and oriental structure. "
             "It opens on a gentle floral note that feels bright and welcoming. "
             "The heart turns smoother and woodier, and the scent dries down into a soft, musky warmth with a creamy, sandalwood-like feel. "
             "Basmah means 'smile', and the fragrance matches the name with an easy, friendly character that is never sharp or heavy. "
             "As an eau de parfum, it wears comfortably for many hours. " + RN.format(n="Basmah"),
     love=[("Warm and approachable", "a soft, rounded scent that is easy to wear every day."),
           ("Balanced structure", "florals, woods and musk blend smoothly for a polished, grown-up feel."),
           ("Works for anyone", "a unisex blend that sits comfortably on all skin."),
           ("A cheerful gift", "a lovely 'just because' present with a name that means smile.")],
     faqs=[("What does Rotana Basmah smell like?", "A gentle floral opening that softens into smooth woods and a warm, musky finish – comforting rather than loud."),
           ("Is it suitable for the office?", "Yes. Its soft floral-woody character is polished and easy-going, so it suits daytime and work as well as evenings."),
           ("What does 'Basmah' mean?", "Basmah is an Arabic word for a smile – a nod to the scent's warm, friendly mood.")],
     status="needs-review",
     note="EAN 6291105874342 = Welzo (GTIN, Rotana Basmah EDP 100ml). 100ml EDP = Welzo + Cosmetify. No named pyramid on any source: Welzo 'classic floral woody oriental' with floral opening, woody middle, musky base, hints of sandalwood; Cosmetify lists floral, woody, oriental, musk. "
          "Notes section left out, facet-level wording only. Gender conflict: Welzo women's, Cosmetify men's – supplier Unisex kept. 'Basmah' = smile (Arabic, general knowledge). ",
     seo_t="Orchid Rotana Basmah Eau de Parfum 100ml – Unisex Floral Woody",
     seo_d="Shop Orchid Rotana Basmah 100ml Eau de Parfum, unisex. A soft floral-woody oriental scent with a warm, musky dry-down. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Woody", "Oriental"], pname="Rotana Basmah Eau de Parfum")

# ---------------------------------------------------------------- 3 Rotana Dar Al Haee (Unisex)
frag(bc="6291105874168", vendor=V, title="Orchid Rotana Dar Al Haee Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[("Base", "Amber, Musk")], family="Oriental · Woody", best_for="Evenings, gatherings and special occasions – autumn and winter especially",
     hook="A warm oriental scent inspired by Middle Eastern heritage, settling into a glowing amber and musk base.",
     opening="Orchid Rotana Dar Al Haee Eau de Parfum 100ml is a unisex oriental fragrance from the Rotana line, inspired by the heritage of the Middle East. "
             "It begins with a bright, inviting opening before moving into a fuller, woodier heart with a hint of florals. "
             "The dry-down is where it shines: amber and musk give it a smooth, enveloping glow that lingers softly on skin and clothes. "
             "The name evokes a traditional family home, and the scent has that same welcoming, hospitable warmth. "
             "As an eau de parfum, it gives lasting wear. " + RN.format(n="Dar Al Haee"),
     love=[("Classic oriental warmth", "amber and musk make for a cosy, enveloping finish."),
           ("Heritage feel", "a traditional Arabian-inspired character with a modern, wearable balance."),
           ("Made for gatherings", "a scent that suits Eid, family occasions and evenings out."),
           ("Full-size value", "a 100ml eau de parfum at an easy price.")],
     faqs=[("Is Dar Al Haee a heavy fragrance?", "It is warm and rich in the dry-down, but its brighter opening keeps it from feeling dense – best enjoyed in cooler weather or in the evening."),
           ("What kind of fragrance family is it?", "It is an oriental fragrance with woody facets, finishing on amber and musk."),
           ("Can men and women both wear it?", "Yes. It is listed as unisex, and its amber-musk warmth suits anyone who likes oriental scents.")],
     status="needs-review",
     note="EAN 6291105874168 = Welzo (GTIN, Rotana Dar Al Haee EDP 100ml). 100ml EDP = Welzo + TJ Hughes + Cosmetify. Pyramids conflict: Welzo (lime, patchouli / vanilla, sandalwood / amber, musk) vs TJ Hughes (bergamot, saffron, cardamom / rose, jasmine, oud / amber, patchouli, musk). "
          "Only base tier agreed (amber, musk) – shown alone, top/heart left out. Oriental = Welzo + Cosmetify (floral, woody, oriental); Middle-East heritage inspiration = TJ Hughes. Gender: Welzo women's, Cosmetify men's, TJH none – supplier Unisex kept. ",
     seo_t="Orchid Rotana Dar Al Haee Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Orchid Rotana Dar Al Haee 100ml Eau de Parfum, unisex. A warm Middle Eastern-inspired oriental with a soft amber-musk base. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Musky"], fr=["Oriental", "Woody"], pname="Rotana Dar Al Haee Eau de Parfum")

# ---------------------------------------------------------------- 4 Rotana Gharam (Unisex)
frag(bc="6291105874229", vendor=V, title="Orchid Rotana Gharam Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Floral · Oriental · Musky", best_for="Date nights, evenings and celebrations – all year round",
     hook="A romantic floral-musk fragrance with a soft oriental glow – made for moments of passion.",
     opening="Orchid Rotana Gharam Eau de Parfum 100ml is a unisex floral oriental fragrance from the Rotana line. "
             "It opens on a bright, fruity-floral note that feels fresh and inviting. "
             "The heart is softly floral with a smooth, almost creamy texture, and the scent settles into a warm, musky finish that stays close to the skin. "
             "Gharam means passionate love in Arabic, and the fragrance answers the name with a tender, sensual character rather than a loud one. "
             "As an eau de parfum, it lasts well through an evening. " + RN.format(n="Gharam"),
     love=[("Softly sensual", "a romantic floral-musk scent that feels intimate and warm."),
           ("Smooth texture", "a creamy floral heart that never turns sharp or powdery."),
           ("Evening-ready", "ideal for dinners, dates and special occasions."),
           ("A romantic gift", "its name and mood make it a natural choice for anniversaries.")],
     faqs=[("What does Rotana Gharam smell like?", "A bright fruity-floral opening, a smooth floral heart and a warm musky dry-down – romantic and soft."),
           ("Is it a strong fragrance?", "It is an eau de parfum with good staying power, but its musky finish stays fairly close to the skin rather than filling a room."),
           ("Is Rotana Gharam the same as Lattafa Pride Gharam?", "No. This is the Rotana Gharam from the Orchid Rotana line; Lattafa Pride Gharam is a different fragrance from another house.")],
     status="needs-review",
     note="EAN 6291105874229 = Welzo (GTIN, Rotana Gharam EDP 100ml). 100ml EDP = Welzo + Cosmetify. No 2-source pyramid: Welzo only (fruit + magnolia / jasmine, milky undertone / warm musk; 'floral oriental musk'); Cosmetify lists floral, oriental, musk. "
          "Notes section left out, facet wording only (fruity opening and creamy heart = Welzo only, general). Gender: Welzo women's, Cosmetify men's – supplier Unisex kept. Not the Lattafa Pride Gharam already in store. ",
     seo_t="Orchid Rotana Gharam Eau de Parfum 100ml – Unisex Floral Musk",
     seo_d="Shop Orchid Rotana Gharam 100ml Eau de Parfum, unisex. A romantic floral oriental fragrance with a smooth heart and warm musk. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Musky"], fr=["Floral", "Oriental"], pname="Rotana Gharam Eau de Parfum")

# ---------------------------------------------------------------- 5 Rotana Hamsat (Unisex)
frag(bc="6291105874212", vendor=V, title="Orchid Rotana Hamsat Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[("Base", "Amber, Musk")], family="Woody · Oriental", best_for="Daytime into evening, all year round",
     hook="A balanced woody-oriental fragrance that whispers rather than shouts, finishing on soft amber and musk.",
     opening="Orchid Rotana Hamsat Eau de Parfum 100ml is a unisex woody oriental from the Rotana line. "
             "It opens with a lively, fresh lift, then moves into a smoother, woody heart with a touch of spice. "
             "The base of amber and musk wraps everything in a soft, skin-like warmth. "
             "Hamsat means a whisper, and the scent lives up to it with a refined, close-wearing elegance. "
             "As an eau de parfum, it lasts comfortably through the day. " + RN.format(n="Hamsat"),
     love=[("Quiet elegance", "a refined scent for people who like to be noticed up close."),
           ("Easy balance", "fresh, woody and warm facets that work from morning meetings to dinner."),
           ("Unisex appeal", "a versatile blend that anyone can wear."),
           ("Great everyday bottle", "a 100ml eau de parfum made for regular use.")],
     faqs=[("What does 'Hamsat' mean?", "Hamsat is Arabic for a whisper – fitting for a soft, close-wearing scent."),
           ("Is it fresh or warm?", "Both: it starts fresh and lively, then becomes woody and finishes with a warm amber-musk glow."),
           ("Is it a good signature scent?", "Yes. Its balanced woody-oriental character is easy to wear every day, in any season.")],
     status="needs-review",
     note="EAN 6291105874212 = Welzo (GTIN, Rotana Hamsat EDP 100ml). 100ml EDP = Welzo + Rackhams (unisex). Pyramid only on Rackhams (saffron, bergamot, orange, mint, pink pepper / sandalwood, patchouli, cardamom / amber, precious wood, white musk); Welzo names no tiers but a 'musk amber base' and floral, woody, oriental blend. "
          "Base tier agreed (amber, musk) – shown alone. Woody = Rackhams + Welzo; oriental = Welzo. Unisex = supplier + Rackhams. 'Hamsat' = whisper (Arabic, general knowledge). ",
     seo_t="Orchid Rotana Hamsat Eau de Parfum 100ml – Unisex Woody Oriental",
     seo_d="Shop Orchid Rotana Hamsat 100ml Eau de Parfum, unisex. A balanced woody oriental scent finishing on soft amber and musk. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Musky"], fr=["Woody", "Oriental"], pname="Rotana Hamsat Eau de Parfum")

# ---------------------------------------------------------------- 6 Rotana Jannat Al Hub (Women)
frag(bc="6291105874090", vendor=V, title="Orchid Rotana Jannat Al Hub Eau de Parfum 100ml", gender="Women", size="100", price="33.49", qty=5,
     pyr=[("Top", "Cinnamon, Bergamot"), ("Base", "Musk, Vanilla Powder, Guaiac Wood")], family="Oriental · Spicy · Gourmand",
     best_for="Evenings, cosy days and festive occasions – autumn and winter especially",
     hook="A warm, spicy oriental for women – cinnamon and bergamot melting into powdery vanilla, musk and guaiac wood.",
     opening="Orchid Rotana Jannat Al Hub Eau de Parfum 100ml is a women's oriental fragrance from the Rotana line with a warm, spicy-sweet character. "
             "It opens with a glow of cinnamon brightened by bergamot. "
             "The heart is soft and oriental, leading into a dry-down of powdery vanilla, musk and smooth guaiac wood. "
             "Jannat Al Hub means 'paradise of love', and the scent delivers it with a cosy, embracing sweetness that feels romantic and comforting. "
             "As an eau de parfum, it leaves a lasting, gentle trail. " + RN.format(n="Jannat Al Hub"),
     love=[("Spice meets sweetness", "cinnamon warmth and powdery vanilla make a comforting, wrap-around scent."),
           ("Romantic mood", "a soft, embracing fragrance made for dates and evenings in."),
           ("Winter favourite", "perfect for chilly days and the festive season."),
           ("Lovely to gift", "a name and character that make it a thoughtful romantic present.")],
     faqs=[("What does Jannat Al Hub smell like?", "Warm and softly sweet: spicy cinnamon and bright bergamot first, settling into powdery vanilla, musk and smooth woods."),
           ("Is it very sweet?", "It is sweet in a warm, powdery way rather than sugary, with spice and woods keeping it balanced."),
           ("When is the best time to wear it?", "It is ideal for evenings and cooler months, and makes a cosy choice for the festive season.")],
     note="EAN 6291105874090 = Welzo (GTIN, Rotana Jannat Al Hub EDP 100ml). 100ml EDP = Welzo + Splash UAE + Cosmetify. Notes = Welzo + Splash: top cinnamon, bergamot; base musk, vanilla powder, gaiac (guaiac) wood – both agree. "
          "Heart differs (Welzo unnamed 'floral-oriental heart', Splash vanilla, toffee) – heart tier left out. Oriental = Welzo + Cosmetify; warm & spicy = Splash. "
          "Gender: supplier Women kept (Cosmetify women's; Splash files under men but calls it for men and women; Welzo none). 'Paradise of love' = translation (general knowledge). ",
     seo_t="Orchid Rotana Jannat Al Hub Eau de Parfum 100ml – Women's Oriental",
     seo_d="Shop Orchid Rotana Jannat Al Hub 100ml Eau de Parfum for women. A warm spicy oriental with cinnamon, vanilla and guaiac wood. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Gourmand"], fr=["Spicy", "Vanilla", "Oriental", "Woody"], pname="Rotana Jannat Al Hub Eau de Parfum")

# ---------------------------------------------------------------- 7 Rotana Khayal (Unisex)
frag(bc="6291105874335", vendor=V, title="Orchid Rotana Khayal Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[("Top", "Bergamot"), ("Base", "Musk")], family="Citrus · Woody · Oriental", best_for="Daytime, work and evenings out – spring through autumn",
     hook="A citrus-bright, woody fragrance that opens on bergamot and settles into a smooth, musky warmth.",
     opening="Orchid Rotana Khayal Eau de Parfum 100ml is a unisex fragrance from the Rotana line, pairing a fresh citrus opening with a woody, oriental depth. "
             "Bergamot gives the first spray a crisp, sparkling lift. "
             "As it develops, the scent turns woodier and warmer, and it dries down to a soft musk that keeps it smooth and close to the skin. "
             "Khayal means imagination or fantasy, and the fragrance suits that idea with a clean but intriguing character. "
             "As an eau de parfum, it gives dependable wear through the day. " + RN.format(n="Khayal"),
     love=[("Fresh start, warm finish", "bright bergamot leads into a soft, musky woodiness."),
           ("Versatile", "clean enough for the office, with enough depth for an evening out."),
           ("For everyone", "a unisex blend that is easy to share."),
           ("Not to be confused", "this is the Rotana Khayal, a different scent from other fragrances named Khayal.")],
     faqs=[("What does Rotana Khayal smell like?", "Crisp bergamot first, then a woody, warmer heart, finishing on soft musk."),
           ("Is this the same as Paris Corner Khayal?", "No. This is Khayal from the Orchid Rotana line; other houses sell different perfumes under the same name."),
           ("Is it suitable for summer?", "Yes. Its citrus opening keeps it fresh in warm weather, while the woody-musky base gives it enough depth for cooler days too.")],
     status="needs-review",
     note="EAN 6291105874335 = Welzo (GTIN, Rotana Khayal EDP 100ml). 100ml EDP = Welzo + Rackhams + Cosmetify. Pyramids conflict: Welzo (bergamot, orange / white grapefruit, woody notes / musk, white amber) vs Rackhams (bergamot, cardamom, geranium / cumin, patchouli, saffron / leather, musk, oud). "
          "Only bergamot (top) and musk (base) agree – shown, heart left out. Citrus/woody/oriental = Cosmetify + Welzo ('citrus woody musk'); Rackhams says oriental animalic. Unisex = supplier + Welzo + Rackhams (Cosmetify men's). Not the Paris Corner Khayal. ",
     seo_t="Orchid Rotana Khayal Eau de Parfum 100ml – Unisex Citrus Woody",
     seo_d="Shop Orchid Rotana Khayal 100ml Eau de Parfum, unisex. A fresh citrus-woody scent opening on bergamot, drying to soft musk. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Oriental"], fr=["Citrus", "Woody"], pname="Rotana Khayal Eau de Parfum")

# ---------------------------------------------------------------- 8 Rotana Laylat Earsuha (Women)
frag(bc="6291105874106", vendor=V, title="Orchid Rotana Laylat Earsuha Eau de Parfum 100ml", gender="Women", size="100", price="33.49", qty=5,
     pyr=[("Base", "Amber, Vanilla")], family="Oriental · Floral", best_for="Weddings, celebrations and special evenings – all year round",
     hook="A celebratory oriental for women, built for special nights and finishing on rich amber and vanilla.",
     opening="Orchid Rotana Laylat Earsuha Eau de Parfum 100ml is a women's oriental fragrance from the Rotana line, named for 'her wedding night'. "
             "It opens with a bright, lively lift, then blooms into a warm, floral heart touched with rose and spice. "
             "The dry-down turns rich and enveloping, with amber and vanilla giving it a glowing, sensual warmth. "
             "True to its name, it feels festive and special-occasion, with a luxurious trail. "
             "As an eau de parfum, it is made to last through a long evening. " + RN.format(n="Laylat Earsuha"),
     love=[("Made for big moments", "a warm, festive scent created with celebrations in mind."),
           ("Rich, glowing finish", "amber and vanilla leave a soft, luxurious trail."),
           ("Elegant character", "a refined oriental-floral balance that feels dressed-up."),
           ("Bridal gifting", "a meaningful present for a bride-to-be or an anniversary.")],
     faqs=[("What does 'Laylat Earsuha' mean?", "It translates from Arabic as 'her wedding night' – a hint at the scent's celebratory, romantic mood."),
           ("Is it only for weddings?", "Not at all. It is perfect for any special evening, celebration or festive occasion."),
           ("What fragrance family is it?", "It is an oriental fragrance with floral touches, drying down to warm amber and vanilla.")],
     status="needs-review",
     note="EAN 6291105874106 = Welzo (GTIN, Rotana Laylat Earsuha EDP 100ml). 100ml EDP = Welzo + Splash UAE + Rackhams. Pyramids conflict: Splash (fresh citrus, spicy accords / jasmine, rose, warm spices / amber, musk, sandalwood, vanilla) vs Rackhams (passionfruit, rose, saffron / oud, patchouli, benzoin / leather, amber, labdanum, vanilla). "
          "Base agreed on amber + vanilla – shown alone; rose and spice appear in both (different tiers) – mentioned in prose only. Oriental = Splash + Welzo. "
          "Gender: supplier Women kept (Welzo 'women's perfume'; Rackhams unisex; Splash men/unisex). Name translation = general knowledge. ",
     seo_t="Orchid Rotana Laylat Earsuha Eau de Parfum 100ml – Women's Oriental",
     seo_d="Shop Orchid Rotana Laylat Earsuha 100ml Eau de Parfum for women. A celebratory oriental with a rich amber and vanilla finish. Free UK delivery over £40.",
     of=["Oriental", "Floral"], fr=["Oriental", "Vanilla", "Rose"], pname="Rotana Laylat Earsuha Eau de Parfum")

# ---------------------------------------------------------------- 9 Rotana Qased (Unisex)
frag(bc="6291105874021", vendor=V, title="Orchid Rotana Qased Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[("Base", "Sandalwood, Amber")], family="Woody · Citrus", best_for="Daytime and evening, all year round",
     hook="A bright, woody fragrance with a citrus lift and a smooth sandalwood and amber base.",
     opening="Orchid Rotana Qased Eau de Parfum 100ml is a unisex woody fragrance from the Rotana line. "
             "It opens fresh and bright with a citrus sparkle that feels clean and energising. "
             "The heart is airy and lightly aromatic, and the scent settles into a smooth, resinous base of sandalwood and amber. "
             "Qased suggests someone with a clear purpose, and the scent matches it with a confident, polished feel. "
             "As an eau de parfum, it keeps its character well through the day. " + RN.format(n="Qased"),
     love=[("Clean and confident", "a citrus-bright opening over a smooth woody base."),
           ("Sandalwood warmth", "a creamy, resinous finish that feels refined."),
           ("Everyday versatile", "suits work, weekends and evenings alike."),
           ("Easy to share", "a unisex scent with broad appeal.")],
     faqs=[("What does Rotana Qased smell like?", "Fresh citrus first, then a lighter aromatic heart, finishing on smooth sandalwood and amber."),
           ("Is it more fresh or more woody?", "It starts fresh, but its character is mainly woody, with sandalwood and amber leading the dry-down."),
           ("Is Qased suitable for daily wear?", "Yes. Its clean citrus-woody balance makes it an easy everyday scent in any season.")],
     status="needs-review",
     note="EAN 6291105874021 = Welzo (GTIN, Rotana Qased EDP 100ml) + eBay listing seen in search. 100ml EDP = Welzo + Splash UAE + Cosmetify. Full pyramid only on Splash (lemon, mandarin, blackcurrant, mint / neroli, white flowers, coriander, cypriol / sandalwood, patchouli, amber, musk); "
          "Welzo names oud, rose, amber, frankincense, sandalwood without tiers ('resinous base'). Agreed: sandalwood + amber – shown as base only. Woody = Splash + Cosmetify; citrus = Cosmetify + Splash top. Unisex = supplier + Splash + Welzo (Cosmetify men's). ",
     seo_t="Orchid Rotana Qased Eau de Parfum 100ml – Unisex Woody Citrus",
     seo_d="Shop Orchid Rotana Qased 100ml Eau de Parfum, unisex. A fresh citrus-woody fragrance with a smooth sandalwood and amber base. Free UK delivery over £40.",
     of=["Woody", "Citrus"], fr=["Woody", "Citrus", "Sandalwood"], pname="Rotana Qased Eau de Parfum")

# ---------------------------------------------------------------- 10 Rotana Shaghaf (Unisex)
frag(bc="6291105874199", vendor=V, title="Orchid Rotana Shaghaf Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Citrus · Floral · Woody · Oriental", best_for="Daytime into evening – spring and autumn especially",
     hook="A citrus-floral fragrance with a warm woody-oriental heart – bright to start, smooth to finish.",
     opening="Orchid Rotana Shaghaf Eau de Parfum 100ml is a unisex fragrance from the Rotana line that moves from fresh to warm. "
             "It opens with a bright, balanced citrus feel, then softens into a floral heart. "
             "The dry-down is woody and oriental, with a gentle musky warmth that rounds it off. "
             "Shaghaf means passion or deep affection, and the scent expresses it through its warm, glowing finish rather than heaviness. "
             "As an eau de parfum, it lasts comfortably for the day. " + RN.format(n="Shaghaf"),
     love=[("Bright to warm", "a citrus start that settles into a cosy woody-oriental finish."),
           ("Well balanced", "fresh, floral and warm facets that never feel overpowering."),
           ("Flexible wear", "easy from daytime to dinner."),
           ("Not the Swiss Arabian one", "a different fragrance from the Swiss Arabian Shaghaf range – this is the Orchid Rotana Shaghaf.")],
     faqs=[("What does Rotana Shaghaf smell like?", "A fresh citrus opening, a soft floral heart and a warm woody-oriental dry-down."),
           ("Is it the same as Swiss Arabian Shaghaf Oud?", "No. Swiss Arabian's Shaghaf range is a separate line; this is Shaghaf from the Orchid Rotana collection."),
           ("Can it be worn every day?", "Yes. Its balanced citrus-to-woody character suits daily wear as well as evenings.")],
     status="needs-review",
     note="EAN 6291105874199 = Welzo (GTIN, Rotana Shaghaf EDP 100ml). 100ml EDP = Welzo + Cosmetify. No named pyramid: Welzo citrus top, floral heart, woody oriental base with musk; Cosmetify lists citrus, floral, woody, oriental. "
          "Notes section left out, facet wording only. Gender: Cosmetify men's, Welzo none – supplier Unisex kept. Not Swiss Arabian Shaghaf (in store) or Asdaaf Shaghaaf. 'Shaghaf' = passion (general knowledge). ",
     seo_t="Orchid Rotana Shaghaf Eau de Parfum 100ml – Unisex Citrus Woody",
     seo_d="Shop Orchid Rotana Shaghaf 100ml Eau de Parfum, unisex. A citrus-floral scent with a warm woody-oriental, musky dry-down. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Woody"], fr=["Citrus", "Floral", "Woody"], pname="Rotana Shaghaf Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e10")
