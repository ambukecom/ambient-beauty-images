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
def how(*steps): return ("How to Use", ul(list(steps)))
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
AF, AR, BB, LT = "Afnan", "Armaf", "Bait Al Bakhoor", "Lattafa"

# ---------------------------------------------------------------- 1 Afnan 9AM Dive EDP 150ml
frag(bc="6290171075905", vendor=AF, title="Afnan 9AM Dive Eau de Parfum 150ml", gender="Unisex", size="150", price="41.49", qty=1,
     pyr=[("Top", "Lemon, Pink Pepper, Mint, Blackcurrant"), ("Heart", "Apple, Incense, Cedar"), ("Base", "Patchouli, Jasmine, Ginger, Sandalwood")],
     family="Fresh · Aquatic · Woody · Aromatic", best_for="Daytime, the office and weekends – spring and summer especially",
     hook="A crisp, sea-fresh morning scent – zesty lemon, cool mint and pink pepper over smooth cedar and sandalwood.",
     opening="Afnan 9AM Dive Eau de Parfum 150ml is a unisex fresh, aquatic-woody fragrance from Afnan's 9 Collection, built around the feeling of a bright early-morning swim. "
             "It opens with a sparkling burst of lemon, mint and pink pepper, sharpened by a juicy touch of blackcurrant. "
             "As it settles, crisp apple meets a clean thread of incense and dry cedar, keeping the freshness from feeling thin. "
             "The dry-down is soft and woody, with patchouli, sandalwood, a hint of ginger and a light jasmine glow. "
             "As an eau de parfum, it wears longer than a typical fresh cologne, and the generous 150ml bottle makes it an easy everyday signature.",
     love=[("Instant freshness", "a bright, citrus-mint opening that feels clean and energising the moment you spray it."),
           ("Fresh but grown-up", "incense, cedar and sandalwood give the airy aquatic mood real depth."),
           ("Made to share", "a unisex scent that suits anyone who loves a cool, effortless fragrance."),
           ("Generous 150ml size", "plenty for spraying freely, every day, all season long.")],
     faqs=[("What does 9AM Dive smell like?", "Like a cool morning by the sea: zesty lemon and mint up top, a crisp apple and cedar heart, and a soft woody trail of sandalwood and patchouli."),
           ("Is 9AM Dive good for hot weather?", "Yes. Its citrus-aquatic character feels light and refreshing in spring and summer, and it is relaxed enough for the office or weekends."),
           ("Can both men and women wear it?", "Yes. 9AM Dive is a unisex fragrance – fresh and clean rather than sweet or heavy, so it works for anyone.")],
     note="NEEDS REVIEW: 150ml size and EAN 6290171075905 not found online (Afnan UAE + Anabis list 100ml only; Anabis 100ml EAN 6290171072836) – please check the box/bottle size. "
          "Notes agreed by Afnan UAE (uae.afnan.com) + Anabis (lemon, pink pepper, mint, blackcurrant / apple, incense, cedar / patchouli, jasmine, ginger, sandalwood). "
          "Fresh woody aromatic = Afnan; citrus/aqueous/woody = Anabis. Shopify already has 9am Dive 100ml (ACTIVE) – this is the 150ml. Supplier gender Unisex kept (Afnan + Anabis unisex).",
     seo_t="Afnan 9AM Dive Eau de Parfum 150ml – Unisex Fresh Aquatic Fragrance",
     seo_d="Shop Afnan 9AM Dive 150ml Eau de Parfum, a unisex fresh aquatic-woody scent with lemon, mint, pink pepper, cedar and sandalwood. Free UK delivery over £40.",
     of=["Fresh", "Aquatic", "Woody"], fr=["Citrus", "Fresh", "Aquatic", "Woody"], pname="9AM Dive", status="needs-review")

# ---------------------------------------------------------------- 2 Afnan Historic Sahara Extrait 100ml
frag(bc="6290171076698", vendor=AF, title="Afnan Historic Sahara Extrait de Parfum 100ml", gender="Unisex", size="100", price="39.99", qty=1,
     pyr=[("Top", "Bergamot, Cinnamon, Cardamom"), ("Heart", "Elemi, Vanilla, Sugar"), ("Base", "Almond, Praline, Tonka Bean, Musk, Woody Notes, Ambroxan")],
     family="Oriental · Gourmand · Spicy", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A warm desert breeze of spice and sweetness – cinnamon and cardamom melting into vanilla, praline and toasted almond.",
     opening="Afnan Historic Sahara Extrait de Parfum 100ml is a unisex oriental-gourmand fragrance inspired by the warmth of the desert at dusk. "
             "It opens with bright bergamot quickly wrapped in cinnamon and cardamom, giving an instantly spiced, inviting feel. "
             "The heart turns creamy and sweet, with resinous elemi folded into vanilla and a sugary glow. "
             "It dries down on almond, praline and tonka bean over soft musk, woods and ambroxan – a cosy, enveloping finish that lingers close to the skin. "
             "In extrait strength the fragrance is rich and concentrated, so a few sprays go a long way.",
     love=[("Spice meets sweetness", "a gourmand that stays elegant, balancing warm spices with creamy vanilla and almond."),
           ("Made for cooler nights", "rich and comforting, perfect for evenings out and autumn or winter days."),
           ("For anyone", "a unisex scent that wears beautifully on everyone who loves warm, sweet fragrances."),
           ("A generous treat", "a 100ml bottle that makes a lovely gift for fans of Arabian gourmands.")],
     faqs=[("What does Historic Sahara smell like?", "Warm and edible in a refined way: cinnamon and cardamom up front, then vanilla and sugar, settling into toasted almond, praline and soft musk."),
           ("When is the best time to wear it?", "It shines on cool evenings and special occasions in autumn and winter, when its spice and sweetness feel cosy rather than heavy."),
           ("Is Historic Sahara too sweet for men?", "No. The cinnamon, cardamom and woody-ambroxan base keep the sweetness grounded, so it suits men and women alike.")],
     note="NEEDS REVIEW: concentration – supplier name says Extrait de Parfum but supplier form column says Eau de Parfum; Notino title 'perfume extract' but spec field EDP; Lyko category EDP but description 'Extrait de Parfum'. Listed as Extrait – please check the box. "
          "Notes agreed by Notino + Lyko (bergamot, cinnamon, cardamom / elemi, vanilla, sugar / almond, musk, praline, tonka, woody notes, ambroxan). Oriental = Notino; spicy-gourmand = Notino + Lyko. "
          "EAN 6290171076698 only appears in a Notino image path. 100ml = Notino + Lyko. Supplier gender Unisex kept (Notino + Lyko unisex).",
     seo_t="Afnan Historic Sahara Extrait de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Afnan Historic Sahara 100ml Extrait de Parfum, a rich unisex oriental gourmand of cinnamon, cardamom, vanilla, praline and toasted almond.",
     of=["Oriental", "Gourmand", "Spicy"], fr=["Spicy", "Vanilla", "Oriental"], pname="Historic Sahara", status="needs-review", **EXT)

# ---------------------------------------------------------------- 3 Armaf Cloud 9 EDP 100ml
frag(bc="6295199810385", vendor=AR, title="Armaf Cloud 9 Eau de Parfum 100ml", gender="Unisex", size="100", price="31.99", qty=1,
     pyr=[("Top", "Sorrento Lemon, Marine Notes, Blue Ginger"), ("Heart", "Indian Sandalwood, Apple, Fig, Coconut, Patchouli"), ("Base", "Somalian Incense, Dry Amber, Vetiver, Tonka")],
     family="Fresh · Aquatic · Woody", best_for="Daytime, holidays and relaxed evenings – spring and summer especially",
     hook="A cool, ocean-inspired fragrance – sparkling lemon and sea notes drifting into creamy fig, coconut and smoky incense.",
     opening="Armaf Cloud 9 Eau de Parfum 100ml is a unisex aquatic-woody fragrance designed to feel light, free and refreshing. "
             "It opens with a splash of Sorrento lemon, marine notes and blue ginger, crisp and breezy like sea air. "
             "The heart is softer and creamier, blending sandalwood, apple, fig and a gentle touch of coconut over earthy patchouli. "
             "As it dries down, incense, dry amber, vetiver and tonka bring a smoky, resinous warmth that keeps the freshness lasting on the skin. "
             "As an eau de parfum, it carries well through the day without ever feeling heavy.",
     love=[("Breezy and uplifting", "a cool marine opening that feels like a deep breath of ocean air."),
           ("More than just fresh", "fig, coconut and sandalwood add a creamy softness, and incense gives a smoky finish."),
           ("Everyday easy", "light enough for work and holidays, interesting enough for evenings."),
           ("Unisex appeal", "a crowd-pleasing aquatic that anyone can wear.")],
     faqs=[("What does Armaf Cloud 9 smell like?", "Fresh and airy at first – lemon, sea notes and ginger – then softly creamy with fig, coconut and sandalwood, finishing smoky and warm with incense and amber."),
           ("Is Cloud 9 a summer fragrance?", "It is at its best in spring and summer and on holiday, but the incense and amber base give it enough warmth for mild evenings too."),
           ("Is Cloud 9 for men or women?", "Armaf presents it as unisex. Its clean aquatic character suits men and women equally.")],
     note="Notes agreed by Armaf official (armaf.com/products/cloud-9) + Cosmetify (Orrento/Sorrento lemon, marine notes, blue ginger / Indian sandalwood, apple, fig, coconut, patchouli / incense Somalia, dry amber, vetiver, tonka). "
          "Fresh family + aquatic-woody = Armaf; citrus/fruity/woody/aqua = Cosmetify. 100ml EDP = Cosmetify + Armaf (3.4oz image). EAN 6295199810385 not shown online. "
          "Supplier gender Unisex kept (Armaf unisex; Cosmetify files it under men).",
     seo_t="Armaf Cloud 9 Eau de Parfum 100ml – Unisex Fresh Aquatic Fragrance",
     seo_d="Shop Armaf Cloud 9 100ml Eau de Parfum, a unisex aquatic-woody scent with Sorrento lemon, sea notes, fig, coconut and incense. Free UK delivery over £40.",
     of=["Aquatic", "Fresh", "Woody"], fr=["Aquatic", "Citrus", "Fresh", "Woody"], pname="Cloud 9")

# ---------------------------------------------------------------- 4 Armaf Odyssey Mandarin Sky EDP 60ml
frag(bc="6294015189575", vendor=AR, title="Armaf Odyssey Mandarin Sky Eau de Parfum 60ml", gender="Men", size="60", price="26.49", qty=5,
     pyr=[("Top", "Mandarin Orange, Orange, Sage, Saffron"), ("Heart", "Caramel, Tonka Bean, Marigold"), ("Base", "Ambroxan, Cedar, Vetiver")],
     family="Citrus · Gourmand · Woody", best_for="Evenings out, dates and weekends – all year round",
     hook="A juicy, addictive men's scent – bright mandarin and saffron melting into golden caramel and smooth woods.",
     opening="Armaf Odyssey Mandarin Sky Eau de Parfum 60ml is a men's citrus-gourmand fragrance that starts radiant and grows warmer and sweeter as it wears. "
             "It opens with sparkling mandarin and orange, lifted by aromatic sage and a spicy thread of saffron. "
             "The heart turns rich and creamy with caramel, tonka bean and marigold, giving the scent its addictive, sweet glow. "
             "It dries down on ambroxan, cedar and vetiver, which add a clean, woody backbone so the sweetness never becomes cloying. "
             "This 60ml eau de parfum is the same fragrance as the 100ml in a more compact bottle.",
     love=[("Sweet and seductive", "juicy citrus and creamy caramel create a scent that draws compliments."),
           ("Balanced by woods", "cedar, vetiver and ambroxan keep it masculine and polished."),
           ("Perfect for nights out", "warm and playful enough for dates, parties and weekends."),
           ("Handy 60ml size", "easy to carry and a great way to try a modern Armaf favourite.")],
     faqs=[("What does Mandarin Sky smell like?", "A bright burst of mandarin and orange with a hint of saffron, turning into sweet, creamy caramel and tonka over a clean woody base."),
           ("Is the 60ml the same scent as the 100ml?", "Yes. It is the same Odyssey Mandarin Sky Eau de Parfum, simply in a smaller 60ml bottle."),
           ("Is it suitable for daytime?", "It can be worn in the day, but its caramel sweetness really comes alive in the evening, on dates and nights out.")],
     note="Notes agreed by Notino (ARF03804) + Parfumo + Allbeauty 60ml (mandarin, orange, sage, saffron / caramel, tonka, marigold-tagetes / ambroxan, cedar, vetiver; Allbeauty lists mandarin, sage, saffron, caramel, tonka, vetiver, cedar). "
          "60ml EDP = Allbeauty (title) + Notino (200/100/60ml). Citrus-gourmand = Notino; men = Notino + Parfumo. EAN 6294015189575 not shown online. "
          "Shopify already has Mandarin Sky 100ml (ACTIVE) and Elixir/Vintage drafts – this is the 60ml. Supplier gender Men kept.",
     seo_t="Armaf Odyssey Mandarin Sky Eau de Parfum 60ml – Men's Citrus Gourmand",
     seo_d="Shop Armaf Odyssey Mandarin Sky 60ml Eau de Parfum for men. A citrus gourmand fragrance with juicy mandarin, saffron, caramel, tonka and cedar.",
     of=["Citrus", "Gourmand", "Woody"], fr=["Citrus", "Woody"], pname="Odyssey Mandarin Sky")

# ---------------------------------------------------------------- 5 Bait Al Bakhoor Riwayat Oud Deodorant 200ml (supplier brand Afnan)
item("Bath & Body", "6290171070146", "Bait Al Bakhoor Riwayat Oud Deodorant Spray 200ml", BB, "Unisex", "13.99", 1,
     "Deodorant Spray", "200", "ml", "deodorant", GPC["personal-care"], {},
     [BB, "Unisex", "Bath & Body", "Deodorant", "Deodorant Spray", "Oud", "Woody"],
     ("Bait Al Bakhoor Riwayat Oud Deodorant Spray 200ml – Unisex Woody Oud",
      "Shop Bait Al Bakhoor Riwayat Oud Deodorant Spray 200ml, a unisex woody oud body spray that freshens the skin with a warm, rich Arabian scent."),
     "A warm, woody Arabian body spray that leaves a soft trail of oud-inspired scent wherever you go.",
     "Bait Al Bakhoor Riwayat Oud Deodorant Spray 200ml is a unisex deodorant body spray that brings the character of an Arabian oud fragrance to your everyday routine. "
     "A light mist over the body freshens the skin and leaves a woody, gently sweet scent with a touch of warmth, true to the oud promise in its name. "
     "It is an easy way to layer a richer fragrance or simply to feel freshly scented through the day, and the 200ml can lasts well with regular use.",
     [how("Shake well before use.", "Hold the can about 15cm from the body and spray onto clean, dry skin.",
          "Avoid spraying on broken or irritated skin and do not spray near the face or eyes.")],
     [("Brand", BB), ("Product Name", "Riwayat Oud"), ("Product Type", "Deodorant body spray"), ("Volume", "200ml / 6.8 fl oz"),
      ("Gender", "Unisex"), ("Scent Profile", "Woody · Oud · Warm"), ("Best For", "Everyday freshness, all year round")],
     [("Arabian character", "a woody oud-style scent that feels richer than a standard deodorant."),
      ("Easy everyday freshness", "a quick spray after showering keeps you feeling fresh and scented."),
      ("Great for layering", "wear it under an oud or woody perfume to build a longer-lasting trail."),
      ("Unisex", "a scent anyone can enjoy.")],
     [("What does Riwayat Oud deodorant smell like?", "Warm and woody with a gentle sweetness – an oud-inspired Arabian scent rather than a sporty, fresh deodorant."),
      ("Can I layer it with perfume?", "Yes. It pairs naturally with woody, oud or amber perfumes and helps the scent last longer on the skin."),
      ("Is it for men or women?", "It is unisex, so it can be worn by anyone who enjoys warm, woody scents.")],
     "needs-review",
     "NEEDS REVIEW: supplier brand 'Afnan' but the only product pages found are 'Bait Al Bakhoor Riwayat Oud Deodorant' 200ml (dxbperfume.co.uk, URL handle afnan-riwayat-oud-deodorant) and freshity.co.uk 'Bait Al Bakhoor Afnan Riwayat Oud Deodorant' (page blocked) – listed as Bait Al Bakhoor, please check the can. "
     "dxbperfume notes (orange, mandarin / white moss / sandalwood, musk) conflict with its own description (cacao, rose, saffron) and are single-source, so the description is kept general (woody, warm). EAN 6290171070146 not found. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Armaf Club de Nuit Woman Shower Gel 360ml
item("Bath & Body", "6294015173086", "Armaf Club de Nuit Woman Shower Gel 360ml", AR, "Women", "20.49", 1,
     "Shower Gel", "360", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     [AR, "Women", "Bath & Body", "Shower Gel", "Body Wash", "Club de Nuit Woman", "Floral Fruity"],
     ("Armaf Club de Nuit Woman Shower Gel 360ml – Women's Floral Fruity",
      "Shop Armaf Club de Nuit Woman Shower Gel 360ml, a fragranced women's body wash with peach, rose, jasmine and vanilla. Free UK delivery over £40."),
     "Your shower, scented with Club de Nuit Woman – juicy peach and citrus, a bouquet of rose and jasmine, and a soft vanilla-musk finish.",
     "Armaf Club de Nuit Woman Shower Gel 360ml is a women's body wash that carries the much-loved Club de Nuit Woman fragrance into your daily routine. "
     "It lathers into a rich, fragrant foam that gently cleanses while helping skin keep its natural moisture balance. "
     "The scent opens bright and fruity with orange, grapefruit, bergamot and peach, moves into an elegant floral heart of rose, geranium, jasmine and litchi, "
     "and leaves a subtle, warm trail of patchouli, vanilla, musk and vetiver on the skin. "
     "It is ideal for daily use and makes a lovely first layer before spraying the matching perfume.",
     [notes(("Top", "Orange, Grapefruit, Bergamot, Peach"), ("Heart", "Rose, Geranium, Jasmine, Litchi"), ("Base", "Patchouli, Vanilla, Musk, Vetiver")),
      how("Massage onto wet skin to create a rich lather.", "Rinse thoroughly.", "For a longer-lasting scent, follow with Club de Nuit Woman Eau de Parfum.")],
     [("Brand", AR), ("Product Name", "Club de Nuit Woman Shower Gel"), ("Product Type", "Shower gel / body wash"), ("Volume", "360ml / 12.2 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity"), ("Best For", "Everyday showers, all year round")],
     [("Signature scent", "the elegant Club de Nuit Woman fragrance in a luxurious everyday wash."),
      ("Rich, gentle foam", "cleanses softly while helping skin keep its natural moisture."),
      ("Perfect for layering", "the scent lingers subtly and builds beautifully with the matching perfume."),
      ("Big 360ml bottle", "plenty for daily use, and a thoughtful gift for Club de Nuit fans.")],
     [("Does it smell like the Club de Nuit Woman perfume?", "Yes. It carries the same fruity-floral signature – peach and citrus, rose and jasmine, with a warm vanilla-musk finish."),
      ("Is it suitable for daily use?", "Yes. It is designed for everyday showering and leaves skin feeling clean and softly scented."),
      ("Would it make a good gift?", "Yes – it is a lovely gift on its own or paired with the Club de Nuit Woman Eau de Parfum.")],
     "done",
     "EAN 6294015173086 + 360ml + notes (orange, grapefruit, bergamot, peach / rose, geranium, jasmine, litchi / patchouli, vanilla, musk, vetiver) = Superdrug. "
     "EAN 6294015173086 + 360ml + rich fragrant foam, daily use, keeps skin's moisture balance, scent lingers subtly = Galaxus. "
     "Same pyramid for Club de Nuit Woman EDP = Fragrance Direct. Supplier gender Women kept. Supplier form/title shower gel.")

# ---------------------------------------------------------------- 7 Bait Al Bakhoor Khashab Al Oud Deodorant 200ml
item("Bath & Body", "6290171060192", "Bait Al Bakhoor Khashab Al Oud Deodorant Spray 200ml", BB, "Unisex", "13.99", 1,
     "Deodorant Spray", "200", "ml", "deodorant", GPC["personal-care"], {},
     [BB, "Unisex", "Bath & Body", "Deodorant", "Deodorant Spray", "Khashab Al Oud", "Oud", "Woody Oriental"],
     ("Bait Al Bakhoor Khashab Al Oud Deodorant Spray 200ml – Unisex Oud",
      "Shop Bait Al Bakhoor Khashab Al Oud Deodorant Spray 200ml, a unisex woody-oriental body spray with rich agarwood, soft musk, spice and warm amber."),
     "A rich, woody-oriental deodorant spray that leaves a warm trail of agarwood, musk, spice and amber.",
     "Bait Al Bakhoor Khashab Al Oud Deodorant Spray 200ml is a unisex deodorant body spray inspired by the luxurious essence of oud wood – 'khashab al oud' means oud wood in Arabic. "
     "It helps neutralise odour through the day while leaving a warm, distinctive scent on the skin. "
     "Agarwood gives it a deep, woody heart, softened by musk and warmed by spice and amber for a smooth oriental finish. "
     "It is an easy way to enjoy the character of the Khashab Al Oud fragrance every day, or to layer underneath the matching eau de parfum.",
     [how("Shake well before use.", "Hold the can about 15cm from the body and spray onto clean, dry skin.",
          "Avoid spraying on broken or irritated skin and do not spray near the face or eyes.")],
     [("Brand", BB), ("Product Name", "Khashab Al Oud"), ("Product Type", "Deodorant body spray"), ("Volume", "200ml / 6.8 fl oz"),
      ("Gender", "Unisex"), ("Scent Profile", "Woody · Oriental · Oud (agarwood, musk, spice, amber)"), ("Best For", "Everyday freshness, autumn and winter especially")],
     [("True oud character", "a deep agarwood scent that feels far richer than an everyday deodorant."),
      ("Fresh all day", "helps neutralise odour while leaving a warm, woody trail."),
      ("Layer with the perfume", "pairs naturally with Khashab Al Oud Eau de Parfum for a longer-lasting scent."),
      ("Unisex", "a classic Arabian oud that anyone can wear.")],
     [("What does Khashab Al Oud smell like?", "Warm and woody: rich agarwood softened by musk, with spice and amber giving a smooth, slightly sweet oriental finish."),
      ("Does it work as a deodorant?", "Yes. It is designed to help neutralise odour through the day while scenting the skin."),
      ("Can I wear it with the Khashab Al Oud perfume?", "Yes. Spraying it first and adding the eau de parfum on top builds a fuller, longer-lasting oud trail.")],
     "done",
     "EAN 6290171060192 + 200ml + 'neutralises odour through the day while leaving a warm, woody-oriental trail of agarwood, musk, spice and amber' = Superdrug. "
     "200ml + 'rich and warm aroma inspired by the luxurious essence of oud wood', woody note, neutralises odours = Cosmetify. "
     "Shopify already has Khashab Al Oud EDP 100ml (UNLISTED) – this is the deodorant. Supplier gender Unisex kept (EDP sold as unisex).")

# ---------------------------------------------------------------- 8 Lattafa Affection Air Freshener 300ml
item("Bath & Body", "6298043161435", "Lattafa Affection Air Freshener 300ml", LT, "Unisex", "13.99", 3,
     "Air Freshener Spray", "300", "ml", "air-freshener", GPC["home-fragrance"], {},
     [LT, "Unisex", "Bath & Body", "Home Fragrance", "Air Freshener", "Room Spray", "Affection"],
     ("Lattafa Affection Air Freshener 300ml – Fruity Floral Room Spray",
      "Shop Lattafa Affection Air Freshener 300ml, a fruity, floral and musky room spray that fills your home with a warm and inviting Arabian scent."),
     "A warm, inviting room spray that fills the home with fruity brightness, creamy florals and soft musk.",
     "Lattafa Affection Air Freshener 300ml brings the luxury of an Arabian perfume house into your home. "
     "A few sprays release a warm, inviting scent that combines fruity brightness with creamy florals, settling into a soft, sweet and musky finish. "
     "It helps freshen the air and mask unwanted odours, and is ideal for living rooms, bedrooms and hallways – or a quick refresh before guests arrive.",
     [how("Shake well before use.", "Hold upright and spray into the centre of the room, away from people, pets and food.",
          "Do not spray directly onto fabrics, polished surfaces or skin.")],
     [("Brand", LT), ("Product Name", "Affection"), ("Product Type", "Air freshener room spray"), ("Volume", "300ml / 10.1 fl oz"),
      ("Gender", "Unisex"), ("Scent Profile", "Fruity · Floral · Sweet · Musky"), ("Best For", "Living rooms, bedrooms and hallways, all year round")],
     [("Perfume for your home", "a rich, Arabian-style scent rather than a basic room spray."),
      ("Warm and welcoming", "fruity, floral and musky – lovely for greeting guests."),
      ("Freshens fast", "helps mask everyday odours in seconds."),
      ("Generous 300ml can", "plenty of sprays for every room.")],
     [("What does Lattafa Affection air freshener smell like?", "Warm and inviting – bright fruity notes with creamy florals, finishing sweet and softly musky."),
      ("Where should I use it?", "It is ideal for living rooms, bedrooms and hallways. Spray into the air rather than onto fabrics or surfaces."),
      ("Is it a perfume I can wear?", "No. This is an air freshener for scenting rooms only – do not spray it on skin.")],
     "needs-review",
     "NEEDS REVIEW: only one product page found – Cosmetify (Lattafa Affection Air Freshener 300ml: notes 'fruity, floral, sweet and musk', warm/inviting, scent living rooms, bedrooms, hallways, neutralise odours). "
     "EAN 6298043161435 not found online; description kept general. Supplier gender Unisex kept. Shopify has Lattafa air freshener duo packs but not a single Affection can.")

write_outputs()
