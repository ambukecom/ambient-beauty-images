import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
AJ, AA, AS = "Ajmal", "Alyssa Ashley", "Angel Schlesser"

# ---------------------------------------------------------------- 1 Ajmal Qadar EDP 100ml
frag(bc="6293708021970", vendor=AJ, title="Ajmal Qadar Eau de Parfum 100ml", gender="Women", size="100", price="33.99", qty=1,
     pyr=[("Top", "Bergamot, Blackcurrant, Mandarin, Pear, Pistachio"), ("Heart", "Iris, Jasmine, Rose, Lily of the Valley"),
          ("Base", "Caramel, Cashmere Wood, Leather, Musk")],
     family="Fruity · Floral · Sweet", best_for="Everyday wear, daytime and relaxed evenings – autumn and spring especially",
     hook="A juicy, softly sweet fruity floral – crisp pear and blackcurrant over powdery iris and a creamy caramel finish.",
     opening="Ajmal Qadar Eau de Parfum 100ml is a fruity floral from the Dubai perfume house, offered here as a women's fragrance. "
             "It opens bright and fresh with bergamot, mandarin and juicy pear, given a tart edge by blackcurrant and a creamy nuance from pistachio. "
             "The heart turns soft and powdery, with iris, jasmine, rose and lily of the valley. "
             "As it settles, caramel and cashmere wood bring warmth and a gentle sweetness, while musk and a touch of leather keep the dry-down smooth rather than sugary. "
             "As an eau de parfum, it wears with a comfortable, lasting presence.",
     love=[("Fruit with a creamy twist", "pear and blackcurrant feel fresh, while pistachio and caramel give the scent a soft, almost dessert-like warmth."),
           ("Easy to wear", "the powdery floral heart keeps it polished enough for the office and pretty enough for weekends."),
           ("Generous 100ml", "a full-size bottle for anyone who wants an everyday signature."),
           ("A thoughtful gift", "a good pick for someone who likes sweet, cosy scents without heavy oud or incense.")],
     faqs=[("What does Ajmal Qadar smell like?", "Fresh pear and citrus first, then a soft, powdery bouquet of iris and rose, finishing on warm caramel, cashmere wood and musk."),
           ("Is Qadar a heavy oriental perfume?", "No. Despite coming from an Arabian perfume house, Qadar is a fruity floral with a creamy, gently sweet base rather than a smoky oud or incense scent."),
           ("Can it be worn by men as well?", "We list it for women, and its fruit-and-flower character suits that best, but several retailers describe it as unisex, so anyone who enjoys sweet florals can wear it.")],
     note="EAN 6293708021970 = Anabis (Ajmal Qadar EDP U 100ml) – but Anabis gives a different, spicy-woody pyramid (saffron, cardamom / patchouli, vetiver / amber, cedar, leather, musk). "
          "Notes used = majority of FragranceNet (517049, 3.4oz EDP), ScentVerdict, FilledWithBarakah (100ml EDP) and Cosmetify/Perfume Click description: bergamot, blackcurrant, mandarin/tangerine, pear, pistachio (FN+SV+Cosmetify) / iris, jasmine, rose (FN+SV+FWB), lily of the valley (SV+FWB) / caramel, cashmere wood (FN+SV+FWB), leather (FN+SV), musk (SV+FWB). "
          "EDP 100ml = Anabis + FWB + FN + Cosmetify. Supplier gender Women kept; Anabis, FragranceNet, ScentVerdict call it unisex (Cosmetify says men's). Doubt: EAN-matched Anabis pyramid conflicts – check box when photos arrive.",
     seo_t="Ajmal Qadar Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Ajmal Qadar 100ml Eau de Parfum for women. A fruity floral with pear, blackcurrant, iris and a creamy caramel base. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Jasmine", "Rose"], pname="Qadar Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 2 Ajmal Raindrops EDP 50ml
frag(bc="6293708001712", vendor=AJ, title="Ajmal Raindrops Eau de Parfum 50ml", gender="Women", size="50", price="22.49", qty=5,
     pyr=[("Top", "Jasmine, Ylang-Ylang, Rose"), ("Heart", "Tonka Bean, Musk, Patchouli, Vanilla"), ("Base", "Rose, Jasmine")],
     family="Floral · Fruity", best_for="Daytime, the office and casual outings – spring and summer especially",
     hook="A fresh, feminine floral with a fruity sparkle – jasmine, ylang-ylang and rose resting on soft tonka, musk and vanilla.",
     opening="Ajmal Raindrops Eau de Parfum 50ml is a light, fresh floral fragrance for women from Ajmal Perfumes. "
             "True to its name, it feels airy and clean, opening on a dewy bouquet of jasmine, ylang-ylang and rose with a fruity lift. "
             "The heart softens with tonka bean, musk, patchouli and vanilla, adding a gentle warmth beneath the flowers. "
             "Rose and jasmine return in the dry-down, so the floral character stays with you from the first spray to the last. "
             "As an eau de parfum, it keeps a soft, steady presence through the day.",
     love=[("Fresh as the name", "an uplifting, rain-fresh take on florals that never feels heavy."),
           ("Soft warmth underneath", "tonka, musk and vanilla give the bright flowers a cosy, comforting base."),
           ("Handy 50ml size", "compact enough for a handbag or gym bag, ideal for top-ups through the day."),
           ("Great value gift", "a pretty, crowd-pleasing floral that is easy to give to friends and family.")],
     faqs=[("What does Ajmal Raindrops smell like?", "Clean and floral: jasmine, ylang-ylang and rose with a fruity touch, softened by a gentle musky, vanilla warmth."),
           ("When is Raindrops best worn?", "It is made for daytime – work, errands and lunches out – and feels especially fresh in spring and summer."),
           ("Is this the same as Raindrops Fleur Intense?", "No. This is the original Ajmal Raindrops Eau de Parfum. Raindrops Fleur Intense is a separate, more intense version.")],
     note="EAN 6293708001712 = Superdrug (Ajmal Raindrops 50ml EDP, mp-00066841, marketplace) + Carrefour UAE product URL. EDP 50ml = Superdrug + Ajmal India site + Carrefour. "
          "Notes = Superdrug + Ajmal India (identical pyramid: jasmine, ylang ylang, rose / tonka, musk, patchouli, vanilla / rose, jasmine; patchouli in Ajmal details table). Carrefour lists a different pyramid (bergamot, orange / jasmine, rose, lily / musk, sandalwood, amber) – not used. "
          "Fruity floral = Superdrug + Carrefour + Ajmal ('aqua fragrance with a fruity twist'). Daytime/spring-summer = Ajmal site. Women = supplier + sources. Not Raindrops Fleur Intense (existing product 15499329700180).",
     seo_t="Ajmal Raindrops Eau de Parfum 50ml – Women's Fresh Floral",
     seo_d="Shop Ajmal Raindrops 50ml Eau de Parfum for women. A fresh, fruity floral with jasmine, ylang-ylang, rose and soft vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Fresh"], fr=["Floral", "Jasmine", "Rose", "Vanilla"], pname="Raindrops Eau de Parfum")

# ---------------------------------------------------------------- 3 Ajmal Ruh EDP 100ml
frag(bc="6293708021994", vendor=AJ, title="Ajmal Ruh Eau de Parfum 100ml", gender="Unisex", size="100", price="33.99", qty=1,
     pyr=[("Top", "Amber, Tonka Bean"), ("Heart", "Labdanum, Patchouli"), ("Base", "Benzoin, Vanilla, Musk")],
     family="Amber · Oriental · Balsamic", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A deep, warm amber scent – sweet tonka and resinous labdanum melting into benzoin, vanilla and soft musk.",
     opening="Ajmal Ruh Eau de Parfum 100ml is a unisex balsamic oriental from Ajmal Perfumes, built around rich amber warmth. "
             "It opens with amber and tonka bean, immediately smooth and gently sweet. "
             "The heart deepens with resinous labdanum and earthy patchouli, giving the scent body and a slightly smoky glow. "
             "It settles on benzoin, vanilla and a clean musk, leaving a soft, enveloping trail that feels close and comforting. "
             "As an eau de parfum, it is made to linger and develop slowly on the skin.",
     love=[("Amber at its cosiest", "resins, tonka and vanilla wrap together into a warm, blanket-like scent."),
           ("Shared by everyone", "a true unisex profile that works equally well for men and women."),
           ("Made for cold weather", "its rich, balsamic depth comes into its own on autumn and winter evenings."),
           ("A gift with soul", "'Ruh' means soul or spirit in Arabic – a meaningful choice for someone who loves warm oriental scents.")],
     faqs=[("What does Ajmal Ruh smell like?", "Warm and resinous: sweet amber and tonka first, a deeper labdanum and patchouli heart, then a soft vanilla, benzoin and musk finish."),
           ("Is Ruh sweet?", "It has a gentle sweetness from tonka and vanilla, but labdanum, patchouli and benzoin keep it balsamic and grown-up rather than sugary."),
           ("Is Ajmal Ruh suitable for daytime?", "It can be worn by day in cooler months with a light hand, but its richness makes it ideal for evenings and special occasions.")],
     note="EAN 6293708021994 = Anabis (Ajmal Ruh EDP U 100ml) – but Anabis gives a different pyramid (bergamot, rose / jasmine, geranium / sandalwood, amber, musk). "
          "Notes used = FragranceNet (517047, 3.4oz EDP) + ScentVerdict + Cosmetify/Perfume Click (amber/ambergris, tonka / labdanum, patchouli (FN+Cosmetify) / benzoin, vanilla, musk). "
          "Balsamic oriental = FragranceNet; amber-gourmand = ScentVerdict; woody oriental sweet = Cosmetify. Unisex = supplier + Anabis + FN + SV (Cosmetify category says men's). "
          "'Ruh' = soul/spirit in Arabic (general language fact, not from a product source). Doubt: EAN-matched Anabis pyramid conflicts.",
     seo_t="Ajmal Ruh Eau de Parfum 100ml – Unisex Amber Oriental",
     seo_d="Shop Ajmal Ruh 100ml Eau de Parfum, a unisex amber oriental. Warm tonka, labdanum and patchouli on benzoin, vanilla and musk. Free UK delivery over £40.",
     of=["Oriental", "Musky"], fr=["Oriental", "Vanilla"], pname="Ruh Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 4 Alyssa Ashley Ambre Gris EDP 100ml
frag(bc="0652685692102", vendor=AA, title="Alyssa Ashley Ambre Gris Eau de Parfum 100ml", gender="Women", size="100", price="37.49", qty=1,
     pyr=[("Top", "Bergamot, Lemon, Pink Pepper"), ("Heart", "Rose, Jasmine"), ("Base", "Amber, Vanilla, Cedarwood")],
     family="Amber · Oriental · Floral", best_for="Evenings, dinners and year-round wear – especially autumn and winter",
     hook="A sensual, glowing amber – sparkling citrus and pink pepper over rose and jasmine, with a warm vanilla-amber trail.",
     opening="Alyssa Ashley Ambre Gris Eau de Parfum 100ml is a warm, sensual women's fragrance inspired by grey amber, the precious ambergris of oriental perfumery. "
             "It opens fresh and bright with bergamot and lemon, sharpened by a gentle spice of pink pepper. "
             "A soft floral heart of rose and jasmine follows, adding femininity and roundness. "
             "The dry-down is where the 'Ambre Gris' comes through: amber, vanilla and cedarwood build a radiant, skin-warm base that lingers beautifully. "
             "As an eau de parfum, it gives the amber accord depth and good staying power.",
     love=[("Bright start, warm finish", "citrus freshness keeps the opening lively before the rich amber takes over."),
           ("Elegant bottle", "a clear rectangular flacon with a black label and gold cap."),
           ("Wear it any season", "luminous enough for spring evenings, cosy enough for winter nights."),
           ("A grown-up gift", "a polished amber for someone who loves warm, sensual perfumes.")],
     faqs=[("What does Alyssa Ashley Ambre Gris smell like?", "It starts zesty and slightly peppery, softens into rose and jasmine, then settles into a warm, smooth amber with vanilla and cedar."),
           ("What is 'ambre gris'?", "It is French for grey amber, or ambergris – a prized material in traditional perfumery. The scent captures that warm, salty-sweet amber character in a wearable eau de parfum."),
           ("How is it different from Alyssa Ashley Ambre Rouge?", "Ambre Gris is a fresher, citrus-lifted amber with a floral heart, whereas Ambre Rouge is a separate fragrance in the Alyssa Ashley amber family.")],
     note="EAN 0652685692102 not found online (no EAN match). Ambre Gris EDP 100ml = Alyssa Ashley US site (100/50/30ml) + Parfumdreams (649597, 30/50/100ml). "
          "Notes = Alyssa Ashley site (Sicilian lemon, pink peppercorn, Calabrian bergamot / rose, jasmine / cedarwood, amber, labdanum, vanilla) + Parfumdreams (bergamot, lemon, pepper / jasmine, rose / amber, resin, sandalwood, vanilla; description adds cedarwood, ambergris, musk) – origin words left out; labdanum and sandalwood only in one each, left out. "
          "Ambergris inspiration = brand site + Parfumdreams. Bottle (clear rectangular, black label, gold cap) = Parfumdreams only – mild doubt. Launch year left out (Parfumo 1995 vs Parfumdreams 2002). "
          "Women = supplier + Parfumo + Parfumdreams (brand says no gender). Ambre Rouge FAQ answer kept general.",
     seo_t="Alyssa Ashley Ambre Gris Eau de Parfum 100ml – Women's Amber",
     seo_d="Shop Alyssa Ashley Ambre Gris 100ml Eau de Parfum for women. A warm amber with bergamot, pink pepper, rose and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Citrus"], fr=["Oriental", "Rose", "Jasmine", "Vanilla"], pname="Ambre Gris Eau de Parfum")

# ---------------------------------------------------------------- 5 Alyssa Ashley White Musk EDP 100ml
frag(bc="3495080331743", vendor=AA, title="Alyssa Ashley White Musk Eau de Parfum 100ml", gender="Women", size="100", price="34.99", qty=1,
     pyr=[("Top", "Bergamot, Tarragon"), ("Heart", "Jasmine, Ylang-Ylang, Rose"), ("Base", "Musk, Patchouli")],
     family="Musky · Floral", best_for="Everyday wear, daytime and the office – all year round",
     hook="A soft, clean musk with a floral heart – fresh bergamot and tarragon, jasmine and rose, and a gentle musky glow.",
     opening="Alyssa Ashley White Musk Eau de Parfum 100ml is a lighter, fresher and more floral descendant of the brand's original Musk, presented here for women. "
             "It opens with a clean lift of bergamot and an aromatic hint of tarragon. "
             "The heart blooms with jasmine, ylang-ylang and rose, soft and feminine without ever becoming heavy. "
             "It dries down to the white musk the name promises – smooth, skin-like and comforting – with a touch of patchouli for depth. "
             "As an eau de parfum, it lasts nicely while staying gentle and close.",
     love=[("The 'clean skin' feeling", "a soft, fresh musk that smells effortlessly polished."),
           ("Gentle florals", "jasmine, ylang-ylang and rose add warmth and femininity without overpowering."),
           ("Office-friendly", "discreet enough to wear every day, from desk to dinner."),
           ("Generous 100ml", "a large bottle for anyone who wears musk as an everyday signature.")],
     faqs=[("What does Alyssa Ashley White Musk smell like?", "Fresh and clean: a bright bergamot opening, a soft floral heart and a smooth, powdery-clean white musk on the skin."),
           ("How is it different from the original Alyssa Ashley Musk?", "White Musk is lighter, fresher and more floral than the classic Musk, which has a deeper, warmer character."),
           ("Can men wear White Musk too?", "We list it for women, but musk scents are naturally versatile and many retailers market it as unisex, so it can easily be shared.")],
     note="EAN 3495080331743 not found online (no EAN match). White Musk EDP 100ml = Alyssa Ashley US site (100/50/30ml) + TJ Hughes (EDP 100ml) + Maison des Fragrances (EDP 100ml). "
          "Notes = Alyssa Ashley site (Sicilian bergamot, tarragon / geranium, ylang ylang, jasmine, rose / musk, patchouli) + Tendance Parfums (bergamot, tarragon / lilac, jasmine, ylang-ylang, rose / white musk, patchouli – Tendance lists the EDT); TJ Hughes base musk + patchouli; geranium and lilac only one source each, left out. "
          "Other retailers (MdF, well.co.uk, Parfumo) give different lists – doubt noted. 'Lighter, fresher, more floral descendant of Musk' = brand site. Musk family = brand site; floral musky = MdF + Tendance. "
          "Supplier gender Women kept; brand says no gender, Notino/TJ Hughes/Parfumo market it unisex.",
     seo_t="Alyssa Ashley White Musk Eau de Parfum 100ml – Women's Musk",
     seo_d="Shop Alyssa Ashley White Musk 100ml Eau de Parfum for women. A clean, soft musk with bergamot, jasmine, rose and patchouli. Free UK delivery over £40.",
     of=["Musky", "Floral"], fr=["Floral", "Jasmine", "Rose"], pname="White Musk Eau de Parfum")

# ---------------------------------------------------------------- 6 Angel Schlesser Immense Peony EDT 150ml
frag(bc="8058045426769", vendor=AS, title="Angel Schlesser Immense Peony Eau de Toilette 150ml", gender="Unisex", size="150", price="41.49", qty=1,
     pyr=[("Top", "Strawberry"), ("Heart", "Peony"), ("Base", "Musk")],
     family="Floral · Fruity", best_for="Daytime, work and social get-togethers – spring and summer especially",
     hook="A soft, fruity floral built on three notes – juicy strawberry, a lush peony heart and a tender musk.",
     opening="Angel Schlesser Immense Peony Eau de Toilette 150ml, from the Les Eaux d'un Instant collection, is a unisex fruity floral that captures a single, carefree moment. "
             "It opens with ripe strawberry, sweet and bright. "
             "Peony is the guiding thread, and the heart is generous and petal-soft, delivering exactly the flower the name promises. "
             "It dries down to a gentle musk that keeps the blossom close to the skin. "
             "As an eau de toilette, it is light and easy to spritz generously.",
     love=[("Peony, front and centre", "a minimalist three-note composition that lets the flower shine."),
           ("Light and joyful", "fresh, fruity and uncomplicated – perfect for sunny days."),
           ("Big 150ml bottle", "plenty to spritz freely and reapply through the day."),
           ("An easy gift", "a cheerful floral that suits almost anyone who loves fresh, pretty scents.")],
     faqs=[("What does Immense Peony smell like?", "Like a fresh bunch of peonies with a sweet strawberry twist, softened by a clean, musky finish."),
           ("Is Immense Peony only for women?", "It is listed as unisex. Its fruity floral style leans soft and romantic, so it will appeal most to lovers of fresh florals."),
           ("Is it part of Les Eaux d'un Instant?", "Yes. Immense Peony belongs to Angel Schlesser's Les Eaux d'un Instant collection of fragrances inspired by fleeting moments.")],
     note="EAN 8058045426769 not found online; Superdrug lists the 100ml as 8058045426752 (same range, consecutive EAN – consistent with 150ml). EDT 150ml = Vivacosmetica (Inmense Peony EDT 150ml) + supplier. "
          "Notes = Superdrug (strawberry / peony / musk, launched 2020, perfumer Ane Ayo) + Druni (fresa / peonía / almizcle). Parfumo pyramid looks erroneous (nonsense ingredient names) – not used. Peony as 'guiding thread' = Vivacosmetica. "
          "Floral = Superdrug + Vivacosmetica; fruity = Druni. Daytime / spring-summer = Superdrug + Vivacosmetica. Unisex = supplier + Superdrug + Parfumo (Druni lists for women).",
     seo_t="Angel Schlesser Immense Peony Eau de Toilette 150ml – Unisex Floral",
     seo_d="Shop Angel Schlesser Immense Peony 150ml Eau de Toilette, a unisex fruity floral with strawberry, peony and soft musk. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity"], pname="Les Eaux d'un Instant Immense Peony Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Angel Schlesser Absolu Deep Leather EDP 100ml
frag(bc="8058045427032", vendor=AS, title="Angel Schlesser Les Eaux d'un Instant Absolu Deep Leather Eau de Parfum 100ml", gender="Unisex", size="100", price="41.49", qty=1,
     pyr=[("Top", "Bergamot"), ("Heart", "Leather"), ("Base", "Amber, Sandalwood")],
     family="Leather · Woody · Spicy", best_for="Evenings and formal occasions – autumn and winter especially",
     hook="A rich, textured leather scent – crisp bergamot giving way to deep leather on a warm amber and sandalwood base.",
     opening="Angel Schlesser Les Eaux d'un Instant Absolu Deep Leather Eau de Parfum 100ml is a unisex leather fragrance from the more intense Absolu line of the collection. "
             "It opens with a fresh, zesty burst of bergamot that keeps the start bright. "
             "Leather takes over at the heart, and this is where the name is delivered: supple, deep and slightly smoky, with a spicy edge. "
             "It settles on warm amber and creamy sandalwood, a smooth base that rounds off the leather and lets it linger. "
             "As an eau de parfum, it has a firm, lasting presence.",
     love=[("Leather done smoothly", "rich and characterful, yet softened by amber and sandalwood so it never feels harsh."),
           ("Absolu intensity", "a deeper eau de parfum within the Les Eaux d'un Instant collection."),
           ("Made for the evening", "a confident choice for dinners, events and cold-weather nights."),
           ("A gift for leather lovers", "ideal for anyone who enjoys warm, woody, grown-up fragrances.")],
     faqs=[("What does Absolu Deep Leather smell like?", "A clean citrus opening, then a deep, warm leather heart that dries down to smooth amber and sandalwood."),
           ("Is Deep Leather unisex?", "Yes. It is made for both men and women and suits anyone who enjoys rich leather and woody scents."),
           ("How is the Absolu range different from the other Les Eaux d'un Instant scents?", "The Absolu fragrances are eaux de parfum with richer, more intense compositions, while many of the original Les Eaux d'un Instant scents are lighter eaux de toilette.")],
     note="EAN 8058045427032 = French Fragrance (Absolu Deep Leather Unisex EDP 100ml). EDP 100ml = FF + Ferwer + Nahdi + Cosmetify. "
          "Notes disagree between sources: bergamot top = FF + Ferwer + Cosmetify; leather heart = FF + Ferwer; amber + sandalwood base = FF + Cosmetify. Other notes (saffron, jasmine, patchouli, musk / vanilla / grapefruit, cinnamon, geranium, tobacco, vetiver) only in one source each – left out; only agreed notes shown. "
          "Leather family = Ferwer + Nahdi + Cosmetify; spicy = FF + Cosmetify; woody = Cosmetify. Evening / autumn-winter = FF. Unisex = supplier + FF + Ferwer + Nahdi (Cosmetify lists men's). "
          "Absolu = EDP line (Ferwer collection + store's Absolu Sublime Rose EDP) – FAQ kept general. Doubt: pyramid only partly agreed.",
     seo_t="Angel Schlesser Absolu Deep Leather Eau de Parfum 100ml – Unisex",
     seo_d="Shop Angel Schlesser Absolu Deep Leather 100ml Eau de Parfum, a unisex leather scent with bergamot, amber and sandalwood. Free UK delivery over £40.",
     of=["Leather", "Woody", "Spicy"], fr=["Woody", "Sandalwood", "Spicy"], pname="Les Eaux d'un Instant Absolu Deep Leather Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 8 Angel Schlesser Joyful Nashi Bloom EDT 150ml
frag(bc="8058045431053", vendor=AS, title="Angel Schlesser Les Eaux d'un Instant Joyful Nashi Bloom Eau de Toilette 150ml", gender="Unisex", size="150", price="35.99", qty=1,
     pyr=[("Top", "Nashi Pear, Citrus"), ("Heart", "Nashi Pear Blossom, Floral Notes"), ("Base", "Cedar, Musk, Amber")],
     family="Fruity · Floral · Citrus", best_for="Sunny days, holidays and relaxed get-togethers – spring and summer especially",
     hook="A bright, happy fruity floral – crisp nashi pear and citrus, delicate pear blossom and a soft cedar-musk finish.",
     opening="Angel Schlesser Les Eaux d'un Instant Joyful Nashi Bloom Eau de Toilette 150ml is a unisex fruity floral inspired by a carefree summer moment with friends. "
             "It opens with juicy nashi pear lifted by sparkling citrus, crisp and refreshing. "
             "The heart turns to nashi blossom and soft flowers, light and luminous. "
             "It dries down to cedar, musk and a touch of amber, leaving a clean, gently warm trail. "
             "As an eau de toilette, it is airy and easy to reapply whenever you want a lift.",
     love=[("Bottled good mood", "a sunny, optimistic scent that feels light and positive."),
           ("Pear with a twist", "nashi pear brings a crisp, watery juiciness unlike everyday fruity scents."),
           ("Big 150ml bottle", "generous enough to spritz freely all summer long."),
           ("Easy to share", "a unisex fruity floral that suits almost anyone.")],
     faqs=[("What is a nashi pear?", "Nashi is an Asian pear with a crisp, juicy, refreshing flesh. In the fragrance it gives a bright, watery fruitiness rather than a jammy sweetness."),
           ("What does Joyful Nashi Bloom smell like?", "Crisp pear and citrus first, then delicate pear blossom and flowers, settling on soft cedar and musk."),
           ("Is it suitable for men?", "Yes. It is a unisex fragrance; its fresh pear and cedar finish works well on anyone who likes light, cheerful scents.")],
     note="EAN 8058045431053 not found online (no EAN match). EDT 150ml = Maison des Fragrances (Joyful Nashi Bloom EDT 150ml) + Cosmetify (150ml & 100ml). "
          "Notes = Cosmetify (nashi pear, quince, citron / hyacinth, pear blossom, jasmine / musk, amber, cedar) + MdF (nashi pear, yuzu, lemon, ginger / peony, nashi flower, freesia, rose / cedar, white musks, ambergris): agreed nashi pear + citrus / nashi blossom + florals / cedar, musk, amber – individual flowers differ so kept general. "
          "Parfumo entry lists an unrelated oriental pyramid (likely erroneous) – not used. Fruity floral = Druni + Cosmetify + MdF. Summer-with-friends story = Druni. Unisex = supplier + Cosmetify + MdF (Druni lists for women). "
          "Nashi = Asian pear (general fact). Doubt: heart notes kept general.",
     seo_t="Angel Schlesser Joyful Nashi Bloom Eau de Toilette 150ml – Unisex",
     seo_d="Shop Angel Schlesser Joyful Nashi Bloom 150ml Eau de Toilette, a unisex fruity floral with nashi pear, citrus, cedar and musk. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Citrus"], fr=["Fruity", "Floral", "Citrus"], pname="Les Eaux d'un Instant Joyful Nashi Bloom Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 9 Angel Schlesser Mediterranean Cypress EDT 150ml
frag(bc="8058045431091", vendor=AS, title="Angel Schlesser Les Eaux d'un Instant Mediterranean Cypress Eau de Toilette 150ml", gender="Unisex", size="150", price="41.49", qty=1,
     pyr=[("Top", "Bergamot, Cardamom, Lavender"), ("Heart", "Jasmine, Iris, Geranium, Mint"), ("Base", "Cedarwood, Cypress, Sandalwood, Tonka Bean")],
     family="Woody · Aromatic · Spicy", best_for="Everyday wear and summer evenings – spring and summer especially",
     hook="A crisp, sun-warmed woody aromatic – bergamot, cardamom and lavender over a green cypress and cedar base.",
     opening="Angel Schlesser Les Eaux d'un Instant Mediterranean Cypress Eau de Toilette 150ml is a unisex woody-spicy fragrance that evokes a sunset in a whitewashed coastal town. "
             "It opens with fresh bergamot, warm cardamom and aromatic lavender. "
             "The heart is cool and herbal, with mint and geranium alongside soft jasmine and powdery iris. "
             "The base brings the name to life: dry, resinous cypress with cedarwood and sandalwood, smoothed by a touch of tonka bean, like the green trees lining a Mediterranean hillside. "
             "As an eau de toilette, it is fresh and easy to wear all day.",
     love=[("A Mediterranean escape", "fresh herbs and sun-warmed woods that feel like a coastal holiday."),
           ("Crisp yet warm", "cool mint and lavender balanced by cardamom and tonka."),
           ("Big 150ml bottle", "a generous size for an everyday signature scent."),
           ("Minimal, modern bottle", "a clear glass, vertical bottle in the Les Eaux d'un Instant style.")],
     faqs=[("What does Mediterranean Cypress smell like?", "Fresh and aromatic at first with bergamot and lavender, then cool mint and soft florals, drying down to green cypress and creamy woods."),
           ("Is it a men's or women's fragrance?", "It is unisex. Its woody, herbal character often appeals to men, but it is light and fresh enough for anyone."),
           ("Is it good for hot weather?", "Yes. As a fresh eau de toilette with citrus and herbal notes, it is especially pleasant in spring and summer.")],
     note="EAN 8058045431091 not found online (no EAN match). Mediterranean Cypress EDT = Ferwer (100ml, 2022, perfumer Alexis Grugeon) + Cosmetify IE (150ml & 100ml) + Druni. "
          "Notes = Ferwer + Cosmetify IE (identical pyramid – possibly shared copy). Parfumo pyramid differs (grapefruit, aquatic / davana, Sichuan pepper / olibanum, 1991) – appears to be a different/older entry; not used. "
          "Woody spicy = Ferwer + Druni; fresh woody = Cosmetify. Coastal town at sunset story = Druni. Clear glass vertical bottle = Ferwer only. Unisex = supplier + Ferwer + Cosmetify (Druni lists men's). "
          "Doubt: both note sources may share one copy.",
     seo_t="Angel Schlesser Mediterranean Cypress Eau de Toilette 150ml – Unisex",
     seo_d="Shop Angel Schlesser Mediterranean Cypress 150ml Eau de Toilette, a unisex woody aromatic with bergamot, lavender and cypress. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Spicy"], fr=["Woody", "Lavender", "Sandalwood"], pname="Les Eaux d'un Instant Mediterranean Cypress Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 Angel Schlesser Pour Elle Sensuelle EDP 100ml
frag(bc="8427395011961", vendor=AS, title="Angel Schlesser Pour Elle Sensuelle Eau de Parfum 100ml", gender="Women", size="100", price="25.49", qty=1,
     pyr=[("Top", "Pink Pepper, White Peach, Bergamot"), ("Heart", "Orange Blossom, Jasmine, Lily, Cedar"), ("Base", "Tonka Bean, Suede, Patchouli, Cypriol")],
     family="Amber · Floral · Woody", best_for="Evenings out, dates and special occasions – autumn and winter especially",
     hook="A warm, seductive floral – pink pepper and white peach, a heart of orange blossom and jasmine, and a soft suede-tonka finish.",
     opening="Angel Schlesser Pour Elle Sensuelle Eau de Parfum 100ml is a women's amber floral, launched in 2016 as a more sensual flanker to Pour Elle and created by perfumer Amandine Clerc-Marie. "
             "It opens with a spark of pink pepper, juicy white peach and bergamot. "
             "The heart is a creamy white-floral bouquet of orange blossom, jasmine and lily, grounded with cedar. "
             "The 'Sensuelle' comes through in the dry-down: soft suede, tonka bean, patchouli and smoky cypriol create a warm, skin-close trail. "
             "As an eau de parfum, it wears with depth and a lingering presence.",
     love=[("Sensual, not heavy", "warm suede and tonka give the white flowers an intimate, velvety finish."),
           ("Peach and pepper sparkle", "a lively, modern opening that feels fresh and flirtatious."),
           ("Made for evenings", "a confident choice for dinners, dates and nights out."),
           ("A romantic gift", "a beautifully feminine scent for someone who loves warm florals.")],
     faqs=[("What does Pour Elle Sensuelle smell like?", "Peppery peach at first, then creamy orange blossom and jasmine, settling into a warm, soft suede and tonka base."),
           ("How is Sensuelle different from the original Pour Elle?", "Sensuelle is a warmer, more sensual take on Pour Elle, with suede, tonka and patchouli giving it a deeper, amber-floral character."),
           ("When is the best time to wear it?", "Its warmth makes it ideal for evenings and cooler months, though a light application also works on special daytime occasions.")],
     note="EAN 8427395011961 not found online (no EAN match). EDP 100ml = Ferwer + FragranceNet (317132, 3.4oz) + NST (100ml EDP). "
          "Notes = Ferwer + FragranceNet (identical pyramid: pink pepper, white peach, bergamot / orange blossom, jasmine, lily, cedar / tonka, suede, patchouli, cypriol); NST list agrees on most notes (bergamot, peach, lily, jasmine, orange blossom, cedar, patchouli, cypriol, tonka, leather). Parfumo lists a different flat list – not used. "
          "2016 = NST + Ferwer + FN; perfumer Amandine (Clerc-)Marie = NST + Ferwer; flanker of 2014 Pour Elle = NST. Amber floral = Ferwer; oriental floral = FN; woody floral = NST. Women = supplier + sources.",
     seo_t="Angel Schlesser Pour Elle Sensuelle Eau de Parfum 100ml – Women's",
     seo_d="Shop Angel Schlesser Pour Elle Sensuelle 100ml Eau de Parfum for women. A warm amber floral of peach, orange blossom and suede. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Woody"], fr=["Floral", "Jasmine", "Oriental"], pname="Pour Elle Sensuelle Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d01")
