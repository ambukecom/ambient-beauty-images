import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
CAV = (" Brand: no brand website, Fragrantica or Parfumo entry; sources are Morele.net (PL, EAN match) and noon.com / EU shop titles."
       " No designer comparison or 'inspired by' claim used (trademark risk).")
NR = "needs-review: no scent pyramid found in 2 sources – listing kept general, no notes list. "
ORCH = " Morele lists the brand field as 'Orchid' with producer Cavalier – check box branding."
NOFAM = " No scent family confirmed by 2 sources – no olfactory metafields set."
LONG_EDP = "As an Eau de Parfum it has more staying power than an Eau de Toilette; how long it lasts depends on your skin and the weather."

# 1 Limar
FS("3534886897418", "Cavalier", "Cavalier Limar Eau de Parfum 100ml", "Women", "100", "19.49", 5, [],
   "Citrus · Floral · Musky", "Daytime, office and spring–summer days; easy to wear all year",
   "A bright, feminine scent where sparkling citrus meets white flowers and a soft, clean musk.",
   "Cavalier Limar Eau de Parfum 100ml is a women's fragrance from the citrus, floral and musky families. It opens fresh and zesty, softens into a creamy white-floral bouquet, and settles into a gentle musk that sits close to the skin. The effect is clean and polished rather than sweet, with the Eau de Parfum concentration keeping it on the skin longer than a light splash.",
   [("Clean and feminine", "fresh citrus and white flowers that feel elegant without being heavy."),
    ("Soft musky finish", "a skin-like dry-down that stays pleasant as the day goes on."),
    ("Easy everyday pick", "polished enough for the office, light enough for weekends."),
    ("Great value", "a full 100ml Eau de Parfum for under £20.")],
   [("What does Limar smell like?", "Like a fresh squeeze of citrus over a bouquet of white flowers, drying down to a soft, clean musk – bright at first, then smooth and close to the skin."),
    ("Is Limar a good everyday perfume?", "Yes. Its fresh, clean character is easy to wear to work and through the day, and it is light enough for warmer weather."),
    ("Is it a nice gift?", "It makes an easy, affordable present for anyone who likes fresh floral perfumes rather than sweet or smoky ones.")],
   NR + "EAN matched on Morele.net (women, EDP 100ml, family Citrus, Floral, Musky). noon.com Bahrain 'The Limar EDP 100ml' by Cavalier Perfume (women; white floral, citrus & musky; pyramid incl. tuberose – noon only, not used). Citrus/floral/musky agreed by 2 sources." + ORCH + CAV + AW,
   "Cavalier Limar Eau de Parfum 100ml – Women's Citrus Floral Musk",
   "Shop Cavalier Limar 100ml Eau de Parfum for women, a fresh citrus floral fragrance with white flowers and soft musk. Free UK delivery over £40.",
   ["Citrus", "Floral", "Musky"], ["Citrus", "Floral"], "Limar", status="needs-review", **EDP)

# 2 Linter
FS("3534886897203", "Cavalier", "Cavalier Linter Eau de Parfum 100ml", "Women", "100", "19.99", 5, [],
   "Floral · Woody · Citrus", "Evenings, dinners and smart daytime plans; autumn and winter, or all year",
   "An elegant floral-woody perfume with a citrus lift and a warm, softly sweet touch.",
   "Cavalier Linter Eau de Parfum 100ml is a women's fragrance from the floral, woody and citrus families. Bright citrus gives it a fresh start, flowers bring a graceful, feminine heart, and soft woods give it a warmer, more grown-up base. It feels refined and a little more sophisticated than a simple fresh floral, with Eau de Parfum depth for wear from day into evening.",
   [("Elegant character", "flowers and woods together give a polished, grown-up feel."),
    ("Day-to-evening", "fresh enough for daytime, warm enough for dinner plans."),
    ("Richer concentration", "an Eau de Parfum made to stay with you longer than a light spray."),
    ("Thoughtful gift", "a stylish, affordable choice for someone who loves classic floral perfumes.")],
   [("What does Linter smell like?", "Fresh citrus at first, then a soft bouquet of flowers resting on warm woods – elegant and gently sweet rather than sharp or sugary."),
    ("When should I wear Linter?", "It suits smart daytime plans and evenings out, and its woody warmth works especially well in cooler months."),
    ("How long does it last?", LONG_EDP)],
   NR + "EAN matched on Morele.net (women, EDP 100ml, family Citrus, Woody, Floral). noon.com UAE title 'The Linter EDP 100ml' by Cavalier Perfume: women, 'elegant floral woody fragrance with sweet and citrus accords' (page not readable). hind.ee lists it for women. Floral/woody/citrus agreed by 2 sources." + ORCH + CAV + AW,
   "Cavalier Linter Eau de Parfum 100ml – Women's Floral Woody Citrus",
   "Shop Cavalier Linter 100ml Eau de Parfum for women, an elegant floral woody fragrance with a fresh citrus lift and a warm finish. Free UK delivery.",
   ["Floral", "Woody", "Citrus"], ["Floral", "Woody", "Citrus"], "Linter", status="needs-review", **EDP)

# 3 Marco Barbara Ganimade
FS("3534886898248", "Cavalier", "Cavalier Marco Barbara Ganimade Eau de Parfum 80ml", "Unisex", "80", "19.99", 5, [],
   "Unisex Eau de Parfum", "Everyday wear for anyone; all year round",
   "A shareable, modern Eau de Parfum made to be worn by anyone, any day.",
   "Cavalier Marco Barbara Ganimade Eau de Parfum 80ml is a unisex fragrance in a handy 80ml bottle. The brand has not published its scent composition, so we keep the description simple: it is an Eau de Parfum, a richer concentration than an Eau de Toilette, made to be worn day to day and shared between partners or friends.",
   [("Made to share", "a unisex scent that anyone in the household can wear."),
    ("Eau de Parfum strength", "a fuller concentration for more presence on the skin."),
    ("Handy 80ml size", "plenty to enjoy without the bulk of a larger bottle."),
    ("Budget-friendly", "an easy way to try something new for under £20.")],
   [("What notes are in Ganimade?", "The notes have not been published by the brand, so we do not list them. It is sold as an Eau de Parfum for everyday wear."),
    ("Can both men and women wear it?", "Yes. It is listed here as unisex, though one retailer markets it towards men – anyone who likes it can wear it."),
    ("How should I apply it?", "Spray two or three times on pulse points such as the wrists and neck; Eau de Parfum is concentrated, so a little goes a long way.")],
   NR + "EAN matched on Morele.net (EDP 80ml, MEN, family 'no data'). pure-gaming.fr URL carries the EAN (page blocked by robots.txt). Gender: supplier Unisex kept – Morele markets it to men. Family/notes not found." + NOFAM + CAV + AW,
   "Cavalier Marco Barbara Ganimade Eau de Parfum 80ml – Unisex Scent",
   "Shop Cavalier Marco Barbara Ganimade 80ml Eau de Parfum, a unisex fragrance made for everyday wear and easy to share. Free UK delivery over £40.",
   [], [], "Marco Barbara Ganimade", status="needs-review", **EDP)

# 4 Marimare
FS("3534886897210", "Cavalier", "Cavalier Marimare Eau de Parfum 80ml", "Unisex", "80", "19.49", 5, [],
   "Unisex Eau de Parfum", "Daily wear, work and weekends; all year round",
   "An easy-going unisex Eau de Parfum with a name that hints at sea and sunshine.",
   "Cavalier Marimare Eau de Parfum 80ml is a unisex fragrance made for everyday wear by anyone. Its full scent composition has not been published by the brand, so we do not describe specific notes. What it does offer is the depth of an Eau de Parfum in a compact 80ml bottle, at a price that makes it easy to keep on the shelf for daily use.",
   [("For everyone", "a unisex Eau de Parfum to share with a partner or friend."),
    ("Everyday staple", "an affordable bottle you won't mind reaching for daily."),
    ("Compact 80ml", "a practical size for the dressing table or a weekend bag."),
    ("Easy gift", "a low-risk present when you're not sure of someone's taste.")],
   [("What does Marimare smell like?", "The brand has not published the fragrance notes, so we can't list them. It is sold as a unisex Eau de Parfum for everyday wear."),
    ("Is Marimare for men or women?", "Both – it is a unisex fragrance, so anyone can wear it."),
    ("How long does it last?", LONG_EDP)],
   NR + "EAN matched on Morele.net (unisex, EDP 80ml, notes 'no information'). ivorysouq.com lists a 'Marimare EDP 100ml unisex' aquatic scent with notes, but no brand/EAN and a different size – not counted, nothing used. Name may echo a designer scent – no comparison used." + NOFAM + CAV + AW,
   "Cavalier Marimare Eau de Parfum 80ml – Unisex Fragrance",
   "Shop Cavalier Marimare 80ml Eau de Parfum, a unisex fragrance made for everyday wear by anyone, in a compact bottle. Free UK delivery over £40.",
   [], [], "Marimare", status="needs-review", **EDP)

# 5 My Love
FS("3534886896602", "Cavalier", "Cavalier My Love Eau de Parfum 100ml", "Men", "100", "19.49", 5, [],
   "Floral · Vanilla", "Evenings, dates and cooler months",
   "A soft, romantic scent where white flowers meet a warm, creamy vanilla.",
   "Cavalier My Love Eau de Parfum 100ml is a men's fragrance built on a floral and vanilla character. White flowers give it a smooth, romantic opening, and warm vanilla rounds it out into a cosy, comforting dry-down – living up to its affectionate name. It is softer and sweeter than a typical fresh men's scent, and the Eau de Parfum concentration gives it good presence for evenings.",
   [("Romantic mood", "a warm, inviting scent that suits dates and special evenings."),
    ("Something different", "a softer floral-vanilla style for those who want an alternative to fresh or woody scents."),
    ("Cosy dry-down", "creamy vanilla that feels comforting in cooler weather."),
    ("Big bottle, small price", "a full 100ml Eau de Parfum for under £20.")],
   [("What does My Love smell like?", "Soft and romantic – smooth white flowers wrapped in warm, creamy vanilla, more cosy and comforting than fresh."),
    ("Is My Love for men or women?", "It is listed here as a men's fragrance, but other retailers sell it for women, so it suits anyone who enjoys warm floral-vanilla scents."),
    ("When is the best time to wear it?", "Its warm, sweet character is made for evenings, dates and the cooler months of the year.")],
   NR + "EAN matched on Morele.net (WOMEN, EDP 100ml, family Floral, Vanilla). noon.com UAE title 'The Cavalier My Love EDP 100ml': WOMEN, 'white floral tuberose vanilla notes' (page not readable). Floral/vanilla agreed by 2 sources. GENDER CONFLICT: supplier Men kept per runbook, but both sources sell it for women – please check box and consider changing to Women. Iranian shop compares it to a designer scent (not used)." + ORCH + CAV + AW,
   "Cavalier My Love Eau de Parfum 100ml – Men's Floral Vanilla",
   "Shop Cavalier My Love 100ml Eau de Parfum for men, a soft, romantic floral vanilla fragrance with a warm, creamy dry-down. Free UK delivery over £40.",
   ["Floral"], ["Floral", "Vanilla"], "My Love", status="needs-review", **EDP)

# 6 Noor Rodrigo
FS("3534886898125", "Cavalier", "Cavalier Noor Rodrigo Eau de Parfum 100ml", "Unisex", "100", "19.49", 5, [],
   "Unisex Eau de Parfum", "Everyday wear and evenings; all year round",
   "A versatile unisex Eau de Parfum with a name that means light, made for wearing your way.",
   "Cavalier Noor Rodrigo Eau de Parfum 100ml is a unisex fragrance in a generous 100ml bottle. The brand has not published a full scent composition, so we don't list notes. It is an Eau de Parfum – a richer concentration than an Eau de Toilette – made to be worn by anyone, from everyday errands to evenings out.",
   [("Wear it your way", "a unisex scent with no rules about who wears it or when."),
    ("Long-wearing concentration", "Eau de Parfum strength for more presence through the day."),
    ("Generous size", "100ml goes a long way for daily use."),
    ("Affordable treat", "a full-size perfume for under £20.")],
   [("What notes does Noor Rodrigo have?", "The notes have not been published, so we don't list them. It is sold as a unisex Eau de Parfum."),
    ("Who is Noor Rodrigo for?", "It is a unisex fragrance, so it is for anyone who likes it – men and women alike."),
    ("How many sprays should I use?", "Two or three sprays on pulse points are usually enough for an Eau de Parfum; add one to clothing for extra trail.")],
   NR + "EAN matched on Morele.net (unisex, EDP 100ml, family Woody – one source only, not used; description text says EDT though spec says EDP). eBay UK lists 'Noor Rodigo/Rodrigo' EDP 100ml under women's fragrances. Gender: supplier Unisex kept." + NOFAM + CAV + AW,
   "Cavalier Noor Rodrigo Eau de Parfum 100ml – Unisex Fragrance",
   "Shop Cavalier Noor Rodrigo 100ml Eau de Parfum, a versatile unisex fragrance for everyday wear and evenings out, made to share. Free UK delivery.",
   [], [], "Noor Rodrigo", status="needs-review", **EDP)

# 7 Parfums De Mary Hilton
FS("3534886897371", "Cavalier", "Cavalier Parfums De Mary Hilton Eau de Parfum 100ml", "Men", "100", "19.99", 5, [],
   "Men's Eau de Parfum", "Work, evenings and smart occasions; all year round",
   "A confident men's Eau de Parfum made in France, ready for work and nights out alike.",
   "Cavalier Parfums De Mary Hilton Eau de Parfum 100ml is a men's fragrance made in France. Its notes have not been published, so we keep things simple rather than guess: it is an Eau de Parfum, so it wears with more depth and staying power than an Eau de Toilette, and it is designed as an everyday signature for the office, evenings and smart plans.",
   [("Made in France", "produced by the French house Cavalier."),
    ("Signature-ready", "a men's Eau de Parfum you can wear from work to dinner."),
    ("Richer concentration", "more presence on the skin than a typical Eau de Toilette."),
    ("Gift for him", "an affordable present for partners, dads and brothers.")],
   [("What does Parfums De Mary Hilton smell like?", "The brand has not published its notes, so we don't describe them in detail. It is sold as a men's Eau de Parfum for everyday and evening wear."),
    ("Is it a good gift for men?", "Yes – a full 100ml Eau de Parfum at under £20 makes an easy, generous present."),
    ("How long does it last?", LONG_EDP)],
   NR + "EAN matched on Morele.net (men, EDP 100ml, made in France, family Aromatic, Spicy – one source only, not used). No second source found." + NOFAM + CAV + AW,
   "Cavalier Parfums De Mary Hilton Eau de Parfum 100ml – Men's Scent",
   "Shop Cavalier Parfums De Mary Hilton 100ml Eau de Parfum for men, a French-made fragrance for work, evenings and smart plans. Free UK delivery.",
   [], [], "Parfums De Mary Hilton", status="needs-review", **EDP)

# 8 Parfums De Mary Picasso
FS("3534886897227", "Cavalier", "Cavalier Parfums De Mary Picasso Eau de Parfum 100ml", "Men", "100", "19.99", 5, [],
   "Men's Eau de Parfum", "Everyday wear and evenings out; all year round",
   "An artful men's Eau de Parfum with an expressive name and easy everyday appeal.",
   "Cavalier Parfums De Mary Picasso Eau de Parfum 100ml is a men's fragrance from the French house Cavalier. Its scent composition has not been published, so we don't list notes. As an Eau de Parfum it has a fuller concentration than an Eau de Toilette, and the 100ml bottle makes it a practical, wallet-friendly choice for daily wear and evenings out.",
   [("Everyday confidence", "a men's Eau de Parfum to make part of your daily routine."),
    ("Fuller concentration", "Eau de Parfum strength for longer wear."),
    ("Generous bottle", "100ml for months of regular use."),
    ("Easy present", "a full-size men's perfume that is simple to give.")],
   [("What notes are in Parfums De Mary Picasso?", "The notes have not been published by the brand, so we don't list them. It is sold as a men's Eau de Parfum."),
    ("Is it suitable for daily wear?", "Yes. It is sold for everyday use – two or three sprays in the morning are usually plenty."),
    ("Is it an Eau de Parfum or Eau de Toilette?", "It is an Eau de Parfum, the richer of the two concentrations.")],
   NR + "EAN matched on Morele.net (men, EDP 100ml, family 'no data'; description text says EDT though spec says EDP – check box). kaina24.lt lists 'Cavalier Parfums De Mary Picasso EDP For Men 100ml' (page not readable). Name uses an artist's name – possible trademark/name-rights risk, check before publishing." + NOFAM + CAV + AW,
   "Cavalier Parfums De Mary Picasso Eau de Parfum 100ml – Men's Scent",
   "Shop Cavalier Parfums De Mary Picasso 100ml Eau de Parfum for men, a fragrance made for everyday wear and evenings out. Free UK delivery over £40.",
   [], [], "Parfums De Mary Picasso", status="needs-review", **EDP)

# 9 Riviera
FS("3534886898071", "Cavalier", "Cavalier Riviera Eau de Parfum 100ml", "Women", "100", "19.49", 5, [],
   "Women's Eau de Parfum", "Daytime, holidays and warm-weather days; spring and summer",
   "An elegant, fresh women's perfume with a name that conjures sunny coastal days.",
   "Cavalier Riviera Eau de Parfum 100ml is a women's fragrance that retailers describe as elegant and fresh. The full list of notes has not been published, so we don't name them, but its character is light and graceful rather than heavy – a scent with holiday ease, given extra staying power by the Eau de Parfum concentration.",
   [("Fresh elegance", "a light, graceful style that feels effortless."),
    ("Holiday mood", "a sunny, easy-going choice for warmer days and trips away."),
    ("Eau de Parfum depth", "more presence than a body mist or light splash."),
    ("Pretty present", "an affordable gift for friends, sisters and mums.")],
   [("What does Riviera smell like?", "Retailers describe it as elegant and fresh. The notes have not been published, so we don't list them."),
    ("When should I wear Riviera?", "Its fresh, elegant character suits daytime, holidays and the warmer months."),
    ("How long does it last?", LONG_EDP)],
   NR + "EAN matched on Morele.net (women, EDP 100ml, 'elegant and fresh', no family). No second source found." + ORCH + NOFAM + CAV + AW,
   "Cavalier Riviera Eau de Parfum 100ml – Women's Fresh Fragrance",
   "Shop Cavalier Riviera 100ml Eau de Parfum for women, an elegant, fresh fragrance for sunny days, holidays and everyday wear. Free UK delivery.",
   [], [], "Riviera", status="needs-review", **EDP)

# 10 Savage Exit
FS("3534886897234", "Cavalier", "Cavalier Savage Exit Eau de Parfum 100ml", "Men", "100", "19.49", 5, [],
   "Men's Eau de Parfum", "Daytime, nights out and casual plans; all year round",
   "A bold, fresh men's Eau de Parfum with a slightly bitter edge and plenty of attitude.",
   "Cavalier Savage Exit Eau de Parfum 100ml is a men's fragrance made in France. A retailer describes it as fresh and slightly bitter – a crisp, characterful style rather than a sweet one. Its full notes have not been published, so we don't list them; the Eau de Parfum concentration gives it more presence and staying power than an Eau de Toilette.",
   [("Bold attitude", "a fresh, slightly bitter style that stands out from sweet scents."),
    ("Versatile wear", "easy to wear for daytime, casual plans and nights out."),
    ("Made in France", "from the French house Cavalier."),
    ("Great value", "a full 100ml Eau de Parfum for under £20.")],
   [("What does Savage Exit smell like?", "It is described as fresh with a slightly bitter edge – crisp and characterful. Full notes have not been published."),
    ("When should I wear Savage Exit?", "Its fresh, crisp character works well for daytime and casual plans, with enough edge to carry into a night out."),
    ("Is it a good gift for him?", "Yes – a full-size men's Eau de Parfum at an easy price makes a simple, generous present.")],
   NR + "EAN matched on Morele.net (men, EDP 100ml, made in France, family Amber, Woody, Spicy – one source only, not used; 'fresh and slightly bitter'). parfumurile.ro lists Savage Exit EDP 100ml for men (no EAN, no notes). Amazon.ae listing exists (unreadable). Name echoes a designer scent – no comparison used (trademark risk)." + NOFAM + CAV + AW,
   "Cavalier Savage Exit Eau de Parfum 100ml – Men's Fragrance",
   "Shop Cavalier Savage Exit 100ml Eau de Parfum for men, a fresh, bold fragrance with a slightly bitter edge and real attitude. Free UK delivery.",
   [], [], "Savage Exit", status="needs-review", **EDP)

write_outputs()
