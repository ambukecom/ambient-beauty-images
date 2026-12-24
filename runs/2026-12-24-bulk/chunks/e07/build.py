import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
V = "Orchid"
MAKER = (" Maker: sources name only the brand 'Orchid' (no manufacturer stated); Elation EANs use the French 353 GS1 prefix, Orchid 6291105 EANs a UAE prefix – "
         "not confirmed as Gulf Orchid, vendor kept as 'Orchid' per run instruction.")

def frag(**k):
    k["note"] = k["note"] + MAKER + AW
    FS(bc=k.pop("bc"), vendor=V, size="100", qty=5, **k)

# ---------------------------------------------------------------- 1 Elation Ambit (Men)
frag(bc="3534886893120", title="Orchid Elation Collection Ambit Eau de Parfum 100ml", gender="Men", price="21.99",
     pyr=[("Top", "Bergamot, Pink Pepper, Grapefruit"), ("Heart", "Lavender, Geranium, Clary Sage"), ("Base", "Vetiver, Cedarwood, Amber")],
     family="Aromatic · Woody · Spicy", best_for="Daytime to evening wear – office, weekends and dinners, all year round",
     hook="A polished aromatic scent for men – sparkling bergamot and pink pepper over lavender, settling into vetiver and cedarwood.",
     opening="Orchid Elation Collection Ambit Eau de Parfum 100ml is a bold yet refined men's fragrance from Orchid's Elation Collection. "
             "It opens bright and lively, with citrus freshness sharpened by a peppery spark. "
             "As it settles, a clean, aromatic heart of lavender, geranium and clary sage gives it a well-groomed, barbershop-style character. "
             "The dry-down turns warm and woody, with vetiver, cedarwood and amber adding depth without becoming heavy. "
             "As an eau de parfum, it is made to last comfortably through the day.",
     love=[("Day-to-night versatility", "fresh enough for the office, warm enough for an evening out."),
           ("Clean and confident", "the aromatic heart keeps it smart and approachable rather than overpowering."),
           ("Great value 100ml", "a generous bottle for anyone who wants an everyday signature scent."),
           ("Easy gift for him", "a crowd-pleasing aromatic-woody style that suits most tastes.")],
     faqs=[("What kind of scent is Ambit?", "An aromatic woody fragrance: citrus and pepper at first, a lavender-and-herb heart, then a warm cedarwood and vetiver base."),
           ("Is Ambit suitable for the office?", "Yes. Its fresh opening and clean aromatic heart make it easy to wear at work without being loud."),
           ("How does Ambit differ from the other Elation Collection men's scents?", "Ambit is the aromatic, lavender-led option of the line; Harvey and Lazuli are described as fresher woody and citrus-woody styles.")],
     note="EAN 3534886893120 = Welzo (Elation Collection Pour Homme 100ml, GTIN 3534886893120). EDP 100ml men = TJ Hughes + Rackhams + Welzo + Splash. "
          "Notes = TJ Hughes + Rackhams (identical pyramid: bergamot, pink pepper, grapefruit / lavender, geranium, clary sage / vetiver, cedarwood, amber; possibly shared supplier copy). "
          "Conflicts: Splash Kuwait lists citrus, spice, blackcurrant, pear / rose, jasmine / woods, vanilla, musk; Welzo lists bergamot, mandarin / orchid, lavender / sandalwood, amber (overlap bergamot, lavender, amber). "
          "Majority used. Men = supplier + sources.",
     seo_t="Orchid Elation Collection Ambit Eau de Parfum 100ml – Men's Aromatic",
     seo_d="Shop Orchid Elation Collection Ambit 100ml Eau de Parfum for men. Aromatic woody with bergamot, lavender and cedarwood. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Spicy"], fr=["Citrus", "Lavender", "Woody"], pname="Elation Collection Ambit Eau de Parfum")

# ---------------------------------------------------------------- 2 Elation Dion (Women) – general
frag(bc="3534886893144", title="Orchid Elation Collection Dion Eau de Parfum 100ml", gender="Women", price="21.99", pyr=[],
     family="Floral · Fresh", best_for="Everyday wear, from daytime plans to relaxed evenings – spring and summer especially",
     hook="A radiant, modern floral for women – fresh and clean, with a soft, feminine glow.",
     opening="Orchid Elation Collection Dion Eau de Parfum 100ml is a women's fragrance from Orchid's Elation Collection, made for easy everyday wear that also carries into the evening. "
             "It opens light and fresh, with a juicy, fruity brightness. "
             "The heart is softly floral and clean, giving it a graceful, feminine character. "
             "It settles into a warm, gentle skin-scent finish that keeps the florals smooth rather than sharp. "
             "As an eau de parfum, it offers good presence and staying power for its style.",
     love=[("Fresh and feminine", "a clean floral that feels light and pretty from the first spray."),
           ("Works around the clock", "subtle enough for daytime, polished enough for dinner plans."),
           ("Easy to wear", "a balanced, non-intrusive scent that suits floral lovers who prefer soft over heavy."),
           ("Thoughtful little gift", "an affordable 100ml bottle that is easy to give.")],
     faqs=[("What does Dion smell like?", "A fresh, modern floral: bright and lightly fruity at first, softly floral at heart, with a warm, gentle finish."),
           ("Is Dion a heavy perfume?", "No. It is described as fresh and clean, so it suits everyday wear and warmer days."),
           ("Is Dion part of a range?", "Yes, it belongs to Orchid's Elation Collection, alongside the women's scents Eloise and Forever.")],
     note="NEEDS REVIEW: no named notes pyramid confirmed. Rackhams: juicy fruits, light citrus / delicate florals / musk, amber with gourmand nuances; Cosmetify: floral, woody, fresh (no tiers). "
          "Floral + fresh = Rackhams + Cosmetify. EDP 100ml women = Rackhams + Cosmetify + Welzo (Elation Pour Femme variants Forever/Dion/Eloise). "
          "No source shows EAN 3534886893144. Women = supplier + sources.",
     seo_t="Orchid Elation Collection Dion Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Elation Collection Dion 100ml Eau de Parfum for women. A radiant, fresh modern floral for everyday wear. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Elation Collection Dion Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 3 Elation Eloise (Women) – general
frag(bc="3534886893151", title="Orchid Elation Collection Eloise Eau de Parfum 100ml", gender="Women", price="21.99", pyr=[],
     family="Floral · Woody", best_for="Everyday wear and special occasions, all year round",
     hook="An elegant floral-woody scent for women – soft, graceful and quietly feminine.",
     opening="Orchid Elation Collection Eloise Eau de Parfum 100ml is a women's fragrance from Orchid's Elation Collection with a gentle floral-woody character. "
             "It is built around a soft floral impression that feels elegant and refined rather than bold. "
             "As it wears, a smooth woody undertone gives the florals a little warmth and structure. "
             "The result is a soft trail that stays close and polished without overpowering. "
             "As an eau de parfum, it is made for comfortable, lasting wear.",
     love=[("Soft, elegant trail", "a refined floral-woody scent that never shouts."),
           ("From desk to dinner", "understated enough for every day, graceful enough for occasions."),
           ("Generous bottle", "100ml of eau de parfum at an easy price."),
           ("Gentle gifting choice", "a safe, feminine pick for someone who likes soft florals.")],
     faqs=[("What type of fragrance is Eloise?", "A soft floral-woody women's scent: florals at its core with a light, warm woody undertone."),
           ("Is Eloise strong?", "It is described as having a soft trail that doesn't overpower, so it suits people who prefer subtle fragrances."),
           ("How is Eloise different from Dion?", "Dion is the fresher, brighter floral of the collection, while Eloise leans softer and slightly woodier.")],
     note="NEEDS REVIEW: no notes pyramid found from any source. Floral-woody, feminine, soft trail = Cosmetify; floral = Welzo (Elation Pour Femme, Eloise variant). "
          "Centrepoint Bahrain files 'Orchid Eloise Collection EDP' under Men – supplier gender Women kept. No source shows EAN 3534886893151. EDP 100ml = Cosmetify + Welzo.",
     seo_t="Orchid Elation Collection Eloise Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Elation Collection Eloise 100ml Eau de Parfum for women. A soft, elegant floral woody scent for every day. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody"], pname="Elation Collection Eloise Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 4 Elation Forever (Women) – partial pyramid
frag(bc="3534886893137", title="Orchid Elation Collection Forever Eau de Parfum 100ml", gender="Women", price="21.99",
     pyr=[("Heart", "Jasmine"), ("Base", "Sandalwood, Vanilla")],
     family="Floral · Woody · Sweet", best_for="Daytime and evening wear, all year round – a romantic choice for date nights",
     hook="A romantic orchid-led bouquet – luminous jasmine resting on creamy sandalwood and vanilla.",
     opening="Orchid Elation Collection Forever Eau de Parfum 100ml is a feminine women's fragrance from Orchid's Elation Collection, centred on an orchid floral bouquet. "
             "It opens with a fresh, floral lift in which the orchid character is clear from the start. "
             "Jasmine forms the heart, giving the scent a rich, romantic floral feel. "
             "It dries down to a smooth, comforting base of sandalwood and vanilla that adds softness and a gentle sweetness. "
             "As an eau de parfum, it wears with good presence from day into evening.",
     love=[("True to the name", "an orchid-centred floral that feels romantic and timeless."),
           ("Creamy finish", "sandalwood and vanilla give it a soft, cosy warmth on the skin."),
           ("Day or night", "pretty enough for daytime, rich enough for an evening out."),
           ("Lovely to give", "a feminine floral that makes an easy present.")],
     faqs=[("Is Forever a floral perfume?", "Yes. It is an orchid-led floral with jasmine at its heart and a warm sandalwood-vanilla base."),
           ("Is Forever sweet?", "Gently. The vanilla in the base adds a soft sweetness, balanced by creamy sandalwood rather than sugary notes."),
           ("Which Elation scent is the richest for women?", "Of the three women's Elation scents, Forever is the warmest and creamiest; Dion is fresher and Eloise softer.")],
     note="EAN 3534886893137 = Welzo (Elation Pour Femme 100ml, GTIN 3534886893137, Forever variant). Notes: Welzo = orchid petals / jasmine, rose / sandalwood, vanilla; "
          "Clear Chemist = fruity citrus / orchid, jasmine, ylang-ylang / vanilla, sandalwood, musk. Only agreed tiers shown (heart jasmine; base sandalwood, vanilla); orchid agreed but tier differs (top vs heart), so mentioned in text only. "
          "EDP 100ml women = Welzo + Clear Chemist + Cosmetify. Splash Bahrain files 'Orchid Forever EDP' as unisex – supplier gender Women kept.",
     seo_t="Orchid Elation Collection Forever Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Elation Collection Forever 100ml Eau de Parfum for women. Orchid floral with jasmine, sandalwood and vanilla. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Jasmine", "Sandalwood", "Vanilla"], pname="Elation Collection Forever Eau de Parfum")

# ---------------------------------------------------------------- 5 Elation Harvey (Men) – general
frag(bc="3534886893113", title="Orchid Elation Collection Harvey Eau de Parfum 100ml", gender="Men", price="21.99", pyr=[],
     family="Woody · Fresh", best_for="The office and evenings out – a versatile year-round men's scent",
     hook="A modern, refreshing woody scent for men – fresh on top, warm and sensual underneath.",
     opening="Orchid Elation Collection Harvey Eau de Parfum 100ml is a men's fragrance from Orchid's Elation Collection that balances fresh and sensual sides. "
             "It opens with a refreshing, invigorating feel that keeps it modern and wearable. "
             "As it develops, warm woods come through and give the scent body. "
             "The finish is smooth and grounded, adding a sensual warmth that lasts. "
             "As an eau de parfum, it is designed for staying power through a working day or a night out.",
     love=[("Fresh meets warm", "a contemporary balance of refreshing and sensual woody tones."),
           ("Office to evening", "smart enough for work, warm enough for after hours."),
           ("Big bottle, small price", "100ml of eau de parfum for everyday wear."),
           ("Gift-ready", "an easy, versatile choice for men who like woody scents.")],
     faqs=[("What does Harvey smell like?", "A fresh, modern woody fragrance: an invigorating start that warms into smooth woods with a sensual finish."),
           ("Is Harvey good for work?", "Yes. It is described as suitable for the office as well as evenings, with lasting but balanced wear."),
           ("Is Harvey a sweet fragrance?", "No – it is positioned as a fresh-woody scent rather than a sweet or gourmand one.")],
     note="NEEDS REVIEW: notes not confirmed by 2 sources. Splash Kuwait: fresh spices, citrus / aromatic herbs, warm woods / musk, amber, smoke (woody spicy); Cosmetify: floral, woody, fresh; "
          "Welzo Pour Homme page (Harvey variant) notes are generic for the line. Woody + fresh = Splash + Cosmetify; office/evening + lasting = Cosmetify. "
          "Splash spec says Unisex, description says men's – supplier gender Men kept. No source shows EAN 3534886893113.",
     seo_t="Orchid Elation Collection Harvey Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Orchid Elation Collection Harvey 100ml Eau de Parfum for men. A modern fresh woody scent for the office and evenings. Free UK delivery over £40.",
     of=["Woody", "Fresh"], fr=["Woody", "Fresh"], pname="Elation Collection Harvey Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 6 Elation Lazuli (Men) – general
frag(bc="3534886893106", title="Orchid Elation Collection Lazuli Eau de Parfum 100ml", gender="Men", price="21.99", pyr=[],
     family="Citrus · Aromatic · Woody", best_for="Day and evening wear – especially spring and summer",
     hook="A crisp, earthy men's scent – citrus freshness and aromatic herbs over smooth woods and amber.",
     opening="Orchid Elation Collection Lazuli Eau de Parfum 100ml is a men's fragrance from Orchid's Elation Collection, combining fresh citrus, aromatic herbs and woody accords. "
             "It opens crisp and cool, with a citrus brightness that feels clean and energising. "
             "The heart turns herbal and aromatic, giving it a more natural, earthy feel. "
             "It dries down to smooth woods and a warm touch of amber for a grounded, lasting finish. "
             "As an eau de parfum, it is made for dependable wear from morning to evening.",
     love=[("Crisp and clean", "a citrus-fresh opening that feels instantly uplifting."),
           ("Earthy character", "aromatic, woody depth keeps it masculine and grown-up."),
           ("All-day versatility", "elegant enough for evenings, easy enough for every day."),
           ("Great for gifting", "a fresh, safe choice for men who prefer clean scents.")],
     faqs=[("What does Lazuli smell like?", "Fresh and earthy: crisp citrus and cool aromatics first, then herbal notes, finishing on smooth woods and amber."),
           ("Is Lazuli good for summer?", "Yes. Its citrus and aromatic freshness suit warmer weather, while the woody base keeps it going into the evening."),
           ("Is this the same as Armani Bleu Lazuli or Al Wataniah Lazuli?", "No. This is Orchid's own Lazuli from the Elation Collection, a separate fragrance.")],
     note="NEEDS REVIEW: tiered notes differ between sources. TJ Hughes: crisp citrus, cool aromatics / herbal, spicy / woods, amber, musk (no named ingredients); "
          "Splash UAE: citrus, mandarin, lemon, lavender, rosemary etc. / lily of the valley, rose, neroli, jasmine / tonka, vanilla, amber, ambrette; Cosmetify: citrus, floral, woody, fresh. "
          "Citrus top + amber base + woody = TJ Hughes + Splash; only general wording used. EDP 100ml men = TJ Hughes + Splash + Cosmetify. No source shows EAN 3534886893106. "
          "Not the Al Wataniah Lazuli already in store (different brand).",
     seo_t="Orchid Elation Collection Lazuli Eau de Parfum 100ml – Men's Citrus",
     seo_d="Shop Orchid Elation Collection Lazuli 100ml Eau de Parfum for men. Fresh citrus, aromatic herbs and smooth woods with amber. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Woody"], fr=["Citrus", "Woody", "Fresh"], pname="Elation Collection Lazuli Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 7 Elegant (Women) – general
frag(bc="6291105874052", title="Orchid Elegant Eau de Parfum 100ml", gender="Women", price="25.49", pyr=[],
     family="Floral · Musky", best_for="Everyday wear and special events – from daytime into the evening",
     hook="A graceful floral for women – orchid and jasmine softened by a smooth, musky finish.",
     opening="Orchid Elegant Eau de Parfum 100ml is a women's fragrance from Orchid with a soft, refined floral character. "
             "Orchid and jasmine are at its core, giving it a feminine, gently luminous bouquet. "
             "As it settles, a warm, smooth musk wraps around the florals and adds a comforting depth. "
             "The overall effect lives up to its name: polished, balanced and quietly sophisticated. "
             "As an eau de parfum, it carries well from day into evening.",
     love=[("Lives up to its name", "a balanced, refined floral that feels effortlessly chic."),
           ("Soft warmth", "a musky finish keeps the florals smooth and close to the skin."),
           ("Event-ready", "dressed-up enough for occasions, easy enough for casual days."),
           ("A pretty gift", "an elegant floral at an accessible price.")],
     faqs=[("What does Orchid Elegant smell like?", "A refined floral built around orchid and jasmine, softened by smooth musk for a warm, polished finish."),
           ("Is Elegant suitable for daytime?", "Yes. It is described as suited to both casual outings and special events, carrying from day into evening."),
           ("Is Elegant the same as Hayari Amour Elegant?", "No. This is Orchid's own Elegant eau de parfum, a separate fragrance.")],
     note="NEEDS REVIEW: no tiered pyramid confirmed. EAN 6291105874052 = Welzo (Orchid Elegant EDP 100ml; notes orchid, jasmine, patchouli, musk, tonka – no tiers; women). "
          "Clear Chemist: bergamot, pear / orchid accord, jasmine, rose / sandalwood, vanilla, amber, musk (lists it as unisex). Orchid + jasmine + musk = Welzo + Clear Chemist; used in prose only. "
          "Floral = Welzo + Clear Chemist + Cosmetify. Women = supplier + Welzo + Cosmetify (Clear Chemist says unisex).",
     seo_t="Orchid Elegant Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Elegant 100ml Eau de Parfum for women. A refined floral fragrance with orchid, jasmine and a soft musky finish. Free UK delivery over £40.",
     of=["Floral", "Musky"], fr=["Floral", "Jasmine"], pname="Elegant Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 8 Elysium (Women)
frag(bc="6291105874137", title="Orchid Elysium Eau de Parfum 100ml", gender="Women", price="24.49",
     pyr=[("Top", "Sea Water, Bergamot, Rose"), ("Heart", "Hibiscus, Lily"), ("Base", "Mango, Musk, Amber")],
     family="Floral · Fruity · Aquatic", best_for="Daytime, holidays and summer evenings – spring and summer especially",
     hook="A fresh, tropical floral for women – breezy sea water and bergamot, a hibiscus and lily heart, and a juicy mango finish.",
     opening="Orchid Elysium Eau de Parfum 100ml is a women's fragrance from Orchid with a fresh, tropical floral character. "
             "It opens with an airy, marine freshness of sea water and bergamot, softened by a touch of rose. "
             "The heart blooms with hibiscus and lily for an exotic, sun-warmed floral feel. "
             "It dries down to ripe mango over musk and amber, a fruity, softly warm finish that keeps the holiday mood going. "
             "As an eau de parfum, it gives the bouquet good presence and lasting wear.",
     love=[("Holiday in a bottle", "a breezy, tropical floral that feels like summer."),
           ("Unusual combination", "sea-salt freshness meets exotic hibiscus and juicy mango."),
           ("Easy everyday wear", "bright and uplifting for daytime, warm enough for evenings."),
           ("Fun to gift", "a cheerful, sunny scent for floral and fruity fans.")],
     faqs=[("Is Elysium a fresh or a sweet fragrance?", "Both, in balance: it starts fresh and marine, then turns floral, with a fruity mango sweetness in the dry-down."),
           ("When is Elysium best worn?", "It shines in spring and summer, on holiday and in the daytime, but its musky amber base also suits warm evenings."),
           ("Is Orchid Elysium related to Roja Elysium?", "No. This is Orchid's own Elysium eau de parfum, a different fragrance.")],
     note="EAN 6291105874137 = Welzo (Orchid Elysium EDP 100ml, women). Notes = Welzo + Splash KSA (identical pyramid: sea water, bergamot, rose / hibiscus, lily / mango, musk, amber). "
          "Floral = Splash; fruity/aquatic family inferred from the agreed notes. Women = supplier + Welzo + Splash + Centrepoint. EDP 100ml = Welzo + Splash.",
     seo_t="Orchid Elysium Eau de Parfum 100ml – Women's Tropical Floral",
     seo_d="Shop Orchid Elysium 100ml Eau de Parfum for women. A fresh tropical floral with sea water, hibiscus, lily and mango. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Aquatic"], fr=["Floral", "Fruity", "Aquatic"], pname="Elysium Eau de Parfum")

# ---------------------------------------------------------------- 9 Emotion (Unisex) – general
frag(bc="6291105874373", title="Orchid Emotion Eau de Parfum 100ml", gender="Unisex", price="25.49", pyr=[],
     family="Woody · Floral", best_for="Everyday wear, special occasions and gifting – all year round",
     hook="A warm, elegant unisex scent – soft florals woven through a smooth, woody warmth.",
     opening="Orchid Emotion Eau de Parfum 100ml is a unisex fragrance from Orchid with a warm, elegant character. "
             "It begins with a lighter, inviting opening that eases you in. "
             "At its centre, a floral heart meets woody warmth, giving the scent a balanced, expressive feel that lives up to its name. "
             "The finish is warm and smooth, lingering through the day without overpowering. "
             "As an eau de parfum, it is made for comfortable, lasting wear for anyone.",
     love=[("Made to share", "a balanced unisex scent that suits any wardrobe."),
           ("Warm and elegant", "woody warmth and florals give it a refined, grown-up feel."),
           ("Lasts without shouting", "lingers through the day while staying easy to wear."),
           ("Gift for anyone", "a safe unisex choice when you're not sure of their taste.")],
     faqs=[("What does Emotion smell like?", "A warm, elegant blend of soft florals and woods, with a lighter opening and a smooth, warm finish."),
           ("Can both men and women wear Emotion?", "Yes. It is sold as a unisex eau de parfum, balanced enough for anyone."),
           ("Is Emotion a good everyday scent?", "Yes. It is described as lasting through the day without overpowering, so it works for daily wear and occasions alike.")],
     note="NEEDS REVIEW: sources conflict on notes and gender. EAN 6291105874373 = Welzo (Orchid Emotion EDP 100ml; floral with orchid heart, lighter top, warmer base; lists women). "
          "Splash Kuwait (unisex, woody spicy): incense, pepper, cistus / cedarwood, osmanthus, vetiver / vanilla, tonka, musk – single source, not used. "
          "Cosmetify: floral, woody, fresh, warm elegant, lasts all day (metadata says men). Woody = Splash + Cosmetify; floral = Welzo + Cosmetify. "
          "Unisex = supplier + Splash + Centrepoint.",
     seo_t="Orchid Emotion Eau de Parfum 100ml – Unisex Woody Floral",
     seo_d="Shop Orchid Emotion 100ml Eau de Parfum, a unisex fragrance. A warm, elegant woody floral scent that lasts all day. Free UK delivery over £40.",
     of=["Woody", "Floral"], fr=["Woody", "Floral"], pname="Emotion Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 10 Erea (Unisex) – general
frag(bc="6291105873833", title="Orchid Erea Eau de Parfum 100ml", gender="Unisex", price="25.49", pyr=[],
     family="Floral · Fresh", best_for="Everyday wear, the office and relaxed evenings – spring and summer especially",
     hook="A clean, modern unisex scent – a bright, refreshing start and a soft, fresh floral character.",
     opening="Orchid Erea Eau de Parfum 100ml is a unisex fragrance from Orchid with a light yet confident, refreshing style. "
             "It opens with a bright, fresh lift that feels instantly clean. "
             "The heart is soft and delicate, with a gentle floral freshness that keeps it smooth and understated. "
             "It settles into a warm, subtle finish that sits close to the skin. "
             "As an eau de parfum, it offers easy, lasting wear for anyone who prefers clean scents.",
     love=[("Clean and modern", "a refreshing floral style that feels light and effortless."),
           ("Understated confidence", "smooth and balanced, never overpowering."),
           ("Office-friendly", "a scent you can wear all day at work and beyond."),
           ("Shareable", "a unisex bottle that suits anyone who loves fresh fragrances.")],
     faqs=[("What does Erea smell like?", "Fresh and clean: a bright start, a soft, delicate floral freshness at heart and a warm, subtle finish."),
           ("Is Erea suitable for work?", "Yes. Its light, understated profile is easy to wear in the office and through the day."),
           ("Is Erea for men or women?", "It is sold here as a unisex eau de parfum; its fresh floral style suits anyone.")],
     note="NEEDS REVIEW: no full pyramid; sources disagree on gender. EAN 6291105873833 = Welzo (Orchid Erea EDP 100ml; floral, light but confident, clean modern; lists women; no notes). "
          "Splash KSA (unisex, fresh): top bergamot, heart soft fresh delicate, base warm subtle. Cosmetify: floral, fresh, balanced and understated (category Men's). "
          "Floral + fresh = Welzo + Splash + Cosmetify; bergamot = Splash only (single source, not used). Unisex = supplier + Splash.",
     seo_t="Orchid Erea Eau de Parfum 100ml – Unisex Fresh Floral",
     seo_d="Shop Orchid Erea 100ml Eau de Parfum, a unisex fragrance. A clean, modern fresh floral scent for everyday and office wear. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Erea Eau de Parfum", status="needs-review")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e07")
