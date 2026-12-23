import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c04"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

GO = "Gulf Orchid"
V110 = "110ml / 3.7 fl oz"

# ---------------------------------------------------------------- 1 Alqasr Dahab 100ml
frag(bc="6290362164449", vendor=GO, title="Gulf Orchid Alqasr Dahab Eau de Parfum 100ml", gender="Unisex", size="100", price="30.49", qty=1,
     pyr=[("Top", "Apple, Pink Pepper, Cardamom"), ("Heart", "Melon, Apricot"), ("Base", "Tonka Bean, Amberwood, Vanilla, Caramel")],
     family="Oriental · Woody · Fruity", best_for="Evenings out, celebrations and cooler days – autumn and winter especially",
     hook="A golden, oriental-woody scent – crisp apple and pink pepper over juicy apricot, finishing on caramel, tonka and amberwood.",
     opening="Gulf Orchid Alqasr Dahab Eau de Parfum 100ml is a rich, unisex oriental-woody fragrance from the Al Qasr line. "
             "It opens with crunchy apple brightened by a peppery, spicy lift of pink pepper and cardamom. "
             "The heart turns soft and fruity with melon and apricot, adding a mellow sweetness. "
             "As it dries down, tonka bean, amberwood, vanilla and caramel take over, leaving a warm, glowing trail that suits the name's golden theme. "
             "As an eau de parfum, it is made to last well on the skin without constant reapplication.",
     love=[("Warm with a fruity spark", "the spicy apple opening keeps the sweet amber base lively rather than heavy."),
           ("Easy to share", "a balanced unisex blend that works on anyone who likes warm, comforting scents."),
           ("Made for the evening", "caramel and amberwood give it a cosy, polished feel for dinners and nights out."),
           ("Generous 100ml", "a full-size bottle at a friendly price – a great introduction to Arabian-style perfumery.")],
     faqs=[("Is Alqasr Dahab very sweet?", "It is sweet but not sugary: the caramel and vanilla are balanced by pink pepper, cardamom and woody amber, so it reads warm and rounded."),
           ("Is Alqasr Dahab the same as Al Qasr Gold?", "Retailers use both names for this golden edition of Gulf Orchid's Al Qasr fragrance; this bottle is the 100ml eau de parfum, barcode 6290362164449."),
           ("What season suits it best?", "Its amber-caramel base shines in autumn and winter, while the fruity heart keeps it wearable on milder spring evenings.")],
     note="EAN 6290362164449 = Superdrug (Lazeco marketplace, Alqasr Dahab EDP 100ml). Notes = Superdrug + Ferwer (Al Qasr / Al Qasr Dahab / Gold EDP 100ml) agree on apple, pink pepper, cardamom / melon, apricot / tonka, amberwood, vanilla, caramel (Ferwer lists extra notes: pineapple, lemon, kumquat, lavender, orange blossom, juniper, grey amber, vetiver – left out). "
          "Oriental-woody = Superdrug + Ferwer; fruity = Cosmetify accords. Cosmetify lists it as men's; Superdrug + Ferwer unisex – supplier Unisex kept. Superdrug shows it no longer available online.",
     seo_t="Gulf Orchid Alqasr Dahab Eau de Parfum 100ml – Unisex Oriental Woody",
     seo_d="Shop Gulf Orchid Alqasr Dahab 100ml Eau de Parfum, unisex. A warm oriental-woody scent with apple, apricot and caramel. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Fruity"], fr=["Oriental", "Woody", "Fruity"], pname="Alqasr Dahab Eau de Parfum")

# ---------------------------------------------------------------- 2 Arabian Nights 100ml
frag(bc="6290362162339", vendor=GO, title="Gulf Orchid Arabian Nights Eau de Parfum 100ml", gender="Unisex", size="100", price="26.99", qty=1,
     pyr=[("Top", "Saffron, Red Fruits"), ("Heart", "Tonka Bean, Rose, Chocolate"), ("Base", "Ambergris, Musk")],
     family="Oriental · Floral · Gourmand", best_for="Date nights, festive gatherings and evening wear – autumn and winter",
     hook="A seductive oriental floral – golden saffron and red fruits melting into rose, chocolate and soft ambergris.",
     opening="Gulf Orchid Arabian Nights Eau de Parfum 100ml is a unisex oriental-floral fragrance with a gourmand heart. "
             "Saffron and red fruits open the scent with a warm, slightly spiced juiciness. "
             "In the heart, rose is wrapped in tonka bean and chocolate, giving a velvety, dessert-like richness that evokes the evening mood of its name. "
             "It settles on sweet ambergris and musk for a smooth, skin-close finish. "
             "As an eau de parfum, it carries good presence through an evening.",
     love=[("Rose with a twist", "chocolate and tonka turn a classic rose into something richer and more playful."),
           ("Night-time character", "saffron and ambergris give it the warm, mysterious feel its name promises."),
           ("For him or her", "a unisex scent that suits anyone drawn to sweet, oriental fragrances."),
           ("Gift-friendly", "a full 100ml bottle that makes a thoughtful winter or Eid present.")],
     faqs=[("Does Arabian Nights smell of chocolate?", "Yes, chocolate is part of the heart alongside rose and tonka, but it is blended rather than dominant, so it comes across as a smooth, sweet warmth."),
           ("Is it a heavy fragrance?", "It is rich rather than heavy: the red fruits keep the opening bright, and the musky base dries down softly."),
           ("Is it better for men or women?", "It is made as a unisex fragrance – the rose and chocolate appeal to many women, while the saffron and ambergris give it depth men enjoy too.")],
     note="EAN 6290362162339 = Superdrug (Lazeco marketplace, Arabian Nights EDP 100ml, 'oriental-floral'). Notes = Superdrug + ScentVerdict (2025 EDP 100ml) agree on saffron, red fruits / tonka, rose, (dark) chocolate / ambergris, musk; ScentVerdict adds sugar cane and oakmoss to the base – left out. "
          "Oriental-floral = Superdrug; gourmand heart = Superdrug wording. Unisex = supplier + Superdrug + ScentVerdict. Superdrug shows it no longer available online.",
     seo_t="Gulf Orchid Arabian Nights Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Gulf Orchid Arabian Nights 100ml Eau de Parfum, unisex. An oriental floral with saffron, rose, chocolate and ambergris. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Gourmand"], fr=["Oriental", "Rose", "Floral"], pname="Arabian Nights Eau de Parfum")

# ---------------------------------------------------------------- 3 Awham 110ml
frag(bc="6290362162247", vendor=GO, title="Gulf Orchid Awham Eau de Parfum 110ml", gender="Unisex", size="110", price="23.99", qty=1,
     pyr=[("Top", "Bergamot, Lemon, Tea"), ("Heart", "Neroli, Rose"), ("Base", "Ambergris, Incense, Musk")],
     family="Citrus · Aromatic · Musky", best_for="Daytime, the office and warm weather – spring and summer, with a soft incense edge for evenings",
     hook="A clean, uplifting citrus scent – sparkling bergamot, lemon and tea over neroli and rose, resting on musky incense.",
     opening="Gulf Orchid Awham Eau de Parfum 110ml is a fresh, citrus-aromatic unisex fragrance with a gently smoky finish. "
             "It opens bright and crisp with bergamot and lemon, made more refined by a calm note of tea. "
             "The heart brings neroli and rose for a light, airy floral softness. "
             "It dries down on ambergris, incense and musk, which give the freshness a warm, slightly resinous depth that lingers close to the skin. "
             "As an eau de parfum, it lasts longer than a typical citrus splash.",
     love=[("Fresh but grown-up", "the incense and ambergris base stops the citrus from fading into a simple cologne."),
           ("Office-friendly", "clean, light and easy to wear all day without overwhelming anyone."),
           ("Extra 110ml", "a slightly larger bottle than the usual 100ml, so it goes further."),
           ("Easy to share", "a unisex blend that suits anyone who prefers fresh, understated scents.")],
     faqs=[("What does Awham smell like?", "Like freshly squeezed citrus and a cup of tea, softened by neroli and rose, then finishing with a light, smoky musk."),
           ("Is Awham good for hot weather?", "Yes – its bergamot, lemon and tea opening is refreshing in warm weather, and the musky base keeps it from disappearing too quickly."),
           ("Is it a smoky incense fragrance?", "Not overall. Incense sits in the base and only adds a soft, resinous warmth to a mainly fresh, citrus scent.")],
     note="EAN 6290362162247 = Superdrug (Lazeco marketplace, Awham EDP 110ml, 'citrus-aromatic'). Notes = Superdrug + FilledWithBarakah (Awham EDP 110ml) agree on bergamot, lemon, tea / neroli, rose / ambergris, incense, musk; FWB adds ginger to the heart – left out. "
          "Parfumo lists a different Awham (2010, almond/oud/saffron spicy-woody) – probably an older version; EAN-matched Superdrug pyramid used. Citrus-aromatic = Superdrug; musky from base. 110ml = Superdrug + FWB + Bjutip. Unisex = supplier + Superdrug + Parfumo.",
     seo_t="Gulf Orchid Awham Eau de Parfum 110ml – Unisex Citrus Aromatic",
     seo_d="Shop Gulf Orchid Awham 110ml Eau de Parfum, unisex. A fresh citrus-aromatic scent with bergamot, tea, neroli and soft incense. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Musky"], fr=["Citrus", "Fresh"], pname="Awham Eau de Parfum", volume=V110)

# ---------------------------------------------------------------- 4 Caramelt 100ml (needs-review: notes not confirmed by 2 sources)
frag(bc="6290362164708", vendor=GO, title="Gulf Orchid Caramelt Eau de Parfum 100ml", gender="Unisex", size="100", price="36.49", qty=1,
     pyr=[], status="needs-review",
     family="Gourmand · Oriental", best_for="Cosy days, winter evenings and the festive season",
     hook="A warm, indulgent gourmand – a sweet, melting scent in the Arabian style, made for anyone who loves dessert-like fragrances.",
     opening="Gulf Orchid Caramelt Eau de Parfum 100ml is a unisex gourmand fragrance with a sweet, oriental character. "
             "As its name suggests, it is built around a soft, sweet warmth that feels comforting from the first spray. "
             "On the skin it settles into a cosy, enveloping sweetness with an oriental depth, the kind of scent that feels like a warm layer on a cold day. "
             "As an eau de parfum, it is made to last well and leave a gentle trail.",
     love=[("Pure comfort", "a sweet, cosy gourmand that feels warm and inviting."),
           ("Perfect for winter", "its rich sweetness comes into its own on cold days and festive evenings."),
           ("For everyone", "a unisex scent for anyone with a sweet tooth when it comes to fragrance."),
           ("Full 100ml", "a generous bottle for regular wear, or an easy present for gourmand lovers.")],
     faqs=[("Is Caramelt a gourmand fragrance?", "Yes, it is a sweet, gourmand-style eau de parfum with an oriental warmth."),
           ("Will it be too sweet for everyday wear?", "It is designed to be sweet and comforting, so it suits people who enjoy dessert-like scents; a spray or two is enough for daytime."),
           ("Is it the same as Gulf Orchid Crème Caramel?", "No. Caramelt and Crème Caramel are separate Gulf Orchid fragrances with their own bottles and barcodes; this is Caramelt, barcode 6290362164708.")],
     note="NEEDS REVIEW: no EAN match found online and no pyramid confirmed by 2 sources – only Just My Look gives notes (caramel top, vanilla heart, oriental base; gourmand/oriental); Cosmetify lists different accords (citrus, floral, spicy, sweet) and calls it men's. "
          "Description kept general (sweet gourmand/oriental). EDP 100ml unisex = Notino UK (Caramelt EDP unisex 100ml) + Just My Look. Gourmand family = JML; sweet = JML + Cosmetify. Unisex = supplier + Notino + JML.",
     seo_t="Gulf Orchid Caramelt Eau de Parfum 100ml – Unisex Gourmand",
     seo_d="Shop Gulf Orchid Caramelt 100ml Eau de Parfum, unisex. A warm, sweet gourmand fragrance with an oriental depth for cosy days. Free UK delivery over £40.",
     of=["Gourmand", "Oriental"], fr=["Oriental"], pname="Caramelt Eau de Parfum")

# ---------------------------------------------------------------- 5 Dark Chocolate 100ml
frag(bc="6290362162667", vendor=GO, title="Gulf Orchid Dark Chocolate Eau de Parfum 100ml", gender="Unisex", size="100", price="32.99", qty=1,
     pyr=[("Top", "Mandarin, Cardamom"), ("Heart", "Chocolate, Cocoa, Jasmine, Anise"), ("Base", "Amber, Labdanum, Vanilla, Musk")],
     family="Oriental · Gourmand · Vanilla", best_for="Winter evenings, nights out and festive occasions",
     hook="A rich, cocoa-dusted gourmand – spiced cardamom and mandarin leading into dark chocolate, jasmine and warm vanilla amber.",
     opening="Gulf Orchid Dark Chocolate Eau de Parfum 100ml is a unisex oriental-vanilla gourmand made for lovers of indulgent scents. "
             "It opens with juicy mandarin and a warm prickle of cardamom. "
             "The heart is where the name comes alive: deep chocolate and cocoa, softened by jasmine and lifted by a hint of anise, smelling bittersweet rather than sugary. "
             "It dries down on amber, labdanum, vanilla and musk, leaving a smooth, resinous sweetness. "
             "As an eau de parfum, it has the richness to carry through an evening.",
     love=[("Bittersweet, not sugary", "cocoa and anise give it the darker edge of real dark chocolate."),
           ("Spice to start", "cardamom and mandarin add a lively warmth before the chocolate takes over."),
           ("A winter favourite", "amber and labdanum make it a cosy companion for cold nights."),
           ("A treat to give", "a fun, indulgent present for anyone who loves gourmand fragrances.")],
     faqs=[("Does Dark Chocolate really smell like chocolate?", "Yes – chocolate and cocoa are at the heart of the scent, with spice at the start and a vanilla-amber finish around them."),
           ("Is it suitable for men?", "Yes. It is unisex; the cardamom, labdanum and amber give it a warm depth that works well on men as well as women."),
           ("When should I wear it?", "It is at its best in autumn and winter, for evenings, dates and festive parties.")],
     note="EAN 6290362162667 = Superdrug (Lazeco marketplace, Dark Chocolate EDP 100ml, 'oriental-vanilla'; notes cardamom, mandarin / chocolate, cocoa / amber, labdanum). Full pyramid = Fragrancehub UK + Arabic Parfums (identical: mandarin, cardamom / chocolate, cocoa, jasmine, anise / amber, labdanum, vanilla, musk), consistent with Superdrug. "
          "Oriental-vanilla = Superdrug; gourmand vanilla oriental = Arabic Parfums. Unisex = supplier + Superdrug + Arabic Parfums.",
     seo_t="Gulf Orchid Dark Chocolate Eau de Parfum 100ml – Unisex Gourmand",
     seo_d="Shop Gulf Orchid Dark Chocolate 100ml Eau de Parfum, unisex. A rich gourmand with cardamom, cocoa, jasmine and vanilla amber. Free UK delivery over £40.",
     of=["Gourmand", "Oriental", "Spicy"], fr=["Vanilla", "Spicy", "Oriental"], pname="Dark Chocolate Eau de Parfum")

# ---------------------------------------------------------------- 6 Exotic Oud 100ml
frag(bc="6290362162636", vendor=GO, title="Gulf Orchid Exotic Oud Eau de Parfum 100ml", gender="Unisex", size="100", price="32.99", qty=1,
     pyr=[("Top", "Passion Fruit, Raspberry, Saffron"), ("Heart", "Rose, Coffee, Incense"), ("Base", "Oud, Leather, Vanilla")],
     family="Woody · Fruity · Oriental", best_for="Evenings, special occasions and statement wear – autumn and winter",
     hook="A bold, fruity take on oud – passion fruit and raspberry with saffron, a rose-and-coffee heart and a smooth oud-leather base.",
     opening="Gulf Orchid Exotic Oud Eau de Parfum 100ml is a unisex woody-fruity oriental that gives oud a vibrant, modern twist. "
             "It opens with tangy passion fruit and raspberry, warmed by a thread of saffron. "
             "The heart pairs rose with roasted coffee and incense for a darker, more sensual mood. "
             "In the base, oud and leather deliver the depth the name promises, while vanilla smooths their edges into a rich, rounded finish. "
             "As an eau de parfum, it has a confident, long-lasting presence.",
     love=[("Oud made approachable", "juicy fruits and vanilla soften the oud for people new to it."),
           ("Unexpected coffee heart", "roasted coffee and incense add an intriguing, smoky depth."),
           ("A statement scent", "rich enough for evenings and special occasions when you want to be noticed."),
           ("Unisex appeal", "the fruit-and-rose side and the oud-leather side make it easy to share.")],
     faqs=[("Is Exotic Oud a strong oud fragrance?", "Oud is clearly there in the base with leather, but the fruity opening and vanilla keep it smooth rather than smoky or medicinal."),
           ("What makes it 'exotic'?", "The tropical passion fruit and raspberry opening sets it apart from more traditional, purely woody ouds."),
           ("Is it suitable for daytime?", "It is best for evenings and cooler weather; for daytime, one or two sprays is plenty.")],
     note="No online EAN match found for 6290362162636 (supplier barcode used). Notes = Just My Look (Exotic Oud EDP 100ml) + Ferwer (Exotic Oud EDP 100ml, PRFB1504) – identical pyramid. "
          "Woody/fruity/oriental = JML; fruity-woody = Ferwer. JML breadcrumb files it under men's but says 'made to be worn by anyone'; Ferwer + Notino unisex – supplier Unisex kept.",
     seo_t="Gulf Orchid Exotic Oud Eau de Parfum 100ml – Unisex Woody Fruity",
     seo_d="Shop Gulf Orchid Exotic Oud 100ml Eau de Parfum, unisex. A woody fruity oriental with passion fruit, rose, coffee and oud. Free UK delivery over £40.",
     of=["Woody", "Fruity", "Oriental"], fr=["Woody", "Fruity", "Rose"], pname="Exotic Oud Eau de Parfum")

# ---------------------------------------------------------------- 7 Heavenly Lychee 30ml (needs-review: 30ml not confirmed)
frag(bc="6290362164562", vendor=GO, title="Gulf Orchid Heavenly Lychee Eau de Parfum 30ml", gender="Unisex", size="30", price="21.49", qty=1,
     pyr=[("Top", "Lychee, Cherry, Apple"), ("Heart", "Pineapple, Violet, Rose"), ("Base", "Cedar, Raspberry, Musk, Vanilla")],
     status="needs-review",
     family="Fruity · Floral · Gourmand", best_for="Daytime, weekends and summer outings – spring and summer especially",
     hook="A bright, playful fruity scent – juicy lychee, cherry and apple over violet and rose, with a soft vanilla-musk finish.",
     opening="Gulf Orchid Heavenly Lychee Eau de Parfum 30ml is a fresh, fruity-gourmand unisex fragrance in a handy smaller size. "
             "It bursts open with lychee, cherry and crisp apple, putting the name's star fruit right at the front. "
             "Pineapple joins violet and rose in the heart, keeping things juicy with a delicate floral touch. "
             "The base of cedar, raspberry, musk and vanilla gives a sweet, soft landing. "
             "As an eau de parfum, it lasts longer than a typical fruity body mist.",
     love=[("Lychee in the spotlight", "the fruit is front and centre from the first spray."),
           ("Cheerful and light", "a sunny, sweet scent that lifts the mood on any day."),
           ("Bag-friendly 30ml", "a compact bottle that is easy to carry or to try before committing to a bigger size."),
           ("Sweet little gift", "a fun stocking filler for anyone who loves fruity fragrances.")],
     faqs=[("What does Heavenly Lychee smell like?", "Juicy and sweet: lychee, cherry and apple first, then pineapple with violet and rose, settling on vanilla, musk and a hint of raspberry."),
           ("Is it a sweet fragrance?", "Yes, it is fruity-sweet, but the violet, rose and cedar keep it fresh rather than sugary."),
           ("Is it only for women?", "Some retailers market it to women, but it is sold as a unisex fragrance and suits anyone who likes bright, fruity scents.")],
     note="NEEDS REVIEW: the 30ml size could not be confirmed online – every source found lists only the 100ml (please check the bottle/box when photographed). No online EAN match for 6290362164562. "
          "Notes = ScentVerdict (2025 EDP) + Ferwer (EDP 100ml) – identical pyramid (apple, cherry, lychee / pineapple, violet, rose / cedar, musk, raspberry, vanilla); Arabic Parfums gives a different pyramid (lychee, bergamot, red apple / rose, freesia, magnolia / white musk, cedar, vanilla) – majority used. "
          "Fruity gourmand = Ferwer; fruity floral with gourmand touch = Arabic Parfums. Arabic Parfums/Triple Traders market it for women; ScentVerdict + Ferwer unisex – supplier Unisex kept.",
     seo_t="Gulf Orchid Heavenly Lychee Eau de Parfum 30ml – Unisex Fruity",
     seo_d="Shop Gulf Orchid Heavenly Lychee 30ml Eau de Parfum, unisex. A bright fruity scent with lychee, cherry, rose and soft vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla"], pname="Heavenly Lychee Eau de Parfum")

# ---------------------------------------------------------------- 8 Hikma 110ml
frag(bc="6290362160618", vendor=GO, title="Gulf Orchid Hikma Eau de Parfum 110ml", gender="Unisex", size="110", price="23.99", qty=1,
     pyr=[("Top", "Red Berries, Blackcurrant, Orange"), ("Heart", "Rose, Jasmine, Incense"), ("Base", "Oud, Amber, Vanilla")],
     family="Amber · Woody · Oriental", best_for="Evenings, gatherings and cooler months – autumn and winter",
     hook="A smoky, ambery rose – red berries and orange giving way to rose and incense over a warm base of oud and vanilla.",
     opening="Gulf Orchid Hikma Eau de Parfum 110ml is a unisex amber-woody fragrance with a fruity start and a resinous heart. "
             "It opens with red berries, blackcurrant and orange for a tart, juicy brightness. "
             "The heart turns smoky and floral as rose and jasmine meet incense. "
             "It settles on oud, amber and vanilla, a warm, rounded base that gives the scent its depth and staying power. "
             "As an eau de parfum, it is made to last through the evening.",
     love=[("Fruit meets smoke", "the berry opening and incense heart make an intriguing, layered contrast."),
           ("Warm oud base", "oud is softened by amber and vanilla for a smooth, easy-to-wear finish."),
           ("Generous 110ml", "a little more than the usual 100ml bottle."),
           ("For him or her", "a balanced unisex scent with both floral and woody sides.")],
     faqs=[("What does Hikma smell like?", "Juicy berries and orange at first, then a smoky rose and incense heart, finishing on warm oud, amber and vanilla."),
           ("Is the oud in Hikma strong?", "It is noticeable but rounded – amber and vanilla keep the base warm and smooth rather than sharp."),
           ("Is it suitable for the office?", "It leans towards evenings; for daytime or the office, use a light hand.")],
     note="EAN 6290362160618 = Superdrug (Lazeco marketplace, Hikma EDP, title 110ml; 'ambery-woody'; notes red berries, orange / rose, incense / amber, oud, vanilla). Full pyramid = Ferwer (Hikma EDP 110ml) + Parfumo (identical: red berries, blackcurrant, orange / jasmine, incense, rose / oud, vanilla, amber). "
          "Amber-woody = Superdrug + Ferwer; oriental-woody = Parfumo. 110ml = Superdrug title + Ferwer + Soghaat (Superdrug size selector shows 100ML). Unisex = supplier + all sources.",
     seo_t="Gulf Orchid Hikma Eau de Parfum 110ml – Unisex Amber Woody",
     seo_d="Shop Gulf Orchid Hikma 110ml Eau de Parfum, unisex. An amber-woody scent with red berries, smoky rose, incense and warm oud. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Fruity"], fr=["Oriental", "Woody", "Rose"], pname="Hikma Eau de Parfum", volume=V110)

# ---------------------------------------------------------------- 9 Maze 100ml (needs-review: notes not confirmed by 2 sources)
frag(bc="6290362164593", vendor=GO, title="Gulf Orchid Maze Eau de Parfum 100ml", gender="Unisex", size="100", price="30.49", qty=1,
     pyr=[], status="needs-review",
     family="Woody · Spicy · Sweet", best_for="Evenings and cooler days – autumn and winter",
     hook="A warm, woody-spicy scent with a sweet tobacco character – smooth, rich and easy to share.",
     opening="Gulf Orchid Maze Eau de Parfum 100ml is a unisex woody-spicy fragrance with a sweet, tobacco-tinged warmth. "
             "It opens with a lively spiciness that soon softens into a woody heart. "
             "As it dries down, the sweetness and tobacco come through, giving the scent a rounded, cosy depth. "
             "As an eau de parfum, it is made to last well on the skin.",
     love=[("Warm and spicy", "a comforting woody-spice character for cooler days."),
           ("Touch of tobacco", "a sweet tobacco nuance adds a smooth, grown-up feel."),
           ("Shareable", "a unisex scent that suits anyone who likes warm, woody fragrances."),
           ("Full 100ml", "a generous bottle at an accessible price.")],
     faqs=[("What kind of scent is Maze?", "A warm, woody-spicy eau de parfum with a sweet tobacco character."),
           ("Is Maze a heavy fragrance?", "It is warm and rich but not overpowering – a couple of sprays is enough for an evening."),
           ("Which season suits Maze?", "Its woody, spicy warmth is best in autumn and winter.")],
     note="NEEDS REVIEW: notes not confirmed by 2 sources and no online EAN match for 6290362164593. Notino UK (Maze EDP unisex 100ml, GFF00095) gives cardamom, pineapple, cinnamon / cedarwood, lavender, cypress / cedarwood, vanilla, tobacco (fruity, spicy, woody, fougère, gourmand); "
          "Cosmetify gives only accords woody, spicy, tobacco, sweet; Parfumo's 'Maze' entry looks corrupted (mixed with Mon Guerlain) – ignored. Description kept general (woody, spicy, sweet, tobacco = Notino + Cosmetify). "
          "EDP 100ml = Notino + Cosmetify. Cosmetify meta says men's; Notino unisex – supplier Unisex kept.",
     seo_t="Gulf Orchid Maze Eau de Parfum 100ml – Unisex Woody Spicy",
     seo_d="Shop Gulf Orchid Maze 100ml Eau de Parfum, unisex. A warm woody-spicy fragrance with a sweet tobacco character for cooler days. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy"], pname="Maze Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
