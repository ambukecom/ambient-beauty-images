import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

LF = "Le Falconé"
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
JML, EO, IO, FWB, TT, PT = "Justmylook", "Emirates Oud", "Intense Oud", "FilledWithBarakah", "Triple Traders", "Perfume Trading UK"

# ---------------------------------------------------------------- 1 Khulood Extrait 85ml
frag(bc="6294019014880", vendor=LF, title="Le Falconé Khulood Extrait de Parfum 85ml", gender="Men", size="85", price="31.99", qty=1,
     pyr=[("Top", "Green Apple, Aquatic Notes, Bergamot, Lemon, Blackcurrant, Pink Pepper"), ("Heart", "Pineapple, Patchouli, Indian Jasmine"),
          ("Base", "White Musk, Oakmoss, Patchouli, Ambroxan, Cedarwood")],
     family="Fruity · Woody · Aquatic", best_for="Office days, daytime and warm-weather evenings – spring and summer especially",
     hook="A crisp, confident fruity-woody scent – green apple and pineapple over a cool aquatic breeze and a mossy, ambroxan-rich base.",
     opening="Le Falconé Khulood Extrait de Parfum 85ml is a fresh, fruity-woody men's fragrance in a rich extrait concentration. "
             "It opens bright and juicy, with green apple, bergamot, lemon and blackcurrant lifted by watery aquatic notes and a flick of pink pepper. "
             "In the heart, ripe pineapple meets earthy patchouli and a soft thread of Indian jasmine, balancing the fruit with depth. "
             "It dries down to white musk, oakmoss, ambroxan and cedarwood – a smooth, slightly smoky, mossy finish in the modern fruity-chypre style. "
             "As an extrait, it is made to stay with you for a long day.",
     love=[("Fresh but grown-up", "the zesty fruit is anchored by moss and woods, so it reads polished rather than sweet."),
           ("Extrait strength", "a high-concentration formula, so a couple of sprays go a long way."),
           ("Easy all-rounder", "clean enough for the office and confident enough for a summer evening out."),
           ("Great-value gift", "a generous 85ml bottle for anyone who loves bright, fruity men's scents.")],
     faqs=[("What does Khulood smell like?", "Crisp green apple and pineapple with a cool, watery freshness, settling into a smoky, mossy base of oakmoss, ambroxan and cedar."),
           ("Is it a sweet fragrance?", "Not really. The fruit is juicy, but bergamot, lemon and aquatic notes keep it fresh, and the oakmoss and patchouli give it a dry, woody edge."),
           ("How many sprays should I use?", "Because it is an extrait de parfum, two or three sprays on pulse points are usually plenty for the day.")],
     note="EAN 6294019014880 = Justmylook (Le Falcone Khulood Extrait De Parfum 85ml). Extrait 85ml = JML + Emirates Oud + FilledWithBarakah + Perfume Trading UK (EO spec line says EDP, title says Extrait – supplier form 'Eau de Parfum' changed to Extrait per name + 4 sources). "
          "Notes = JML + EO + FWB (identical pyramid); Perfume Trading base shorter (oakmoss, ambergris, musk). Fruity/woody/aquatic = JML + EO ('woody aquatic'). 'Muharib collection' (JML only) and '14 hours' (EO) left out; no 'inspired by' claims used. "
          "Men = supplier + JML + EO (Perfume Trading lists unisex).",
     seo_t="Le Falconé Khulood Extrait de Parfum 85ml – Men's Fruity Woody",
     seo_d="Shop Le Falconé Khulood 85ml Extrait de Parfum for men. A fresh fruity-woody scent with green apple, pineapple and oakmoss. Free UK delivery over £40.",
     of=["Fruity", "Woody", "Aquatic"], fr=["Fruity", "Fresh", "Citrus", "Woody"], pname="Khulood Extrait de Parfum", **EXT)

# ---------------------------------------------------------------- 2 Mirsaal Valentine EDP 100ml
frag(bc="6294019026883", vendor=LF, title="Le Falconé Mirsaal Valentine Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[("Top", "Mint, Lemon, Apple, Blackcurrant, Basil, Thyme"), ("Heart", "Lavender, Rosemary, Jasmine"), ("Base", "Lemon Verbena, Musk")],
     family="Citrus · Aromatic · Green", best_for="Everyday wear, daytime dates and the office – spring and summer especially",
     hook="A clean, herb-garden freshness – cool mint and lemon, aromatic basil and lavender, and a soft lemon-verbena musk.",
     opening="Le Falconé Mirsaal Valentine Eau de Parfum 100ml is a crisp citrus-aromatic unisex fragrance with a bright, green character. "
             "It opens with a lively rush of mint and lemon, made juicy by apple and blackcurrant and sharpened by basil and thyme. "
             "The heart turns herbal and gently floral, with lavender and rosemary softened by a touch of jasmine. "
             "It settles on lemon verbena and musk, a clean, light finish that sits close to the skin. "
             "Rather than a heavy romantic scent, its 'Valentine' charm is fresh and uplifting – easy to wear and easy to like.",
     love=[("Garden-fresh character", "mint, basil and rosemary give it a green, just-picked feel that is rare in sweeter niche-style perfumes."),
           ("Made to share", "a unisex scent that works equally well for him and her."),
           ("Clean and light", "an easy daytime fragrance that never feels overpowering at work."),
           ("A thoughtful gift", "a fresh, feel-good choice for Valentine's Day or a birthday.")],
     faqs=[("Is Mirsaal Valentine a sweet, romantic fragrance?", "No – despite the name it is fresh and herbal: mint, lemon and basil lead, with only a soft floral touch of jasmine in the heart."),
           ("Is it suitable for summer?", "Yes. Its citrus, mint and green herbs make it especially refreshing in warm weather."),
           ("Can both men and women wear it?", "Yes. It is a unisex fragrance with a clean aromatic profile that suits anyone.")],
     note="EAN 6294019026883 = Justmylook + Intense Oud (Mirsaal Valentine EDP 100ml). EDP 100ml = JML + IO + FilledWithBarakah. "
          "Notes = IO + FWB (identical) + JML (same notes, mint/lemon order differs). Citrus aromatic = JML + FWB; IO tags citrus/fruity/green. '2025 launch' (JML only) left out. "
          "Unisex = supplier + JML + IO ('men and women').",
     seo_t="Le Falconé Mirsaal Valentine Eau de Parfum 100ml – Unisex Citrus",
     seo_d="Shop Le Falconé Mirsaal Valentine 100ml Eau de Parfum, unisex. A crisp citrus aromatic with mint, lemon, basil and lavender. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Fresh"], fr=["Citrus", "Fresh", "Lavender"], pname="Mirsaal Valentine Eau de Parfum")

# ---------------------------------------------------------------- 3 Muharib Alpha Extrait 85ml
frag(bc="6294019026135", vendor=LF, title="Le Falconé Muharib Alpha Extrait de Parfum 85ml", gender="Men", size="85", price="33.49", qty=1,
     pyr=[("Top", "Lavender, Mint, Cinnamon"), ("Heart", "Vanilla, Benzoin, Nutmeg, Cardamom"), ("Base", "Honey, Tonka Bean, Tobacco")],
     family="Oriental · Spicy · Gourmand", best_for="Evenings, special occasions and cold-weather wear – autumn and winter especially",
     hook="A bold, warm statement scent – aromatic lavender and cinnamon over creamy vanilla, golden honey and smoky tobacco.",
     opening="Le Falconé Muharib Alpha Extrait de Parfum 85ml is a warm oriental-spicy men's fragrance from the house's Muharib line, in a powerful extrait concentration. "
             "It opens fresh and spicy at once, with lavender and cool mint wrapped in warm cinnamon. "
             "The heart grows richer as vanilla and resinous benzoin melt into nutmeg and cardamom. "
             "It dries down to honey, tonka bean and tobacco – a sweet, smoky, deeply masculine trail. "
             "The 'Alpha' name shows in its presence: this is a confident, attention-holding scent rather than a quiet one.",
     love=[("Honeyed tobacco warmth", "a rich, cosy dry-down that feels luxurious on cold evenings."),
           ("Fresh start, deep finish", "lavender and mint keep the opening bright before the spice and sweetness build."),
           ("Extrait power", "a concentrated formula with a strong, lasting presence – a little goes a long way."),
           ("A gift with impact", "an easy win for anyone who loves warm, spicy, after-dark fragrances.")],
     faqs=[("What does Muharib Alpha smell like?", "Fresh lavender and mint with a cinnamon kick, turning into creamy vanilla and spice and finishing on sweet honey and smoky tobacco."),
           ("How is it different from the original Muharib?", "The original Muharib is a drier, peppery woody-aromatic scent. Alpha is warmer and sweeter, built around vanilla, honey and tobacco."),
           ("Is it suitable for daytime?", "It is best for evenings and cooler weather. If you wear it by day, one or two sprays are enough.")],
     note="EAN 6294019026135 = Justmylook + Intense Oud (Muharib Alpha Extrait 85ml). Extrait 85ml = JML + IO + FilledWithBarakah + Emirates Oud listing title (supplier form EDP changed to Extrait per name + sources). "
          "Notes = IO + FWB (identical) + JML (same notes). Oriental spicy = JML + IO; gourmand = FWB ('spicy-gourmand'). Muharib collection = JML + product name. Original Muharib comparison uses that product's sourced notes. "
          "Men = supplier + JML (IO says men and women).",
     seo_t="Le Falconé Muharib Alpha Extrait de Parfum 85ml – Men's Spicy",
     seo_d="Shop Le Falconé Muharib Alpha 85ml Extrait de Parfum for men. A warm spicy oriental with lavender, vanilla, honey and tobacco. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Gourmand"], fr=["Spicy", "Vanilla", "Oriental"], pname="Muharib Alpha Extrait de Parfum", **EXT)

# ---------------------------------------------------------------- 4 Muharib Extrait 85ml
frag(bc="6294019017515", vendor=LF, title="Le Falconé Muharib Extrait de Parfum 85ml", gender="Men", size="85", price="31.99", qty=1,
     pyr=[("Top", "Pepper, Bergamot, Nutmeg"), ("Heart", "Vetiver, Lavender, Sichuan Pepper, Pink Pepper, Geranium, Elemi"),
          ("Base", "Ambroxan, Cedar, Labdanum, Patchouli")],
     family="Woody · Spicy · Aromatic", best_for="Work, evenings out and year-round signature wear",
     hook="A sharp, commanding woody-spicy scent – peppery bergamot and nutmeg, aromatic lavender and vetiver, and a smooth ambroxan-cedar base.",
     opening="Le Falconé Muharib Extrait de Parfum 85ml is the original fragrance of the Muharib ('warrior') line – a fresh woody-spicy men's scent in an intense extrait concentration. "
             "It opens with a bright, peppery burst of bergamot and nutmeg. "
             "The heart is aromatic and layered, with vetiver and lavender sparked by Sichuan and pink pepper and softened by geranium and resinous elemi. "
             "It dries down to ambroxan, cedar, labdanum and patchouli, leaving a warm, mineral-woody trail. "
             "The warrior theme comes through in its structure: dry, upright and confident from first spray to dry-down.",
     love=[("Peppery and precise", "three kinds of pepper give it a crisp, energetic spice without sweetness."),
           ("Office to evening", "refined enough for work, with the depth to carry into a night out."),
           ("Modern woody base", "ambroxan and cedar give a clean, contemporary finish that lasts."),
           ("Compact 85ml bottle", "a generous size that still slips easily into a bag.")],
     faqs=[("What does Muharib smell like?", "Peppery citrus and nutmeg at first, then an aromatic heart of lavender, vetiver and geranium, drying to warm, smooth woods and ambroxan."),
           ("What does 'Muharib' mean?", "It means 'warrior' – the scent is designed around courage and quiet determination, which is why it has such a dry, confident character."),
           ("Is it suitable for summer?", "Yes. The bergamot, pepper and lavender keep it fresh, so it works in warm weather as well as in cooler months.")],
     note="EAN 6294019017515 = Justmylook + Triple Traders ('upc: 6294019017515'). Extrait 85ml = JML + FilledWithBarakah + Triple Traders description ('powerful Extrait de Parfum'); Emirates Oud and TT titles say EDP – title follows supplier name 'Extrait'. "
          "Notes = JML + FWB + TT (identical); EO same except no Sichuan pepper and 'Ambroxide'. Woody spicy = JML + FWB; aromatic = EO. 'Warrior' meaning + original of the Muharib line = JML; courage theme = JML + TT. Made in Dubai = TT. "
          "Men = supplier + JML + EO (TT also tags unisex).",
     seo_t="Le Falconé Muharib Extrait de Parfum 85ml – Men's Woody Spicy",
     seo_d="Shop Le Falconé Muharib 85ml Extrait de Parfum for men. A fresh woody spicy scent with pepper, bergamot, lavender and cedar. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Aromatic"], fr=["Spicy", "Woody", "Lavender"], pname="Muharib Extrait de Parfum", **EXT)

# ---------------------------------------------------------------- 5 Muharib Hero Extrait 85ml
frag(bc="6294019033447", vendor=LF, title="Le Falconé Muharib Hero Extrait de Parfum 85ml", gender="Men", size="85", price="31.49", qty=1,
     pyr=[("Top", "Apple, Green Mandarin, Cardamom, Violet"), ("Heart", "Mango, Lavender, Black Pepper, Patchouli, Peony"),
          ("Base", "Vanilla, Amber, Teak Wood, Vetiver, Moss")],
     family="Fruity · Woody · Aromatic", best_for="Everyday confidence, evenings out and special occasions – all year round",
     hook="A vibrant, fruity-woody extrait – crisp apple and green mandarin, juicy mango with black pepper, and a warm teak-wood and amber base.",
     opening="Le Falconé Muharib Hero Extrait de Parfum 85ml is a bold fruity-woody men's fragrance from the Muharib line, in a concentrated extrait strength. "
             "It opens with crisp apple and green mandarin, warmed by cardamom and softened by a hint of violet. "
             "The heart is full of contrast: juicy mango and airy peony against aromatic lavender, black pepper and patchouli. "
             "It settles on vanilla and amber grounded by teak wood, vetiver and moss for a smooth, long-lasting trail. "
             "Where Muharib is dry and peppery, Hero is brighter and fruitier – a heroic, upbeat take on the line.",
     love=[("Tropical twist", "mango gives a juicy, sunny character that sets it apart from typical woody men's scents."),
           ("Balanced depth", "pepper, patchouli and teak wood keep the fruit grounded and masculine."),
           ("Long-wearing extrait", "a rich concentration designed for lasting presence."),
           ("Crowd-pleasing gift", "fresh and fruity enough for most tastes, with a confident finish.")],
     faqs=[("What does Muharib Hero smell like?", "Fresh apple and mandarin first, then a juicy mango heart edged with black pepper and lavender, finishing in warm vanilla, amber and woods."),
           ("Which Muharib should I choose?", "Choose Hero for a bright, fruity-woody scent, the original Muharib for dry peppery woods, or Alpha for a warm, sweet tobacco-vanilla style."),
           ("Is it too sweet for everyday wear?", "No. The fruit and vanilla are balanced by pepper, vetiver and moss, so it stays wearable from day to night.")],
     note="EAN 6294019033447 = Intense Oud (Muharib Hero Extrait 85ml). Extrait 85ml = IO + Emirates Oud + FilledWithBarakah (+ Justmylook listing title in search; JML page could not be loaded). "
          "Notes = EO + FWB (same notes and tiers). IO differs: cardamom in heart, no violet/lavender/vanilla – majority pyramid used. Fruity woody = EO ('fruity-woody'); IO tags aromatic/fruity/woods. "
          "Comparison with Muharib/Alpha uses those products' sourced notes. Men = supplier + EO + IO.",
     seo_t="Le Falconé Muharib Hero Extrait de Parfum 85ml – Men's Fruity Woody",
     seo_d="Shop Le Falconé Muharib Hero 85ml Extrait de Parfum for men. A fruity woody scent with apple, mango, black pepper and teak wood. Free UK delivery over £40.",
     of=["Fruity", "Woody", "Aromatic"], fr=["Fruity", "Woody", "Spicy"], pname="Muharib Hero Extrait de Parfum", **EXT)

# ---------------------------------------------------------------- 6 Qannas EDP 90ml
frag(bc="6294019015030", vendor=LF, title="Le Falconé Qannas Eau de Parfum 90ml", gender="Men", size="90", price="31.49", qty=4,
     pyr=[("Top", "Apple, Wild Lavender, Cinnamon, Bergamot"), ("Heart", "Orange Blossom, Lily of the Valley"), ("Base", "Vanilla, Tonka Bean, Amber, Patchouli")],
     family="Aromatic Fougère · Amber · Sweet", best_for="Office to evening, dates and nights out – autumn and winter especially",
     hook="A smooth, sweet-lavender fougère – crisp apple and cinnamon, soft orange blossom, and a creamy vanilla-tonka base.",
     opening="Le Falconé Qannas Eau de Parfum 90ml is a sweet aromatic fougère for men, fresh and spicy on top with a warm, ambery finish. "
             "It opens with crisp apple and bergamot, laced with wild lavender and a warm hint of cinnamon. "
             "A clean floral heart of orange blossom and lily of the valley softens the spice. "
             "It dries down to vanilla, tonka bean, amber and patchouli – a smooth, slightly sweet base that lingers. "
             "It is a polished take on the popular sweet-lavender style, easy to wear from the office into the evening.",
     love=[("Sweet-lavender appeal", "a much-loved style of men's fragrance: fresh lavender over creamy vanilla and tonka."),
           ("Warm without heaviness", "apple and bergamot keep it bright, so the sweetness never turns cloying."),
           ("Day-to-night versatility", "smart enough for work, warm enough for a date night."),
           ("Easy gift", "a confident, compliment-friendly scent that suits most men.")],
     faqs=[("What does Qannas smell like?", "Fresh apple and lavender with a touch of cinnamon, softened by orange blossom, then a warm, creamy finish of vanilla, tonka and amber."),
           ("What is a fougère?", "A classic men's fragrance family built around lavender, herbs and a warm base. Qannas is a sweet, modern fougère thanks to its vanilla and tonka."),
           ("Is it better for winter or summer?", "Its warm vanilla-amber base makes it ideal for autumn and winter, though the fresh opening keeps it wearable on cooler summer evenings.")],
     note="EAN 6294019015030 = Justmylook (Qannas EDP 90ml). EDP 90ml = JML + Emirates Oud + FilledWithBarakah. Notes = JML + EO + FWB (identical). "
          "Sweet aromatic fougère = JML + EO ('spiced fougere'); amber = FWB ('aromatic-amber') + EO ('ambery'). 'Inspired by' claim (EO) and '10 hours' left out. Men = supplier + JML + EO.",
     seo_t="Le Falconé Qannas Eau de Parfum 90ml – Men's Sweet Fougère",
     seo_d="Shop Le Falconé Qannas 90ml Eau de Parfum for men. A sweet aromatic fougère with apple, wild lavender, cinnamon and vanilla. Free UK delivery over £40.",
     of=["Fougere", "Aromatic", "Oriental"], fr=["Lavender", "Vanilla", "Spicy"], pname="Qannas Eau de Parfum")

# ---------------------------------------------------------------- 7 Risala Autograph EDP 100ml
frag(bc="6294019026852", vendor=LF, title="Le Falconé Risala Autograph Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=1,
     pyr=[("Top", "Lemon, Lime, Apple, Blackcurrant, Thyme, Pink Pepper"), ("Heart", "Orange Blossom, Lily, Coconut, Labdanum, Oakmoss"),
          ("Base", "Cedarwood, Ambergris, Amber, Leather, Moss, Mate, Tonka Bean, Juniper Berries")],
     family="Aromatic · Woody · Citrus", best_for="Signature everyday wear, evenings out and special occasions – all year round",
     hook="A bold, characterful signature – sparkling lime and blackcurrant, a creamy coconut-and-oakmoss heart, and a leather-amber base.",
     opening="Le Falconé Risala Autograph Eau de Parfum 100ml is a fresh yet deep aromatic-woody unisex fragrance with a citrus sparkle. "
             "It opens with lemon, lime, apple and blackcurrant, sharpened by thyme and pink pepper. "
             "The heart adds texture: orange blossom and lily meet resinous labdanum and oakmoss, smoothed by a creamy hint of coconut. "
             "It dries down to cedarwood and moss layered with ambergris, amber and leather, with mate, tonka and juniper berries for a dry, aromatic finish. "
             "True to its 'Autograph' name, it is a distinctive, signature-style scent with plenty of personality.",
     love=[("A true signature scent", "an unusual mix of citrus, coconut, moss and leather that feels personal and memorable."),
           ("Fresh meets deep", "a sparkling opening that gives way to a rich, mossy leather-amber trail."),
           ("For anyone", "a unisex fragrance with a balanced character that suits both men and women."),
           ("Big 100ml bottle", "plenty to wear every day as your go-to.")],
     faqs=[("What does Risala Autograph smell like?", "Zesty lime and blackcurrant with a peppery edge, then soft florals, coconut and oakmoss, finishing on warm leather, amber and cedar."),
           ("Does the coconut make it smell tropical?", "No. The coconut is a subtle, creamy accent in the heart, balanced by oakmoss and labdanum, so the overall feel stays aromatic and woody."),
           ("Is it suitable for women as well as men?", "Yes. It is a unisex fragrance; its fresh citrus and soft florals suit women, while the leather and woods appeal to men.")],
     note="EAN 6294019026852 = Intense Oud (Risala Autograph EDP 100ml). EDP 100ml = IO + FilledWithBarakah + Emirates Oud/Justmylook/Triple Traders listing titles (those pages did not load). "
          "Notes = IO + FWB (same notes and tiers; 'mate herb' = mate). Aromatic woody = FWB; IO 'citrus spicy', woody finish. Unisex = supplier + IO ('men and women'); FWB describes a masculine trail.",
     seo_t="Le Falconé Risala Autograph Eau de Parfum 100ml – Unisex Woody",
     seo_d="Shop Le Falconé Risala Autograph 100ml Eau de Parfum, unisex. An aromatic woody scent with lime, oakmoss, amber and leather. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Citrus", "Leather"], fr=["Citrus", "Woody", "Spicy"], pname="Risala Autograph Eau de Parfum")

# ---------------------------------------------------------------- 8 Risala For You EDP 100ml
frag(bc="6294019026876", vendor=LF, title="Le Falconé Risala For You Eau de Parfum 100ml", gender="Women", size="100", price="33.49", qty=3,
     pyr=[("Top", "Honeysuckle, Orange Blossom, Neroli, Pink Pepper, Coriander"), ("Heart", "Iris, Jasmine, Rose, Marshmallow"),
          ("Base", "Vanilla, Caramel, Sugar, Musk, Labdanum")],
     family="Floral · Gourmand · Powdery", best_for="Dates, celebrations and cosy everyday wear – autumn and winter especially",
     hook="A soft, sugary floral – honeysuckle and orange blossom, powdery iris with fluffy marshmallow, and a warm caramel-vanilla finish.",
     opening="Le Falconé Risala For You Eau de Parfum 100ml is a sweet, powdery floral-gourmand fragrance for women. "
             "It opens with a radiant bouquet of honeysuckle, orange blossom and neroli, lifted by a faint spice of pink pepper and coriander. "
             "The heart is soft and romantic: iris, jasmine and rose melt into a fluffy marshmallow accord. "
             "It dries down to vanilla, caramel and sugar with musk and labdanum, leaving a cosy, long-lasting sweet trail. "
             "As the name suggests, it feels like a love note – tender, playful and made to be noticed up close.",
     love=[("Dessert-soft florals", "white flowers and iris wrapped in marshmallow and caramel for a comforting sweetness."),
           ("Playful and romantic", "a feminine, feel-good scent that suits dates and celebrations."),
           ("Powdery finish", "iris and musk keep the sugar soft and elegant rather than sticky."),
           ("A sweet gift", "a lovely present for anyone who adores gourmand perfumes.")],
     faqs=[("What does Risala For You smell like?", "Fresh white flowers first, then a powdery heart of iris and rose with marshmallow, settling into a warm caramel, sugar and vanilla base."),
           ("Is it very sweet?", "It is a gourmand, so yes, it is sweet – but the floral top notes and powdery iris keep it soft and wearable rather than sugary-heavy."),
           ("Is it a good winter perfume?", "Yes. Its caramel, vanilla and musk base feels especially cosy in cooler months, though it also works for evenings all year.")],
     note="EAN 6294019026876 = Justmylook + Intense Oud (Risala For You EDP 100ml). EDP 100ml = JML + IO + Emirates Oud + FilledWithBarakah. "
          "Notes = JML + EO + FWB (identical); IO omits marshmallow/caramel/sugar. Floral gourmand = JML + EO + FWB; powdery = JML + EO. '2025 launch' (JML only) and 'inspired by' claim (EO) left out. "
          "Women = supplier + JML + IO (EO lists unisex).",
     seo_t="Le Falconé Risala For You Eau de Parfum 100ml – Women's Gourmand",
     seo_d="Shop Le Falconé Risala For You 100ml Eau de Parfum for women. A sweet floral gourmand with orange blossom, iris and caramel. Free UK delivery over £40.",
     of=["Floral", "Gourmand", "Powdery"], fr=["Floral", "Vanilla", "Jasmine", "Rose"], pname="Risala For You Eau de Parfum")

# ---------------------------------------------------------------- 9 Shouq EDP 90ml
frag(bc="6294019015023", vendor=LF, title="Le Falconé Shouq Eau de Parfum 90ml", gender="Women", size="90", price="31.49", qty=4,
     pyr=[("Top", "Lemon, Citrus, Sugar"), ("Heart", "Panna Cotta, Orange Blossom, Rum"), ("Base", "Vanilla")],
     family="Citrus · Gourmand", best_for="Daytime treats, holidays and evenings out – all year round",
     hook="A bright, dessert-like gourmand – sugared lemon, creamy panna cotta with a splash of rum, and smooth vanilla.",
     opening="Le Falconé Shouq Eau de Parfum 90ml is a sweet citrus-gourmand fragrance for women with a cheerful, elegant character. "
             "It opens with zesty lemon and sweet citrus dusted with sugar, like candied peel. "
             "The heart turns creamy and indulgent, with panna cotta and orange blossom warmed by a touch of rum. "
             "It settles into a smooth vanilla base that leaves a soft, comforting sweetness on the skin. "
             "The result is a sunny, playful scent that feels like a Mediterranean dessert.",
     love=[("Zesty, not sugary", "lemon keeps the sweet notes bright and lively."),
           ("Creamy indulgence", "a panna cotta and rum heart gives it a soft, boozy-dessert warmth."),
           ("Simple, polished structure", "a short pyramid that lets the lemon-vanilla pairing shine."),
           ("Fun to gift", "a joyful choice for anyone who loves sweet, happy fragrances.")],
     faqs=[("What does Shouq smell like?", "Sugared lemon and citrus first, then creamy panna cotta, orange blossom and a hint of rum, drying down to soft vanilla."),
           ("Does the rum make it smell boozy?", "Only slightly. The rum adds warmth to the creamy heart rather than a strong alcohol note."),
           ("When is the best time to wear Shouq?", "Its bright lemon makes it lovely by day and on holiday, while the vanilla base also suits relaxed evenings.")],
     note="EAN 6294019015023 = Justmylook (Shouq EDP 90ml). EDP 90ml = JML + Emirates Oud + FilledWithBarakah. Notes = JML + EO (lemon, citrus, sugar / panna cotta, orange blossom, rum / vanilla); FWB same heart and base, top 'caramelized lemon'. "
          "Citrus gourmand = JML + EO; 'Mediterranean dessert' = EO, dessert-like = JML. 'Inspired by' claim (EO) and '10 hours' left out. Women = supplier + JML + EO.",
     seo_t="Le Falconé Shouq Eau de Parfum 90ml – Women's Citrus Gourmand",
     seo_d="Shop Le Falconé Shouq 90ml Eau de Parfum for women. A sweet citrus gourmand with sugared lemon, panna cotta, rum and vanilla. Free UK delivery over £40.",
     of=["Gourmand", "Citrus"], fr=["Citrus", "Vanilla"], pname="Shouq Eau de Parfum")

# ---------------------------------------------------------------- 10 Symphony Harmony EDP 100ml
frag(bc="6294019027316", vendor=LF, title="Le Falconé Symphony Harmony Eau de Parfum 100ml", gender="Unisex", size="100", price="32.49", qty=4,
     pyr=[("Top", "Galbanum, Bergamot, Grapefruit"), ("Heart", "Ginger, Solar Notes"), ("Base", "Sandalwood, Cedarwood")],
     family="Citrus · Woody · Green", best_for="Everyday wear, the office and casual days – spring and summer especially",
     hook="A calm, sunlit freshness – green galbanum and grapefruit, warm ginger and solar notes, and smooth sandalwood and cedar.",
     opening="Le Falconé Symphony Harmony Eau de Parfum 100ml is a fresh citrus-woody unisex fragrance built around balance. "
             "It opens with a crisp, slightly bitter burst of green galbanum, bergamot and grapefruit. "
             "The heart brings gentle warmth, as ginger meets radiant solar notes for a sun-kissed glow. "
             "It settles into creamy sandalwood and dry cedarwood, a clean, polished base that stays soft on the skin. "
             "The 'Harmony' name fits: each stage flows smoothly into the next, with nothing loud or out of place.",
     love=[("Quietly sophisticated", "clean citrus and soft woods for an effortless, put-together feel."),
           ("Uplifting and serene", "galbanum and grapefruit refresh, while ginger and sandalwood calm."),
           ("Shareable", "a unisex scent that suits anyone who prefers fresh, understated fragrances."),
           ("Office-friendly", "light enough for close quarters, with a smooth, lasting woody base.")],
     faqs=[("What does Symphony Harmony smell like?", "Green, zesty grapefruit and bergamot first, then a warm, sunny ginger heart, finishing on smooth sandalwood and cedar."),
           ("What are solar notes?", "An accord that evokes warm sunlight on skin – here it adds a radiant, slightly warm brightness to the ginger heart."),
           ("Is it a strong fragrance?", "It is fresh and balanced rather than heavy, so it suits everyday wear and offices; reapply later in the day if you want more presence.")],
     note="EAN 6294019027316 = Justmylook + Intense Oud (Symphony Harmony EDP 100ml). EDP 100ml = JML + IO + Emirates Oud + FilledWithBarakah. "
          "Notes = JML + IO + FWB (identical); EO adds neroli, ambroxan, musk and drops grapefruit – majority used. Citrus woody = IO + FWB; green/woody-aromatic = JML. '2025 launch' (JML only) and 'inspired by' claim (EO) left out. "
          "Unisex = supplier + JML + IO + EO.",
     seo_t="Le Falconé Symphony Harmony Eau de Parfum 100ml – Unisex Citrus",
     seo_d="Shop Le Falconé Symphony Harmony 100ml Eau de Parfum, unisex. A fresh citrus woody scent with grapefruit, ginger and sandalwood. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Fresh"], fr=["Citrus", "Woody", "Sandalwood", "Fresh"], pname="Symphony Harmony Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c11")
