import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e01"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

M = "Montale"

# ---------------------------------------------------------------- 1 Amber & Spices 100ml
frag(bc="3760260450454", vendor=M, title="Montale Amber & Spices Eau de Parfum 100ml", gender="Unisex", size="100", price="69.99", qty=1,
     pyr=[("Top", "Nutmeg"), ("Heart", "Rose, Oud"), ("Base", "Amber, Sandalwood, Musk")],
     family="Amber · Spicy · Woody", best_for="Evenings and cosy cold-weather days – autumn and winter especially",
     hook="A rich, enveloping amber scent – warm nutmeg and rose folded into oud, sandalwood and glowing amber.",
     opening="Montale Amber & Spices Eau de Parfum 100ml is a unisex amber fragrance that feels like a slow journey through a spice market at dusk. "
             "It opens on the warmth of nutmeg, with a spiced glow that sets the tone straight away. "
             "Rose and oud form the heart, the flower softening the dark, resinous wood. "
             "The dry-down is where the name really comes through: amber, sandalwood and musk melt together into a smooth, golden trail that keeps the spice humming underneath. "
             "As an eau de parfum, it has the depth for a lasting, close-to-the-skin warmth.",
     love=[("Spice with softness", "the heat of the spices is rounded by rose and amber, so it feels comforting rather than sharp."),
           ("Made for cooler days", "a warm, wrapping scent that comes into its own on winter evenings."),
           ("Shared by all", "a unisex blend that sits equally well on anyone who loves ambery, oriental fragrances."),
           ("Signature Montale bottle", "the house's trademark aluminium flacon, a recognisable niche-perfume gift.")],
     faqs=[("Is Amber & Spices more amber or more spice?", "Both, in turn. The spice leads the opening, then the scent settles into a soft amber and sandalwood base where the spice lingers as a warm undertone."),
           ("Does it contain oud?", "Yes. Oud sits in the heart with rose, adding a resinous, woody depth, but it is not an aggressive oud scent – amber is the star."),
           ("Is it suitable for daytime?", "It can be worn by day in the colder months, but its rich, enveloping character is best enjoyed in the evening.")],
     note="EAN 3760260450454 = Encapture Store (Montale Amber Spices EDP U 100ml). EDP 100ml = Montale site (100/50ml) + Notino UK + Perfume.com + FragranceX. "
          "Notes: sources disagree on tiers. Montale site: nutmeg, saffron, clove, lemon / rose, geranium, oud / sandalwood, amber, patchouli, musk, guaiac; Notino + FragranceX: nutmeg, rose / agarwood, cumin-caraway / sandalwood, ebony, amber; Perfume.com: cinnamon, cardamom / rose, oud / amber, sandalwood, musk. "
          "Kept only notes in 2+ sources (nutmeg top; rose + oud heart per Montale + Perfume.com; amber, sandalwood, musk base); Notino/FragranceX put rose in the top. "
          "Amber family = Montale site; spicy woody = Notino + FragranceX; oriental spicy = Perfume.com. Unisex = supplier + Notino + Perfume.com.",
     seo_t="Montale Amber & Spices Eau de Parfum 100ml – Unisex Amber Spicy",
     seo_d="Shop Montale Amber & Spices 100ml Eau de Parfum, a unisex amber spicy scent with nutmeg, rose, oud and sandalwood. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Woody"], fr=["Oriental", "Spicy", "Rose", "Sandalwood"], pname="Amber & Spices Eau de Parfum")

# ---------------------------------------------------------------- 2 Aoud Damascus 100ml (supplier: Women)
frag(bc="3760260450669", vendor=M, title="Montale Aoud Damascus Eau de Parfum 100ml", gender="Women", size="100", price="68.49", qty=1,
     pyr=[("Key Notes", "Oud, Rose, Olibanum (Frankincense), Gurjun Balsam")],
     family="Oriental · Floral · Woody", best_for="Evenings, celebrations and special occasions – autumn and winter especially",
     hook="An opulent rose-and-oud scent – tart, glowing roses wrapped in precious oud, incense-like olibanum and balsamic gurjun.",
     opening="Montale Aoud Damascus Eau de Parfum 100ml is a women's rose-oud fragrance that pairs the refinement of Arabian oud with the acidulous freshness of Damascus roses, as the house describes it. "
             "The rose comes through first, bright and slightly tart, giving the opening a lively, jewel-like quality. "
             "Oud unfolds beneath it, adding a smooth, woody richness that makes the rose feel deeper and more velvety. "
             "Olibanum lends a softly smoky, resinous glow, while gurjun balsam rounds it off with a warm, balsamic finish – this is how the name's promise of oud and Damascus rose is delivered, the two woven together from start to finish. "
             "As an eau de parfum, it has an intense, lingering presence.",
     love=[("The classic rose-oud pairing", "a timeless Middle-Eastern-inspired duo, with the rose kept fresh and lively rather than powdery."),
           ("Evening elegance", "rich and refined enough for dinners, weddings and festive nights out."),
           ("Resinous depth", "olibanum and gurjun balsam give the oud a softly smoky, glowing warmth."),
           ("A luxurious gift", "a statement niche fragrance in Montale's signature aluminium bottle.")],
     faqs=[("What does Aoud Damascus smell like?", "A tart, radiant rose wrapped in smooth oud, with a soft trail of incense-like olibanum and warm balsamic woods."),
           ("Is the oud strong?", "The oud is clearly present, but the rose keeps it bright and elegant. It reads as a rose-oud rather than a raw, animalic oud."),
           ("Can it be worn by men as well?", "It is listed here as a women's fragrance, but many retailers market it as unisex, so anyone who loves rose and oud can enjoy it.")],
     note="EAN 3760260450669 not found on a retailer page (identified by name; Montale 376026045 range). EDP 100ml = Montale site + Notino IE + Perfume.com. "
          "Notes = Montale site description (Aoud, acidulous Damascus roses, olibanum, gurjum) + Notino composition (frankincense, rose, gurjun balsam, agarwood, safflower); Perfume.com agrees on rose + oud (adds aldehydes, jasmine, sandalwood, patchouli, musk – left out). "
          "No source pair agrees on tiers, so notes shown as Key Notes without a pyramid. Parfumo stored copy shows an unrelated pyramid – ignored. 'Damascus roses' wording is the brand's own. "
          "Oriental floral = Notino; oriental woody floral = Perfume.com. Gender: supplier = Women (kept); Notino + Perfume.com market it unisex. Notino lists it as discontinued.",
     seo_t="Montale Aoud Damascus Eau de Parfum 100ml – Women's Rose Oud",
     seo_d="Shop Montale Aoud Damascus 100ml Eau de Parfum for women, an opulent rose oud fragrance with olibanum and gurjun balsam. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Woody"], fr=["Rose", "Oriental", "Woody"], pname="Aoud Damascus Eau de Parfum")

# ---------------------------------------------------------------- 3 Aoud Forest 100ml
frag(bc="3760260450157", vendor=M, title="Montale Aoud Forest Eau de Parfum 100ml", gender="Unisex", size="100", price="74.99", qty=1,
     pyr=[("Top", "Lemon, Grapefruit, Rosemary"), ("Heart", "Rose, Ginger"), ("Base", "Oud, Cedarwood, White Musk, Ambergris")],
     family="Woody · Aromatic · Aquatic", best_for="Daytime, travel and fresh-air weekends – spring through autumn",
     hook="A fresh, green oud – zesty lemon and grapefruit, wild rosemary and ginger over cedar, oud and a salty touch of ambergris.",
     opening="Montale Aoud Forest Eau de Parfum 100ml is a unisex woody fragrance inspired by a dreamlike forest at the edge of the ocean. "
             "It opens with a bright zest of lemon and grapefruit, sharpened by aromatic rosemary. "
             "Rose and ginger warm the heart, the spice adding a lively tingle to the flower. "
             "The base brings the 'forest': oud and cedarwood give a deep, woody backbone, while white musk and ambergris add a clean, faintly marine softness. "
             "As an eau de parfum, it combines freshness with real staying power.",
     love=[("Oud for fresh-scent lovers", "a brighter, greener way to wear oud, lifted by citrus and herbs."),
           ("Sea-air woodiness", "ambergris and musk give the woods a breezy, coastal feel."),
           ("Easy, versatile wear", "fresh enough for daytime yet deep enough for an evening out."),
           ("Unisex by design", "its citrus, herbs and woods suit anyone, whatever their usual style.")],
     faqs=[("Is Aoud Forest a heavy oud fragrance?", "No. It is one of the fresher oud scents, with citrus, rosemary and ginger keeping it airy before the woods settle in."),
           ("Why is it called Aoud Forest?", "The name reflects its green, woody character – aromatic herbs and cedar over oud, with a breezy, ocean-edge freshness the house describes as a forest by the sea."),
           ("Can it be worn in summer?", "Yes. Its zesty, aromatic opening and clean musky base make it one of the more summer-friendly Montale ouds.")],
     note="EAN 3760260450157 not found on a retailer page (identified by name). EDP 100ml = Montale site (100/50ml) + Perfume.com + Aedes. "
          "Notes = agreed across Montale site (tiers: pepper, nutmeg, lemon, rhubarb / rose, violet, ginger / cedar, oakmoss, patchouli, musk, oud; description adds grapefruit, rosemary, white musk, ambergris), "
          "Perfume.com (lemon, grapefruit, rosemary / marine, ginger / oud, cedar, white musk) and Aedes (lemon, grapefruit, salt / rose, ginger / amber, oud, musk). Only notes in 2+ sources kept. "
          "Woody = Montale; woody aquatic aromatic = Perfume.com; Aedes = oriental. Unisex = supplier + Perfume.com.",
     seo_t="Montale Aoud Forest Eau de Parfum 100ml – Unisex Fresh Woody",
     seo_d="Shop Montale Aoud Forest 100ml Eau de Parfum, a unisex fresh woody oud with lemon, grapefruit, rosemary, ginger and cedar. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Aquatic"], fr=["Woody", "Citrus", "Fresh"], pname="Aoud Forest Eau de Parfum")

# ---------------------------------------------------------------- 4 Aoud Lagoon 100ml (supplier: Men)
frag(bc="3760260454223", vendor=M, title="Montale Aoud Lagoon Eau de Parfum 100ml", gender="Men", size="100", price="73.99", qty=1,
     pyr=[("Top", "Mandarin, Osmanthus"), ("Heart", "Tiare Flower, Lotus Flower, Oud"), ("Base", "Vetiver, Oakmoss")],
     family="Floral · Fruity · Woody", best_for="Warm days, holidays and relaxed evenings – spring and summer especially",
     hook="An exotic, breezy oud – juicy mandarin and apricot-like osmanthus, lush tiare and lotus, over vetiver and moss.",
     opening="Montale Aoud Lagoon Eau de Parfum 100ml is a men's fragrance that the house says carries you between sea and jungle on a soft, woody breeze. "
             "It opens with sparkling mandarin and the soft, fruity glow of osmanthus. "
             "The heart turns lush and tropical with tiare flower and lotus, while oud runs quietly beneath them – the 'Lagoon' is in this watery, exotic floral mood rather than in a heavy oud. "
             "It dries down on earthy vetiver and oakmoss for a cool, green, woody finish. "
             "As an eau de parfum, it keeps that tropical freshness on the skin for longer.",
     love=[("A sunny side of oud", "fruit and tropical flowers make this one of Montale's lightest, most uplifting oud fragrances."),
           ("Holiday in a bottle", "mandarin, tiare and lotus bring a relaxed, warm-weather feel."),
           ("Green, woody finish", "vetiver and moss give the florals a clean, grounded edge."),
           ("Striking flacon", "the gradient blue-gold aluminium bottle stands out on any shelf.")],
     faqs=[("What does Aoud Lagoon smell like?", "Fresh and exotic: a juicy citrus-and-osmanthus opening, a tropical floral heart with a hint of oud, then a cool, mossy vetiver finish."),
           ("Is it a strong oud?", "No. The oud is soft and woven into the floral heart, so it feels breezy and fruity rather than dark or smoky."),
           ("Is Aoud Lagoon only for men?", "It is listed here as a men's fragrance, but many retailers sell it as unisex – its tropical florals suit anyone who likes fresh, exotic scents.")],
     note="EAN 3760260454223 not found on a retailer page (identified by name). EDP 100ml = Montale site (100/50ml) + Notino UK + Perfume.com. "
          "Notes = agreed across Montale site (lemon, mandarin, osmanthus / tiare, lotus, patchouli, oud / leather, oakmoss, vetiver, white musk), Notino (tangerine, osmanthus / Tahitian gardenia, lotus / vetiver, guaiac, moss) and Perfume.com (mandarin, floral / tiare, lily / oud, moss). "
          "Oud placed in heart per Montale (Perfume.com puts it in base). Blue-gold gradient bottle = Ausliebezumduft image title + Montale range. Fruity = Montale; floral = Notino; woody floral = Perfume.com. "
          "Gender: supplier = Men (kept); Notino + Perfume.com market it unisex.",
     seo_t="Montale Aoud Lagoon Eau de Parfum 100ml – Men's Floral Woody",
     seo_d="Shop Montale Aoud Lagoon 100ml Eau de Parfum for men, a fresh floral woody oud with mandarin, osmanthus, lotus and vetiver. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Woody"], pname="Aoud Lagoon Eau de Parfum")

# ---------------------------------------------------------------- 5 Aoud Legend 100ml
frag(bc="3760260454261", vendor=M, title="Montale Aoud Legend Eau de Parfum 100ml", gender="Unisex", size="100", price="73.99", qty=1,
     pyr=[("Top", "Oud, Leather, Saffron"), ("Heart", "Rose, Sandalwood, Vetiver, Patchouli"), ("Base", "Ambergris, Labdanum")],
     family="Woody · Leather · Spicy", best_for="Evenings, formal occasions and statement wear – autumn and winter especially",
     hook="A smoky, legendary oud – leather and saffron from the first spray, a rose-sandalwood heart and a deep ambergris-labdanum trail.",
     opening="Montale Aoud Legend Eau de Parfum 100ml is a unisex oud fragrance, launched in 2016, that sets out to reveal a new side of the precious wood. "
             "Oud, leather and saffron arrive together at once, giving it a dark, smoky and spicy character from the very start. "
             "The heart softens with rose and sandalwood, while vetiver and patchouli keep it earthy and structured. "
             "It settles into ambergris and labdanum, a warm, resinous base that leaves the long, mysterious trail the 'Legend' name suggests. "
             "As an eau de parfum, it is built for a lasting presence.",
     love=[("Oud and leather up front", "no slow build here – the signature notes are there from the first spray."),
           ("Smoky sophistication", "saffron and resins give it a polished, mysterious feel."),
           ("A trail people notice", "ambergris and labdanum leave a rich, lingering sillage."),
           ("For oud connoisseurs", "a thoughtful gift for someone who already loves deep, niche ouds.")],
     faqs=[("What makes Aoud Legend different from other Montale ouds?", "It leans smoky and leathery, pairing oud with saffron and leather from the start rather than with sweet florals or fruit."),
           ("Is it very dark?", "It is rich and smoky, but rose and sandalwood in the heart soften it so it feels refined rather than harsh."),
           ("When should I wear it?", "It is at its best on cool evenings and formal occasions, when its deep, resinous trail can really unfold.")],
     note="EAN 3760260454261 not found on a retailer page (identified by name). EDP 100ml = Montale site + Notino UK + Perfume.com (50/100ml) + TJ Hughes title. "
          "Notes = Notino + Perfume.com (near-identical: oud, leather, saffron / rose, vetiver, sandalwood (+patchouli Notino) / ambergris, labdanum (+oakmoss Notino, patchouli Perfume.com)); Montale site description names leather, rose, patchouli, ambergris, incense, benzoin (no tiers). "
          "Oakmoss/incense/benzoin single-source – left out. 2016 = Notino + ScentVerdict. Woody spicy = Perfume.com; oriental woody = Notino; leather = Montale description. Unisex = supplier + Montale + Notino + Perfume.com.",
     seo_t="Montale Aoud Legend Eau de Parfum 100ml – Unisex Woody Leather",
     seo_d="Shop Montale Aoud Legend 100ml Eau de Parfum, a unisex smoky oud with leather, saffron, rose, sandalwood and ambergris. Free UK delivery over £40.",
     of=["Woody", "Leather", "Spicy"], fr=["Woody", "Spicy", "Rose", "Sandalwood"], pname="Aoud Legend Eau de Parfum")

# ---------------------------------------------------------------- 6 Black Musk 100ml
frag(bc="3760260451307", vendor=M, title="Montale Black Musk Eau de Parfum 100ml", gender="Unisex", size="100", price="65.99", qty=1,
     pyr=[("Top", "Black Pepper, Nutmeg, Clove"), ("Heart", "Orris, Patchouli, Leather"), ("Base", "Musk, Sandalwood, Guaiacwood, Amber")],
     family="Musky · Spicy · Woody", best_for="Evenings, date nights and cooler seasons",
     hook="A dark, sensual musk – black pepper and nutmeg crackling over leather, patchouli and a warm sandalwood-amber base.",
     opening="Montale Black Musk Eau de Parfum 100ml is a unisex spicy musk fragrance with a trail of spice and mystery. "
             "It opens with a bold burst of black pepper, nutmeg and clove. "
             "The heart deepens with powdery orris, earthy patchouli and supple leather. "
             "Then musk takes over, warmed by sandalwood, guaiacwood and amber – this is where the 'Black' comes in, a darker, slightly animalic musk rather than a clean, soapy one. "
             "As an eau de parfum, it wears with a deep, lasting intensity.",
     love=[("Musk with an edge", "spice and leather give it a dark, magnetic character far from the usual clean musks."),
           ("Evening allure", "a sensual, mysterious scent made for nights out."),
           ("Warm, woody depth", "sandalwood, guaiac and amber leave a smooth, enveloping finish."),
           ("Shareable", "a unisex fragrance that suits anyone who likes bold, intense scents.")],
     faqs=[("Is Black Musk a clean musk?", "No. It is a darker, spicier musk with leather and patchouli, closer to a sensual evening scent than a fresh, laundry-like musk."),
           ("How spicy is it?", "The opening is distinctly peppery, with nutmeg and clove, but the spice softens as the leather and musk come forward."),
           ("Is it better for men or women?", "It is unisex. Its blend of spice, leather and soft musk works equally well on anyone who enjoys intense fragrances.")],
     note="EAN 3760260451307 = Mazzolari (Black Musk 100ml, SKU = EAN). EDP 100ml = Montale site (100/50ml) + Mazzolari + Notino UK + Perfume.com. "
          "Notes = Montale site + Mazzolari (black pepper, nutmeg, clove / iris, patchouli, leather / musk, guaiac, sandalwood; Montale adds saffron top + amber base, Mazzolari puts amber in heart); "
          "Perfume.com (nutmeg, pepper / teak, leather / amber, musk, sandalwood) + Notino list agree. Saffron and teak left out. "
          "Amber family = Montale; spicy woody musky = Perfume.com; oriental spicy = Notino. Unisex = supplier + Notino + Perfume.com.",
     seo_t="Montale Black Musk Eau de Parfum 100ml – Unisex Spicy Musk",
     seo_d="Shop Montale Black Musk 100ml Eau de Parfum, a unisex spicy musk scent with black pepper, nutmeg, leather and sandalwood. Free UK delivery over £40.",
     of=["Musky", "Spicy", "Woody"], fr=["Spicy", "Woody", "Sandalwood"], pname="Black Musk Eau de Parfum")

# ---------------------------------------------------------------- 7 Boise Fruite 100ml
frag(bc="3760260451383", vendor=M, title="Montale Boise Fruite Eau de Parfum 100ml", gender="Unisex", size="100", price="72.49", qty=1,
     pyr=[("Top", "Bergamot, Lime, Blackcurrant"), ("Heart", "Violet Leaf"), ("Base", "Sandalwood, Musk")],
     family="Woody · Fruity · Aromatic", best_for="Daytime, the office and warm weather – spring and summer especially",
     hook="A fresh, fruity-woody scent – sparkling bergamot, lime and blackcurrant over green violet leaf and creamy sandalwood.",
     opening="Montale Boise Fruite Eau de Parfum 100ml is a unisex woody fragrance that balances fruity brightness with woody depth, just as its name – 'fruity woody' – promises. "
             "It opens with a zesty mix of bergamot and lime, rounded by the tart juiciness of blackcurrant. "
             "Green violet leaf gives the heart a crisp, leafy freshness. "
             "It settles on smooth sandalwood and soft musk, a light, airy woody base that keeps the scent clean rather than sweet. "
             "As an eau de parfum, it lasts well for a fresh-style fragrance.",
     love=[("Fresh, not sweet", "a fruity scent with a dry, woody backbone that never turns sugary."),
           ("Daytime favourite", "light and energising for the office, weekends and summer days."),
           ("Green and juicy", "violet leaf and blackcurrant add a lively, natural feel."),
           ("Easy to share", "a relaxed unisex fragrance anyone can reach for.")],
     faqs=[("What does Boise Fruite mean?", "It is French for 'fruity woody' – and that is exactly the style: a juicy citrus-and-berry opening on a soft woody base."),
           ("Is it a sweet fruity fragrance?", "No. The fruit is fresh and tangy, and the green violet leaf and sandalwood keep it dry and airy."),
           ("Does it contain oud?", "Oud is not one of its featured notes. It is one of Montale's fresh woody scents rather than an oud fragrance.")],
     note="EAN 3760260451383 = Superdrug marketplace (Montale Boise Fruite EDP 100ml Spray Unisex). EDP 100ml = Montale site (100/50ml) + Superdrug + Notino UK + Perfume.com. "
          "Notes: sources differ. Montale site tiers: mandarin, bergamot, lemon, blackcurrant / oud, violet, lotus / amber, musk, sandalwood (description: bergamot, mandarin leaf, lime, violet leaves); "
          "Superdrug + Notino: vetiver, bergamot, lime, violet leaf, sandalwood, petitgrain; Perfume.com: citrus, bergamot, blackcurrant / fig, sandalwood, patchouli / cedar, musk. Only notes in 2+ sources kept; tiers per Montale. "
          "Oud is only on Montale's tier list – left out, hence FAQ answer worded carefully. Woody = Montale; woody aromatic = Superdrug; aromatic fruity woody = Notino. Unisex = supplier + Superdrug + Notino + Perfume.com. Superdrug shows it unavailable.",
     seo_t="Montale Boise Fruite Eau de Parfum 100ml – Unisex Fruity Woody",
     seo_d="Shop Montale Boise Fruite 100ml Eau de Parfum, a unisex fruity woody scent with bergamot, lime, blackcurrant and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Fruity", "Aromatic"], fr=["Woody", "Fruity", "Citrus", "Sandalwood"], pname="Boise Fruite Eau de Parfum")

# ---------------------------------------------------------------- 8 Intense Cafe 50ml
frag(bc="3760260450072", vendor=M, title="Montale Intense Café Eau de Parfum 50ml", gender="Unisex", size="50", price="54.49", qty=1,
     pyr=[("Top", "Floral Notes"), ("Heart", "Rose, Coffee"), ("Base", "Amber, Vanilla, White Musk")],
     family="Gourmand · Amber · Floral", best_for="Cosy days, evenings out and cooler months",
     hook="An addictive coffee gourmand – freshly brewed coffee and soft rose, sweetened with vanilla, amber and creamy white musk.",
     opening="Montale Intense Café Eau de Parfum 50ml is a unisex gourmand fragrance built around the aroma of fresh coffee. "
             "A delicate floral opening leads quickly to the heart, where roasted coffee meets rose – a surprising pairing that keeps the coffee dry and refreshing rather than heavy. "
             "As it develops, vanilla and white musk soften everything with a hint of cream and sugar. "
             "It dries down on warm amber, with the coffee still gently present. "
             "The 'Intense' is in that rich, lingering coffee character, and as an eau de parfum it leaves a well-known, long-lasting trail.",
     love=[("For coffee lovers", "a realistic coffee note that is warm and comforting, not bitter."),
           ("Rose makes it special", "the floral heart lifts the coffee and gives it an unexpected elegance."),
           ("Creamy, cosy finish", "vanilla, musk and amber wrap it up like a sweet latte."),
           ("Handy 50ml size", "a great way to try a Montale icon, or to give as a gift.")],
     faqs=[("Does Intense Café really smell of coffee?", "Yes. Coffee is the main note, but it is softened by rose and sweetened by vanilla and musk, so it smells more like a creamy coffee than an espresso."),
           ("Is it very sweet?", "It is a gourmand, so it has a soft sweetness, but rose and amber keep it balanced rather than sugary."),
           ("Is Intense Café a rose fragrance?", "Rose plays a key supporting role in the heart, giving the coffee a floral lift, but the overall impression is a warm coffee gourmand.")],
     note="EAN 3760260450072 not found on a retailer page (identified by name; stockfile name says 50ml). 50ml EDP = Montale site (100/50ml) + Notino UK (50ml £44 / 100ml). "
          "Notes = Montale site + Harrods + Escentual + Notino (identical: floral notes / rose, coffee / amber, vanilla, white musk). "
          "Gourmand = Montale + Harrods; amber = Escentual; oriental = Notino. 'Cream and sugar' description = Harrods + Escentual. Unisex = supplier + Escentual + Notino. Title uses brand spelling 'Café' (supplier: Cafe).",
     seo_t="Montale Intense Café Eau de Parfum 50ml – Unisex Coffee Gourmand",
     seo_d="Shop Montale Intense Café 50ml Eau de Parfum, a unisex coffee gourmand scent with rose, vanilla, amber and white musk. Free UK delivery over £40.",
     of=["Gourmand", "Oriental", "Floral"], fr=["Vanilla", "Rose", "Oriental"], pname="Intense Café Eau de Parfum")

# ---------------------------------------------------------------- 9 Intense Pepper 50ml
frag(bc="3760260453837", vendor=M, title="Montale Intense Pepper Eau de Parfum 50ml", gender="Unisex", size="50", price="54.99", qty=5,
     pyr=[("Top", "Lemon, Pink Pepper, Black Pepper"), ("Heart", "Floral Notes"), ("Base", "Oud, Cedarwood, Amber, White Musk")],
     family="Spicy · Woody", best_for="Night-time, special events and the colder months",
     hook="A fiery pepper-led scent – pink and black pepper with a lemon twist, settling into smoky oud, cedar and amber.",
     opening="Montale Intense Pepper Eau de Parfum 50ml is a bold, pepper-forward unisex fragrance from the house's spicy collection. "
             "The first spray is bright and crackling: pink pepper and black pepper sharpened with lemon. "
             "A discreet floral heart takes the edge off the heat. "
             "Underneath, oud, cedarwood, amber and white musk build a smoky, dry and resinous base – the 'Intense' shows in how the spice glows on into this dark finish instead of fading. "
             "As an eau de parfum in a 50ml bottle, it is a powerful scent in a compact size.",
     love=[("Unapologetically peppery", "for those who want spice to be the star, not a background note."),
           ("Smoky dry-down", "oud and amber give the pepper a dark, glowing warmth."),
           ("Compact 50ml", "an easy size to carry or to try a bold niche scent."),
           ("Evening statement", "a distinctive choice for special nights and cooler weather.")],
     faqs=[("How strong is the pepper?", "Very noticeable at first – a bright, sparkling mix of pink and black pepper – before it mellows into the woody, ambery base."),
           ("Is it the same fragrance as the 100ml?", "Yes. This is the same Intense Pepper Eau de Parfum, just in a smaller 50ml bottle."),
           ("Who would enjoy Intense Pepper?", "Anyone who loves spicy, woody fragrances with character. It is unisex and suits people who like a scent that stands out.")],
     note="EAN 3760260453837 = Superdrug (Montale Intense Pepper EDP 50ml Spray, unisex). 50ml EDP = Superdrug + Lookincredible UK + Europacosmetica title. "
          "Notes = Montale site + Lookincredible (lemon, pink pepper, black pepper / floral notes / oud-agarwood, cedar, amber, white musk); Montale also lists oakmoss (single source – left out). "
          "'Sicilian'/'Peru'/'Malaysia' origin words left out. Spicy = Montale; evening/cooler seasons + smoky dry-down = Superdrug. Unisex = supplier + Superdrug + Lookincredible. Store already has the 100ml (separate size, not a duplicate).",
     seo_t="Montale Intense Pepper Eau de Parfum 50ml – Unisex Spicy Woody",
     seo_d="Shop Montale Intense Pepper 50ml Eau de Parfum, a bold unisex spicy woody scent with pink and black pepper, oud and amber. Free UK delivery over £40.",
     of=["Spicy", "Woody"], fr=["Spicy", "Woody"], pname="Intense Pepper Eau de Parfum")

# ---------------------------------------------------------------- 10 Jasmin Full 100ml
frag(bc="3760260452595", vendor=M, title="Montale Jasmin Full Eau de Parfum 100ml", gender="Unisex", size="100", price="63.49", qty=1,
     pyr=[("Top", "Orange Blossom"), ("Heart", "Jasmine, Honeysuckle")],
     family="Floral · White Floral", best_for="Evenings and romantic occasions, and sunny spring and summer days",
     hook="A heady white floral – lush jasmine with sweet honeysuckle and a bright touch of orange blossom.",
     opening="Montale Jasmin Full Eau de Parfum 100ml is a unisex floral fragrance inspired by Arabian nights, and true to its name it is jasmine through and through. "
             "Orange blossom gives the opening a bright, slightly citrusy lift. "
             "Jasmine then blooms fully at the heart – heady, creamy and seductive – with honeysuckle adding a soft, honeyed sweetness. "
             "The three white flowers blend into a smooth, timeless floral that stays rich on the skin. "
             "As an eau de parfum, it has the depth to carry from day into night.",
     love=[("Jasmine, in full", "a generous, unapologetic jasmine for true white-flower lovers."),
           ("Romantic and heady", "a seductive floral that feels made for evenings."),
           ("Simple and elegant", "just three white flowers, blended into a seamless bouquet."),
           ("A floral for everyone", "unisex, and lovely on anyone who enjoys rich floral scents.")],
     faqs=[("What does Jasmin Full smell like?", "Mostly rich, creamy jasmine, brightened by orange blossom and sweetened by honeysuckle – a lush white floral bouquet."),
           ("Is it suitable for men?", "Yes. It is unisex, and jasmine-led scents are popular with anyone who likes bold florals."),
           ("Is Jasmin Full an oud fragrance?", "No. Unlike many Montale scents, it is a pure floral built around white flowers, with no oud among its featured notes.")],
     note="EAN 3760260452595 = Encapture Store (Montale Jasmine Full). EDP 100ml = Montale site (100/50ml) + Notino UK + FragranceX. Title uses brand spelling 'Jasmin Full' (supplier: Jasmine Full). "
          "Notes: Montale tiers jasmine, orange blossom / tuberose / white musk (description: jasmine, orange blossom, honeysuckle); Notino: honeysuckle, orange blossom, jasmine (jasmine as heart); FragranceX: orange blossom / jasmine / honeysuckle. "
          "Only the 3 agreed notes kept; tiers disagree, so orange blossom top (Montale + FX), jasmine heart (FX + Notino), honeysuckle with the heart (Notino), no base tier. Tuberose/white musk single-source – left out. "
          "Floral = Montale + Notino + FX; Arabian-nights inspiration = Montale; night-time wear = Notino. Unisex = supplier + Notino + FX description.",
     seo_t="Montale Jasmin Full Eau de Parfum 100ml – Unisex White Floral",
     seo_d="Shop Montale Jasmin Full 100ml Eau de Parfum, a unisex white floral fragrance with jasmine, honeysuckle and orange blossom. Free UK delivery over £40.",
     of=["Floral"], fr=["Jasmine", "Floral"], pname="Jasmin Full Eau de Parfum")

write_outputs(OUT)
