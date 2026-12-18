import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
CL, LT = "Clarins", "Lattafa"

# ---------------------------------------------------------------- 1 Zimaya Fatima Velvet Love Extrait 100ml
frag(bc="6290171071068", vendor="Zimaya", title="Zimaya Fatima Velvet Love Extrait de Parfum 100ml", gender="Women",
     size="100", price="27.49", qty=1,
     pyr=[("Top", "Passion Fruit, Peach, Pear, Aquatic Notes, Amber"), ("Heart", "Lily of the Valley, Jasmine, Ylang-Ylang"),
          ("Base", "Musk, Sandalwood, Caramel")],
     family="Floral · Fruity · Sweet", best_for="Date nights, celebrations and everyday treats, spring and summer",
     hook="A juicy, sweet floral – passion fruit and peach melting into jasmine and a soft caramel-musk finish.",
     opening="Zimaya Fatima Velvet Love Extrait de Parfum 100ml is a fruity floral fragrance for women from Zimaya, a house of Afnan Perfumes. "
             "It opens bright and succulent, with passion fruit, peach and pear given a cool, watery lift by aquatic notes and a touch of amber. "
             "The heart turns floral and creamy, as lily of the valley, jasmine and ylang-ylang bloom over the fruit. "
             "The velvet of the name comes through in the dry-down: musk, smooth sandalwood and caramel leave a soft, sweet trail that feels warm and plush on the skin. "
             "As an extrait-strength perfume it is richer than an eau de toilette, so a few sprays go a long way.",
     love=[("Fruit with a soft heart", "tropical passion fruit and peach that settle into gentle white flowers rather than turning sharp."),
           ("Cosy, sweet finish", "caramel and musk give the dry-down a comforting, velvety warmth."),
           ("Concentrated strength", "an extrait-level fragrance, so it wears richer than a light spray."),
           ("A generous gift", "a full 100ml bottle of a pretty, easy-to-love fragrance at an affordable price.")],
     faqs=[("What does Fatima Velvet Love smell like?", "Like a bowl of ripe tropical fruit set beside a bunch of white flowers – juicy and bright at first, then creamy and floral, finishing on a soft, sweet caramel musk."),
           ("Is it a daytime or evening fragrance?", "It is easy enough for daytime in spring and summer, while the warm caramel-musk base makes it a lovely choice for dinners and date nights too."),
           ("Is it the same as the original Zimaya Fatima?", "No. Fatima Velvet Love is its own fragrance in the Fatima family, with a fruitier, sweeter profile built around passion fruit, peach and caramel.")],
     note="needs-review: concentration – supplier name says Extrait, supplier form column says EDP; EAN pages split (theperfumespot.com UPC 06290171071068 = Extrait; anabis.com EAN 6290171071068 = EDP 100ml); Extrait also almanaar.co.uk, lyko, beautyhouse, intenseoud, eBay – listed as Extrait, please check the box. "
          "Pyramid = Fragrantica + theperfumespot + anabis + arabicparfums (two other note sets circulate online – lyko/beautyhouse and almanaar/fragrancex – not used). Floral fruity sweet = theperfumespot + anabis + arabicparfums. "
          "Brand Zimaya by Afnan = Fragrantica + almanaar + tripletraders (vendor set to Zimaya like existing Zimaya listings; supplier brand Afnan). Women = supplier + retailers. Launch year single-source – left out.",
     seo_t="Zimaya Fatima Velvet Love Extrait de Parfum 100ml – Women's Floral",
     seo_d="Shop Zimaya Fatima Velvet Love 100ml Extrait de Parfum for women. A sweet fruity floral of passion fruit, peach, jasmine and caramel. Free UK delivery.",
     of=["Floral", "Fruity"], fr=["Fruity", "Floral", "Jasmine"], pname="Fatima Velvet Love", status="needs-review", **EXT)

# ---------------------------------------------------------------- 2 Dolce & Gabbana Q EDP Intense 100ml
frag(bc="8057971187829", vendor="Dolce & Gabbana", title="Dolce & Gabbana Q Eau de Parfum Intense 100ml", gender="Women",
     size="100", price="59.49", qty=1,
     pyr=[("Top", "Black Cherry"), ("Heart", "Heliotrope"), ("Base", "Amber")],
     family="Woody · Amber · Fruity", best_for="Evenings, parties and special occasions, autumn and winter",
     hook="A deeper, darker Q – black cherry and powdery heliotrope sinking into warm amber.",
     opening="Dolce & Gabbana Q by Dolce&Gabbana Eau de Parfum Intense 100ml is a women's woody amber fragrance, the 2024 intense version of Q, created by perfumer Daphné Bugey. "
             "Where the original Q is bright and fruity, the Intense lives up to its name by going richer and moodier: it opens on dark, juicy black cherry. "
             "Heliotrope follows in the heart, adding a soft, almond-like powderiness that rounds off the fruit. "
             "Amber carries it into a warm, enveloping dry-down, giving the scent a glowing, sensual depth that suits the evening.",
     love=[("Original Q, turned up", "the same cherry signature, made darker and warmer for after-dark wear."),
           ("Three notes, done boldly", "a short, confident composition where each note has room to shine."),
           ("Crowned bottle", "Q's signature bottle with its gold and red crown cap, filled with a deep cherry-coloured juice."),
           ("A designer gift", "a statement Dolce & Gabbana fragrance that looks as good on the dressing table as it smells.")],
     faqs=[("How is Q Intense different from the original Q?", "The original Q is a bright, fruity fragrance; the Intense keeps the cherry but pairs it with heliotrope and amber, so it is darker, warmer and more sensual."),
           ("What does Q Intense smell like?", "Ripe, dark cherry at first, then a soft, slightly almondy powder from heliotrope, settling into a warm, glowing amber."),
           ("When is the best time to wear it?", "Its warmth makes it ideal for evenings, parties and the colder months, though a light spray works on a winter's day too.")],
     note="needs-review: EAN 8057971187829 = D&G official page URL (Q EDP Intense) + Next ingredients PDF AE3378 (Q Intense EDP) – but neither ties the EAN to a size; 100ml from supplier only, please check the box. "
          "Pyramid black cherry / heliotrope / amber = D&G + John Lewis + Next + Lyko + Sephora US + Parfumo (Harrods reverses tiers, Sephora UK text is K Intense copy – not used). Woody amber = D&G; fruity = Parfumo. 2024 = Parfumo + Fragrantica news + NST. "
          "Daphné Bugey = Sephora US + John Lewis + Lyko + Parfumo. Flanker of Q (2023) = NST + D&G. Bottle crown cap, cherry juice = D&G + Sephora US + John Lewis. John Lewis: no longer available online. Women = supplier.",
     seo_t="Dolce & Gabbana Q Eau de Parfum Intense 100ml – Women's Woody Amber",
     seo_d="Shop Dolce & Gabbana Q Eau de Parfum Intense 100ml for women. A woody amber fragrance of black cherry, heliotrope and amber. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Fruity"], fr=["Fruity", "Oriental"], pname="Q by Dolce&Gabbana Eau de Parfum Intense", status="needs-review", **EDP)

# ---------------------------------------------------------------- 3 Khadlaj Rose & Romance EDP 100ml
frag(bc="6291107970370", vendor="Khadlaj", title="Khadlaj Rose & Romance Eau de Parfum 100ml", gender="Women",
     size="100", price="21.49", qty=5,
     pyr=[("Top", "Bergamot, Tuberose"), ("Heart", "Jasmine, Musk"), ("Base", "Rose, Hyacinth, Sandalwood")],
     family="Floral · Woody", best_for="Weddings, date nights and spring days, all year round",
     hook="A romantic bouquet – creamy tuberose and jasmine resting on rose, hyacinth and soft sandalwood.",
     opening="Khadlaj Rose & Romance Eau de Parfum 100ml is a floral fragrance for women that is all about flowers. "
             "It opens with a fresh spark of bergamot that quickly gives way to creamy, heady tuberose. "
             "Jasmine and soft musk form the heart, making it smoother and more intimate as it settles. "
             "Rose, as the name promises, comes forward in the dry-down, joined by green, springlike hyacinth and a warm bed of sandalwood that keeps the romance soft rather than sugary.",
     love=[("A true flower lover's scent", "tuberose, jasmine, rose and hyacinth layered into one lush bouquet."),
           ("Soft and skin-close", "musk and sandalwood give the florals a warm, gentle finish."),
           ("Made for romantic moments", "a natural choice for weddings, anniversaries and evenings out."),
           ("Great value", "a full 100ml eau de parfum at an easy price – a thoughtful gift.")],
     faqs=[("What does Rose & Romance smell like?", "Like a fresh-cut bouquet: a citrus sparkle, then creamy white flowers, finishing with rose and hyacinth over smooth sandalwood."),
           ("Is it a heavy fragrance?", "No. It is a full floral, but the musk and sandalwood keep it soft and wearable rather than overpowering, so it suits daytime as well as evenings."),
           ("Would it suit a bride or wedding guest?", "Yes. Its romantic rose-and-white-flower character makes it a lovely choice for weddings and other special days.")],
     note="needs-review: EAN 6291107970370 = klinq.com (Rose and Romance EDP 100ml) + galaxus.ch (GTIN) – but Galaxus names it 'Rose & Romance In Gold'; please check whether the bottle is the gold edition (notes are the same). "
          "Pyramid = klinq + orientfragance + tripletraders + ferwer + intenseoud (Parfumo shows a different floral-chypre pyramid – not used). Floral / floral woody = orientfragance + intenseoud. Launch year conflicts (2018 vs 2024) – left out. Women = supplier + klinq + galaxus.",
     seo_t="Khadlaj Rose & Romance Eau de Parfum 100ml – Women's Floral Fragrance",
     seo_d="Shop Khadlaj Rose & Romance 100ml Eau de Parfum for women. A romantic floral of tuberose, jasmine, rose and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Jasmine", "Sandalwood"], pname="Rose & Romance", status="needs-review", **EDP)

# ---------------------------------------------------------------- 4 Khadlaj Shiyaaka White EDP 100ml
frag(bc="6291107971186", vendor="Khadlaj", title="Khadlaj Shiyaaka White Eau de Parfum 100ml", gender="Women",
     size="100", price="23.49", qty=2,
     pyr=[("Top", "Plumeria, Peony"), ("Heart", "Lily of the Valley"), ("Base", "Amber")],
     family="Floral · Amber", best_for="Office days, brunch and warm weather, spring and summer",
     hook="Clean, airy flowers – plumeria and peony with a fresh lily of the valley heart and a soft amber glow.",
     opening="Khadlaj Shiyaaka White Eau de Parfum 100ml is a floral amber fragrance for women from Khadlaj's Shiyaaka collection. "
             "It opens with the creamy, tropical sweetness of plumeria and the fresh, rosy petals of peony. "
             "Lily of the valley gives the heart a crisp, dewy brightness – the white of the name, clean and luminous. "
             "Underneath, amber warms the flowers gently, so the dry-down feels soft and glowing rather than sharp.",
     love=[("Fresh and clean", "an easy, bright floral that feels like freshly laundered linen and spring flowers."),
           ("Simple, elegant structure", "a handful of well-chosen notes that stay clear and wearable."),
           ("Office-friendly", "soft enough for workdays, pretty enough for weekends."),
           ("Part of the Shiyaaka family", "a lighter, flower-led sister to the Shiyaaka range.")],
     faqs=[("What does Shiyaaka White smell like?", "Fresh, creamy flowers – plumeria and peony up front, a bright lily of the valley heart and a gentle, warm amber finish."),
           ("Is it suitable for everyday wear?", "Yes. Its clean, airy floral character makes it an easy signature for the office, errands and daytime plans, especially in spring and summer."),
           ("Can men wear Shiyaaka White?", "It is presented here as a women's fragrance, and most retailers describe it as feminine, but a few sell it as unisex – anyone who enjoys clean florals can wear it.")],
     note="EAN 6291107971186 = tripletraders.com (UPC) + Target (UPC, 3.4oz). Pyramid = tripletraders + justmylook (UK) + fragrancex + arabicparfums (sandalwood only on 2 – left out; cosmetify/emiratesoud list a different set – not used). "
          "Floral amber = fragrancex + Target (amber) + justmylook/arabicparfums (floral woody). Gender marketed inconsistently (women: fragrancenet, justmylook, arabicparfums; men: fragrancex; everyone: Target) – supplier gender Women kept. Dupe claims conflict – not used.",
     seo_t="Khadlaj Shiyaaka White Eau de Parfum 100ml – Women's Floral Amber",
     seo_d="Shop Khadlaj Shiyaaka White 100ml Eau de Parfum for women. A clean floral amber fragrance with plumeria, peony and lily of the valley. Free UK delivery.",
     of=["Floral", "Oriental"], fr=["Floral"], pname="Shiyaaka White", **EDP)

# ---------------------------------------------------------------- 5 Lattafa Ana Abiyedh EDP 60ml
frag(bc="6291106066890", vendor=LT, title="Lattafa Ana Abiyedh Eau de Parfum 60ml", gender="Unisex",
     size="60", price="23.49", qty=5,
     pyr=[("Top", "Bergamot, Orange"), ("Heart", "Pear, Vanilla"), ("Base", "Amber, Musk")],
     family="Musky · Powdery · Sweet", best_for="Everyday wear, the office and cosy evenings, all year round",
     hook="Soft, clean and powdery – sunny citrus, juicy pear and vanilla drifting into a white-musk haze.",
     opening="Lattafa Ana Abiyedh Eau de Parfum 60ml is the original unisex 'I Am White' fragrance from Lattafa, the scent that started the Ana Abiyedh family. "
             "It opens with fresh bergamot and orange for a bright, clean lift. "
             "Pear and vanilla make the heart soft and lightly sweet, adding a creamy, powdery feel. "
             "Amber and musk carry it into a smooth, skin-like dry-down – a clean white musk that lives up to the name and feels comforting rather than loud.",
     love=[("The original white musk", "the fragrance behind Rouge, Leather, Poudrée, Coral and the other Ana Abiyedh editions."),
           ("Clean and comforting", "a soft, powdery musk that feels like fresh skin and warm cotton."),
           ("Easy for anyone", "a unisex scent that suits men and women alike, day or night."),
           ("Compact 60ml bottle", "a handy size for a handbag, gym bag or travel.")],
     faqs=[("What does Ana Abiyedh smell like?", "Clean and soft: a fresh citrus start, a creamy pear and vanilla heart, and a powdery amber-musk finish that sits close to the skin."),
           ("Is this the original Ana Abiyedh or a flanker?", "This is the original white Ana Abiyedh ('I Am White'). Rouge, Leather, Poudrée and Coral are separate editions with their own scents."),
           ("Can men and women both wear it?", "Yes. It is a unisex fragrance, and its clean musky profile works equally well on anyone.")],
     note="EAN 6291106066890 = Superdrug UK (Ana Abiyedh EDP 60ml) + muscorient (EAN13, 60ml) + klinq + vanilla.sa + Gush. Pyramid = Fragrantica + Superdrug + klinq + Gush + scento (muscorient and vanilla.sa list other notes – not used). "
          "Musky powdery = Fragrantica accords + scento; sweet/gourmand = Fragrantica + Gush. 'I Am White' = tripletraders + oasisfashion + perfume.com. Flankers = Fragrantica. Unisex = supplier + Superdrug + klinq + Gush. Launch year not confirmed – left out.",
     seo_t="Lattafa Ana Abiyedh Eau de Parfum 60ml – Unisex Musky Fragrance",
     seo_d="Shop Lattafa Ana Abiyedh 60ml Eau de Parfum, unisex. A clean, powdery musk with bergamot, pear, vanilla and amber. Free UK delivery over £40.",
     of=["Musky", "Powdery", "Gourmand"], fr=["Vanilla", "Citrus"], pname="Ana Abiyedh", **EDP)

# ---------------------------------------------------------------- 6/7 Clarins Skin Illusion Velvet
SIV_SRC = ("Natural matte / bare-skin / controls shine / blurs imperfections / hydrating = Clarins.ca + Woolworths ZA + Superdrug; Anti-Pollution complex = Clarins.ca + Woolworths; "
           "white horehound, leaf of life, nipplewort, bamboo powder = Clarins.ca + Woolworths + Redcare; strawberry tree = Woolworths + Redcare + Superdrug; all skin types = Clarins.ca + Woolworths + Lyko + Superdrug; "
           "apply centre outwards with brush/sponge/fingers = Woolworths + Lyko + Luxplus. Coverage sources conflict (sheer to medium) – written as buildable natural coverage; no wear-hour claim used; no SPF stated. Line may be discontinued (Lyko, Superdrug).")

def siv(bc, shade, shade_desc, price, qty, seo, hook, opening, love, faqs, status, note, tagx):
    item("Makeup", bc, f"Clarins Skin Illusion Velvet Foundation 30ml – {shade}", CL, "Unisex", price, qty,
         "Foundation", "30", "ml", "foundation", GPC["makeup"], {"product-form": ["Liquid"]},
         [CL, "Unisex", "Makeup", "Foundation", "Liquid Foundation", "Skin Illusion Velvet", shade, "Natural Matte"] + tagx, seo, hook, opening,
         [keys(("White horehound and leaf of life", "plant extracts Clarins uses to help protect and hydrate the skin."),
               ("Strawberry tree extract", "helps keep shine under control."),
               ("Nipplewort", "one of the plant extracts in the skincare-rich formula."),
               ("Bamboo powder", "absorbs excess oil for the velvety matte finish."),
               ("Anti-Pollution complex", "Clarins' blend to help defend the skin against pollution.")),
          how("Apply in the morning to cleansed, moisturised skin.",
              "Start at the centre of the face and work outwards to the hairline, ears and neck with a foundation brush, sponge or fingertips.",
              "Build up a second thin layer only where you need more coverage.")],
         [("Brand", CL), ("Product Name", "Skin Illusion Velvet Foundation"), ("Shade", f"{shade} – {shade_desc}"), ("Volume", "30ml / 1 fl oz"),
          ("Gender", "Unisex"), ("Coverage", "Natural, buildable"), ("Finish", "Natural matte, bare-skin effect"),
          ("Skin Type", "All skin types"), ("Best For", "Everyday wear, workdays and warmer weather, all year round")],
         love, faqs, status, note + " " + SIV_SRC)

siv("3380810482447", "108.5W Cashew", "beige, warm undertone", "24.49", 4,
    ("Clarins Skin Illusion Velvet Foundation 30ml – 108.5W Cashew",
     "Shop Clarins Skin Illusion Velvet Foundation 30ml in 108.5W Cashew, a hydrating natural matte foundation for beige skin with warm tones. Free UK delivery."),
    "A plant-powered, natural matte foundation that tames shine while skin still looks like skin – in 108.5W Cashew, a warm beige.",
    "Clarins Skin Illusion Velvet Foundation 30ml in 108.5W Cashew is a unisex liquid foundation in a beige shade with a warm, golden undertone (W stands for warm). "
    "Its fluid texture melts into an invisible, even veil with a natural matte, bare-skin finish, so the complexion looks smoother and more even without a heavy, made-up look. "
    "Bamboo powder and strawberry tree extract help keep shine at bay through the day, while plant extracts such as leaf of life and white horehound keep skin feeling hydrated and comfortable rather than tight. "
    "Coverage is natural and easy to build where you want a little more, and Clarins' Anti-Pollution complex completes the formula.",
    [("Warm and golden", "a beige shade with a warm undertone that keeps the complexion glowing, not grey."),
     ("Matte without dryness", "mattifying powders balanced by hydrating plant extracts."),
     ("Bare-skin finish", "evens tone and blurs imperfections while letting your skin show through."),
     ("Suits every skin type", "comfortable on dry skin, shine-controlling on oily and combination.")],
    [("Who is 108.5W Cashew for?", "It is a beige shade with a warm, golden undertone, so it suits skin that looks golden or peachy in daylight rather than pink."),
     ("Will it look cakey?", "It is designed to give a natural, bare-skin matte rather than a heavy mask. Apply a thin layer and build only where needed for the most natural result."),
     ("Is it good for combination skin?", "Yes. Bamboo powder and strawberry tree extract help control shine on the T-zone, while the hydrating plant extracts keep drier areas comfortable.")],
    "done",
    "EAN 3380810482447 = Galaxus (GTIN, '108.5W Cashew 30ml') + Redcare.it (EAN, 'Skin Illusion Velvet 108.5W Cashew 30 ml') + Amazon UK snippet. Cashew = Galaxus + Redcare + Luxplus UK + Chemco. "
    "Beige = Redcare (single-source); W = warm = Clarins W/N/C naming convention (not spelled out on a page). Supplier gender Unisex kept.",
    ["Warm Undertone"])

siv("3380810482522", "114N Cappuccino", "deep, neutral undertone", "28.49", 4,
    ("Clarins Skin Illusion Velvet Foundation 30ml – 114N Cappuccino",
     "Shop Clarins Skin Illusion Velvet Foundation 30ml in 114N Cappuccino, a natural matte foundation for deep skin with neutral tones. Free UK delivery."),
    "A velvety, natural matte base that controls shine and evens tone – in 114N Cappuccino, a rich deep shade with a neutral undertone.",
    "Clarins Skin Illusion Velvet Foundation 30ml in 114N Cappuccino is a unisex liquid foundation for deep skin with a neutral undertone (N stands for neutral), balanced between warm and cool. "
    "It blends out into a light, even layer and dries to a natural matte with a bare-skin effect, smoothing the look of imperfections without hiding the skin's natural depth. "
    "Bamboo powder and strawberry tree extract help absorb oil and reduce shine, while leaf of life and white horehound keep the skin hydrated, so the finish stays soft and comfortable. "
    "Build it up where you need more coverage, and let the Anti-Pollution complex add an extra layer of everyday care.",
    [("Rich, neutral depth", "a deep shade balanced between warm and cool, so it avoids looking ashy or too red."),
     ("Shine control that feels soft", "a velvety matte that never feels tight or dry."),
     ("Skin first", "natural, buildable coverage that keeps your own complexion visible."),
     ("Skincare in your base", "hydrating plant extracts and an Anti-Pollution complex in every layer.")],
    [("Who is 114N Cappuccino for?", "It is a deep shade with a neutral undertone, so it suits deep skin that is neither clearly golden nor clearly red or rosy."),
     ("Will it leave a grey or ashy cast on deep skin?", "It is a deep neutral shade made for deeper complexions, and the bare-skin finish is designed to look natural rather than chalky. Blend it well into the neck and jaw for a seamless result."),
     ("Does it contain SPF?", "No sun protection is stated for Skin Illusion Velvet, so wear your usual sunscreen underneath during the day.")],
    "done",
    "EAN 3380810482522 = Superdrug UK (EAN, '114N Cappuccino', deep neutral, 30ml) + Galaxus.de (GTIN, slug 'no114n-cappuccino'). Deep neutral = Superdrug (single-source, consistent with N). Supplier name '114N' – shade name Cappuccino added from the two EAN pages. Supplier gender Unisex kept.",
    ["Neutral Undertone"])

# ---------------------------------------------------------------- 8 Clinique High Impact Mascara 7ml – 01 Black
item("Makeup", "0020714192334", "Clinique High Impact Mascara 7ml – 01 Black", "Clinique", "Women", "22.49", 5,
     "Mascara", "7", "ml", "mascara", GPC["mascara"], {"color-pattern": ["Black"]},
     ["Clinique", "Women", "Makeup", "Mascara", "High Impact", "Black", "Volumising", "Lengthening", "Fragrance Free"],
     ("Clinique High Impact Mascara 7ml – 01 Black, Volume & Length",
      "Shop Clinique High Impact Mascara 7ml in 01 Black: buildable volume and length, ophthalmologist tested and fragrance free. Free UK delivery over £40."),
     "Bold, thick, longer-looking lashes in rich black – buildable volume and length from Clinique's classic mascara.",
     "Clinique High Impact Mascara 7ml in 01 Black is a volumising and lengthening mascara for women who want dramatic lashes without clumps. "
     "The liquid formula is packed with rich black pigment for deep, intense colour, and its soft-fibre precision brush combs through every lash to thicken and separate it. "
     "One coat defines and lifts; a second builds noticeably fuller, longer-looking lashes that hold their volume through the day. "
     "Like all Clinique eye makeup, it is ophthalmologist tested, allergy tested and 100% fragrance free, and it is suitable for sensitive eyes and contact lens wearers.",
     [how("Start at the base of the upper lashes and wiggle the brush up to the tips.",
          "Let it dry briefly, then add another coat for more drama.",
          "For lower lashes, hold the wand vertically and use the tip.",
          "Remove with an eye makeup remover at the end of the day."),
      ("Good to Know", ul(["Ophthalmologist tested and allergy tested.", "100% fragrance free.",
                           "Suitable for sensitive eyes and contact lens wearers."]))],
     [("Brand", "Clinique"), ("Product Name", "High Impact Mascara"), ("Shade", "01 Black"), ("Volume", "7ml"),
      ("Gender", "Women"), ("Effect", "Volume and length, buildable"), ("Brush", "Soft-fibre precision brush"),
      ("Suitable For", "Sensitive eyes and contact lens wearers"), ("Best For", "Everyday wear through to evenings out, all year round")],
     [("Volume and length in one", "thickens and lengthens at the same time, so you don't need two mascaras."),
      ("Clump-resistant", "the precision brush separates lashes for a defined, fanned-out look."),
      ("Gentle on eyes", "ophthalmologist tested and fragrance free, a good choice for sensitive eyes."),
      ("Fully buildable", "go natural with one coat or dramatic with two or three.")],
     [("Is High Impact Mascara suitable for sensitive eyes?", "Yes. It is ophthalmologist tested, allergy tested and 100% fragrance free, and Clinique says it is safe for sensitive eyes and contact lens wearers."),
      ("Does it give volume or length?", "Both. The formula thickens each lash while the precision brush separates and lengthens, and you can build extra coats for more drama."),
      ("Is it waterproof?", "This is the classic, non-waterproof High Impact Mascara. It is designed to wear well through the day and remove easily with an eye makeup remover.")],
     "done",
     "EAN 0020714192334 = Superdrug (7ml, 01 Black) + Argos (7ml, Shade 1 Black) + eBay UK catalogue (UPC, Black 7ml). 7ml = Superdrug + Argos + John Lewis + M&S (Lookfantastic says 7g). "
     "Volume + length = Superdrug + John Lewis + M&S + Argos; clump resistance = M&S + John Lewis (separates); rich black = M&S + John Lewis; brush = M&S (soft fibre) + Superdrug (precision). "
     "Ophthalmologist tested, sensitive eyes, contact lenses = Clinique UK eye-safety promise + M&S (+ Lookfantastic Q&A); allergy tested, fragrance free = Clinique UK + M&S + John Lewis + Superdrug. "
     "How to use = M&S + Lookfantastic + John Lewis + Argos. Non-waterproof: this is the standard (not Waterproof) version per all EAN pages. Supplier gender Women kept.")

# ---------------------------------------------------------------- 9/10 Lattafa body mists
def mist(bc, name, gender, price, qty, sig, character, fam, of, fr, seo, hook, opening, love, faqs, status, note, tagx):
    title = f"Lattafa {name} Perfumed Body Mist 250ml"
    item("Bath & Body", bc, title, LT, gender, price, qty, "Body Mist", "250", "ml", "body-mist", GPC["fragrance"],
         {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr},
         [LT, gender, "Bath & Body", "Body Mist", name, "Perfume Mist"] + tagx, seo, hook, opening,
         [("Scent", kd([("Character", character), ("Signature", sig)])),
          how("Spray over the body after a shower, from a short distance.",
              "Refresh through the day whenever you like.",
              "Flammable – for external use only. Avoid the eyes.")],
         [("Brand", LT), ("Product Name", f"{name} Perfume Mist"), ("Product Type", "Perfumed body mist"),
          ("Volume", "250ml / 8.4 fl oz"), ("Gender", gender), ("Fragrance Family", fam),
          ("Best For", "Everyday freshness, post-shower and on the go, autumn and winter")],
         love, faqs, status, note)

mist("6290362348832", "Angham", "Unisex", "18.99", 5, "Ginger, Pink Pepper, Lavender, Praline, Cocoa, Vanilla, Amber",
     "Warm, spicy gourmand", "Gourmand · Spicy · Amber", ["Gourmand", "Spicy"], ["Vanilla", "Spicy", "Lavender"],
     ("Lattafa Angham Perfumed Body Mist 250ml – Unisex Spicy Gourmand",
      "Shop Lattafa Angham Perfumed Body Mist 250ml, unisex. A warm spicy gourmand mist of ginger, praline, cocoa and vanilla. Free UK delivery over £40."),
     "A cosy, spiced gourmand mist – zingy ginger and pink pepper wrapped in praline, cocoa and vanilla.",
     "Lattafa Angham Perfumed Body Mist 250ml is a unisex body mist that brings the warm, sweet-spicy character of Lattafa's Angham fragrance to a light, all-over spray. "
     "It opens with a lively kick of ginger, mandarin and pink pepper, then softens into a heart of lavender, jasmine, praline and cocoa that smells like a spiced dessert. "
     "Vanilla, amber and musk bring it to a smooth, comforting finish. "
     "Lighter than an eau de parfum, it is made for spraying generously over the body and topping up whenever you want a cosy cloud of scent.",
     [("Dessert with a spark", "ginger and pink pepper keep the praline and cocoa from feeling too sugary."),
      ("Big 250ml bottle", "plenty to spray freely over the body every day."),
      ("Wear it your way", "on its own for a soft scent, or with Angham Eau de Parfum for more depth."),
      ("For everyone", "a unisex gourmand that works on anyone who loves warm, sweet scents.")],
     [("What does Angham body mist smell like?", "Like a warm, spiced chocolate praline: a fresh ginger and pepper start, a sweet cocoa and lavender heart, and a soft vanilla-amber finish."),
      ("Is it the same scent as Angham Eau de Parfum?", "It shares Angham's note pyramid and sweet-spicy character in a lighter body-mist form, so it pairs naturally with the eau de parfum."),
      ("How does a body mist differ from the perfume?", "A body mist is lighter and softer than an eau de parfum, so it is designed to be sprayed more generously and reapplied through the day.")],
     "done",
     "EAN 6290362348832 = Lattafa USA (UPC, Angham Perfume Mist Unisex 250ml) + Anabis UK + DubaiScent.de + Jomashop. 250ml mist = Lattafa.com + the above. "
     "Notes = Lattafa USA + DubaiScent + Arabic Parfums + Life Pharmacy (match the Angham EDP pyramid on Notino UK + Parfumo); no source states the mist is identical to the EDP – written as sharing its pyramid. "
     "Gourmand/amber = DubaiScent + Notino; spicy = notes. Gender: Lattafa.com says Women, Lattafa USA/Life Pharmacy/DubaiScent/Jomashop say Unisex – supplier Unisex kept. "
     "How to use: general wording (DubaiScent body/after shower + Arabic Parfums after showering). No ingredient claims found.",
     ["Gourmand", "Spicy"])

mist("6290362348801", "Eclaire", "Women", "18.99", 5, "Caramel, Milk, Honey, White Flowers, Vanilla, Praline",
     "Sweet, creamy gourmand", "Gourmand · Sweet", ["Gourmand"], ["Vanilla"],
     ("Lattafa Eclaire Perfumed Body Mist 250ml – Women's Sweet Gourmand",
      "Shop Lattafa Eclaire Perfumed Body Mist 250ml for women. A creamy gourmand mist of caramel, milk, honey and vanilla. Free UK delivery over £40."),
     "A creamy patisserie in a mist – caramel and milk with honeyed white flowers and soft vanilla praline.",
     "Lattafa Eclaire Perfumed Body Mist 250ml is a women's body mist inspired by Lattafa's Eclaire, a sweet, creamy gourmand that smells good enough to eat. "
     "It opens on caramel, milk and sugar – the buttery, golden sweetness of a freshly made pastry. "
     "Honey and white flowers add a soft, floral glow in the heart, keeping the sweetness from feeling flat. "
     "Vanilla, praline and musk leave a warm, cosy finish, in a light mist you can spritz over the body whenever you want a sweet, comforting scent.",
     [("A bakery-sweet treat", "caramel, milk and praline for a cosy, dessert-like scent."),
      ("Softened with flowers", "honey and white flowers give the sweetness a pretty, rounded feel."),
      ("Generous 250ml", "a big bottle for spraying freely over the body every day."),
      ("Layer with Eclaire", "pairs with Eclaire Eau de Parfum for a longer-lasting sweet trail.")],
     [("What does Eclaire body mist smell like?", "Like a caramel éclair fresh from the patisserie: milky, sugary caramel up front, honey and soft flowers in the middle, and a cosy vanilla-praline finish."),
      ("Is it too sweet for everyday wear?", "As a light body mist it is softer than the perfume, so the sweetness feels cosy rather than heavy and works well for everyday wear, especially in cooler months."),
      ("Does it make a good gift?", "Yes. It is a lovely, affordable present for anyone who loves gourmand scents, and makes a great companion to Eclaire Eau de Parfum.")],
     "done",
     "EAN 6290362348801 = Lattafa USA (UPC, Eclaire Perfume Mist 250ml) + Perfume Giants (UPC, Eclaire Body Mist 250ml, women) + Walmart Business URL. 250ml mist = Lattafa.com (Women) + Cosmetify UK. "
     "Notes = Cosmetify + Perfume Giants (match the Eclaire EDP pyramid on Notino UK + Cosma + Parfumo); the Lattafa USA mist page lists unrelated floral notes (looks like template copy) – not used. No source says identical to the EDP – written as 'inspired by'. "
     "Sweet creamy gourmand = Cosmetify + Perfume Giants. Women = supplier + Lattafa.com + Cosmetify + Perfume Giants. How to use: 'spray over the body' Cosmetify only – kept general. No ingredient claims found.",
     ["Gourmand", "Sweet"])

import sys as _s
if "chk" in _s.argv:
    [print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"]) for p in P]; _s.exit()
write_outputs()
