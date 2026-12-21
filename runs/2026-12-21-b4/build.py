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
BAL, BIO, CLA, AV = "Baldessarini", "Biotherm", "Clarins", "Aveda"
SET = "50ml Eau de Toilette + 200ml Shower Gel"
SIG = [("Top", "Pink Pepper, Cypress, Bergamot, Apple"), ("Heart", "Akigalawood, Fern, Patchouli"), ("Base", "Amber, Leather, Labdanum, Cypriol")]
SIG_N = ("Signature notes = Mäurer & Wirtz (licensee) + ScentVerdict + Notino UK/FR + makeup.uk (Notino omits cypriol); woody oriental fougère = M&W, aromatic woody fougère = Notino UK; "
         "available from Sept 2020 = M&W + ScentVerdict. Men = supplier + all sources. ")

# ---------------------------------------------------------------- 1 Baldessarini Ambré Eau Fraîche EDT 90ml
frag(bc="4011700907014", vendor=BAL, title="Baldessarini Ambré Eau Fraîche Eau de Toilette 90ml", gender="Men",
     size="90", price="29.49", qty=2,
     pyr=[("Top", "Bergamot, Watermelon"), ("Heart", "Apple, Nutmeg, Sage, Violet, Cypress"), ("Base", "Sandalwood, Leather, Amber, Oak")],
     family="Fresh · Woody · Aromatic", best_for="Daytime, work and weekends, spring and summer",
     hook="Breezy and clean-cut, with watery watermelon and bergamot drifting over sage, cypress and smooth sandalwood.",
     opening="Baldessarini Ambré Eau Fraîche Eau de Toilette 90ml is a fresh woody fragrance for men, created in 2020 as the airy, sea-breeze counterpart to the darker Baldessarini Ambré. "
             "The first spray is cool and sparkling: bergamot brightens a juicy, watery watermelon note. "
             "Underneath, an aromatic heart of sage, cypress and nutmeg meets crisp apple and a soft touch of violet. "
             "Living up to the Ambré name, the drydown keeps a warm amber glow, framed by sandalwood, oak and a hint of leather, so the freshness never feels thin. "
             "As an eau de toilette it has a lighter, easy-going presence that suits everyday wear.",
     love=[("Fresh with backbone", "the clean, watery start settles into warm woods and amber rather than fading away."),
           ("Office-friendly", "polished and quietly confident, never overpowering in close quarters."),
           ("Made for warmer days", "cool and uplifting when the weather heats up."),
           ("The bigger bottle", "a 90ml size for anyone who reaches for it every day.")],
     faqs=[("Does Ambré Eau Fraîche smell like the original Ambré?", "It shares the amber and woody base, but it is a different, lighter scent: the original is a warm woody oriental, while Eau Fraîche is fresh and aromatic, with watermelon, bergamot and sage up front."),
           ("Is it a good choice for hot weather?", "Yes. Its cool, watery opening and aromatic heart make it one of the easier Baldessarini scents to wear on summer days."),
           ("How long does it last?", "As an eau de toilette it is lighter than an eau de parfum; reapply during the day if you want the freshness to stay noticeable.")],
     note="EAN 4011700907014 = Perfume Clearance Centre AU (barcode, 90ml) + Carrefour UAE URL. Notes = Mäurer & Wirtz (licensee) + PCC (identical) + ScentVerdict + makeup.uk; agreed notes only (M&W 'aromatic accord' top and patchouli base left out – not on ScentVerdict). "
          "Fresh woody variant, launched March 2020 = M&W; sizes 50/90ml = M&W. Men = supplier + all sources.",
     seo_t="Baldessarini Ambré Eau Fraîche Eau de Toilette 90ml – Men's Fresh",
     seo_d="Shop Baldessarini Ambré Eau Fraîche 90ml Eau de Toilette for men: fresh woody watermelon, bergamot, sage and sandalwood. Free UK delivery over £40.",
     of=["Fresh", "Woody", "Aromatic"], fr=["Fresh", "Woody"], pname="Ambré Eau Fraîche", **EDT)

# ---------------------------------------------------------------- 2 Baldessarini Ambré Gift Set
frag(bc="4011700906192", vendor=BAL, title="Baldessarini Ambré Eau de Toilette 50ml Gift Set with 200ml Shower Gel", gender="Men",
     size="50", price="34.99", qty=5,
     pyr=[("Top", "Red Apple, Mandarin"), ("Heart", "Violet, Leather"), ("Base", "Amber, Labdanum, Oak, Vanilla")],
     family="Oriental · Woody · Leather", best_for="Evenings, autumn and winter – and Christmas or birthday gifting",
     hook="A warm, sophisticated woody oriental of red apple, supple leather and golden amber – boxed with a matching shower gel.",
     opening="The Baldessarini Ambré Gift Set pairs a 50ml Eau de Toilette for men with a 200ml shower gel in the same scent. "
             "Ambré is the house's classic woody oriental: it opens with crisp red apple and a bright twist of mandarin, then turns smooth and masculine as violet and leather come through. "
             "The name is delivered in the base, where amber and resinous labdanum melt into oak and a soft vanilla warmth that lingers on the skin. "
             "Starting with the shower gel and finishing with the fragrance is a simple way to layer the scent through the day.",
     love=[("Ready to give", "fragrance and shower gel together in one box – no extra shopping or wrapping."),
           ("Layer it up", "wash with the gel, then spray, for a fuller scent trail."),
           ("Grown-up warmth", "leather and amber give it a refined, evening-ready character."),
           ("Cold-weather companion", "rich and cosy for autumn and winter.")],
     faqs=[("What is in the Baldessarini Ambré Gift Set?", "A 50ml Ambré Eau de Toilette spray and a 200ml Ambré shower gel."),
           ("Is this Ambré or Ambré Eau Fraîche?", "It is the original Ambré – the warm woody oriental with apple, leather, amber and vanilla – not the lighter, fresher Eau Fraîche version."),
           ("Who would this gift suit?", "A man who likes warm, polished fragrances with a hint of leather; it makes an easy Christmas, birthday or Father's Day present.")],
     note="EAN 4011700906192 = Notino FR set page (image files, '50 ml EDT + 200 ml gel douche') + Rossmann DE URL. Contents 50ml EDT + 200ml shower gel = Notino FR + Cosmetify (Tira Beauty says shower cream – not used). "
          "Original Ambré (not Eau Fraîche). Notes = Notino UK/FR + Cosmetify agree (apple, mandarin / violet, leather / amber, labdanum, oak, vanilla); whiskey/rum (Cosmetify, Rossmann) and resin/moss (Rossmann) left out. "
          "Oriental woody = Notino + M&W. Men = supplier + all sources.",
     seo_t="Baldessarini Ambré Eau de Toilette 50ml Gift Set – Men's Oriental",
     seo_d="Shop the Baldessarini Ambré Gift Set for men: 50ml Eau de Toilette + 200ml shower gel. A warm woody oriental of apple, leather, amber and vanilla.",
     of=["Oriental", "Woody", "Leather"], fr=["Woody", "Oriental", "Vanilla"], pname="Ambré Gift Set", volume=SET, **EDT)

# ---------------------------------------------------------------- 3 Baldessarini Black EDT 75ml
frag(bc="4011700902699", vendor=BAL, title="Baldessarini Black Eau de Toilette 75ml", gender="Men",
     size="75", price="27.49", qty=5,
     pyr=[("Top", "Pink Pepper, Basil, Icy Accord"), ("Heart", "Geranium, Patchouli, Myrrh"), ("Base", "Tonka Bean, Labdanum, Suede Accord")],
     family="Woody · Oriental · Spicy", best_for="Evenings and nights out, autumn and winter",
     hook="Dark and magnetic – an icy flash of pink pepper and basil giving way to myrrh, tonka and soft suede.",
     opening="Baldessarini Black Eau de Toilette 75ml is a powerful, distinctive woody fragrance for men, launched in 2019. "
             "It starts with a striking contrast: spicy pink pepper and green basil wrapped in a cool, icy accord. "
             "The heart deepens with geranium, earthy patchouli and resinous myrrh, giving the scent its shadowy, multi-faceted character. "
             "True to the name, it finishes dark and smooth, as tonka bean and labdanum settle into a supple suede-leather base. "
             "As an eau de toilette it projects confidently without feeling heavy.",
     love=[("Cool meets warm", "the icy, peppery opening is unusual and memorable."),
           ("Evening presence", "myrrh, tonka and suede give it a sleek, after-dark feel."),
           ("Sharp black bottle", "a striking, masculine design that looks good on any shelf."),
           ("A confident gift", "for the man who prefers a deeper, more intense scent.")],
     faqs=[("What does Baldessarini Black smell like?", "Fresh and peppery for the first few minutes, then warm and resinous, finishing on a smooth, slightly sweet suede and tonka base."),
           ("Is it a daytime or evening fragrance?", "It leans towards evenings and cooler months, though a light application works for the office in winter."),
           ("Is it the same as Baldessarini Ambré?", "No. Black is a separate scent – darker and spicier, built on pepper, myrrh and suede rather than Ambré's apple and amber.")],
     note="EAN 4011700902699 = Notino UK (image files, 75ml) + Carrefour UAE URL ('Classic Black'). Notes = Mäurer & Wirtz (licensee) + Notino UK + Carrefour (Highlights) – same 9 notes; M&W 'ice cream accord' / 'suede accord' vs retailers 'ice' / 'leather' – written as icy accord / suede accord. "
          "Powerful woody, launched Sept 2019, sizes 50/75ml = M&W; oriental woody = Notino. Men = supplier + all sources.",
     seo_t="Baldessarini Black Eau de Toilette 75ml – Men's Woody Spicy Fragrance",
     seo_d="Shop Baldessarini Black 75ml Eau de Toilette for men. A dark woody spicy scent with pink pepper, basil, myrrh, tonka and suede. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Spicy", "Oriental"], pname="Black", **EDT)

# ---------------------------------------------------------------- 4 Baldessarini Signature EDT 50ml
frag(bc="4011700908103", vendor=BAL, title="Baldessarini Signature Eau de Toilette 50ml", gender="Men",
     size="50", price="29.49", qty=5, pyr=SIG,
     family="Woody · Oriental · Fougère", best_for="Office, smart-casual days and dinners, all year round",
     hook="Smart and modern – crisp apple and pink pepper sharpened by cypress, over a polished core of akigalawood and amber.",
     opening="Baldessarini Signature Eau de Toilette 50ml is a woody oriental fougère for men, introduced in 2020. "
             "It begins with a lively burst of bergamot and apple, spiked with pink pepper and the green, resinous freshness of cypress. "
             "At its heart, akigalawood, a modern woody note, joins fern and patchouli in a classic fougère structure. "
             "The base brings warmth and texture, with amber, labdanum, cypriol and a hint of leather giving the clean-cut opening a confident, tailored finish. "
             "As an eau de toilette, it is easy to wear from morning meetings to evening plans.",
     love=[("A modern fougère", "a timeless men's structure updated with akigalawood and pink pepper."),
           ("Versatile", "fresh enough for work, warm enough for a dinner out."),
           ("Handy size", "a 50ml bottle that's easy to keep at home or carry when travelling."),
           ("Easy to gift", "a refined designer scent most men will enjoy.")],
     faqs=[("What is a fougère fragrance?", "A classic family of men's scents built on fresh, herbal and woody notes – in Signature you'll notice fern and patchouli at the heart, framed by cypress up front and amber and leather in the base."),
           ("Is Signature suitable for everyday wear?", "Yes. Its fresh, peppery opening and polished woods make it a versatile choice for the office and weekends alike."),
           ("How is Signature different from Baldessarini Black?", "Signature is fresher and more aromatic – a fougère built on apple, cypress and fern – while Black is darker and spicier, with myrrh, tonka and suede.")],
     note="EAN 4011700908103 = Qogita (B2B wholesaler, GTIN, 50ml) only – no consumer retailer page; 50ml size = Notino FR + makeup.uk. " + SIG_N,
     seo_t="Baldessarini Signature Eau de Toilette 50ml – Men's Woody Fougère",
     seo_d="Shop Baldessarini Signature 50ml Eau de Toilette for men. A woody fougère with apple, pink pepper, akigalawood and amber. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Fougere"], fr=["Woody", "Spicy"], pname="Signature", **EDT)

# ---------------------------------------------------------------- 5 Baldessarini Signature EDT 90ml
frag(bc="4011700908110", vendor=BAL, title="Baldessarini Signature Eau de Toilette 90ml", gender="Men",
     size="90", price="35.99", qty=2, pyr=SIG,
     family="Woody · Aromatic · Fougère", best_for="Daily wear, work and evenings out, all year round",
     hook="A confident woody fougère where bergamot, apple and cypress lead into fern, patchouli and a warm amber-leather base.",
     opening="Baldessarini Signature Eau de Toilette 90ml is a men's woody fougère that has been part of the Baldessarini line-up since 2020. "
             "It feels bright and assured from the start, as bergamot and apple are lifted by pink pepper and aromatic cypress. "
             "The scent then turns greener and more textured, with fern and patchouli wrapped around akigalawood. "
             "Over time it settles close to the skin on amber, labdanum, cypriol and a soft leather note – the warm, tailored finish that gives Signature its name as a calling-card scent. "
             "The eau de toilette concentration keeps it fresh enough for regular wear.",
     love=[("Everyday signature", "a reliable, well-groomed scent you can wear on repeat."),
           ("Fresh to warm", "a crisp, peppery start that dries down to smooth amber and leather."),
           ("The generous bottle", "90ml for daily use."),
           ("Polished gift", "a classic choice for birthdays, Christmas or Father's Day.")],
     faqs=[("What does Baldessarini Signature smell like?", "Crisp and peppery at first, with apple and bergamot, then green and woody, finishing warm with amber and a touch of leather."),
           ("Which season suits it best?", "It works all year round: fresh enough for spring and summer days, with a warm base that holds up in autumn and winter."),
           ("Is the 90ml the same fragrance as the 50ml?", "Yes. It is the same Signature Eau de Toilette, in a larger bottle.")],
     note="EAN 4011700908110 = Notino FR (image files; 50/90ml offered) + Carrefour UAE URL (90ml EDT men). " + SIG_N,
     seo_t="Baldessarini Signature Eau de Toilette 90ml – Men's Woody Fougère",
     seo_d="Shop Baldessarini Signature 90ml Eau de Toilette for men: a woody fougère of bergamot, apple, cypress, amber and leather. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fougere"], fr=["Woody", "Fresh"], pname="Signature", **EDT)

# ---------------------------------------------------------------- 6 Baldessarini Signature Gift Set
frag(bc="4011700908172", vendor=BAL, title="Baldessarini Signature Eau de Toilette 50ml Gift Set with 200ml Shower Gel", gender="Men",
     size="50", price="41.49", qty=4, pyr=SIG,
     family="Woody · Aromatic · Fougère", best_for="Gifting – Christmas, birthdays and Father's Day – and everyday wear",
     hook="A smart, fresh-woody fougère gift duo – apple and pink pepper over akigalawood, amber and leather, with a matching shower gel.",
     opening="The Baldessarini Signature Gift Set brings together a 50ml Eau de Toilette for men and a 200ml shower gel in the same scent. "
             "Signature is a modern woody fougère: apple, bergamot and pink pepper give it a crisp start, cypress adds a green, aromatic edge, and fern and patchouli build a classic masculine heart around akigalawood. "
             "It dries down to amber, labdanum and leather for a warm, well-groomed finish. "
             "Use the shower gel first and follow with the fragrance to carry the scent from the morning routine through the day.",
     love=[("A complete grooming gift", "fragrance and shower gel, boxed and ready to hand over."),
           ("Scent from shower to evening", "the matching gel lays a fresh base for the Eau de Toilette."),
           ("Easy to like", "a versatile fougère that suits most men and most occasions."),
           ("Good value", "a 50ml fragrance plus a full-size 200ml shower gel.")],
     faqs=[("What is in the Baldessarini Signature Gift Set?", "A 50ml Signature Eau de Toilette spray and a 200ml Signature shower gel."),
           ("Is Signature a good gift for someone who likes fresh scents?", "Yes. It opens fresh and peppery with apple and bergamot, then turns woody and warm, so it pleases fans of both fresh and woody fragrances."),
           ("Can he wear it to work?", "Yes. It is polished and not overpowering, which makes it a good everyday office scent.")],
     note="EAN 4011700908172 = Superdrug UK (marketplace, '50ml EDT + 200ml Shower Gel') + Notino UK set page (image files) + Qogita. Contents 50ml EDT + 200ml shower gel = Notino UK + Superdrug + Qogita (Tira 'shower gel & shampoo' – not used). " + SIG_N,
     seo_t="Baldessarini Signature Eau de Toilette 50ml Gift Set – Men's Fougère",
     seo_d="Shop the Baldessarini Signature Gift Set for men: 50ml Eau de Toilette + 200ml shower gel. A woody fougère with apple, pink pepper, amber and leather.",
     of=["Woody", "Aromatic", "Fougere"], fr=["Woody", "Fresh"], pname="Signature Gift Set", volume=SET, **EDT)

# ---------------------------------------------------------------- 7 Biotherm Homme Aquapower Comfort Gel 75ml
item("Skincare", "3614272975064", "Biotherm Homme Aquapower Comfort Gel 75ml", BIO, "Men", "39.49", 5,
     "Face Gel", "75", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [BIO, "Men", "Skincare", "Face Moisturiser", "Aquapower", "Hydrating", "Dry Skin", "Men's Skincare"],
     ("Biotherm Homme Aquapower Comfort Gel 75ml – Men's Moisturiser",
      "Shop Biotherm Homme Aquapower Comfort Gel 75ml, a cooling men's face gel with Life Plankton, shea butter and ceramide to fight dryness and tightness."),
     "A cooling, non-sticky men's moisturiser that comforts dry, tight skin with Life Plankton, shea butter and ceramide.",
     "Biotherm Homme Aquapower Comfort Gel 75ml is a hydrating face gel for men, made to fight dryness and the effects of external aggressions such as shaving, wind and cold. "
     "It pairs Biotherm's signature Life Plankton thermal water with nourishing shea butter, apricot kernel oil and ceramide NP, plus glycerin, urea and panthenol. "
     "The light water-gel texture feels instantly cool on application, absorbs quickly and leaves no sticky or greasy finish – just skin that feels comfortable, softer and soothed. "
     "It suits all skin types and is especially good for skin that is prone to dryness or feels tight after shaving.",
     [keys(("Life Plankton", "Biotherm's thermal-water ingredient at the heart of the Aquapower range."),
           ("Shea butter and apricot kernel oil", "nourish and help relieve dryness and tightness."),
           ("Ceramide NP", "supports a comfortable, protected-feeling skin surface."),
           ("Glycerin, urea and panthenol", "help draw in and hold moisture.")),
      how("Use morning and evening on clean skin, and after shaving.",
          "Dispense one dose into your palm and press onto the face from the centre outwards.",
          "Avoid the eye area and finish on the neck.")],
     [("Brand", BIO), ("Product Name", "Homme Aquapower Comfort Gel"), ("Product Type", "Hydrating face gel moisturiser"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Skin Type", "All skin types, especially dry or dehydration-prone skin"),
      ("Formula", "Free of parabens, mineral oils and EDTA"), ("Best For", "Daily morning and evening care and post-shave comfort, especially in colder months")],
     [("Instant cool-down", "a refreshing feel the moment it touches the skin."),
      ("Comfort for dry skin", "shea butter and apricot oil ease that tight, rough feeling."),
      ("No greasy finish", "absorbs fast, so you can get on with your day."),
      ("Shave-friendly", "a soothing step straight after shaving.")],
     [("What is the difference between Aquapower Comfort Gel and Advanced Gel?", "Comfort Gel is the richer option, with shea butter, apricot kernel oil and ceramide to fight dryness and tightness; Advanced Gel is Biotherm's separate everyday Aquapower moisturiser."),
      ("Can I use it after shaving?", "Yes. Biotherm recommends applying it morning and evening and after shaving, when skin needs comfort most."),
      ("Will it feel heavy or oily?", "No. Despite its nourishing ingredients it is a light water-gel that absorbs quickly and leaves a non-sticky finish.")],
     "done",
     "EAN 3614272975064 = Cocoon Center UK + Galaxus (GTIN); brand page int.biotherm.com BIO216011 (separate from Advanced Gel BIO227202). Fights dryness/external aggressions, cooling, non-sticky, comfortable/softer/soothed = brand + Cocoon. "
     "Ingredients = brand INCI + Cocoon INCI. Free of parabens/mineral oils/EDTA = brand only. Skin type: brand 'all skin types, especially dehydration-prone' vs retailers 'dry skin' – both reflected. How-to = brand. "
     "Clinical % claims not used. Galaxus 'fragrance-free/oil-free' contradicts INCI – not used. Contains parfum. Pump vs jar unclear – not stated. Men = supplier. Advanced Gel FAQ answer kept general (no claim beyond brand page).")

# ---------------------------------------------------------------- 8 Clarins Hydra-Essentiel Silky Cream 30ml
item("Skincare", "3666057097973", "Clarins Hydra-Essentiel [HA²] Silky Cream 30ml", CLA, "Unisex", "23.49", 5,
     "Face Cream", "30", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [CLA, "Unisex", "Skincare", "Face Moisturiser", "Hydra-Essentiel", "Hyaluronic Acid", "Hydrating", "Normal to Dry Skin"],
     ("Clarins Hydra-Essentiel [HA²] Silky Cream 30ml – Hydrating Day Cream",
      "Shop Clarins Hydra-Essentiel [HA²] Silky Cream 30ml, a hyaluronic acid day cream with leaf of life extract that hydrates and plumps normal to dry skin."),
     "A fresh, silky day cream that floods normal to dry skin with hydration and leaves it looking plumper and smoother.",
     "Clarins Hydra-Essentiel [HA²] Silky Cream 30ml is a hydrating day moisturiser for normal to dry skin, suitable for anyone looking for a comfortable daily cream. "
     "At its heart is a Hyaluronic Power Complex that combines low and high molecular weight hyaluronic acid to support the skin's own hydration, alongside organic leaf of life extract and plant extracts including white horehound. "
     "The fresh, silky cream melts straight into the skin, leaving it soft, comfortable and visibly plumped. "
     "This 30ml size is ideal for trying the formula or keeping in a travel bag.",
     [keys(("Hyaluronic Power Complex", "low and high molecular weight hyaluronic acids that support the skin's self-hydration."),
           ("Organic leaf of life extract", "a plant extract at the core of the Hydra-Essentiel range."),
           ("Plant extracts", "including white horehound and seaweed (Furcellaria lumbricalis)."),
           ("Squalane and glycerin", "help soften skin and keep it comfortable.")),
      how("Apply every morning to cleansed face and neck.",
          "Smooth on after your serum.",
          "It contains no SPF, so follow with sun protection during the day.")],
     [("Brand", CLA), ("Product Name", "Hydra-Essentiel [HA²] Silky Cream"), ("Product Type", "Hydrating day face cream"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal to dry skin"),
      ("Texture", "Fresh, silky cream"), ("Best For", "Morning skincare routines, all year round")],
     [("Plumped, hydrated look", "a hyaluronic acid complex for skin that looks fuller and smoother."),
      ("Melts in", "a silky texture that absorbs quickly and feels comfortable all day."),
      ("Clarins plant expertise", "leaf of life and botanical extracts at the core of the formula."),
      ("Try-me size", "30ml to test the cream or keep in your travel kit.")],
     [("Is Hydra-Essentiel Silky Cream right for my skin type?", "It is designed for normal to dry skin. If your skin is oilier, a lighter gel texture may suit you better."),
      ("When should I use it?", "Every morning, after cleansing and your serum. Clarins designed it as a day cream, so it fits neatly into your morning routine."),
      ("Does it contain SPF?", "No. It is a day cream without sun protection, so apply a sunscreen afterwards when you are outdoors.")],
     "done",
     "Name 'Hydra-Essentiel [HA²] Silky Cream' = Clarins UK (supplier: 'Hydra Essentiel Moisturizes & Quenches Silky Face Cream'). 30ml exists = Clarins UK (80092153) + Clarins AU + Clarins US (1 oz). "
     "EAN 3666057097973 NOT found on any page (50ml 3666057097980 in Notino image path suggests sister barcode) – please check the box. Hydrates/plumps, HA complex, leaf of life = Clarins UK + Boots. "
     "Ingredients = Clarins UK + Notino INCI (+ Harrods). Normal to dry = Clarins UK + Boots + Notino. Morning after serum = Clarins UK + Boots; no SPF = Notino. Silky melting texture = 3 sources. "
     "Consumer-test % claims not used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Aveda Brilliant Shampoo 250ml
item("Haircare", "0018084811078", "Aveda Brilliant Shampoo 250ml", AV, "Unisex", "26.99", 5,
     "Shampoo", "250", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [AV, "Unisex", "Haircare", "Shampoo", "Brilliant", "Shine", "Textured Hair", "Vegan"],
     ("Aveda Brilliant Shampoo 250ml – Shine-Enhancing Cleansing Shampoo",
      "Shop Aveda Brilliant Shampoo 250ml, a vegan shampoo with organic aloe and calendula that removes build-up and leaves hair shiny and easy to comb."),
     "A gentle deep-cleansing shampoo that lifts away product build-up and leaves hair glossy, soft and easy to comb.",
     "Aveda Brilliant Shampoo 250ml is a unisex daily shampoo that thoroughly cleanses away product build-up and debris without stripping the hair. "
     "Made with certified organic aloe and calendula, it moisturises as it cleans, helping hair comb through more easily and leaving it shiny, healthy-looking and fresh. "
     "It suits all hair types and is especially good for textured and chemically treated hair that needs cleansing without dryness. "
     "The formula is vegan, and the bottle is made with at least 80% post-consumer recycled plastic.",
     [keys(("Certified organic aloe", "part of Aveda's plant-based cleansing formula."),
           ("Certified organic calendula", "a botanical extract in the Brilliant formula.")),
      how("Massage into wet hair and scalp.",
          "Rinse thoroughly.",
          "Follow with Aveda Brilliant Conditioner.")],
     [("Brand", AV), ("Product Name", "Brilliant Shampoo"), ("Product Type", "Daily deep-cleansing shampoo"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially textured and chemically treated hair"),
      ("Formula", "Vegan"), ("Best For", "Regular washing, especially if you use styling products")],
     [("Clears build-up gently", "lifts away styling residue without leaving hair squeaky or stripped."),
      ("Shine you can see", "leaves hair glossy and healthy-looking."),
      ("Easier combing", "moisturises as it cleanses, so knots slip out more easily."),
      ("Plant-powered", "vegan, with certified organic aloe and calendula.")],
     [("Is it suitable for chemically treated hair?", "It is designed to cleanse without stripping and is especially recommended for textured and chemically treated hair."),
      ("I use a lot of styling products – will it help?", "Yes. Brilliant Shampoo is made to remove product build-up and debris, so it suits anyone who styles their hair often."),
      ("What should I use with it?", "Aveda recommends following with Brilliant Conditioner for extra softness and shine.")],
     "needs-review",
     "needs-review: John Lewis says discontinued; LookFantastic now sells 'Brilliant Shine Boosting Shampoo' (new pack, same formula) – no live Aveda UK page; check which pack the supplier sends (photos/title may need updating). "
     "UPC 0018084811078 = Harvey Nichols. Removes build-up without stripping, moisturises, easier combing, shine = Harvey Nichols + John Lewis + LookFantastic. Vegan = JL + Liberty. 80% PCR bottle = Liberty only. "
     "Ingredients: organic aloe + calendula = HN + JL + Liberty + LF (camellia vs chamomile disagree – left out). All hair types, esp. textured/chemically treated = JL + Liberty + LF. How-to = LF + Liberty (retailer copy). "
     "Scent descriptions conflict (ylang/olibanum vs jasmine/rose) – not used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Aveda Color Control Conditioner 200ml
item("Haircare", "0018084037331", "Aveda Color Control Conditioner 200ml", AV, "Unisex", "28.49", 5,
     "Conditioner", "200", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Colored"], "conditioner-effect": ["Color protection", "Detangling"]},
     [AV, "Unisex", "Haircare", "Conditioner", "Color Control", "Colour Protection", "Silicone-Free", "Vegan"],
     ("Aveda Color Control Conditioner 200ml – Colour-Protecting Conditioner",
      "Shop Aveda Color Control Conditioner 200ml, a vegan, silicone-free conditioner that protects hair colour and detangles. Free UK delivery over £40."),
     "A silicone-free conditioner that helps colour-treated hair stay vibrant, soft and tangle-free – without the weight.",
     "Aveda Color Control Conditioner 200ml is a unisex, plant-derived conditioner for colour-treated hair, made to fight colour fade and protect your shade wash after wash – for up to eight weeks, based on 24 washes. "
     "It conditions, detangles and helps seal the cuticle, leaving hair soft and silky without relying on silicones. "
     "Mineral magnets from rice and corn, bio-fermented arginine and sugar beet work alongside certified organic apricot seed oil, avocado oil, shea butter and coconut oil. "
     "It is 100% vegan and suits all hair types and textures that have been coloured, highlighted or chemically processed.",
     [keys(("Mineral magnets from rice and corn", "part of Aveda's colour-protecting technology."),
           ("Bio-fermented arginine and sugar beet", "plant-derived ingredients in the Color Control formula."),
           ("Certified organic apricot seed oil", "rich in omega-9 to help condition."),
           ("Avocado oil, shea butter and coconut oil", "nourishing plant oils and butters for softness.")),
      how("Use after Aveda Color Control Shampoo.",
          "Massage into wet hair from roots to ends.",
          "Rinse thoroughly.")],
     [("Brand", AV), ("Product Name", "Color Control Conditioner"), ("Product Type", "Colour-protecting conditioner"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Colour-treated hair of all types and textures"),
      ("Formula", "100% vegan, silicone-free"), ("Best For", "Every wash after colouring, all year round")],
     [("Colour that lasts", "helps protect your shade for up to eight weeks (based on 24 washes)."),
      ("Soft without silicones", "silky, manageable hair without the weight."),
      ("Detangles with ease", "conditions and seals the cuticle for smoother hair."),
      ("Vegan and plant-derived", "Aveda's botanical approach in every bottle.")],
     [("Is it suitable for highlighted hair?", "Yes. It is made for colour-treated hair, including highlighted and chemically processed hair."),
      ("Will it weigh down fine hair?", "It is silicone-free and designed to leave hair soft and silky without the weight of silicones, so it suits fine hair as well as thicker textures."),
      ("Do I need the matching shampoo?", "Aveda recommends using it after Color Control Shampoo, massaged from roots to ends and rinsed, as part of its colour-care routine.")],
     "done",
     "UPC 0018084037331 = Harvey Nichols. Name: brand spells 'Color' (US) – kept; retailers 'Colour'. Colour protection up to 8 weeks (24 washes), vegan, silicone-free, detangles/seals cuticle = Aveda UK; colour fade/protect = HN + LF. "
     "Ingredients = Aveda UK + HN + LF. Colour-treated, all hair types/textures, highlighted/chemically processed = HN + LF. How-to roots-to-ends = Aveda UK (LF says lengths and ends). "
     "Supplier gender Unisex kept.")

write_outputs()
