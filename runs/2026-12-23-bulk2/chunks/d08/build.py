import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
DG = "Dolce & Gabbana"

# ---------------------------------------------------------------- 1 Cuba Chic EDP 100ml
frag(bc="5425017736028", vendor="Cuba", title="Cuba Chic Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Orange, Lemon, Bergamot"), ("Heart", "Jasmine, Melon, Cinnamon"), ("Base", "Praline, Pomelo, Rose")],
     family="Fruity · Floral · Sweet", best_for="Casual days, the office and dates – spring and summer especially",
     hook="A sunny, playful fruity floral – zesty orange and bergamot, juicy melon and jasmine, and a sweet praline finish.",
     opening="Cuba Chic Eau de Parfum 100ml is a cheerful, easy-going women's fragrance from Cuba Paris, presented in the brand's distinctive cigar-shaped bottle. "
             "It opens bright and zesty with orange, lemon and bergamot. "
             "The heart turns softer and juicier, with melon and jasmine warmed by a pinch of cinnamon. "
             "It settles on a creamy, gourmand-leaning base of praline and rose, with pomelo keeping the sweetness light rather than heavy. "
             "As an eau de parfum, it gives a pleasant, comfortable presence through the day.",
     love=[("Fresh but sweet", "the citrus opening keeps it lively, while praline adds a soft, cosy sweetness on the skin."),
           ("Everyday easy", "an uncomplicated scent that suits work, weekends and casual evenings alike."),
           ("Big bottle, small price", "a generous 100ml eau de parfum that is easy to wear freely."),
           ("Fun to give", "a playful choice for a stocking filler or a little treat for a friend.")],
     faqs=[("Is Cuba Chic a sweet perfume?", "It is sweet in the dry-down thanks to praline, but the citrus and melon keep it fresh and fruity rather than sugary."),
           ("Which season does Cuba Chic suit best?", "Its bright citrus and juicy melon make it ideal for spring and summer days, though the creamy base also works in cooler weather."),
           ("Why is the bottle shaped like a cigar?", "The tube-like, cigar-inspired bottle is the signature design of the Cuba Paris range, which takes its inspiration from Havana.")],
     note="NEEDS REVIEW: Ferwer reports a 2023 EU safety warning on Cuba Chic EDP batches A5548, A6981 and A7865 (contained BMHCA/lilial, banned in EU/UK cosmetics) – please check the batch code on our stock before publishing. "
          "Notes = Ferwer + Scentverdict (identical pyramid); Notino UK lists the same notes untiered (+ honey). Fruity floral = Notino + perfume.com; sweet = Ferwer accords. EDP 100ml women = Ferwer + Scentverdict + Notino. "
          "Cigar bottle = brand range design (Ferwer/TJ Hughes on sister Cuba scents). Launch year 2018 (Ferwer + Scentverdict) not used in text. Women = supplier + sources. Title uses 'Cuba' as on existing store listings.",
     seo_t="Cuba Chic Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Cuba Chic 100ml Eau de Parfum for women. A playful, sweet fruity floral with orange, melon, jasmine and praline. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Citrus", "Jasmine"], pname="Cuba Chic Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 2 Cuba Touch EDP 100ml
frag(bc="5425039222998", vendor="Cuba", title="Cuba Touch Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Lemon, Bergamot, Aldehydes, Neroli"), ("Heart", "Iris, Jasmine, Rose"), ("Base", "Musk, Patchouli, Vetiver, Vanilla")],
     family="Floral · Woody · Musky", best_for="Evenings, dinners and special occasions – all year round",
     hook="A soft, powdery floral with polish – sparkling aldehydes and neroli, an iris and rose heart, and a musky patchouli base.",
     opening="Cuba Touch Eau de Parfum 100ml is an elegant, powdery floral fragrance for women from Cuba Paris, in the brand's cigar-shaped bottle. "
             "It opens with a clean, sparkling lift of lemon, bergamot and neroli, given a classic, airy feel by aldehydes. "
             "The heart is softly powdery, with iris layered over jasmine and rose. "
             "It dries down to a warm, sensual base of musk, patchouli and vetiver, rounded with a touch of vanilla. "
             "As an eau de parfum, it gives the floral bouquet a little extra depth for evenings out.",
     love=[("Classic, grown-up feel", "aldehydes and iris give it a refined, slightly retro elegance."),
           ("Soft skin finish", "musk and vanilla leave a gentle, warm trail rather than a loud one."),
           ("Dress-up ready", "a natural pick for dinners, parties and occasions when you want to feel polished."),
           ("Affordable luxury", "a full 100ml eau de parfum at a budget-friendly price.")],
     faqs=[("What does 'aldehydic' mean in Cuba Touch?", "Aldehydes give a bright, sparkling, almost soapy-clean lift at the start, the kind of effect found in many classic powdery florals."),
           ("Is Cuba Touch a powdery fragrance?", "Yes, softly. Iris in the heart gives it a smooth, powdery character, balanced by fresh citrus at the top and warm musk below."),
           ("Is it suitable for daytime too?", "It is described as ideal for evenings and special occasions, but a light application works well for the office or daytime events.")],
     note="Notes = Ferwer + Notino FR (agreed tiers: lemon, bergamot, aldehydes, neroli / iris, jasmine, rose / musk, patchouli, vetiver, vanilla); lily of the valley, amber, sandalwood (Ferwer only) and moss (Notino only) left out. "
          "perfume.com and FragranceX give different, vaguer pyramids. Floral woody musky = Ferwer; floral woody = Notino. Evening/special occasions = Ferwer. EDP 100ml women = Ferwer + Notino + perfume.com + FragranceX. "
          "Cigar bottle = Ferwer. Supplier name 'Cuba Paris Cuba Touch'; title uses 'Cuba' as on existing store listings. Women = supplier + sources.",
     seo_t="Cuba Touch Eau de Parfum 100ml – Women's Powdery Floral",
     seo_d="Shop Cuba Touch 100ml Eau de Parfum for women. An elegant powdery floral with aldehydes, iris, rose and soft musk. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky", "Powdery"], fr=["Floral", "Rose", "Jasmine", "Vanilla"], pname="Cuba Touch Eau de Parfum")

# ---------------------------------------------------------------- 3 Cuba Fierce EDT 100ml
frag(bc="5425039222844", vendor="Cuba", title="Cuba Fierce Eau de Toilette 100ml", gender="Men", size="100", price="16.99", qty=1,
     pyr=[("Top", "Grapefruit, Lemon, Mandarin"), ("Heart", "Elemi, Geranium, Lavender, Magnolia"), ("Base", "Leather, Musk, Patchouli, Tonka Bean, Woody Notes")],
     family="Aromatic · Woody · Citrus", best_for="Evenings out and smart occasions, also everyday wear – all year round",
     hook="A bold, confident aromatic woody scent – sharp grapefruit and lemon, lavender and resinous elemi, and a smooth leather-tonka base.",
     opening="Cuba Fierce Eau de Toilette 100ml is a bold aromatic woody fragrance for men from Cuba Paris, presented in the brand's cigar-shaped bottle. "
             "It opens with a bright, zesty burst of grapefruit, lemon and mandarin. "
             "The heart is classically masculine and aromatic, with lavender and geranium sharpened by resinous elemi and softened by a fresh touch of magnolia. "
             "It dries down to a warm base of leather, musk, patchouli, tonka bean and woods – this is where the 'Fierce' comes through, with a darker, more assertive edge beneath the citrus. "
             "As an eau de toilette, it is easy to wear and refresh through the day.",
     love=[("Fresh start, strong finish", "a lively citrus opening that settles into confident leather and woods."),
           ("Classic barbershop touch", "lavender and geranium give it a clean, well-groomed feel."),
           ("Day-to-night", "light enough for the office, with enough depth for an evening out."),
           ("Great-value gift", "a 100ml eau de toilette in an eye-catching cigar bottle.")],
     faqs=[("Is Cuba Fierce the same as Abercrombie & Fitch Fierce?", "No. Cuba Fierce is Cuba Paris's own men's eau de toilette – an aromatic woody scent with citrus, lavender, leather and tonka – and is not made by Abercrombie & Fitch."),
           ("What is elemi?", "Elemi is a resin with a fresh, slightly peppery-citrus aroma; in Cuba Fierce it adds a bright, resinous edge to the lavender heart."),
           ("How should I apply it for the best effect?", "Spray onto warm pulse points such as the wrists and inner elbows and let it dry naturally rather than rubbing it in.")],
     note="Notes = Ferwer + Scentverdict + Parfumo (grapefruit, lemon, mandarin/tangerine / elemi, geranium, lavender, magnolia / leather, musk, patchouli, tonka, woody notes); pink pepper (Parfumo) and rose hip (Scentverdict) left out. "
          "TJ Hughes gives accords only (aromatic, citrus, spicy / balsamic / woody, leather, musk) – consistent. Aromatic woody = Ferwer; citrus = Parfumo. Evening/formal = Ferwer + TJ Hughes; everyday = Scentverdict. "
          "Cigar bottle = TJ Hughes + Ferwer. Pulse-point tip = TJ Hughes. EDT 100ml men = TJ Hughes + Ferwer + Scentverdict. Title uses 'Cuba' as on existing listings. Men = supplier + sources.",
     seo_t="Cuba Fierce Eau de Toilette 100ml – Men's Aromatic Woody",
     seo_d="Shop Cuba Fierce 100ml Eau de Toilette for men. A bold aromatic woody scent with grapefruit, lavender, leather and tonka. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Citrus", "Leather"], fr=["Citrus", "Lavender", "Woody"], pname="Cuba Fierce Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Diesel Only The Brave Gift Set 125ml + 35ml
frag(bc="3614273587716", vendor="Diesel", title="Diesel Only The Brave Eau de Toilette 125ml Gift Set with 35ml Eau de Toilette", gender="Men", size="125", price="56.49", qty=5,
     pyr=[("Top", "Lemon, Mandarin"), ("Heart", "Coriander, Violet Leaf"), ("Base", "Cedar, Amber, Leather")],
     family="Citrus · Woody · Leather", best_for="Everyday wear and nights out all year round – and Christmas or birthday gifting",
     hook="Two bottles of Diesel's fearless signature – zesty lemon and mandarin, green violet leaf and a rugged leather-amber base.",
     opening="The Diesel Only The Brave Gift Set for men pairs a 125ml Only The Brave Eau de Toilette spray with a 35ml Eau de Toilette spray of the same scent. "
             "Only The Brave opens with a bright, zesty burst of lemon and mandarin. "
             "Coriander and green violet leaf give the heart a crisp, slightly spicy edge, while cedar adds structure. "
             "It dries down to warm amber and leather, giving the scent its tough, self-assured character – the 'brave' in the name, delivered as a fresh citrus that finishes strong. "
             "The larger bottle comes in Diesel's iconic fist-shaped flacon, with the 35ml spray ideal for the gym bag or travel.",
     extra_blocks=[("What's Inside", ul(["Diesel Only The Brave Eau de Toilette spray, 125ml",
                                         "Diesel Only The Brave Eau de Toilette spray, 35ml"]))],
     extra_specs=[("Set Contents", "2 pieces – 125ml EDT and 35ml EDT")],
     love=[("Home and away", "keep the 125ml bottle on the shelf and the 35ml spray in your bag, car or suitcase."),
           ("An icon of confidence", "the fist-shaped bottle is one of the most recognisable designs in men's fragrance."),
           ("Fresh with grit", "citrus brightness on top, leather and amber underneath – easy to wear yet distinctive."),
           ("Generous 160ml in total", "plenty of fragrance for daily wear, ready-boxed for gifting.")],
     faqs=[("What is in the Only The Brave gift set?", "Two Only The Brave Eau de Toilette sprays: a full-size 125ml bottle and a 35ml bottle of the same fragrance."),
           ("Is the 35ml bottle the same fragrance?", "Yes. Both bottles contain Only The Brave Eau de Toilette, so the smaller one is simply a handy size for travel or the gym."),
           ("Is Only The Brave a good gift for a younger man?", "Yes. Its fresh citrus-and-leather style and bold bottle make it a popular choice for men who want something confident but easy to wear.")],
     note="Set contents (125ml EDT + 35ml EDT) = supplier name + HotUKDeals (Lloyds Pharmacy deal) + LatestDeals (125ml + 35ml EDT, 160ml total). EAN 3614273587716 not found online (stockfile also lists 3614274673999) – contents from supplier name + deal pages. "
          "Notes = agreed across Lookfantastic (125ml + set pages), Sephora UK and The Perfume Shop: lemon, mandarin / coriander, violet (leaf) / amber, leather; cedar = LF heart vs TPS + Sephora base (placed in base). "
          "Styrax, benzoin, labdanum, rosemary only in some sources – left out. Citrus woody = LF + Sephora. Fist bottle = LF. Men = supplier + sources.",
     seo_t="Diesel Only The Brave Eau de Toilette 125ml Gift Set – Men's",
     seo_d="Shop the Diesel Only The Brave gift set for men: 125ml and 35ml Eau de Toilette. A citrus woody scent with leather and amber. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Leather"], fr=["Citrus", "Woody"], pname="Only The Brave Eau de Toilette Gift Set",
     volume="125ml / 4.2 fl oz + 35ml / 1.2 fl oz Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 DKNY Be Delicious Fresh Blossom Gift Set
frag(bc="0085715961198", vendor="DKNY", title="DKNY Be Delicious Fresh Blossom Eau de Parfum 100ml Gift Set with Body Mist and Pouch", gender="Women", size="100", price="48.99", qty=1,
     pyr=[("Top", "Grapefruit, Apricot, Cassis"), ("Heart", "Rose, Lily of the Valley, Jasmine")],
     family="Fruity · Floral", best_for="Daytime, spring outings and holidays – and a ready-made gift for her",
     hook="A light, airy burst of spring – grapefruit and apricot over a heart of rose, jasmine and lily of the valley, with a matching body mist and pouch.",
     opening="The DKNY Be Delicious Fresh Blossom Gift Set for women brings together a 100ml Fresh Blossom Eau de Parfum spray, a 125ml Fresh Blossom body mist and a DKNY pouch. "
             "Fresh Blossom opens with a juicy sparkle of grapefruit, apricot and cassis. "
             "Its heart is a soft, romantic bouquet of rose, lily of the valley and jasmine, giving the scent its fresh, blossoming feel. "
             "It settles into a gentle, woody finish that keeps the fruit and flowers light and airy. "
             "The body mist lets you refresh the scent through the day, and the eau de parfum comes in DKNY's iconic apple-shaped bottle.",
     extra_blocks=[("What's Inside", ul(["DKNY Be Delicious Fresh Blossom Eau de Parfum spray, 100ml",
                                         "DKNY Be Delicious Fresh Blossom body mist, 125ml",
                                         "DKNY pouch"]))],
     extra_specs=[("Set Contents", "3 pieces – 100ml EDP, 125ml body mist, pouch")],
     love=[("Layer and refresh", "mist on the lighter body spray between applications of the eau de parfum for a soft, all-day veil."),
           ("Spring in a bottle", "airy fruit and flowers that feel cheerful whatever the weather."),
           ("The famous apple", "Fresh Blossom comes in the apple-shaped bottle that has become a DKNY icon."),
           ("Bonus pouch", "a handy pouch for make-up or travel essentials, making it an easy all-in-one gift.")],
     faqs=[("What is in the Fresh Blossom gift set?", "A 100ml Be Delicious Fresh Blossom Eau de Parfum spray, a 125ml Fresh Blossom body mist and a DKNY pouch."),
           ("How is the body mist different from the eau de parfum?", "The body mist is a lighter, more refreshing version of the scent, ideal for spritzing generously over the body or topping up during the day; the eau de parfum is more concentrated."),
           ("Is Fresh Blossom a summer fragrance?", "It is light, fruity and floral, so it shines in spring and summer, but its soft character makes it easy to wear all year.")],
     note="EAN 0085715961198 = Xpressions UAE (SKU 085715961198, EDP 100ml + body mist 125ml + pouch) + eBay listing title (not opened – rate limited). Contents = Xpressions + Inish Pharmacy IE + Flannels/Sports Direct titles + supplier name. "
          "Top/heart = Beauty Bay + Inish + Xpressions (identical). Base disputed (red apple + woody notes = Beauty Bay + Inish; musk + blonde woods = Xpressions) – base tier left out, text says 'woody finish' (all agree on woods). "
          "Fruity floral = Beauty Bay + Inish. Apple-shaped bottle = Inish + range design. Women = supplier + sources.",
     seo_t="DKNY Be Delicious Fresh Blossom Eau de Parfum 100ml Gift Set – Women's",
     seo_d="Shop the DKNY Be Delicious Fresh Blossom gift set: 100ml Eau de Parfum, 125ml body mist and pouch. An airy fruity floral with apricot, rose and jasmine.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Rose", "Jasmine"], pname="Be Delicious Fresh Blossom Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz Eau de Parfum + 125ml Body Mist")

# ---------------------------------------------------------------- 6 Dolce Shine EDP 75ml
frag(bc="3423473005353", vendor=DG, title="Dolce & Gabbana Dolce Shine Eau de Parfum 75ml", gender="Women", size="75", price="53.99", qty=1,
     pyr=[("Top", "Mango, Grapefruit, Quince"), ("Heart", "Jasmine, Orange Blossom"), ("Base", "Blonde Woods, Sandalwood, Musk")],
     family="Fruity · Floral · Musky", best_for="Sunny days, weekends and holidays – spring and summer especially",
     hook="A radiant, sun-kissed fruity floral – luscious mango and grapefruit, airy jasmine and a soft blonde-wood glow.",
     opening="Dolce & Gabbana Dolce Shine Eau de Parfum 75ml is a joyful, fruity floral fragrance for women, inspired by springtime on Italy's Amalfi Coast. "
             "It opens with luscious mango, zesty grapefruit and a fresh touch of quince. "
             "The heart is light and airy, with jasmine and orange blossom bringing a bright, sunny floral feel. "
             "It dries down to a supple base of blonde woods, sandalwood and musk – the 'Shine' in the name, a warm, glowing finish like sunlight on skin. "
             "As an eau de parfum, it keeps that radiance with you through the day.",
     love=[("Pure Mediterranean sunshine", "a cheerful, uplifting scent that captures the mood of an Italian spring."),
           ("Fruity without being sugary", "mango and grapefruit are juicy and fresh, balanced by clean, airy florals."),
           ("A bottle to display", "the soft yellow Dolce flacon with its sculpted flower cap and grosgrain ribbon."),
           ("A happy gift", "a bright, easy-to-love choice for birthdays and summer celebrations.")],
     faqs=[("How is Dolce Shine different from the original Dolce?", "The original Dolce is a soft, white floral; Dolce Shine is brighter and fruitier, with mango and grapefruit over jasmine and a warm blonde-wood base."),
           ("Is Dolce Shine good for summer?", "Yes. Its juicy mango, citrus and sunny florals make it ideal for warm days, holidays and spring weekends."),
           ("What does the Dolce Shine bottle look like?", "It comes in the signature Dolce flacon in a soft, sunny yellow, with a sculpted flower cap and a grosgrain ribbon at the neck.")],
     note="EAN 8057971180042 (also in stockfile) = D&G UAE site (Dolce Shine EDP 75ml, URL code) + Superdrug marketplace (EDP 75ml); supplier EAN 3423473005353 not found online. "
          "Notes = Superdrug + Dillard's agree on mango, grapefruit, quince / jasmine, orange blossom / sandalwood, musk; blonde woods = Dillard's + Next; D&G key notes mango, tiaré, orange blossom, sandalwood. Salty accord, cedar, amber, vanilla only in one source – left out. "
          "Fruity floral = D&G + Superdrug + Next + Dillard's. Amalfi spring inspiration = Superdrug + Next + D&G (winter into spring). Yellow bottle, floral cap = D&G + Next + Superdrug; ribbon = D&G. "
          "Parfumo page returned nonsense notes – not used. Women = supplier + sources.",
     seo_t="Dolce & Gabbana Dolce Shine Eau de Parfum 75ml – Women's Fruity Floral",
     seo_d="Shop Dolce & Gabbana Dolce Shine 75ml Eau de Parfum for women. A sunny fruity floral with mango, grapefruit, jasmine and blonde woods. Free UK delivery.",
     of=["Fruity", "Floral", "Musky"], fr=["Fruity", "Floral", "Jasmine", "Citrus"], pname="Dolce Shine Eau de Parfum")

# ---------------------------------------------------------------- 7 K EDP 200ml
frag(bc="8057971183937", vendor=DG, title="Dolce & Gabbana K Eau de Parfum 200ml", gender="Men", size="200", price="78.99", qty=4,
     pyr=[("Top", "Lemon, Blood Orange, Cardamom, Juniper"), ("Heart", "Geranium, Clary Sage, Lavender, Fig Nectar"), ("Base", "Cedar, Patchouli, Vetiver, Cypriol")],
     family="Woody · Aromatic · Spicy", best_for="Everyday signature wear, the office and evenings – all year round",
     hook="A regal, aromatic woody scent – blood orange and cardamom, lavender and fig nectar, and a deep cedar-vetiver base.",
     opening="Dolce & Gabbana K Eau de Parfum 200ml is a more intense take on K by Dolce & Gabbana for men, inspired by the rolling hills of Tuscany and dedicated to a man who chooses his own destiny. "
             "It opens with citrus and spice: lemon, blood orange, cardamom and juniper. "
             "The heart is herbal and aromatic, with geranium, clary sage and lavender softened by a juicy fig nectar. "
             "It dries down to an earthy, woody base of cedar, patchouli, vetiver and cypriol, giving the eau de parfum more depth and staying power than the original eau de toilette. "
             "This 200ml size is ideal for anyone who wears K every day.",
     love=[("Built to last", "the eau de parfum concentration and woody base give K a richer, longer-lasting trail."),
           ("Fresh meets earthy", "bright citrus and herbs on top, grounded by vetiver and patchouli."),
           ("Crowned bottle", "the geometric K flacon in deep regal blue, topped with a silver crown and lapis-blue dome."),
           ("Best value size", "a generous 200ml bottle for a signature scent you reach for daily.")],
     faqs=[("How is K Eau de Parfum different from K Eau de Toilette?", "The eau de parfum is described by Dolce & Gabbana as a more intense version of the eau de toilette, with a deeper, earthier woody base of patchouli, vetiver and cedar."),
           ("Is K Eau de Parfum suitable for the office?", "Yes. Its fresh citrus and aromatic lavender make it smart and versatile; apply lightly for daytime and a little more for the evening."),
           ("Why choose the 200ml size?", "It is a generous bottle for anyone who wears K as their everyday fragrance, so you can spray freely without restocking often.")],
     note="EAN 8057971183937 not found on retailer pages; 200ml EDP = JustMyLook + McGrocer titles. Notes = JustMyLook + Lookfantastic (blood orange, cardamom, juniper / geranium, sage, lavender/lavandin, fig nectar / cedar, patchouli, vetiver, cypriol = nagarmotha); "
          "lemon = D&G UK + JustMyLook (LF 'sparkling citrus'); pimento (JML only) left out; 'Sicilian' left out. Woody aromatic = D&G (woody aromatic fruity) + JML + LF (aromatic spicy woody). "
          "Tuscany inspiration + 'more intense than EDT' + regal blue bottle, silver crown, lapis dome = D&G UK site; blue bottle + silver crown = LF. Men = supplier + sources.",
     seo_t="Dolce & Gabbana K Eau de Parfum 200ml – Men's Woody Aromatic",
     seo_d="Shop Dolce & Gabbana K 200ml Eau de Parfum for men. A woody aromatic scent with blood orange, lavender, fig and vetiver. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Spicy"], fr=["Woody", "Citrus", "Lavender", "Spicy"], pname="K by Dolce & Gabbana Eau de Parfum")

# ---------------------------------------------------------------- 8 Light Blue Capri In Love EDP 100ml
frag(bc="8054754407235", vendor=DG, title="Dolce & Gabbana Light Blue Capri In Love Eau de Parfum 100ml", gender="Women", size="100", price="65.99", qty=5,
     pyr=[("Top", "Jasmine Tea"), ("Heart", "Green Apple"), ("Base", "Longoza")],
     family="Floral · Fruity · Fresh", best_for="Summer days, holidays and daytime wear – spring and summer especially",
     hook="A bright, summery love letter to Capri – delicate jasmine tea, crisp green apple and a spicy-floral longoza finish.",
     opening="Dolce & Gabbana Light Blue Capri In Love Eau de Parfum 100ml is a fresh, sunlit women's fragrance in the Light Blue family, inspired by the island of Capri. "
             "It opens with delicate jasmine tea, light and gently floral. "
             "The heart brings a crisp, juicy green apple – a nod to the original Light Blue's famous apple freshness. "
             "It dries down on longoza, a spicy, softly floral note that gives the scent its warm, alluring finish – the 'in love' part of the story, a summery romance that lingers. "
             "As an eau de parfum, it carries a little more depth than the classic Light Blue eau de toilette.",
     love=[("Light Blue, reimagined", "the crisp apple freshness of the original, made softer and more romantic with jasmine tea."),
           ("Distinctive finish", "longoza is an unusual, spicy-floral note that sets this apart from typical summer scents."),
           ("Capri-inspired bottle", "a sinuous bottle with an enamelled cap decorated in blue majolica motifs."),
           ("Holiday mood", "a perfect suitcase scent for sunny breaks and summer evenings.")],
     faqs=[("What is longoza?", "Longoza is a flower whose scent is described as warm and spicy; in Capri In Love it forms the base, giving a softly spicy floral finish."),
           ("How does it compare with the original Light Blue?", "Both share a crisp green apple freshness, but Capri In Love adds jasmine tea and a spicy longoza base for a softer, more romantic character, and it is an eau de parfum."),
           ("Is there a men's version?", "Yes, Dolce & Gabbana also makes Light Blue Capri In Love Pour Homme; this listing is the women's eau de parfum.")],
     note="Notes = Harrods + Sephora UK (identical: jasmine tea / green apple / longoza, spicy). EDP 100ml = Harrods + Sephora UK + Lookfantastic title. EAN 8054754407235 not found on retailer pages. "
          "Floral = Harrods; fresh, bright = Sephora UK; fruity from green apple (our interpretation). Capri inspiration + majolica bottle = Sephora UK. Pour Homme version exists = Harrods + LF. "
          "Perfumer Emilie Coppermann = Sephora UK only – left out. Original Light Blue apple comparison = general brand knowledge (Light Blue EDT notes include green apple). Women = supplier + sources.",
     seo_t="Dolce & Gabbana Light Blue Capri In Love Eau de Parfum 100ml – Women",
     seo_d="Shop Dolce & Gabbana Light Blue Capri In Love 100ml Eau de Parfum for women. A fresh summery floral with jasmine tea, crisp green apple and spicy longoza.",
     of=["Floral", "Fruity", "Fresh"], fr=["Floral", "Fruity", "Fresh", "Jasmine"], pname="Light Blue Capri In Love Eau de Parfum")

# ---------------------------------------------------------------- 9 Q EDP 100ml
frag(bc="8057971183661", vendor=DG, title="Dolce & Gabbana Q Eau de Parfum 100ml", gender="Women", size="100", price="55.49", qty=3,
     pyr=[("Top", "Lemon, Red Orange, Jasmine"), ("Heart", "Cherry, Heliotrope"), ("Base", "Cedarwood, Crystal Musk, Soft Musk")],
     family="Fruity · Floral · Woody", best_for="Day-to-evening wear, dates and celebrations – all year round",
     hook="A bold, sparkling fruity scent – zesty lemon and red orange, a heart of cherry and creamy heliotrope, and a cedarwood-musk base.",
     opening="Dolce & Gabbana Q Eau de Parfum 100ml is a refined yet bold fruity fragrance for women, the 'queen' companion to K by Dolce & Gabbana. "
             "It opens with a fresh, sparkling burst of lemon and red orange, lifted by delicate jasmine petals. "
             "At the heart, juicy cherry is softened by creamy heliotrope, giving the scent its sensual, slightly gourmand character. "
             "It settles on a strong woody base of cedarwood with crystal and soft musks. "
             "As an eau de parfum, it is made to leave a confident, lasting impression.",
     love=[("Fruity with backbone", "bright citrus and cherry over a strong cedarwood base, so it never feels too sweet."),
           ("Regal bottle", "a heavy glass flacon in a cherry-red tone, crowned with a gold cap."),
           ("Versatile", "fresh enough for the day, sensual enough for evenings out."),
           ("A statement gift", "a beautiful choice for someone who loves confident, modern fragrances.")],
     faqs=[("What does Q by Dolce & Gabbana smell like?", "Fresh and fruity at first with lemon and red orange, then a juicy cherry and creamy heliotrope heart, finishing on clean woods and musk."),
           ("Is Q the same as Q Eau de Parfum Intense?", "No. This is the original Q Eau de Parfum; the Intense is a separate, richer version."),
           ("Is Q a sweet fragrance?", "It has a juicy cherry sweetness, but the citrus opening and woody cedarwood base keep it fresh and balanced.")],
     note="Notes = Harrods + Sephora US (identical pyramid; 'Sicilian' left out of lemon). Cherry-red bottle with gold crown = Sephora US. Fruity with woody base = Sephora + D&G duo set page. "
          "EDP 100ml = Harrods + Sephora (3.4oz) + Lookfantastic title. EAN 8057971183661 not found on retailer pages. Q as companion to K = brand range naming (K/Q) – general. "
          "Store already has Q Parfum 100ml and Q EDP Intense 100ml (different products). Women = supplier + sources.",
     seo_t="Dolce & Gabbana Q Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Dolce & Gabbana Q 100ml Eau de Parfum for women. A bold fruity scent with lemon, red orange, cherry, heliotrope and cedarwood. Free UK delivery.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Citrus", "Woody", "Floral"], pname="Q by Dolce & Gabbana Eau de Parfum")

# ---------------------------------------------------------------- 10 Q EDP Gift Set 100ml + 10ml
frag(bc="8057971185481", vendor=DG, title="Dolce & Gabbana Q Eau de Parfum 100ml Gift Set with 10ml Travel Spray", gender="Unisex", size="100", price="59.49", qty=1,
     pyr=[("Top", "Lemon, Red Orange, Jasmine"), ("Heart", "Cherry, Heliotrope"), ("Base", "Cedarwood, Musk")],
     family="Fruity · Floral · Woody", best_for="Gifting, travel and everyday wear – all year round",
     hook="Q by Dolce & Gabbana at home and on the go – a full-size eau de parfum of citrus, cherry and cedarwood, plus a 10ml travel spray.",
     opening="The Dolce & Gabbana Q Eau de Parfum Gift Set pairs a 100ml Q Eau de Parfum spray with a 10ml Q travel spray, presented here as a unisex gift set. "
             "Q opens bright and sparkling with lemon and red orange, touched with jasmine. "
             "Its heart is juicy cherry wrapped in creamy heliotrope, bringing warmth and a hint of sweetness. "
             "It dries down to a confident woody base of cedarwood and musk. "
             "The 10ml spray means you can top up wherever you go without carrying the full bottle.",
     extra_blocks=[("What's Inside", ul(["Dolce & Gabbana Q Eau de Parfum spray, 100ml",
                                         "Dolce & Gabbana Q Eau de Parfum travel spray, 10ml"]))],
     extra_specs=[("Set Contents", "2 pieces – 100ml EDP and 10ml EDP travel spray")],
     love=[("Two sizes, one scent", "the full 100ml bottle for the dressing table and a 10ml spray for your bag."),
           ("Bold and polished", "fruity cherry and citrus grounded by cedarwood for a strong, modern signature."),
           ("Crown-topped bottle", "Q's cherry-red flacon with its gold crown cap looks striking on display."),
           ("Gift-ready", "a boxed set that makes an impressive present for Christmas or a birthday.")],
     faqs=[("What is in the Q gift set?", "A 100ml Q by Dolce & Gabbana Eau de Parfum spray and a 10ml Q Eau de Parfum travel spray."),
           ("Can I take the 10ml spray on a flight?", "At 10ml it is well under the usual 100ml limit for liquids in hand luggage, so it is a convenient size for travel – just pack it in your clear liquids bag."),
           ("Who is Q designed for?", "Dolce & Gabbana markets Q mainly as a women's fragrance, but its fruity-woody character can be enjoyed by anyone who likes bold, sparkling scents.")],
     note="NEEDS REVIEW: supplier gender is Unisex (kept as the brief requires), but D&G and retailers market Q as a women's fragrance (JustMyLook 'female'; the Q EDP 100ml item in this run is Women) – please confirm gender. "
          "Contents 100ml EDP + 10ml travel spray = JustMyLook (Q For Her EDP gift set 100ml) + Cosmetify title + supplier name; D&G site also sells a 50ml + 10ml duo (different size). EANs 8057971185481 / 8057971185528 not found online. "
          "Notes = Harrods + Sephora US (Q EDP; base trimmed to cedarwood + musk) + JustMyLook set (jasmine, lemon, blood orange, heliotrope, cherry, cedarwood, musk). Bottle = Sephora US. "
          "Flight FAQ = general 100ml cabin-liquids rule.",
     seo_t="Dolce & Gabbana Q Eau de Parfum 100ml Gift Set with 10ml Travel Spray",
     seo_d="Shop the Dolce & Gabbana Q gift set: 100ml Eau de Parfum and 10ml travel spray. A bold fruity scent with cherry and cedarwood. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Citrus", "Woody"], pname="Q by Dolce & Gabbana Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz + 10ml / 0.3 fl oz Eau de Parfum", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d08")
