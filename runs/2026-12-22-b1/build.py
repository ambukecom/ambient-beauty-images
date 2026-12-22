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
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
BAL, BH, BO, CL, AV = "Baldessarini", "Bharara", "Boucheron", "Clinique", "Aveda"

# ---------------------------------------------------------------- 1 Baldessarini Uomo EDT 50ml
frag(bc="4011700911134", vendor=BAL, title="Baldessarini Uomo Eau de Toilette 50ml", gender="Men", size="50", price="33.49", qty=2,
     pyr=[("Top", "Bergamot, Ginger, Black Pepper, Cardamom"), ("Heart", "Jasmine, Lily of the Valley, Iris"), ("Base", "Amber, Sandalwood, Tonka Bean")],
     family="Fougère · Woody · Spicy", best_for="Work, dinners and weekends, autumn into spring",
     hook="Crisp and quietly spicy, with bergamot, ginger and cardamom settling into iris and warm sandalwood.",
     opening="Baldessarini Uomo Eau de Toilette 50ml is a spicy woody fougère for men, launched in 2023 and composed by perfumer Maurus Bachmann. "
             "It opens with a lively flash of bergamot sharpened by ginger, black pepper and cardamom, giving it an energetic, well-groomed start. "
             "As it settles, a smooth floral heart of jasmine, lily of the valley and powdery iris softens the spice and adds polish. "
             "The drydown is warm and comfortable: amber and sandalwood, rounded off with creamy tonka bean. "
             "As an eau de toilette it wears with an easy, refined presence that suits a man who likes his fragrance confident rather than loud.",
     love=[("Spice with finesse", "the ginger and pepper are bright and clean, never heavy."),
           ("A modern classic", "a fougère structure updated with iris and tonka for a smoother, more contemporary feel."),
           ("Easy to wear", "versatile enough for the office, a smart dinner or a relaxed weekend."),
           ("Striking bottle", "angular dark-blue glass finished with a silver UOMO plaque.")],
     faqs=[("What does Baldessarini Uomo smell like?", "Fresh and spicy at first – bergamot, ginger and cardamom – then smooth and slightly powdery as iris comes through, finishing warm and woody with sandalwood, amber and tonka."),
           ("Is this the same as Baldessarini Uomo Eau de Parfum?", "No. This is the Eau de Toilette from 2023; there is also an Eau de Parfum and a fresher Uomo Mare, which are separate fragrances."),
           ("Is it a good gift for a man who wears classic scents?", "Yes. It keeps the familiar aromatic, woody shape of a classic fougère but adds a modern spicy and powdery twist, so it suits someone who likes polished, grown-up fragrances.")],
     note="EAN 4011700911134 = Galaxus CH (Uomo EDT 50ml). Notes = Mäurer & Wirtz (licensee) + ScentVerdict (identical); Shop-Apotheke/ScentAdvice add clary sage, cedar, labdanum, musk (left out); Superdrug 90ml pyramid contradicts brand – not used. "
          "2023 + perfumer Maurus Bachmann = M&W + ScentVerdict; fougère/woody/spicy = M&W. Men = supplier + all sources.",
     seo_t="Baldessarini Uomo Eau de Toilette 50ml – Men's Spicy Woody Fougère",
     seo_d="Shop Baldessarini Uomo 50ml Eau de Toilette for men: a spicy woody fougère of bergamot, ginger, iris and sandalwood. Free UK delivery over £40.",
     of=["Fougere", "Woody", "Spicy"], fr=["Woody", "Spicy"], pname="Uomo", **EDT)

# ---------------------------------------------------------------- 2 Bharara Bleu EDP 100ml
frag(bc="0850050062073", vendor=BH, title="Bharara Bleu Eau de Parfum 100ml", gender="Men", size="100", price="59.49", qty=2,
     pyr=[("Top", "Orange, Bergamot, Lemon"), ("Heart", "Wild Berries"), ("Base", "White Musk, Amber, Vanilla")],
     family="Citrus · Fruity · Musky", best_for="Daytime, dates and nights out, spring and summer",
     hook="Bright and juicy – a burst of orange, lemon and bergamot over wild berries and a soft vanilla-musk trail.",
     opening="Bharara Bleu Eau de Parfum 100ml is a sparkling citrus fragrance for men, introduced by Bharara Beauty in 2021. "
             "It opens with a zesty trio of orange, bergamot and lemon that feels clean and instantly uplifting. "
             "Wild berries in the heart add a sweet, fruity juiciness, turning the freshness into something more playful and modern. "
             "As it dries down, white musk, amber and vanilla give the scent a smooth, gently sweet warmth that stays close and comfortable. "
             "The eau de parfum concentration gives it more depth and staying power than a lighter eau de toilette.",
     love=[("Feel-good freshness", "a bright citrus opening that lifts the mood from the first spray."),
           ("Sweet but grown-up", "berries and vanilla add charm without tipping into sugary."),
           ("Easy crowd-pleaser", "fresh enough for daytime, smooth enough for an evening out."),
           ("Generous size", "a 100ml bottle for anyone who wears it often.")],
     faqs=[("What does Bharara Bleu smell like?", "Like freshly squeezed citrus with a handful of berries: orange, lemon and bergamot first, a juicy fruity heart, then a soft finish of musk, amber and vanilla."),
           ("Can women wear Bharara Bleu?", "It is sold as a men's fragrance, but its citrus, berry and vanilla character has a broad appeal and some retailers describe it as unisex – wear it if you love the scent."),
           ("Is Bharara Bleu good for summer?", "Yes. The citrus-led opening and juicy berries make it fresh and easy in warm weather, while the musky base keeps it from fading too quickly.")],
     note="EAN 850050062073 = John Beerens (Bleu EDP 100ml). Notes = John Beerens + FragranceNet + FragranceX + Perfume.com + ArabicParfums (all identical); Cosmetify base 'woody'; TJ Hughes pyramid contradicts – not used. "
          "2021 = FragranceNet + FragranceX + Perfume.com. Family not stated consistently – described from the agreed notes. Gender: supplier Men kept; FragranceNet/ArabicParfums/Cosmetify men, FragranceX/Perfume.com unisex. "
          "Inspired-by claim (Parfums de Marly Layton) only on ArabicParfums – not used. Vendor 'Bharara' (supplier brand 'Bharara Beauty'); new brand collection Bharara.",
     seo_t="Bharara Bleu Eau de Parfum 100ml – Men's Fresh Citrus Fragrance",
     seo_d="Shop Bharara Bleu 100ml Eau de Parfum for men: a fresh citrus fragrance with orange, bergamot, wild berries and vanilla. Free UK delivery over £40.",
     of=["Citrus", "Fruity", "Musky"], fr=["Citrus", "Fruity", "Vanilla"], pname="Bleu")

# ---------------------------------------------------------------- 3 Bharara King EDP 100ml
frag(bc="0850050062035", vendor=BH, title="Bharara King Eau de Parfum 100ml", gender="Men", size="100", price="52.99", qty=5,
     pyr=[("Top", "Orange, Lemon, Bergamot"), ("Heart", "Fruity Notes"), ("Base", "Vanilla, White Musk, Amber")],
     family="Citrus · Fruity · Amber", best_for="Evenings, special occasions and year-round signature wear",
     hook="Regal and smooth – sunny citrus and ripe fruit melting into a rich base of vanilla, amber and white musk.",
     opening="Bharara King Eau de Parfum 100ml is a confident fruity-citrus fragrance for men from Bharara Beauty. "
             "The first impression is radiant and fresh, with orange, lemon and bergamot catching the light. "
             "A fruity heart then brings warmth and roundness, so the citrus never feels sharp. "
             "The royal name shows in the drydown, where vanilla, amber and white musk build a plush, enveloping finish that feels luxurious on skin. "
             "As an eau de parfum it has a fuller, longer-lasting presence than an eau de toilette.",
     love=[("Fit for a statement", "a fragrance with enough richness for nights out and celebrations."),
           ("Fresh meets warm", "bright citrus up top, a smooth amber-vanilla finish below."),
           ("Easy to gift", "a crowd-pleasing fresh-to-warm character that suits most men who like sweeter scents."),
           ("Versatile through the year", "fresh enough for warmer days, cosy enough for winter evenings.")],
     faqs=[("Is Bharara King Eau de Parfum the same as King Parfum?", "No. King Parfum is a separate, more concentrated version; this listing is the original King Eau de Parfum in 100ml. There are also King Gold Edition and King Soleil flankers."),
           ("What does Bharara King smell like on skin?", "It starts fresh and zesty with orange, lemon and bergamot, turns fruity and smooth, then settles into a warm, slightly sweet trail of vanilla, amber and white musk."),
           ("Is it a good gift for him?", "Yes – it has a crowd-pleasing fresh-to-warm character that is easy to like, which makes it a safe birthday or Christmas present.")],
     note="EAN 850050062035 = John Beerens (King EDP; page URL says 200ml, no size stated – 100ml = Notino UK + FragranceX + FilledWithBarakah + IntenseOud + Walmart). "
          "Notes = Notino UK + John Beerens + FragranceX + FilledWithBarakah + IntenseOud + Walmart (identical); Catch second pyramid conflicts – not used. Heart given only as 'fruits' – no fruit named. "
          "Year/perfumer not confirmed (left out); family not consistent – described from agreed notes. No bottle claims (not confirmed). Men = supplier + Notino + FragranceX; Parfumo unisex. Vendor 'Bharara'.",
     seo_t="Bharara King Eau de Parfum 100ml – Men's Fruity Amber Fragrance",
     seo_d="Shop Bharara King 100ml Eau de Parfum for men: citrus, ripe fruit, vanilla, amber and white musk in a rich, regal fragrance. Free UK delivery over £40.",
     of=["Citrus", "Fruity", "Oriental"], fr=["Citrus", "Fruity", "Vanilla"], pname="King")

# ---------------------------------------------------------------- 4 Boucheron Pour Homme EDP 100ml
frag(bc="3386460036429", vendor=BO, title="Boucheron Pour Homme Eau de Parfum 100ml", gender="Men", size="100", price="41.49", qty=1,
     pyr=[("Top", "Bergamot, Verbena"), ("Heart", "Coriander, Basil"), ("Base", "Patchouli, Sandalwood")],
     family="Citrus · Woody · Aromatic", best_for="Office, smart occasions and evenings, all year round",
     hook="Elegant and aromatic – bergamot and verbena over coriander and basil, grounded in patchouli and sandalwood.",
     opening="Boucheron Pour Homme Eau de Parfum 100ml is a refined citrus woody aromatic fragrance for men from the Parisian jewellery house. "
             "It opens clean and bright with bergamot and lemony verbena, an instantly fresh and polished start. "
             "The heart turns herbal and gently spicy as coriander and basil come through, giving the scent its distinguished, aromatic character. "
             "In the base, patchouli and creamy sandalwood add depth and a smooth, lasting warmth. "
             "The eau de parfum interprets the house's signature men's scent with a richer, more intense feel than the eau de toilette.",
     love=[("Jeweller's elegance", "a polished, tailored scent from one of Paris's great jewellery houses."),
           ("Fresh yet substantial", "citrus and herbs on top, warm woods underneath."),
           ("Made for the working week", "smart and understated – ideal for the office or a business dinner."),
           ("A bottle like a watch", "wide shoulders and gadrooned edges inspired by Boucheron's Reflet watch.")],
     faqs=[("What is the difference between Boucheron Pour Homme Eau de Parfum and Eau de Toilette?", "They are different compositions. The Eau de Parfum is a more focused citrus woody aromatic of bergamot, verbena, coriander, basil, patchouli and sandalwood, while the Eau de Toilette is a broader citrus-aromatic blend with lavender, florals and amber."),
           ("When is it best worn?", "Its fresh, aromatic character makes it easy to wear all year, from the office to a smart evening."),
           ("Does it suit a man who likes understated fragrances?", "Yes. It is refined rather than loud – a clean, herbal citrus opening and a smooth woody finish.")],
     note="EAN 3386460036429 = Shop-Apotheke (Pour Homme EDP 100ml) + Carrefour UAE product ID. Notes = Interparfums (licensee) + Sweetcare (identical); Carrefour 'specification' close; Notino EDP page repeats EDT pyramid – not used. "
          "Citrus woody aromatic + Reflet-watch bottle = Interparfums. Launch year and perfumer not confirmed for the EDP – left out. Men = supplier + all sources. New brand collection Boucheron.",
     seo_t="Boucheron Pour Homme Eau de Parfum 100ml – Men's Woody Aromatic",
     seo_d="Shop Boucheron Pour Homme 100ml Eau de Parfum for men: a citrus woody aromatic of bergamot, verbena, basil and sandalwood. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Aromatic"], fr=["Citrus", "Woody", "Sandalwood"], pname="Pour Homme")

# ---------------------------------------------------------------- 5 Boucheron Pour Homme EDT 100ml
frag(bc="3386460036405", vendor=BO, title="Boucheron Pour Homme Eau de Toilette 100ml", gender="Men", size="100", price="32.49", qty=5,
     pyr=[("Top", "Lemon, Bergamot, Orange, Mandarin, Verbena, Lavender, Basil"),
          ("Heart", "Jasmine, Rose, Carnation, Lily of the Valley, Iris, Ylang-Ylang"),
          ("Base", "Sandalwood, Vetiver, Amber, Benzoin, Musk, Tonka Bean")],
     family="Citrus · Aromatic · Woody", best_for="Daytime, the office and warmer months",
     hook="A classic citrus aromatic – sparkling lemon and bergamot, lavender and basil, warmed by amber and sandalwood.",
     opening="Boucheron Pour Homme Eau de Toilette 100ml is the house's original men's fragrance, a citrus aromatic first launched in 1991. "
             "It opens with a generous splash of lemon, bergamot, orange and mandarin, threaded with verbena, lavender and basil for a crisp, barbershop-clean feel. "
             "A soft floral heart of jasmine, rose, carnation and iris adds refinement and a hint of spice. "
             "It dries down to a smooth, warm base of sandalwood, vetiver, amber, benzoin and tonka bean that keeps the freshness grounded. "
             "As an eau de toilette it is lighter and breezier than the Pour Homme Eau de Parfum.",
     love=[("A true classic", "a 1991 original that still feels fresh, clean and well-dressed."),
           ("Citrus with character", "lavender, basil and a floral heart give it more depth than a simple cologne."),
           ("Office-friendly", "polished and approachable for everyday wear."),
           ("Iconic bottle", "Boucheron's watch-inspired bottle makes it a handsome gift.")],
     faqs=[("Is this the original Boucheron Pour Homme?", "Yes. The Eau de Toilette is the house's first men's fragrance from 1991; the Eau de Parfum is a different, more focused composition."),
           ("Is Boucheron Pour Homme EDT good for summer?", "Yes. Its bright citrus and herbal opening makes it refreshing on warm days, and the amber-sandalwood base keeps it smooth."),
           ("How long does it last?", "As an eau de toilette it is lighter than an eau de parfum; a few sprays give a fresh presence, and you can top up during the day if you want more.")],
     note="EAN 3386460036405 = WatchMaxx (Pour Homme EDT 3.3oz). Notes = WatchMaxx + Allbeauty + Notino UK/FR (agree on top/heart; base agreed notes only – oakmoss and incense only on WatchMaxx/Allbeauty, left out); Printemps simplified pyramid. "
          "1991 = WatchMaxx + Notino UK; citrus aromatic = Notino + Allbeauty; first men's fragrance = Printemps. Perfumer not confirmed – left out. Men = supplier + all sources.",
     seo_t="Boucheron Pour Homme Eau de Toilette 100ml – Men's Citrus Aromatic",
     seo_d="Shop Boucheron Pour Homme 100ml Eau de Toilette for men: the 1991 citrus aromatic of lemon, bergamot, lavender and sandalwood. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Woody"], fr=["Citrus", "Lavender", "Floral"], pname="Pour Homme", **EDT)

# ---------------------------------------------------------------- 6 Boucheron Quatre EDP 100ml (women)
frag(bc="3386460066075", vendor=BO, title="Boucheron Quatre Eau de Parfum 100ml", gender="Women", size="100", price="46.49", qty=5,
     pyr=[("Top", "Bitter Orange, Green Mandarin, Currant"), ("Heart", "Rose, Jasmine"), ("Base", "Cedarwood, Blond Woods, Musk")],
     family="Floral · Fruity · Woody", best_for="Daytime, celebrations and gifting, spring and summer",
     hook="Radiant and joyful – bitter orange and green mandarin over a bouquet of rose and jasmine, resting on soft woods and musk.",
     opening="Boucheron Quatre Eau de Parfum 100ml is a luminous floral fruity fragrance for women, launched in 2015 and named after Boucheron's celebrated Quatre ring. "
             "It opens with a sparkling, slightly bitter citrus of orange and green mandarin, lifted by a tart touch of currant. "
             "The heart blooms into a feminine bouquet of rose and jasmine, fresh rather than heavy. "
             "A clean base of cedarwood, blond woods and musk gives the florals a smooth, glowing finish. "
             "Just as the ring layers four bands into one design, the scent layers citrus, flowers and woods into a bright, elegant whole.",
     love=[("Inspired by fine jewellery", "a fragrance that echoes the house's iconic Quatre ring."),
           ("Bright, modern florals", "rose and jasmine made fresh and sparkling by citrus and currant."),
           ("Easy elegance", "polished enough for occasions, light enough for everyday."),
           ("A beautiful gift", "a name and a house with real jewellery heritage make it feel special to give.")],
     faqs=[("What does Boucheron Quatre smell like?", "Bright and fresh at first – bitter orange, green mandarin and currant – then softly floral with rose and jasmine, finishing clean and woody with cedar and musk."),
           ("Is this the women's Quatre or Quatre Pour Homme?", "This is the original women's Quatre Eau de Parfum from 2015. Quatre Pour Homme, Quatre en Bleu, Quatre Iconic and Quatre Absolu de Nuit are separate fragrances."),
           ("When is the best time to wear it?", "Its radiant citrus and florals shine in spring and summer and in the daytime, but it is elegant enough for celebrations all year round.")],
     note="EAN 3386460066075 = Superdrug (Quatre EDP 100ml) + Shop-Apotheke AT (Quatre Pour Femme EDP 100ml). Notes = Parfumo + Printemps UK + NST launch post (agreed notes; currant = Parfumo + NST, musk = Parfumo + NST; 'Bulgarian' origin left out). "
          "Superdrug/Shop-Apotheke give a different pyramid (grapefruit, apple, peach, vanilla, caramel) – not used. 2015 + Quatre ring = Parfumo + NST; floral fruity = Parfumo + Printemps + Superdrug. Women = supplier + all sources.",
     seo_t="Boucheron Quatre Eau de Parfum 100ml – Women's Floral Fruity",
     seo_d="Shop Boucheron Quatre 100ml Eau de Parfum for women: a radiant floral fruity scent of bitter orange, rose, jasmine and cedar. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Rose", "Jasmine", "Fruity"], pname="Quatre")

# ---------------------------------------------------------------- 7 Clinique All-in-One Cleansing Micellar Milk 200ml (Types 1 & 2)
item("Skincare", "0192333013328", "Clinique All About Clean All-in-One Cleansing Micellar Milk + Makeup Remover 200ml – Very Dry to Dry Combination Skin",
     CL, "Unisex", "28.99", 5, "Cleansing Milk", "200", "ml", "face-cleanser", GPC["skin-care"], {"age-group": ["Adults"]},
     [CL, "Unisex", "Skincare", "Cleanser", "Micellar Milk", "Makeup Remover", "All About Clean", "Dry Skin"],
     ("Clinique All-in-One Cleansing Micellar Milk 200ml – Dry Skin Cleanser",
      "Shop Clinique All-in-One Cleansing Micellar Milk + Makeup Remover 200ml for very dry to dry combination skin. Removes face, lip and eye makeup in one step."),
     "A creamy micellar milk that cleanses and lifts away face, eye and lip makeup in one gentle, comforting step.",
     "Clinique All About Clean All-in-One Cleansing Micellar Milk + Makeup Remover 200ml is a dual-purpose cleanser for very dry to dry combination skin (Clinique skin types 1 and 2), suitable for everyone. "
     "Its creamy micellar formula cleanses skin of pollution and impurities while removing face, lip and eye makeup at the same time, so you can skip a separate remover. "
     "Glycerin, vitamin E and algae extract give a softer, more conditioning cleanse that leaves drier skin feeling comfortable rather than tight. "
     "It is suitable for sensitive eyes and contact lens wearers, and non-acnegenic.",
     [keys(("Glycerin", "helps keep skin feeling soft and comfortable while you cleanse."),
           ("Vitamin E", "a conditioning antioxidant for a gentler cleanse."),
           ("Algae extract", "part of the softening, conditioning formula.")),
      how("Gently massage over a dry face, lips and eyes.",
          "Tissue off or rinse with water.")],
     [("Brand", CL), ("Product Name", "All-in-One Cleansing Micellar Milk + Makeup Remover"), ("Product Type", "Micellar cleansing milk and makeup remover"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Very dry to dry combination (Clinique skin types 1 & 2)"),
      ("Formula", "Non-acnegenic; free of SLS and synthetic colours"), ("Best For", "Daily cleansing and makeup removal for drier skin")],
     [("Two steps in one", "cleanses and removes makeup – including eye and lip makeup – in a single step."),
      ("Comfort for drier skin", "a creamy milk texture that won't leave skin feeling stripped."),
      ("Gentle on eyes", "suitable for sensitive eyes and contact lens wearers."),
      ("Thoughtful packaging", "the bottle is made with 96% plant-derived plastic.")],
     [("Does it remove eye makeup?", "Yes. It is designed to remove face, lip and eye makeup, and it is suitable for sensitive eyes and contact lens wearers."),
      ("Which skin type is this version for?", "This is the creamy formula for very dry to dry combination skin (Clinique types 1 and 2). Clinique makes a separate milky-liquid version for combination oily to oily skin."),
      ("Do I need to rinse it off?", "No – you can simply tissue it off, or rinse with water if you prefer.")],
     "done",
     "Clinique UK + John Lewis + Boots + Ulta (dual-use micellar milk, cleanses pollution/impurities, removes face/lip/eye makeup; glycerin + vitamin E + algae extract = Clinique UK + Ulta; how to use = JL + Boots + Ulta; "
     "sensitive eyes/contact lens + non-acnegenic = Clinique UK + JL + Boots; SLS/synthetic colour free = Clinique UK; 96% plant-derived plastic bottle = JL + Boots). Fragrance-free/derm-tested only on Ulta – left out. "
     "EAN 0192333013328 not found online. Title keeps supplier's 'All About Clean' range name. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Clinique iD Active Cartridge Concentrate for Imperfections 10ml
item("Skincare", "0192333042335", "Clinique iD Active Cartridge Concentrate for Imperfections 10ml",
     CL, "Unisex", "19.99", 4, "Face Serum", "10", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [CL, "Unisex", "Skincare", "Face Concentrate", "Clinique iD", "Imperfections", "Salicylic Acid", "Blemish Care"],
     ("Clinique iD Active Cartridge Concentrate for Imperfections 10ml",
      "Shop Clinique iD Active Cartridge Concentrate for Imperfections 10ml. A salicylic acid booster for your Clinique iD base, for clearer-looking skin."),
     "A targeted salicylic acid booster that clicks into your Clinique iD moisturiser to help skin look clearer.",
     "Clinique iD Active Cartridge Concentrate for Imperfections 10ml is a customisable skincare concentrate, suitable for everyone, that you insert into a Clinique iD Dramatically Different hydrating base (sold separately). "
     "Once combined, every pump delivers your moisturiser together with the concentrate, so hydration and blemish care happen in one step. "
     "Its key active is salicylic acid, which helps slough off dulling surface cells and minimise the look of imperfections for clearer-looking skin. "
     "It is particularly suited to oily and blemish-prone skin.",
     [keys(("Salicylic acid", "helps exfoliate dulling surface skin cells and target the look of imperfections.")),
      how("The first time, insert the cartridge into your Clinique iD hydrating base until it clicks into place.",
          "Use twice a day, morning and night.",
          "Apply to face and throat all over, or where needed. Avoid the eye area.")],
     [("Brand", CL), ("Product Name", "Clinique iD Active Cartridge Concentrate for Imperfections"), ("Product Type", "Active cartridge concentrate for Clinique iD"),
      ("Volume", "10ml / 0.34 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily and blemish-prone skin"),
      ("Formula", "Fragrance free"), ("Best For", "Daily morning and evening use as part of a Clinique iD routine")],
     [("Custom-made routine", "pair it with the Clinique iD base that suits your skin type."),
      ("One pump, two jobs", "hydration and blemish care together, morning and night."),
      ("Targets imperfections", "salicylic acid helps reveal clearer-looking skin."),
      ("Easy refill", "swap in a new cartridge whenever you run out.")],
     [("Do I need anything else to use this cartridge?", "Yes. It is a concentrate only, designed to be inserted into a Clinique iD Dramatically Different hydrating base, which is sold separately."),
      ("Who is the Imperfections cartridge best for?", "It is aimed at skin with breakouts and imperfections, and is ideal for oily, blemish-prone skin types."),
      ("Can I use it around my eyes?", "No – apply it to the face and throat, all over or where needed, but avoid the eye area.")],
     "done",
     "Lookfantastic + Beauty Bay + Brown Thomas + Flannels + Notino UK + Myer (Clinique iD Active Cartridge Concentrate for Imperfections 10ml; insert into iD base sold separately; salicylic acid = all; "
     "'helps slough off dulling surface cells' = Myer + Flannels; oily/acne-prone = Lookfantastic; how to use = Brown Thomas + Lookfantastic + Flannels; fragrance-free = Notino + Myer). "
     "Cartridge colour not confirmed – left out. Supplier '2 For Imperfections' wording not used by any source – title uses brand name. EAN 0192333042335 not found online; several retailers out of stock/coming soon. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Aveda Control Paste 75ml
item("Haircare", "0018084967232", "Aveda Control Paste Finishing Paste 75ml", AV, "Unisex", "29.49", 5,
     "Hair Styling", "75", "ml", "hair-wax", GPC["hair-care"], {},
     [AV, "Unisex", "Haircare", "Styling Paste", "Control Paste", "Medium Hold", "Texture", "Vegan"],
     ("Aveda Control Paste Finishing Paste 75ml – Medium Hold Styling Paste",
      "Shop Aveda Control Paste 75ml, a vegan finishing paste with a pliable, medium hold for smooth, high-textured, low-sheen styles on all hair types."),
     "A smooth, non-sticky finishing paste for buildable texture and pliable control – without the stiffness.",
     "Aveda Control Paste Finishing Paste 75ml is a unisex styling paste that gives hair a high-textured, low-sheen look that is smooth rather than sticky. "
     "It offers a pliable, medium hold, so you can shape, define and piece out your style while keeping natural movement. "
     "The texture is buildable: start with a little for subtle definition and add more for a stronger, more sculpted finish. "
     "It suits all hair types and is 100% vegan and Leaping Bunny approved.",
     [keys(("Castor seed oil", "part of the plant-derived base that gives the paste its smooth, workable texture."),
           ("Annatto seed extract", "a plant extract in the Control Paste formula.")),
      how("Emulsify a small amount between your palms.",
          "Work through dry hair with your fingertips to shape and texturise.",
          "Add more as desired for extra definition.")],
     [("Brand", AV), ("Product Name", "Control Paste"), ("Product Type", "Finishing paste"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types"),
      ("Hold & Finish", "Pliable medium hold, high texture, low sheen"), ("Best For", "Everyday textured, flexible styles")],
     [("Control without rigidity", "a pliable hold that lets you restyle through the day."),
      ("Texture you can build", "go from subtle to sculpted by adding a little more."),
      ("Never sticky", "smooth to work with and easy to spread through hair."),
      ("Vegan and cruelty free", "100% vegan and Leaping Bunny approved.")],
     [("What kind of hold does Control Paste give?", "A pliable, medium hold – enough to shape and define your style while keeping it flexible and natural-looking."),
      ("Is it shiny?", "No. It gives a high-textured, low-sheen look, so hair looks styled without a greasy shine."),
      ("Should I use it on wet or dry hair?", "Aveda UK recommends working it through dry hair with your fingertips; Aveda notes it can also be used on damp hair.")],
     "done",
     "EAN 0018084967232 = Superdrug ('Aveda Control Paste Finishing Paste 75ml', no longer available online). 75ml = aveda.com + John Lewis + Superdrug (aveda.co.uk now shows 50ml). "
     "High-textured low-sheen smooth not sticky = aveda.co.uk + John Lewis; pliable medium hold = aveda.com + Superdrug; all hair types = aveda.com + aveda.co.uk + JL + Escentual; how to use = aveda.co.uk + JL; "
     "vegan = aveda.com + JL + Escentual; Leaping Bunny = aveda.com + Escentual. Ingredients from aveda.com INCI (castor seed oil, annatto); flax (JL only) not used. Finish 'matt' vs 'natural' conflicting – low sheen used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Aveda Damage Remedy Restructuring Conditioner 40ml
item("Haircare", "0018084945421", "Aveda Damage Remedy Restructuring Conditioner 40ml", AV, "Unisex", "12.49", 5,
     "Conditioner", "40", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged"], "conditioner-effect": ["Strengthening", "Shine"]},
     [AV, "Unisex", "Haircare", "Conditioner", "Damage Remedy", "Damaged Hair", "Travel Size", "Vegan"],
     ("Aveda Damage Remedy Restructuring Conditioner 40ml – Travel Size",
      "Shop Aveda Damage Remedy Restructuring Conditioner 40ml, a vegan conditioner with quinoa protein for damaged, weakened hair. Free UK delivery over £40."),
     "A restructuring conditioner with quinoa protein that helps damaged hair feel stronger, softer and shinier.",
     "Aveda Damage Remedy Restructuring Conditioner 40ml is the travel size of Aveda's daily conditioner for hair weakened by chemical processing, heat styling and environmental exposure, suitable for everyone. "
     "It helps repair and re-moisturise damaged hair, restoring movement, silkiness and shine. "
     "Quinoa protein is the star ingredient for stronger-looking hair, supported by barley, sandalwood and phellodendron bark extract. "
     "It is part of Aveda's three-step Damage Remedy restructuring system and is 100% vegan.",
     [keys(("Quinoa protein", "helps hair look and feel stronger."),
           ("Barley", "part of the plant-based restructuring blend."),
           ("Sandalwood and phellodendron bark extract", "botanical extracts in the Damage Remedy formula.")),
      how("Use after Damage Remedy Restructuring Shampoo: apply to wet hair, then rinse.",
          "Follow with Damage Remedy Daily Hair Repair.",
          "Once a week, replace the conditioner with Damage Remedy Intensive Restructuring Treatment.")],
     [("Brand", AV), ("Product Name", "Damage Remedy Restructuring Conditioner"), ("Product Type", "Restructuring conditioner (travel size)"),
      ("Volume", "40ml / 1.35 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Damaged hair – chemically treated, heat-styled or weathered"),
      ("Formula", "100% vegan"), ("Best For", "Travel, the gym bag or trying the range before the full size")],
     [("Stronger-looking hair", "quinoa protein helps weakened hair look and feel more resilient."),
      ("Softness and shine", "re-moisturises for silky, glossy movement."),
      ("Pocket-sized", "a 40ml tube that fits in hand luggage and gym bags."),
      ("Vegan and plant-powered", "Aveda's botanical approach in a travel-friendly size.")],
     [("Is Damage Remedy Conditioner good for bleached or coloured hair?", "Yes. It is made for hair weakened by chemical processes such as colouring and bleaching, as well as heat styling and environmental exposure."),
      ("Can I take this size on a plane?", "Yes. At 40ml it is well under the 100ml limit for liquids in hand luggage."),
      ("Do I need to use the whole Damage Remedy range?", "It works on its own as a daily conditioner, but Aveda designed it as step two of a system: Restructuring Shampoo, then this conditioner, then Daily Hair Repair, with the Intensive Restructuring Treatment once a week.")],
     "done",
     "EAN 0018084945421 = Superdrug ('Damage Remedy Restructuring Conditioner 40ml', travel size). 40ml also = Liberty; aveda.co.uk sells 200ml and mentions the 40ml tube. "
     "Claims (weakened by chemical processes/heat/environment, repair + re-moisturise, movement/silkiness/shine), quinoa protein + barley + sandalwood + phellodendron, 3-step system + weekly treatment = aveda.co.uk + Liberty. "
     "Vegan = Liberty + Aveda site banner. Contains dimethicone – no silicone-free claim. 'Apply to wet hair, rinse' is the standard conditioner step (no step-by-step on either source). Supplier gender Unisex kept.")

write_outputs()
