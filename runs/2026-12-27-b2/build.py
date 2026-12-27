import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def snotes(*tiers): return ("Scent Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))
SPRAY_HOW = how("Shake well before use.", "Hold the can upright and spray into the centre of the room, about 30cm away from surfaces.",
                "Do not spray onto skin, fabrics, polished surfaces or near flames. Keep away from children and pets.")
AR, LT, LJ = "Armaf", "Lattafa", "Liu Jo"

def room(bc, title, gender, price, qty, pname, fam_tags, seo, hook, opening, blocks, profile, best, love, faqs, status, note):
    item("Bath & Body", bc, title, LT, gender, price, qty, "Room Spray", "300", "ml", "air-freshener", GPC["home-fragrance"], {},
         [LT, gender, "Bath & Body", "Room Spray", "Air Freshener", pname] + fam_tags, seo, hook, opening, blocks + [SPRAY_HOW],
         [("Brand", LT), ("Product Name", pname), ("Product Type", "Air freshener room spray"), ("Volume", "300ml / 10.1 fl oz"),
          ("Gender", gender), ("Scent Profile", profile), ("Best For", best)], love, faqs, status, note)

# ---------------------------------------------------------------- 1 Armaf Odyssey Mega EDP 60ml
frag(bc="6294015189582", vendor=AR, title="Armaf Odyssey Mega Eau de Parfum 60ml", gender="Men", size="60", price="26.49", qty=1,
     pyr=[("Top", "Orange, Bergamot, Lemon, Ginger, Mint"), ("Heart", "Pineapple, Juniper, Sage, Geranium"), ("Base", "Musk, Tonka Bean, Cedar, Vetiver")],
     family="Woody · Aromatic · Fresh", best_for="The office, daytime and weekends – spring and summer especially",
     hook="A bright, energetic men's scent – zesty citrus, ginger and mint over juicy pineapple and clean cedar.",
     opening="Armaf Odyssey Mega Eau de Parfum 60ml is a men's woody-aromatic fragrance with a fresh, confident character, recognisable at a glance by its bold yellow bottle. "
             "It opens with a lively rush of orange, bergamot and lemon, sharpened by spicy ginger and a cool flash of mint. "
             "The heart turns aromatic, with sage, juniper and geranium lifted by a juicy note of pineapple. "
             "It dries down on cedar and vetiver, softened by musk and a touch of tonka bean, for a clean, smooth finish. "
             "This 60ml eau de parfum is the same fragrance as the larger bottles in an easy-to-carry size.",
     love=[("Instant energy", "a sparkling citrus-ginger opening that feels fresh and invigorating."),
           ("Polished, not sweet", "aromatic herbs and woods keep it crisp and grown-up."),
           ("Easy to wear anywhere", "smart enough for the office, relaxed enough for weekends."),
           ("Compact 60ml bottle", "ideal for travel, the gym bag or trying a new signature scent.")],
     faqs=[("What does Odyssey Mega smell like?", "Fresh and vibrant: zesty citrus, ginger and mint first, then aromatic sage and juniper with a juicy touch of pineapple, settling into clean cedar, vetiver and soft musk."),
           ("Is it like YSL Y?", "Some retailers describe Odyssey Mega as inspired by Yves Saint Laurent Y. It shares that fresh, aromatic-woody style, but it is Armaf's own fragrance."),
           ("Is the 60ml the same as the 100ml?", "Yes. It is the same Odyssey Mega Eau de Parfum, simply in a smaller 60ml bottle.")],
     note="Notes agreed by Notino (ARF03805) + Anabis + Lyko (orange, bergamot, lemon, ginger, mint / pineapple, juniper, sage, geranium (+berries Notino/Lyko) / musk, tonka, cedar, vetiver). "
          "Woody aromatic = Lyko; woody spicy fruity = Anabis; men = all three. 60ml listed by Notino (200/100/60ml); Anabis/Lyko list 100ml only. EAN 6294015189582 not found online. "
          "'Inspired by YSL Y' = Anabis + Emirates Oud. Shopify already has Odyssey Mega 100ml/200ml EDP + body spray (ACTIVE) – this is the 60ml. Supplier gender Men kept.",
     seo_t="Armaf Odyssey Mega Eau de Parfum 60ml – Men's Woody Aromatic",
     seo_d="Shop Armaf Odyssey Mega 60ml Eau de Parfum for men. A fresh woody aromatic scent with citrus, ginger, mint, pineapple and cedar. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fresh"], fr=["Citrus", "Fresh", "Woody"], pname="Odyssey Mega")

# ---------------------------------------------------------------- 2 Lattafa 24 Carat Pure Gold EDP 100ml
frag(bc="6291106063998", vendor=LT, title="Lattafa 24 Carat Pure Gold Eau de Parfum 100ml", gender="Unisex", size="100", price="21.49", qty=1,
     pyr=[("Top", "Oud, Cinnamon, Saffron"), ("Heart", "Rose, Sandalwood"), ("Base", "Vanilla, Amber, Leather, Frankincense, Musk")],
     family="Oriental · Woody · Spicy", best_for="Evenings, celebrations and special occasions – autumn and winter especially",
     hook="An opulent, golden oriental – smoky oud, saffron and rose wrapped in warm vanilla, amber and leather.",
     opening="Lattafa 24 Carat Pure Gold Eau de Parfum 100ml is a unisex oriental-woody fragrance that lives up to its luxurious name with a rich, glowing warmth. "
             "It opens boldly with oud, warmed by cinnamon and saffron for a spiced, resinous first impression. "
             "At the heart, rose softens the woods and blends with creamy sandalwood. "
             "The dry-down is deep and enveloping, with vanilla, amber, smooth leather, frankincense and musk leaving a lingering golden trail. "
             "As an eau de parfum it is generously concentrated, so a few sprays carry well through an evening.",
     love=[("Pure Arabian luxury", "oud, saffron and rose in the classic, opulent Middle Eastern style."),
           ("Warm and enveloping", "vanilla, amber and leather give it a rich, cosy depth."),
           ("Made for special moments", "a scent for evenings, weddings, Eid and celebrations."),
           ("For anyone", "a unisex fragrance loved by men and women who enjoy bold, warm scents.")],
     faqs=[("What does 24 Carat Pure Gold smell like?", "Rich and glowing: smoky oud with cinnamon and saffron, a soft rose and sandalwood heart, then warm vanilla, amber and leather with a hint of incense."),
           ("Is it a strong fragrance?", "It is a full-bodied oriental eau de parfum, so it has a noticeable presence – start with two or three sprays, especially indoors."),
           ("Is it a good gift?", "Yes. Its golden presentation and luxurious oud-rose character make it a lovely gift for anyone who enjoys Arabian perfumes.")],
     note="Pyramid agreed by Parfumo (oud, cinnamon, saffron / rose, sandalwood / vanilla, amber, leather, frankincense, musk) + Carrefour UAE highlights (same pyramid; its spec table lists a different short pyramid) + Anabis flat list (same 10 notes). "
          "EAN 6291106063998 = Anabis + Carrefour UAE (100ml EDP). Oriental woody = Parfumo + Carrefour. Unisex = Carrefour + Parfumo (women and men); Anabis also files under men. Supplier gender Unisex kept.",
     seo_t="Lattafa 24 Carat Pure Gold Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Lattafa 24 Carat Pure Gold 100ml Eau de Parfum, a unisex oriental woody fragrance with smoky oud, saffron, rose, vanilla, amber and leather.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Rose", "Spicy", "Vanilla"], pname="24 Carat Pure Gold")

# ---------------------------------------------------------------- 3 Lattafa Ekhtiari EDP 100ml (notes conflict -> general)
frag(bc="6291106069037", vendor=LT, title="Lattafa Ekhtiari Eau de Parfum 100ml", gender="Unisex", size="100", price="20.49", qty=1,
     pyr=[], family="Floral · Fruity · Musky", best_for="Daytime, the office and relaxed occasions – spring and summer especially",
     hook="A soft, elegant fruity-floral – creamy gardenia and white florals resting on a smooth vanilla-musk base.",
     opening="Lattafa Ekhtiari Eau de Parfum 100ml is a unisex fruity-floral fragrance – 'ekhtiari' means 'my choice' in Arabic – made for anyone who loves clean, graceful scents. "
             "It opens bright and fruity, quickly giving way to a soft floral heart where creamy gardenia takes the lead. "
             "As it settles, the florals melt into a smooth base of vanilla and musk that feels warm, clean and gently sweet. "
             "The overall effect is fresh yet slightly mysterious, easy to wear every day. "
             "As an eau de parfum, it lasts comfortably through the day without feeling heavy.",
     love=[("Clean and graceful", "a soft floral character that feels polished without being overpowering."),
           ("Everyday elegance", "light enough for the office and daytime, pretty enough for occasions."),
           ("Gentle warmth", "vanilla and musk give the florals a cosy, skin-like finish."),
           ("Great value", "a full 100ml bottle from one of the best-known Arabian perfume houses.")],
     faqs=[("What does Ekhtiari smell like?", "Fresh, fruity and floral at first, with creamy gardenia at its heart, drying down to a soft, clean vanilla and musk."),
           ("Is Ekhtiari for men or women?", "It is sold as a unisex fragrance. Its floral, softly sweet style tends to appeal most to people who enjoy feminine or clean florals, but anyone can wear it."),
           ("When is the best time to wear it?", "It suits daytime, the office and warmer months best, when its light floral freshness really shines.")],
     note="NEEDS REVIEW: note pyramids conflict – Notino + Intense Oud scent section: fruits, tangerine / jasmine, gardenia / musk, vanilla, tonka; Lyko + Intense Oud 'About' text: bergamot, peach, gardenia / white roses, water lilies, lotus / amber, musk, vanilla, sandalwood. "
          "Only fruity opening, gardenia, vanilla and musk agree, so no notes list – description kept general. 100ml EDP = Notino + Lyko + Intense Oud. EAN 6291106069037 only in a Notino image file name. "
          "Gender: Notino + Lyko unisex, Intense Oud women – supplier gender Unisex kept.",
     seo_t="Lattafa Ekhtiari Eau de Parfum 100ml – Unisex Floral Fruity",
     seo_d="Shop Lattafa Ekhtiari 100ml Eau de Parfum, a unisex fruity floral fragrance with creamy gardenia and a soft vanilla musk finish. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Musky"], fr=["Floral", "Fruity", "Vanilla"], pname="Ekhtiari", status="needs-review")

# ---------------------------------------------------------------- 4 Lattafa Asad Room Spray 300ml
room("6290362341031", "Lattafa Asad Room Spray 300ml", "Unisex", "13.99", 5, "Asad", ["Spicy", "Oriental"],
     ("Lattafa Asad Room Spray 300ml – Spicy Amber Home Fragrance",
      "Shop Lattafa Asad Room Spray 300ml, a warm oriental amber home fragrance with pineapple, black pepper, coffee, tobacco and vanilla. Free UK delivery."),
     "The bold Asad fragrance for your home – spicy black pepper and pineapple, rich coffee and tobacco, settling into warm vanilla and amber.",
     "Lattafa Asad Room Spray 300ml brings the much-loved Asad scent from Lattafa's perfume range into your living space. "
     "A few sprays release a spicy, slightly fruity opening of black pepper, pineapple and tobacco, followed by a darker heart of coffee, iris and patchouli. "
     "It settles into a warm, oriental-amber finish of vanilla, amber and benzoin that makes a room feel cosy and inviting. "
     "Ideal for living rooms, hallways and evenings in, or a quick refresh before guests arrive.",
     [snotes(("Top", "Black Pepper, Tobacco, Pineapple"), ("Heart", "Coffee, Iris, Patchouli"), ("Base", "Vanilla, Amber, Benzoin"))],
     "Oriental · Amber · Spicy", "Living rooms, hallways and cosy evenings, autumn and winter especially",
     [("Perfume for your home", "the signature Asad scent, not a basic room spray."),
      ("Warm and inviting", "coffee, vanilla and amber make any room feel cosy."),
      ("Instant refresh", "a few sprays freshen the air in seconds."),
      ("Generous 300ml can", "plenty of sprays for every room in the house.")],
     [("Does it smell like Lattafa Asad perfume?", "It shares the Asad character – spicy black pepper and pineapple, coffee and tobacco, with a warm vanilla-amber finish – made for scenting rooms."),
      ("Which rooms is it best for?", "Living rooms, hallways and lounges, especially in the cooler months when its warm, spicy style feels most at home."),
      ("Can I spray it on my skin?", "No. It is a room spray only – spray it into the air, not on skin, clothes or furniture.")],
     "done",
     "Notes agreed by Arabic Parfums (black pepper, tobacco, pineapple / patchouli, coffee, iris / vanilla, amber, dried woods, benzoin, labdanum; 'Oriental Amber') + Welzo (pineapple, black pepper, tobacco / iris, coffee, patchouli / amber, vanilla, benzoin; GTIN 6290362341031). "
     "Superdrug page unreadable; Cosmetify only generic labels. Supplier lists it in the Fragrance tab – recorded as Bath & Body / Home Fragrance per the 27/12 rule. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Lattafa Al Qiam Gold Air Freshener 300ml
room("6298043161442", "Lattafa Al Qiam Gold Air Freshener 300ml", "Unisex", "13.99", 1, "Al Qiam Gold", ["Woody", "Oud", "Leather"],
     ("Lattafa Al Qiam Gold Air Freshener 300ml – Oud Leather Room Spray",
      "Shop Lattafa Al Qiam Gold Air Freshener 300ml, a rich room spray of saffron and raspberry over leather, oud and amber. Free UK delivery over £40."),
     "A rich, golden room spray – saffron and raspberry over smooth leather, deep oud and warm amber.",
     "Lattafa Al Qiam Gold Air Freshener 300ml fills your home with the opulent character of the Lattafa Pride Al Qiam Gold perfume. "
     "It opens with a vivid pairing of saffron and juicy raspberry, then deepens into a heart of supple leather and earthy patchouli. "
     "The base is warm and luxurious, with oud, guaiac wood, vetiver, amber and benzoin creating a woody, regal atmosphere. "
     "Perfect for living rooms and entrance halls, or for adding a touch of Arabian elegance before guests arrive.",
     [snotes(("Top", "Saffron, Raspberry"), ("Heart", "Leather, Patchouli"), ("Base", "Amber, Oud, Guaiac Wood, Vetiver, Benzoin"))],
     "Woody · Oud · Leather · Amber", "Living rooms, entrance halls and special occasions, all year round",
     [("Regal atmosphere", "an oud-leather scent that makes a room feel luxurious."),
      ("Fruity spark", "raspberry and saffron keep it bright rather than heavy."),
      ("Matches the perfume", "lovely for fans of Al Qiam Gold who want the scent at home."),
      ("300ml can", "a generous size for regular use.")],
     [("What does Al Qiam Gold air freshener smell like?", "Warm and luxurious: saffron and raspberry up front, a leather and patchouli heart, then a deep base of oud, amber and woods."),
      ("Is it the same scent as Al Qiam Gold perfume?", "It is made in the Al Qiam Gold style for the home, so it carries the same rich saffron, leather and oud character."),
      ("Can I use it in the car?", "Yes, sparingly. Spray into the air from around 30cm, away from upholstery, delicate surfaces and the driver's face.")],
     "done",
     "Notes agreed by Arabic Parfums (saffron, raspberry / patchouli, leather / amber, oud, guaiac wood, vetiver, benzoin; home or car, 30–40cm) + Cosmetify (same notes in description; amber-oud leather). "
     "EAN 6298043161442 = Superdrug (3-pack listing) + Qogita (GTIN). Lattafa Pride line; vendor Lattafa as for the Pride perfumes in Shopify. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Lattafa Ana Abiyedh Air Freshener 300ml (notes conflict)
room("6291107454399", "Lattafa Ana Abiyedh Air Freshener 300ml", "Unisex", "13.99", 1, "Ana Abiyedh", ["Floral", "Musky"],
     ("Lattafa Ana Abiyedh Air Freshener 300ml – Soft Vanilla Musk Room Spray",
      "Shop Lattafa Ana Abiyedh Air Freshener 300ml, a soft, clean room spray inspired by the Ana Abiyedh perfume, with a gentle vanilla and musk finish."),
     "A soft, clean room spray inspired by Ana Abiyedh – 'I am white' – with a gentle, comforting vanilla-musk warmth.",
     "Lattafa Ana Abiyedh Air Freshener 300ml brings the airy, clean mood of the Ana Abiyedh perfume – its name means 'I am white' in Arabic – into your home. "
     "A light mist leaves a soft, sweet scent with a tender, comforting feel, finishing on gentle vanilla and musk. "
     "It is a calm, welcoming fragrance rather than a loud one, ideal for bedrooms, living rooms and hallways, and for freshening the air between cleans.",
     [], "Soft · Sweet · Musky", "Bedrooms, living rooms and hallways, all year round",
     [("Clean and calming", "a soft, gentle scent that feels fresh rather than heavy."),
      ("Inspired by a favourite", "the mood of Lattafa's popular Ana Abiyedh perfume, for your home."),
      ("Quick refresh", "freshens a room in seconds."),
      ("300ml can", "plenty of sprays for everyday use.")],
     [("What does Ana Abiyedh air freshener smell like?", "Soft, clean and gently sweet, with a comforting vanilla and musk finish – a calm scent rather than a strong one."),
      ("What does 'Ana Abiyedh' mean?", "It means 'I am white' in Arabic, reflecting the clean, pure feel of the fragrance."),
      ("Where is it best used?", "Bedrooms, living rooms and hallways – anywhere you want a calm, fresh atmosphere. Spray into the air, never onto fabrics or skin.")],
     "needs-review",
     "NEEDS REVIEW: notes conflict – Superdrug (EAN 6291107454399 match): bergamot, orange / vanilla, pear / musk, amber; Cosmetify + Intense Oud: woody, vanilla, saffron, cardamom, guaiac wood, nagarmotha (Intense Oud: geranium, vanilla, white musk, saffron / cardamom, saffron, vanilla / guaiac, white musk, jasmine, nagarmotha). "
     "Only vanilla and musk agree, so no notes list – kept general. Lattafa.com lists it (300ml) without notes. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Lattafa Fakhar Men Air Freshener 300ml
room("6291108735145", "Lattafa Fakhar Men Air Freshener 300ml", "Men", "13.99", 4, "Fakhar Men", ["Spicy", "Woody"],
     ("Lattafa Fakhar Men Air Freshener 300ml – Aromatic Woody Room Spray",
      "Shop Lattafa Fakhar Men Air Freshener 300ml, a room spray with fresh citrus and spice, a rose heart and a warm amber and woods base. Free UK delivery."),
     "The Fakhar Men fragrance for your home – fresh citrus and spice, a rose heart and a warm trail of amber and woods.",
     "Lattafa Fakhar Men Air Freshener 300ml – 'fakhar' means pride – brings the character of Lattafa's Fakhar for men into your living space. "
     "It opens fresh and aromatic, with bright citrus and a lift of spice, before a floral heart centred on rose. "
     "The finish is warm and masculine, with amber and woods giving the room a smooth, lasting depth. "
     "Great for living rooms, studies and hallways, or for a quick freshen-up before visitors arrive.",
     [], "Aromatic · Spicy · Woody · Amber", "Living rooms, studies and hallways, all year round",
     [("Fresh yet warm", "bright citrus and spice settle into a smooth amber-wood finish."),
      ("A refined masculine touch", "the Fakhar Men character, made for your home."),
      ("Works fast", "freshens the air in seconds."),
      ("300ml can", "a generous size for regular use.")],
     [("What does Fakhar Men air freshener smell like?", "Fresh and aromatic at first with citrus and spice, then a rose heart, drying down to warm amber and woods."),
      ("Is it only for men?", "It is the 'Men' version of Fakhar, with a fresher, woodier style – but as a room spray anyone who likes that scent can enjoy it."),
      ("How do I use it?", "Shake well and spray lightly into the centre of the room from around 30cm. Do not spray on skin or fabrics.")],
     "done",
     "Scent agreed at profile level by Superdrug (EAN 6291108735145 match: citrus + aromatic herbs / rose, saffron, floral-spicy / amber, precious woods, musk; shake, spray 20–30cm) + Perfumebox (bergamot, green apple, spices / lily of the valley, lavender, rose, tonka / oak, amber, cedar, patchouli; Men). "
     "Pyramids differ in detail, so only the shared citrus, spice, rose, amber, woods are described – no notes list. Lattafa.com: 'Fakhar Lattafa Men Air Freshener' 300ml. Anabis page failed. Supplier gender Men kept.")

# ---------------------------------------------------------------- 8 Lattafa Mahasin Crystal Air Freshener 300ml
room("6291107456331", "Lattafa Mahasin Crystal Air Freshener 300ml", "Unisex", "14.49", 1, "Mahasin Crystal", ["Floral", "Fruity"],
     ("Lattafa Mahasin Crystal Air Freshener 300ml – Fruity Floral Room Spray",
      "Shop Lattafa Mahasin Crystal Air Freshener 300ml, a fruity floral room spray with apple, blackcurrant, jasmine, freesia and a soft vanilla musk base."),
     "A bright, fruity-floral room spray – crisp apple and blackcurrant, a bouquet of freesia and jasmine, and a soft vanilla-musk finish.",
     "Lattafa Mahasin Crystal Air Freshener 300ml fills your space with the vibrant, multifaceted Mahasin Crystal fragrance. "
     "It opens with a fresh, juicy burst of apple, blackcurrant, mandarin and bergamot, then blooms into a pretty floral heart of freesia, lily, jasmine and gardenia. "
     "The finish is soft and creamy, with vanilla, sandalwood and musk leaving a clean, gentle warmth in the air. "
     "Lovely for living rooms, bedrooms and bathrooms, and a cheerful way to refresh the home.",
     [snotes(("Top", "Apple, Blackcurrant, Mandarin, Bergamot"), ("Heart", "Freesia, Lily, Jasmine, Gardenia"), ("Base", "Vanilla, Sandalwood, Musk"))],
     "Floral · Fruity · Musky", "Living rooms, bedrooms and bathrooms, spring and summer especially",
     [("Bright and uplifting", "a juicy, fruity opening that instantly freshens a room."),
      ("Pretty floral heart", "freesia, lily and jasmine bring a soft, elegant bouquet."),
      ("Clean, cosy finish", "vanilla, sandalwood and musk keep it smooth and inviting."),
      ("300ml can", "plenty of sprays for every room.")],
     [("What does Mahasin Crystal air freshener smell like?", "Fresh and fruity at first with apple and blackcurrant, then a floral bouquet of freesia and jasmine, finishing soft and creamy with vanilla and musk."),
      ("Which rooms suit it best?", "Its light, fruity-floral style is lovely in bedrooms, bathrooms and living rooms, especially in spring and summer."),
      ("Is it safe to spray on fabrics?", "No. Spray into the air only, away from fabrics, polished surfaces, skin and flames.")],
     "done",
     "Notes agreed by Superdrug (EAN 6291107456331 match: apple, blackcurrant, tangerine, bergamot / freesia, lily of the valley, jasmine, gardenia / vanilla, sandalwood, musk, amber; floral woody musk) + Triple Traders (blackcurrant, mandarin, apple, bergamot / jasmine, white freesia, gardenia, lily, roses, vanilla / musk, vanilla, sandalwood). "
     "Only shared notes listed. Lattafa.com lists it (300ml). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Lattafa Ramz Gold Air Freshener 300ml (single detailed source)
room("6291108735190", "Lattafa Ramz Gold Air Freshener 300ml", "Unisex", "13.99", 1, "Ramz Gold", ["Fruity", "Floral"],
     ("Lattafa Ramz Gold Air Freshener 300ml – Fruity Floral Room Spray",
      "Shop Lattafa Ramz Gold Air Freshener 300ml, a fresh fruity floral room spray inspired by the Ramz Lattafa Gold perfume. Free UK delivery over £40."),
     "A fresh, uplifting room spray with a fruity-floral character, inspired by the Ramz Lattafa Gold perfume.",
     "Lattafa Ramz Gold Air Freshener 300ml brings the bright, welcoming style of the Ramz Lattafa Gold fragrance into your home. "
     "A quick spray releases a fresh, fruity opening that softens into a light floral heart and a gentle, clean finish. "
     "It is an easy, uplifting scent for everyday use in living rooms, bedrooms and hallways, and a handy way to freshen the air before guests arrive.",
     [], "Fresh · Fruity · Floral", "Living rooms, bedrooms and hallways, all year round",
     [("Fresh and uplifting", "a bright, fruity-floral scent that lifts a room."),
      ("Inspired by Ramz Gold", "the mood of Lattafa's Ramz perfume, for your home."),
      ("Easy everyday freshness", "shake, spray and enjoy."),
      ("300ml can", "a generous size for regular use.")],
     [("What does Ramz Gold air freshener smell like?", "Fresh and cheerful – fruity at first, then softly floral, with a clean, gentle finish."),
      ("Is it the same as Ramz Lattafa Gold perfume?", "It is made in the style of Ramz Lattafa Gold for scenting rooms, not for wearing on skin."),
      ("How long does one can last?", "That depends on how often you use it, but the 300ml can gives plenty of sprays for regular use around the home.")],
     "needs-review",
     "NEEDS REVIEW: only one detailed source – Arabic Parfums 'Room Spray Ramz Gold LATTAFA 300ml' (meta: apple, rose, sandalwood; pyramid from a page summary: apple, peach, blackcurrant, pear, sweet orange / rose, jasmine sambac, orange blossom / sandalwood, white musk, vanilla, patchouli). "
     "Cosmetify: 'citrus, floral and fresh' only; Lattafa.com 'Ramz Lattafa Air Freshener' 300ml (no 'Gold', no notes); Triple Traders: name + 'shake and spray'. EAN 6291108735190 not found. Kept general. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Liu Jo Fabulous Orchid Fragrance Mist 200ml
item("Bath & Body", "0810876033091", "Liu Jo Fabulous Orchid Fragrance Mist 200ml", LJ, "Women", "19.99", 4,
     "Body Mist", "200", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Fruity", "Gourmand"], "fragrance": ["Floral", "Jasmine", "Vanilla"]},
     [LJ, "Women", "Bath & Body", "Body Mist", "Fragrance Mist", "Fabulous Orchid", "Floral", "Fruity"],
     ("Liu Jo Fabulous Orchid Fragrance Mist 200ml – Women's Floral Mist",
      "Shop Liu Jo Fabulous Orchid Fragrance Mist 200ml for women, a floral fruity body and hair mist with orchid, jasmine, iris, cocoa and vanilla."),
     "An elegant, powdery floral mist – orchid, jasmine and iris over a soft, gourmand trail of cocoa and vanilla.",
     "Liu Jo Fabulous Orchid Fragrance Mist 200ml is a women's body and hair mist dedicated, in Liu Jo's words, to a woman of pure and unmistakable elegance. "
     "It opens with an unusual, softly gourmand blend of almond and coffee brightened by bergamot, lemon and blackcurrant. "
     "The heart is a lush white-floral bouquet of orchid, tuberose, jasmine, gardenia and orange blossom, with iris adding a powdery softness. "
     "It dries down on tonka bean, cocoa, vanilla, musk and amber over cashmere wood and cedar – warm and comforting, yet lighter than a perfume, so you can mist it freely through the day.",
     [notes(("Top", "Almond, Coffee, Bergamot, Lemon, Blackcurrant"), ("Heart", "Orchid, Tuberose, Jasmine, Gardenia, Iris, Orange Blossom"),
            ("Base", "Tonka Bean, Cocoa, Vanilla, Musk, Amber, Cashmere Wood, Cedarwood")),
      how("Spray over the body or lightly through the hair from a short distance.",
          "Reapply during the day whenever you want a refresh.",
          "Avoid the eyes and irritated skin. Flammable until dry.")],
     [("Brand", LJ), ("Product Name", "Fabulous Orchid Fragrance Mist"), ("Product Type", "Body and hair fragrance mist"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Powdery"),
      ("Best For", "Everyday wear and the office, all year round")],
     [("Elegant and feminine", "a lush floral bouquet with a soft, powdery iris touch."),
      ("A cosy twist", "cocoa, coffee and vanilla give the florals a gently gourmand warmth."),
      ("Body and hair", "a light mist you can layer and top up throughout the day."),
      ("Italian fashion style", "from Liu Jo, in a generous 200ml bottle that makes an easy gift.")],
     [("What does Fabulous Orchid smell like?", "Like a soft, elegant bouquet: orchid, jasmine and tuberose with powdery iris, warmed by a creamy trail of cocoa, vanilla and tonka."),
      ("Can I use it on my hair?", "Yes. It is a body and hair mist – spray lightly from a short distance and avoid the eyes."),
      ("How is it different from a perfume?", "A fragrance mist is lighter than an eau de parfum, giving a softer veil of scent you can reapply freely through the day.")],
     "done",
     "EAN 810876033091 (GTIN) + 200ml body mist + 'Body and Hair Fragrance Spray' + floral fruity + iris, jasmine, bergamot, cocoa, vanilla = Galaxus. "
     "Pyramid (almond, coffee, bergamot, lemon, blackcurrant / tuberose, jasmine, gardenia, iris, orange blossom, orchid / tonka, cocoa, vanilla, musk, amber, cashmere wood, cedar) = Liu Jo official Fabulous Orchid page (body cream listing, same line) + Moodnose; Parfumdreams 200ml body mist same notes. "
     "Origins (Calabrian/Sicilian/Indian/Madagascan) left out per standard. Supplier gender Women kept.")

write_outputs()
