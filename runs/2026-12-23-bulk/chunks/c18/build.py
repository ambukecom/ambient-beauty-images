import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c18"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
PR = "Paco Rabanne"

# ---------------------------------------------------------------- 1 Nylaa Uhura EDP 100ml
frag(bc="6290360832432", vendor="Nylaa", title="Nylaa Uhura Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Top", "Aldehydes, Eucalyptus, Pine, Lemon Oil, Pineapple"), ("Heart", "Jasmine, Lily of the Valley, Rose, Hyacinth"),
          ("Base", "Patchouli, Amber, Vanilla")],
     family="Fruity · Floral · Fresh", best_for="Day or night, all year round – office, weekends and evenings out",
     hook="A bright, soft-yet-intense fruity floral – sparkling pineapple and lemon, a bouquet of jasmine and rose, and a warm vanilla-amber trail.",
     opening="Nylaa Uhura Eau de Parfum 100ml is a unisex fragrance from Nylaa's Premium collection, a line inspired by Arabian tales and legends. "
             "It opens with a fizz of aldehydes and lemon oil, cooled by eucalyptus and pine and sweetened by juicy pineapple, so the first impression is crisp and luminous. "
             "As it settles, a soft floral heart of jasmine, lily of the valley, rose and hyacinth comes through, keeping the scent fresh and elegant. "
             "It dries down on patchouli, amber and vanilla, which give the fruit and flowers a smooth, lingering warmth. "
             "As an eau de parfum, it is made to last well through the day.",
     love=[("Bright and uplifting", "the green, citrus-and-pineapple opening feels clean and energising from the first spray."),
           ("Easy to share", "a unisex fruity floral that works just as well on him as on her."),
           ("Wear it anywhere", "fresh enough for the office, with a warm base that carries into the evening."),
           ("Premium at a sensible price", "a generous 100ml eau de parfum from Nylaa's Premium line – a smart gift for fragrance lovers.")],
     faqs=[("Is Uhura sweet?", "It has a juicy pineapple sweetness and a soft vanilla finish, but eucalyptus, pine and lemon keep it fresh rather than sugary."),
           ("Is Nylaa Uhura suitable for men?", "Yes. It is a unisex fragrance – the fresh, green opening and patchouli-amber base suit men and women alike."),
           ("What is the Nylaa Premium collection?", "It is Nylaa's line of eau de parfums inspired by Arabian tales and legends; Uhura is one of its fruity floral scents.")],
     note="EAN 6290360832432 = Superdrug marketplace (Nylaa Uhura 100ml, unisex; title says Extrait but text says Eau de Parfum). EDP 100ml = FilledWithBarakah + Centrepoint UAE + Superdrug text + supplier – EDP used. "
          "Notes = Superdrug + FilledWithBarakah + ArabicParfums (identical; 'Indonesian' origin left out). Fruity floral = FilledWithBarakah + ArabicParfums + Superdrug ('fruity and floral'). "
          "Premium collection inspired by Arabian tales = FilledWithBarakah; supplier name says 'Premium'. 'Soft yet intense' = Superdrug + FWB. Inspiration (Xerjoff Accento Overdose per 2 sellers) not mentioned. "
          "'Premium' dropped from title. Unisex = supplier + Superdrug + Centrepoint + ArabicParfums.",
     seo_t="Nylaa Uhura Eau de Parfum 100ml – Unisex Fruity Floral",
     seo_d="Shop Nylaa Uhura 100ml Eau de Parfum, unisex. A fresh fruity floral with pineapple, lemon, jasmine, rose and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Fresh"], fr=["Fruity", "Floral", "Jasmine", "Rose", "Vanilla"], pname="Uhura Eau de Parfum")

# ---------------------------------------------------------------- 2 1 Million Aftershave Lotion 100ml
item("Fragrances", "3349666007983", "Paco Rabanne 1 Million Aftershave Lotion 100ml", PR, "Men", "43.99", 5,
     "Aftershave Lotion (Splash)", "100", "ml", "aftershave", GPC["fragrance"], {"product-form": ["Liquid"]}, [PR, "Men", "Aftershave"],
     ("Paco Rabanne 1 Million Aftershave Lotion 100ml – Men's Spicy Leather",
      "Shop Paco Rabanne 1 Million Aftershave Lotion 100ml for men. A cooling splash-on aftershave with blood mandarin, peppermint, rose and spicy leather."),
     "The bold 1 Million signature as a cooling splash-on aftershave – blood mandarin and peppermint over rose and spicy leather.",
     "Paco Rabanne 1 Million Aftershave Lotion 100ml is a men's splash-on aftershave carrying the famous 1 Million fragrance. "
     "Splashed on after shaving, it cools and refreshes the skin with a toning, invigorating feel, helping it feel smooth and supple. "
     "The scent opens with zesty blood mandarin and a fresh lift of peppermint, then warms through rose into the spicy leather character that 1 Million is known for. "
     "It is an easy way to wear the scent every morning, on its own or layered under the eau de toilette.",
     [("Fragrance Notes", kd([("Key notes", "Blood Mandarin, Peppermint, Rose, Spicy Leather")])),
      how("After shaving, pour a little into your palms.",
          "Pat gently onto the face and neck.",
          "Avoid the eyes; it may tingle on freshly shaved or sensitive skin.")],
     [("Brand", PR), ("Product Name", "1 Million Aftershave Lotion"), ("Product Type", "Splash-on aftershave lotion"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Spicy · Leather · Fresh"),
      ("Best For", "Daily post-shave routine, all year round")],
     [("Post-shave refresh", "a cooling, toning splash that leaves freshly shaved skin feeling invigorated."),
      ("The 1 Million signature", "the same confident, spicy-leather personality as the iconic fragrance."),
      ("Layer for longer wear", "use it under 1 Million Eau de Toilette to build a fuller scent trail."),
      ("A classic gift", "an easy present for anyone who already loves 1 Million.")],
     [("Is this a splash or a balm?", "It is a liquid aftershave lotion that you splash or pat on after shaving – not a cream or balm."),
      ("Does it smell like 1 Million Eau de Toilette?", "Yes. It carries the 1 Million fragrance, with fresh blood mandarin and peppermint up top and a warm, spicy leather character underneath."),
      ("Will it sting after shaving?", "Aftershave lotions can tingle on freshly shaved skin. If your skin is very sensitive, apply a little first and avoid any cuts or irritated areas.")],
     "done",
     "EAN 3349666007983 = eBay UK catalogue (Paco Rabanne One Million Aftershave Lotion 100ml) + Skroutz GR listing title (One Million After Shave Lotion 100ml) – older Paco Rabanne-era code; Superdrug now uses 3349668680788 for the Rabanne relaunch. "
     "100ml lotion = Superdrug + Escentual + Sephora UK + Lookfantastic. Splash-on after shaving, cools/refreshes, smooth and supple = Escentual; toning/invigorating = Superdrug + Sephora. "
     "Notes: blood mandarin, peppermint, rose = Superdrug + Escentual; spicy leather = Superdrug + Sephora (amber/cinnamon Superdrug only, musk Escentual only – left out). Full pyramid not given by sources, so key notes only. "
     "Title uses 'Aftershave Lotion' (retail name) instead of supplier 'Aftershave Splash'. Filed like Brut Splash-On (22/12). Men = supplier + sources.",
     ptype=TYPE["Men"])

# ---------------------------------------------------------------- 3 1 Million Lucky EDT 100ml
frag(bc="3349668562671", vendor=PR, title="Paco Rabanne 1 Million Lucky Eau de Toilette 100ml", gender="Men", size="100", price="62.99", qty=5,
     pyr=[("Top", "Green Plum, Grapefruit, Bergamot"), ("Heart", "Hazelnut"), ("Base", "Cedarwood, Patchouli, Amberwood, Vanilla")],
     family="Woody · Gourmand · Fruity", best_for="Nights out, dates and weekends – autumn and winter especially",
     hook="A playful, addictive woody gourmand – tart green plum and citrus over a moreish hazelnut heart and warm cedar.",
     opening="Paco Rabanne 1 Million Lucky Eau de Toilette 100ml is a men's woody fragrance that gives the 1 Million family a fresh, sweet and nutty twist. "
             "It opens juicy and bright, with sour green plum sharpened by grapefruit and bergamot. "
             "The heart is built around an addictive hazelnut accord, which gives the scent its gourmand, slightly roasted warmth. "
             "It dries down on cedarwood, patchouli, amberwood and vanilla for a smooth, sensual woody base. "
             "As an eau de toilette, it feels lively and easy to wear while keeping a warm trail.",
     love=[("A different kind of 1 Million", "fruity and nutty rather than spicy – a lighter, more playful take on the line."),
           ("That hazelnut heart", "a cosy, gourmand note that makes the scent instantly memorable."),
           ("Made for going out", "sweet woods and vanilla suit evenings, dates and colder days."),
           ("A collector's bottle", "the gold-bar bottle given a platinum-toned finish for Lucky – a striking gift.")],
     faqs=[("What makes 1 Million Lucky different from the original 1 Million?", "The original is a spicy, leathery scent, while Lucky is fresher and more gourmand, with green plum and citrus on top and a hazelnut heart over woods."),
           ("Is 1 Million Lucky very sweet?", "It has a nutty, vanilla sweetness, but tart plum, grapefruit and cedar keep it balanced rather than sugary."),
           ("When is the best time to wear it?", "It shines in the evening and in cooler months, though the fresh opening makes it wearable on milder days too.")],
     note="EAN 3349668562671 = Superdrug (1 Million Lucky EDT 100ml) + Galaxus CH (GTIN, EDT 100ml). EDT 100ml = Superdrug + Galaxus + Lookfantastic + Sephora US + The Perfume Shop. "
          "Pyramid differs between sources: plum/green plum + grapefruit + bergamot (top) = Galaxus + TPS; hazelnut = Superdrug + Galaxus + TPS + Sephora; cedar, patchouli, amber(wood), vanilla = Galaxus + TPS – tiers placed by majority (TPS lists hazelnut as top in one section). "
          "Honey, jasmine, cashmere wood (Galaxus only) left out. Woody = TPS + Galaxus + Sephora; gourmand = TPS ('woody-gourmand'). Platinum bottle = TPS (+ review summary); 2018 TPS only – not used. Men = supplier + sources.",
     seo_t="Paco Rabanne 1 Million Lucky Eau de Toilette 100ml – Men's Woody",
     seo_d="Shop Paco Rabanne 1 Million Lucky 100ml Eau de Toilette for men. A woody gourmand with green plum, hazelnut, cedar and vanilla. Free UK delivery over £40.",
     of=["Woody", "Gourmand", "Fruity"], fr=["Woody", "Fruity", "Vanilla"], pname="1 Million Lucky Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 1 Million Royal Parfum 100ml
frag(bc="3349668617050", vendor=PR, title="Paco Rabanne 1 Million Royal Parfum 100ml", gender="Men", size="100", price="80.49", qty=5,
     pyr=[("Top", "Mandarin, Bergamot, Cardamom"), ("Heart", "Violet Leaves, Lavender, Sage"), ("Base", "Benzoin, Cedarwood, Patchouli")],
     family="Woody · Aromatic · Amber", best_for="Evenings, special occasions and confident everyday wear – all year round",
     hook="A fresh, regal woody parfum – sparkling mandarin and cardamom, a calm heart of lavender and sage, and warm benzoin and cedar.",
     opening="Paco Rabanne 1 Million Royal Parfum 100ml is a men's fresh woody fragrance that reimagines the 1 Million signature in a richer parfum concentration. "
             "It opens with bright mandarin and bergamot lifted by a spark of cardamom. "
             "The heart turns aromatic, with violet leaves, lavender and sage creating a smooth, composed middle. "
             "It dries down on benzoin, cedarwood and patchouli for a warm, comforting finish. "
             "The 'Royal' comes through in that polished, resinous depth – and in the bottle, the classic gold bar set with red, jewel-like accents.",
     love=[("Fresh but grown-up", "a woody, aromatic twist on 1 Million that feels confident without being heavy."),
           ("Parfum strength", "a richer concentration than the eau de toilette for a fuller, longer-lasting trail."),
           ("A crowned gold bar", "the iconic 1 Million bottle updated with red accents inspired by jewels and royal insignia."),
           ("An impressive gift", "a statement bottle that makes a memorable present for a 1 Million fan.")],
     faqs=[("How is 1 Million Royal different from the original 1 Million?", "The original is spicy and leathery, while Royal is fresher and more aromatic, built on citrus, lavender and sage over warm benzoin and cedarwood."),
           ("Is it an eau de parfum or a parfum?", "It is a parfum, a richer concentration than the 1 Million Eau de Toilette, so a few sprays go a long way."),
           ("Where should I apply it?", "Spray onto pulse points such as the neck and wrists; a light mist on clothing can help the scent linger.")],
     note="EAN 3349668617050 = The Perfume Shop (1 Million Royal Parfum Spray 100ml); also in Escentual image file names. Concentration is PARFUM per TPS + Harrods + Escentual + Lookfantastic + Sephora CA (Well.co.uk calls it EDP) – title/form use Parfum instead of supplier 'Eau de Parfum'; please check the box. "
          "Notes = TPS + Harrods + Escentual (identical). Woody = TPS + Escentual; aromatic + amber = Escentual; fresh woody = TPS + Well. Gold bar with red accents (jewels/royal insignia) = TPS + Well + Escentual. "
          "Pulse points/clothing = TPS. 2023 TPS only – not used. Men = supplier + sources.",
     seo_t="Paco Rabanne 1 Million Royal Parfum 100ml – Men's Fresh Woody",
     seo_d="Shop Paco Rabanne 1 Million Royal 100ml Parfum for men. A fresh woody scent with mandarin, cardamom, lavender and benzoin. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Spicy"], fr=["Woody", "Citrus", "Lavender"], pname="1 Million Royal Parfum",
     conc="Parfum", concl="Parfum", abbr="Parfum")
P[-1]["desc"] = P[-1]["desc"].replace("Parfum (Parfum)", "Parfum")
P[-1]["form"] = "Parfum"

# ---------------------------------------------------------------- 5 Pour Homme Aftershave Lotion 100ml
item("Fragrances", "3349668022304", "Paco Rabanne Pour Homme Aftershave Lotion 100ml", PR, "Men", "36.49", 5,
     "Aftershave Lotion (Splash)", "100", "ml", "aftershave", GPC["fragrance"], {"product-form": ["Liquid"]}, [PR, "Men", "Aftershave"],
     ("Paco Rabanne Pour Homme Aftershave Lotion 100ml – Men's Fougère",
      "Shop Paco Rabanne Pour Homme Aftershave Lotion 100ml for men. A classic 1973 fougère with rosemary, lavender and oakmoss. Free UK delivery over £40."),
     "The 1973 classic as a refreshing splash-on – herbal rosemary and clary sage, lavender and geranium, and a honeyed oakmoss finish.",
     "Paco Rabanne Pour Homme Aftershave Lotion 100ml is a men's splash-on aftershave in the timeless Pour Homme scent, first launched in 1973. "
     "It opens green and herbal with rosemary and clary sage, giving freshly shaved skin a clean, invigorating lift. "
     "The heart is pure classic barbershop – lavender and geranium – before it settles on a softly sweet base of honey, oakmoss and musk. "
     "It is a refined, understated way to start the day, and pairs naturally with Pour Homme Eau de Toilette.",
     [("Fragrance Notes", kd([("Top", "Rosemary, Clary Sage"), ("Heart", "Lavender, Geranium"), ("Base", "Honey, Oakmoss, Musk")])),
      how("After shaving, pour a small amount into your hands.",
          "Pat lightly onto the face and neck.",
          "Avoid the eyes and any cuts; it can tingle on freshly shaved skin.")],
     [("Brand", PR), ("Product Name", "Pour Homme Aftershave Lotion"), ("Product Type", "Splash-on aftershave lotion"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fougère · Woody"),
      ("Best For", "Daily post-shave routine, office and everyday wear")],
     [("A true heritage scent", "the green, herbal Paco Rabanne Pour Homme character that has been around since 1973."),
      ("Fresh after every shave", "a splash-on lotion that leaves skin feeling refreshed and invigorated."),
      ("Quietly refined", "lavender, honey and oakmoss give it a clean, gentlemanly feel that suits the office."),
      ("Match your fragrance", "layer it with Pour Homme Eau de Toilette for a seamless scent.")],
     [("What does Paco Rabanne Pour Homme aftershave smell like?", "Herbal and green at first – rosemary and clary sage – then classic lavender and geranium, drying down to a soft honey, oakmoss and musk warmth."),
      ("Is it old-fashioned?", "It is a 1970s aromatic fougère, so it has a classic barbershop feel, but its clean, herbal style still reads as polished and understated today."),
      ("Can I use it instead of the eau de toilette?", "It carries the same scent but is lighter and designed for after shaving; for longer wear, use it with the eau de toilette.")],
     "needs-review",
     "NEEDS REVIEW: EAN 3349668022304 not found on any retailer page or search result (Rabanne/Puig 3349668 prefix fits). Please check the barcode on the box. "
     "Pour Homme Aftershave Lotion 100ml = Costco UK + Justmylook + Lookfantastic + Well + Kruidvat. Notes: rosemary, clary sage / lavender, geranium / honey, oakmoss, musk = Justmylook (aftershave lotion) + Well (aftershave); "
     "rosewood/tonka/amber (JML) and thyme (Well) single-source – left out. Aromatic woody = JML; fougère with lavender + oakmoss = Vertaa.fi; 1973 = JML + Well + rabanne.com. "
     "How to use is general (not stated by sources). Title uses 'Aftershave Lotion' (retail name). Men = supplier + sources.",
     ptype=TYPE["Men"])

# ---------------------------------------------------------------- 6 Pour Homme EDT 200ml
frag(bc="3349668021246", vendor=PR, title="Paco Rabanne Pour Homme Eau de Toilette 200ml", gender="Men", size="200", price="57.99", qty=5,
     pyr=[("Top", "Rosemary, Brazilian Rosewood"), ("Heart", "Lavender, Geranium"), ("Base", "Amber, Musk, Honey, Oakmoss")],
     family="Aromatic · Fougère · Woody", best_for="Everyday wear, the office and daytime – spring through autumn",
     hook="A timeless aromatic fougère – herbal rosemary, classic lavender and geranium, and a softly honeyed, mossy base.",
     opening="Paco Rabanne Pour Homme Eau de Toilette 200ml is the house's original men's fragrance, created in 1973 and still loved as a clean, refined classic. "
             "It opens fresh and aromatic with rosemary and rosewood, giving it an energising, green start. "
             "At the heart, lavender and geranium bring the traditional fougère character – crisp, herbal and quietly floral. "
             "It settles into a warm base of amber, musk, honey and oakmoss, so the freshness finishes on an understated, woody-sweet note. "
             "This large 200ml eau de toilette is ideal for everyday, generous wear.",
     love=[("The original Paco Rabanne for men", "a 1973 classic with a loyal following that never feels showy."),
           ("Clean and versatile", "the fresh aromatic style suits work, daytime and relaxed weekends."),
           ("Big 200ml bottle", "excellent value if it is your daily signature scent."),
           ("Grown-up and gentle", "a soft honeyed finish keeps it refined rather than sharp.")],
     faqs=[("What type of fragrance is Paco Rabanne Pour Homme?", "It is an aromatic fougère – a classic style built on fresh herbs and lavender over a mossy, woody base."),
           ("Is it the same as the 100ml version?", "Yes, it is the same Pour Homme Eau de Toilette, simply in a larger 200ml bottle that works out better value for regular wear."),
           ("Is it suitable for the office?", "Yes. Its clean, understated character is ideal for daytime and professional settings.")],
     note="EAN 3349668021246 = BeautyTheShop UK (Pour Homme EDT spray 200ml) + PerfumesClub UK (EAN listed with 100/200ml). EDT 200ml = Justmylook + BeautyTheShop + PerfumesClub. "
          "Notes: rosemary + Brazilian rosewood (top), lavender + geranium (heart), amber + musk (base) = Justmylook + PerfumesClub; honey = JML + PerfumesClub/rabanne.com ('honeyed tobacco'); oakmoss = JML + PerfumesClub FAQ + BeautyTheShop allergen list. "
          "Clary sage/tonka/tarragon/tobacco inconsistent between sources – left out. Fougère = PerfumesClub + rabanne.com ('aromatic ferns'); aromatic woody = JML + BeautyTheShop. 1973 = rabanne.com + JML + PerfumesClub. "
          "Shop has the 100ml EDT already (different size, not a duplicate). Men = supplier + sources (BeautyTheShop/Parfumo gender fields say women – errors).",
     seo_t="Paco Rabanne Pour Homme Eau de Toilette 200ml – Men's Aromatic Fougère",
     seo_d="Shop Paco Rabanne Pour Homme 200ml Eau de Toilette for men. A 1973 aromatic fougère with rosemary, lavender, honey and oakmoss. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Woody"], fr=["Lavender", "Woody", "Fresh"], pname="Pour Homme Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
