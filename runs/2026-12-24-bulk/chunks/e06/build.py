import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
V = "Orchid"
MK = (" Maker: sold as brand 'Orchid' (100ml EDPs, country of manufacture AE per eBay.de listing; the house behind the range is not confirmed "
      "by sources - possibly linked to Gulf Orchid; vendor kept as 'Orchid' per run instruction).")

def frag(**k):
    k["note"] = k["note"] + MK + AW
    FS(vendor=V, size="100", qty=5, **k)

# ---------------------------------------------------------------- 1 Ambero
frag(bc="6291105873826", title="Orchid Ambero Eau de Parfum 100ml", gender="Unisex", price="25.49",
     pyr=[("Top", "Bergamot, Pink Grapefruit, Apple"), ("Heart", "Patchouli Leaves, Brown Sugar"), ("Base", "Amber, Vanilla, Oakmoss, Musk")],
     family="Amber · Fruity · Musky", best_for="Evenings out and cooler days – autumn and winter especially, though light enough for daytime",
     hook="A glowing amber scent with a juicy twist – sparkling grapefruit and apple over brown sugar, vanilla and soft musk.",
     opening="Orchid Ambero Eau de Parfum 100ml is a unisex amber fragrance that pairs a fresh, fruity lift with a warm, sweet heart. "
             "It opens bright and zesty with bergamot, pink grapefruit and crisp apple. "
             "As it settles, patchouli leaves add an earthy edge while brown sugar brings a caramel-like sweetness. "
             "The drydown is where the name comes through: amber and vanilla give a smooth, golden warmth, grounded by oakmoss and softened by musk. "
             "As an eau de parfum, it is made to stay with you through the day and into the evening.",
     love=[("Fresh meets cosy", "a citrus-and-apple opening keeps the warm amber base from ever feeling heavy."),
           ("Shareable", "a unisex scent that suits anyone who likes sweet, golden fragrances."),
           ("Generous 100ml", "plenty to wear as an everyday signature through the colder months."),
           ("Easy to give", "a crowd-pleasing amber that makes a good-value present.")],
     faqs=[("Is Ambero very sweet?", "It has a noticeable brown-sugar and vanilla sweetness, but the grapefruit, apple and earthy patchouli keep it balanced rather than sugary."),
           ("What does the amber in Ambero smell like?", "Warm, smooth and slightly resinous – a golden base that blends with vanilla and musk for a soft, comforting finish."),
           ("Can it be worn in the daytime?", "Yes. The fresh citrus opening makes it easy for daytime, while the amber base comes into its own in the evening and in cooler weather.")],
     note="EAN 6291105873826 not matched online. Notes = Splash Fashions SA (Orchid Ambero Unisex EDP 100ml) + Cosmetify (Orchid Ambero EDP 100ml) - identical pyramid. "
          "Amber family = Splash; fruity/floral/musk tags = Cosmetify. Size/EDP = both. Unisex = supplier + Splash (Cosmetify files under men).",
     seo_t="Orchid Ambero Eau de Parfum 100ml – Unisex Amber Fragrance",
     seo_d="Shop Orchid Ambero 100ml Eau de Parfum, unisex. A warm, golden amber with grapefruit, apple, brown sugar and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Fruity", "Musky"], fr=["Vanilla", "Citrus", "Fruity"], pname="Ambero Eau de Parfum")

# ---------------------------------------------------------------- 2 Aperol Spritz
frag(bc="6291105875080", title="Orchid Aperol Spritz Eau de Parfum 100ml", gender="Unisex", price="30.99",
     pyr=[("Top", "Cognac, Bergamot, Cinnamon, Nutmeg, Cherry"), ("Heart", "Date, Heliotrope, Rose, Cashmere Wood"), ("Base", "Dry Wood, Vanilla, Tonka Bean, Benzoin")],
     family="Warm · Spicy · Woody", best_for="Aperitif hour, parties and evenings out – autumn, winter and festive season",
     hook="A spirited, cocktail-inspired fragrance – cognac and cherry warmed with cinnamon, softened by date and finished with vanilla and tonka.",
     opening="Orchid Aperol Spritz Eau de Parfum 100ml is a unisex scent from Orchid's The Fusion Scentology line, inspired by the sociable mood of aperitif hour. "
             "It opens with a boozy, sparkling mix of cognac and bergamot, spiced with cinnamon and nutmeg and brightened by juicy cherry. "
             "The heart turns mellow and gently floral as date, heliotrope and rose meet soft cashmere wood. "
             "It settles on dry woods, vanilla, tonka bean and benzoin for a lingering, sweet warmth. "
             "Rather than a literal orange-bitter drink, it captures the cheerful, glowing feel of a spritz on a warm evening.",
     love=[("Cocktail-hour mood", "a fun, characterful scent that feels made for meeting friends and celebrating."),
           ("Spice and sweetness", "warm cinnamon and nutmeg balanced by cherry, date and creamy vanilla."),
           ("Day to night", "bright enough to start the afternoon, rich enough to carry you through the evening."),
           ("A talking point", "a playful, cocktail-named fragrance that makes a fun gift.")],
     faqs=[("Does it smell like an actual Aperol Spritz?", "Not literally. It is inspired by the drink's mood: a boozy cognac and cherry opening with warm spice, rather than a bitter-orange accord."),
           ("Is it a warm or a fresh fragrance?", "Mostly warm. Bergamot adds a brief lift, but cinnamon, date, vanilla, tonka and benzoin give it a cosy, spicy-sweet character."),
           ("What is The Fusion Scentology?", "It is Orchid's cocktail-inspired line of eau de parfums; this Aperol Spritz sits alongside other drink-themed scents in the range.")],
     note="Supplier name 'Aperol Sprits' corrected to 'Aperol Spritz' (as sources). EAN 6291105875080 not matched online. "
          "Notes = Rackhams ('The Fusion Scentology Aperol Apritz EDP 100ml Unisex') + Splash Fashions SA (Orchid Aperol Spritz EDP 100ml) - identical pyramid. "
          "Warm & spicy family = Splash; aperitif-hour inspiration = Rackhams + Cosmetify. Unisex = supplier + Rackhams (Splash/Cosmetify file under men).",
     seo_t="Orchid Aperol Spritz Eau de Parfum 100ml – Unisex Warm Spicy",
     seo_d="Shop Orchid Aperol Spritz 100ml Eau de Parfum, unisex. A cocktail-inspired scent with cognac, cherry, cinnamon and vanilla. Free UK delivery over £40.",
     of=["Spicy", "Woody", "Gourmand"], fr=["Spicy", "Vanilla", "Woody"], pname="Aperol Spritz Eau de Parfum")

# ---------------------------------------------------------------- 3 Element N.06 (needs-review: no notes)
frag(bc="6291105874441", title="Orchid Black & White Collection Element N.06 Eau de Parfum 100ml", gender="Men", price="24.49", pyr=[],
     family="Woody · Fresh · Aromatic", best_for="Everyday wear, the office and evenings – all year round", status="needs-review",
     hook="A clean, modern scent for men – a fresh, invigorating start that settles into smooth woods and musk.",
     opening="Orchid Black & White Collection Element N.06 Eau de Parfum 100ml is a men's fragrance from Orchid's monochrome Black & White Collection. "
             "It opens fresh and invigorating, moves through a balanced aromatic heart and dries down to a warm base of woody and musky accents. "
             "The result is an understated, versatile scent that feels polished without being loud. "
             "As an eau de parfum, it is made to last well through a working day and into the evening.",
     love=[("Understated confidence", "a fresh-to-woody scent that suits men who prefer something clean and easy to wear."),
           ("One for every day", "versatile enough for work, weekends and evenings out."),
           ("Monochrome bottle", "part of the sleek Black & White Collection, numbered rather than named."),
           ("A simple gift", "an affordable 100ml eau de parfum that is easy to give.")],
     faqs=[("What kind of scent is Element N.06?", "A fresh, aromatic men's fragrance with a warm woody and musky base – clean rather than sweet."),
           ("How is N.06 different from the other Element numbers?", "Each number in the Black & White Collection is a different scent. N.06 is marketed for men with a fresh, woody character, while others in the range lean more floral or more spicy."),
           ("Is it suitable for the office?", "Yes. Its clean, balanced character is well suited to daily wear and work settings.")],
     note="NEEDS REVIEW: no named notes found - Centrepoint QA (Orchid Element 06 EDP 100ml, men) gives only 'fresh & invigorating / balanced aromatics / woody & musk accents', family 'woody & earthy'; "
          "Welzo (Black & White Collection Element, variants 03/04/06/09, 100ml EDP) gives only general copy. General wording used. EAN 6291105874441 not matched online. Men = supplier + Centrepoint.",
     seo_t="Orchid Black & White Element N.06 Eau de Parfum 100ml – Men's",
     seo_d="Shop Orchid Black & White Collection Element N.06 100ml Eau de Parfum for men. A fresh, aromatic scent with a woody, musky base. Free UK delivery over £40.",
     of=["Woody", "Fresh", "Aromatic"], fr=["Woody", "Fresh"], pname="Black & White Collection Element N.06 Eau de Parfum")

# ---------------------------------------------------------------- 4 Element No. 03
frag(bc="6291105874427", title="Orchid Black and White Collection Element No. 03 Eau de Parfum 100ml", gender="Unisex", price="24.49",
     pyr=[("Top", "Grapefruit, Cardamom, Pink Pepper"), ("Heart", "Lavender, Sage, Iris"), ("Base", "Cedarwood, Vetiver, Tonka Bean")],
     family="Woody · Aromatic · Citrus", best_for="Day to night, all year round – work, weekends and evenings",
     hook="A crisp woody aromatic – zesty grapefruit and pink pepper, herbal lavender and sage, and a dry cedar-vetiver finish.",
     opening="Orchid Black and White Collection Element No. 03 Eau de Parfum 100ml is a unisex woody aromatic from Orchid's monochrome Black and White Collection. "
             "It opens bright and energising with grapefruit, sparked by cardamom and pink pepper. "
             "The heart turns herbal and clean with lavender and sage, softened by a powdery touch of iris. "
             "It settles on dry cedarwood and earthy vetiver, with tonka bean adding a hint of smooth sweetness. "
             "As an eau de parfum, it gives a steady, polished presence throughout the day.",
     love=[("Fresh but grown-up", "citrus and spice up top, with a grounded woody base that keeps it refined."),
           ("Barbershop-clean heart", "lavender and sage give it a crisp, well-groomed feel."),
           ("Year-round wear", "light enough for summer days, woody enough for winter evenings."),
           ("Sleek monochrome bottle", "a smart, minimalist design from the Black and White Collection.")],
     faqs=[("Is Element No. 03 more masculine or feminine?", "It is sold as unisex. Its lavender, sage and cedar give it a classic, slightly masculine woody-aromatic feel, while iris and tonka soften it for anyone to wear."),
           ("Does it smell spicy?", "Lightly. Cardamom and pink pepper add a gentle sparkle at the start, but it settles into a clean, herbal and woody scent."),
           ("How should I apply it for the best wear?", "Spray onto warm pulse points such as the wrists and inner elbows, and avoid rubbing it in.")],
     note="Notes = TJ Hughes (Element No. 03 EDP 100ml) + Rackhams (Element No. 03 EDP 100ml Unisex) - identical pyramid. Woody aromatic = both. "
          "Application tip = TJ Hughes. EAN 6291105874427 not matched online. Unisex = supplier + Rackhams (TJ Hughes copy mentions a 'masculine trail').",
     seo_t="Orchid Black and White Element No. 03 Eau de Parfum 100ml – Unisex",
     seo_d="Shop Orchid Black and White Collection Element No. 03 100ml Eau de Parfum. A unisex woody aromatic: grapefruit, lavender, cedar. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Citrus"], fr=["Woody", "Lavender", "Citrus", "Spicy"], pname="Black and White Collection Element No. 03 Eau de Parfum")

# ---------------------------------------------------------------- 5 Element No. 09 (needs-review)
frag(bc="6291105874458", title="Orchid Black and White Collection Element No. 09 Eau de Parfum 100ml", gender="Unisex", price="24.49", pyr=[],
     family="Woody · Fresh", best_for="Any occasion – day or evening, all year round", status="needs-review",
     hook="A versatile woody scent for everyone – fresh at first, then warm, smooth and quietly confident.",
     opening="Orchid Black and White Collection Element No. 09 Eau de Parfum 100ml is a unisex fragrance from Orchid's Black and White Collection, designed to appeal to men and women alike. "
             "It balances a fresh, lively opening with a warmer woody character as it develops on the skin. "
             "The effect is clean and modern rather than sweet, making it an easy choice for any time of day. "
             "As an eau de parfum, it offers good staying power for its price.",
     love=[("Made to share", "a genuinely unisex scent that works just as well for him as for her."),
           ("Fresh-to-warm", "it starts bright and settles into a comfortable, woody warmth."),
           ("Goes anywhere", "easy to wear from the office to dinner."),
           ("Numbered collection", "a minimalist Black and White bottle that looks smart on any shelf.")],
     faqs=[("What does Element No. 09 smell like?", "A fresh opening that warms into a woody, gently earthy scent – clean, balanced and not overly sweet."),
           ("Is No. 09 really unisex?", "Yes. It is marketed as a unisex fragrance intended to suit both men and women."),
           ("Which Element should I choose?", "No. 09 suits anyone after a versatile fresh-woody scent; if you prefer herbal lavender and spice, No. 03 is the more aromatic option in the range.")],
     note="NEEDS REVIEW: pyramid only from Centrepoint AE (Orchid Black White 09 EDP 100ml unisex: grapefruit, black pepper, elemi / cedarwood, vetiver, lavender / musk, tonka, leather; family woody & earthy) - "
          "no second source (Welzo lists No. 09 without notes), so notes left out and general wording used. EAN 6291105874458 not matched online. Unisex = supplier + Centrepoint.",
     seo_t="Orchid Black and White Element No. 09 Eau de Parfum 100ml – Unisex",
     seo_d="Shop Orchid Black and White Collection Element No. 09 100ml Eau de Parfum. A versatile unisex scent, fresh then woody. Free UK delivery over £40.",
     of=["Woody", "Fresh"], fr=["Woody", "Fresh"], pname="Black and White Collection Element No. 09 Eau de Parfum")

# ---------------------------------------------------------------- 6 Element No.04 (needs-review)
frag(bc="6291105874434", title="Orchid Black and White Collection Element No.04 Eau de Parfum 100ml", gender="Men", price="24.49", pyr=[],
     family="Woody · Floral · Fresh", best_for="Evenings, special occasions and everyday wear – all year round", status="needs-review",
     hook="A bold yet balanced statement scent – a fresh opening, a floral-woody heart and a rich, lasting base.",
     opening="Orchid Black and White Collection Element No.04 Eau de Parfum 100ml is a men's fragrance from Orchid's minimalist Black and White Collection, made for those who like elegance with a touch of individuality. "
             "It opens fresh and bright, develops into a heart where soft florals meet woods, and settles into a warm, rich base. "
             "It mixes intensity with subtlety, so it feels confident without overpowering. "
             "As an eau de parfum, it is made for a long-lasting trail.",
     love=[("Balanced statement", "strong enough to be noticed, smooth enough to wear every day."),
           ("A softer side", "a floral-woody heart gives it more nuance than a typical fresh men's scent."),
           ("Minimalist design", "a clean black-and-white bottle with a numbered label."),
           ("Great value", "a full 100ml eau de parfum at an easy price.")],
     faqs=[("What is the character of Element No.04?", "Fresh at the start, with a floral and woody heart and a warm, lasting base – elegant and balanced rather than sharp."),
           ("Is No.04 only for men?", "We list it as a men's fragrance, as our supplier does, though some retailers present it for women thanks to its floral heart, so it can be worn by anyone who likes the style."),
           ("How do I make it last longer?", "Apply to warm pulse points like the wrists and inner elbows and avoid rubbing, which helps the scent develop and last.")],
     note="NEEDS REVIEW: no named notes - TJ Hughes (Element No.04 EDP 100ml) gives 'fresh & spicy top, floral & woody heart, rich lasting base'; Splash Fashions SA (Black White Collection Element N°04) gives "
          "'fresh, fruity / floral, soft aromatic / warm woods, musk', family floral, gender WOMEN. General wording used. EAN 6291105874434 = Welzo (Element No. 04 GTIN). "
          "Gender conflict: supplier Men (kept) vs Splash Women - please check.",
     seo_t="Orchid Black and White Element No.04 Eau de Parfum 100ml – Men's",
     seo_d="Shop Orchid Black and White Collection Element No.04 100ml Eau de Parfum for men. Fresh, floral-woody and warmly lasting. Free UK delivery over £40.",
     of=["Woody", "Floral", "Fresh"], fr=["Woody", "Floral", "Fresh"], pname="Black and White Collection Element No.04 Eau de Parfum")

# ---------------------------------------------------------------- 7 Cherish (needs-review)
frag(bc="6291105875011", title="Orchid Cherish Pour Femme Eau de Parfum 100ml", gender="Women", price="26.99", pyr=[],
     family="Floral · Fresh", best_for="Everyday wear, work and casual weekends – spring and summer especially",
     status="needs-review",
     hook="A light, feminine floral – fresh, soft and easy to wear from morning to evening.",
     opening="Orchid Cherish Pour Femme Eau de Parfum 100ml is a women's fragrance with a fresh, floral character made for everyday wear. "
             "It feels light and graceful on the skin, with a soft floral lift that keeps it bright rather than heavy. "
             "Its gentle, refined style makes it easy to wear to work, on weekends and into the evening. "
             "As an eau de parfum, it is made to last through the day.",
     love=[("Effortlessly feminine", "a soft, fresh floral that never feels overpowering."),
           ("Everyday signature", "easy to reach for, whatever the day holds."),
           ("Elegant bottle", "pretty packaging that looks lovely on a dressing table."),
           ("A thoughtful gift", "a good-value 100ml eau de parfum for someone who loves florals.")],
     faqs=[("What does Cherish Pour Femme smell like?", "A fresh, light floral – soft and feminine, designed for daily wear rather than a heavy evening scent."),
           ("Is it suitable for the office?", "Yes. Its light, floral-fresh character is subtle enough for work and close company."),
           ("Is it a good gift?", "Yes – its elegant packaging and easy-to-love floral style make it a safe and pretty present for her.")],
     note="NEEDS REVIEW: no notes pyramid found. EAN 6291105875011 = Welzo (Cherish Pour Femme EDP 100ml, GTIN) + eBay.de (Cherish Pour Femme EDP 100ml, EAN). "
          "Floral/fresh = Welzo + Cosmetify. Title uses 'Pour Femme' as all sources name it. Women = supplier + sources.",
     seo_t="Orchid Cherish Pour Femme Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Cherish Pour Femme 100ml Eau de Parfum for women. A fresh, feminine floral that is light and easy to wear every day. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Cherish Pour Femme Eau de Parfum")

# ---------------------------------------------------------------- 8 Cosmopolitan (needs-review)
frag(bc="6291105875097", title="Orchid Cosmopolitan Eau de Parfum 100ml", gender="Unisex", price="30.99", pyr=[],
     family="Cocktail-inspired · Warm", best_for="Nights out, celebrations and special occasions – all year round", status="needs-review",
     hook="A cocktail-inspired eau de parfum with a polished, modern character – made for evenings and celebrations.",
     opening="Orchid Cosmopolitan Eau de Parfum 100ml is a unisex scent from Orchid's The Fusion Scentology line, which draws its inspiration from classic cocktails. "
             "Named after one of the most famous party drinks, it is designed to feel sociable, sophisticated and a little glamorous. "
             "It develops on the skin over the course of the day, making it suitable for everyday wear as well as special occasions. "
             "As an eau de parfum, it gives a confident, long-lasting presence.",
     love=[("Party-ready", "a cocktail-named scent that fits nights out and celebrations."),
           ("Polished and modern", "a sophisticated character that works day or night."),
           ("Part of a fun range", "collect it alongside the other drink-inspired Fusion Scentology scents."),
           ("Gift-worthy", "a characterful 100ml eau de parfum that makes a fun present.")],
     faqs=[("What is the Cosmopolitan fragrance inspired by?", "It is part of Orchid's The Fusion Scentology line, where each eau de parfum takes its name and mood from a well-known cocktail."),
           ("Is it a unisex fragrance?", "Yes, we list it as unisex, as our supplier does, so it can be worn by anyone."),
           ("When is it best worn?", "It suits evenings, parties and celebrations, but its polished style also works as an everyday scent.")],
     note="NEEDS REVIEW: notes only from Centrepoint SA (Cosmopolitan Scentology EDP 100ml: nutmeg, date, bergamot, cinnamon, coriander / chocolate, sandalwood, coconut cream / musk, oakmoss, cedarwood, amberwood; "
          "warm & spicy; Women) - Splash is the same retail group; Cosmetify lists only fruity, floral, woody, fresh (men); Rackhams (The Fusion Scentology Cosmopolitan EDP 100ml, unisex) has no notes. "
          "General wording used; family left general. EAN 6291105875097 not matched online. Unisex = supplier + Rackhams (gender conflict across retailers).",
     seo_t="Orchid Cosmopolitan Eau de Parfum 100ml – Unisex Fragrance",
     seo_d="Shop Orchid Cosmopolitan 100ml Eau de Parfum, unisex. A modern, cocktail-inspired scent from the Fusion Scentology line. Free UK delivery over £40.",
     of=["Spicy"], fr=["Spicy"], pname="Cosmopolitan Eau de Parfum")

# ---------------------------------------------------------------- 9 Divine (needs-review)
frag(bc="6291105874120", title="Orchid Divine Eau de Parfum 100ml", gender="Unisex", price="24.49", pyr=[],
     family="Floral · Fresh", best_for="Day-to-evening wear – work, social plans and quiet evenings", status="needs-review",
     hook="A refined, softly floral eau de parfum – elegant, subtle and easy to wear from day into evening.",
     opening="Orchid Divine Eau de Parfum 100ml is a unisex fragrance built around a refined floral heart, with a fresh, elegant feel. "
             "It is subtle rather than loud, designed to take you from work to social plans and on into a relaxed evening. "
             "Its understated character makes it a natural everyday signature. "
             "As an eau de parfum, it is made to last through the day.",
     love=[("Quiet elegance", "a subtle floral that feels polished without shouting."),
           ("Easy layering", "pairs well with lighter body mists if you like to build your scent."),
           ("Everyday signature", "a versatile fragrance for work, weekends and evenings in."),
           ("Good-value gift", "a full 100ml eau de parfum at an accessible price.")],
     faqs=[("What does Divine smell like?", "A refined, fresh floral – soft and elegant, rather than sweet or heavy."),
           ("Is Divine for men or women?", "We list it as unisex, following our supplier; some retailers present it for women and others for men, which reflects its easy, versatile style."),
           ("Can I layer it with other products?", "Yes. Its subtle floral character layers well with lighter body mists.")],
     note="NEEDS REVIEW: no notes pyramid found. EAN 6291105874120 = Welzo (Orchid Divine EDP 100ml GTIN; floral, marketed for women; layering tip). "
          "Cosmetify (Orchid Divine EDP 100ml) lists only citrus, floral, woody, musk and files it under men. Floral = both. Unisex = supplier (retailers conflict).",
     seo_t="Orchid Divine Eau de Parfum 100ml – Unisex Floral Fragrance",
     seo_d="Shop Orchid Divine 100ml Eau de Parfum, unisex. A refined, fresh floral that is subtle and elegant, for day to evening. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Divine Eau de Parfum")

# ---------------------------------------------------------------- 10 Dreamy Day (needs-review)
frag(bc="6291105874472", title="Orchid Dreamy Day Eau de Parfum 100ml", gender="Unisex", price="25.49", pyr=[],
     family="Floral · Fresh", best_for="Daily wear, the office and relaxed evenings – spring and summer especially", status="needs-review",
     hook="A calm, uplifting floral – bright and fresh at first, then soft, light and comforting on the skin.",
     opening="Orchid Dreamy Day Eau de Parfum 100ml is a unisex floral fragrance that captures the feeling of a slow, serene morning. "
             "It opens bright and fresh, blossoms into a polished floral heart and settles into a soft, comforting finish. "
             "It sits close to the skin, so it is easy to wear in the office and on quieter occasions. "
             "As an eau de parfum, it offers gentle, lasting wear through the day.",
     love=[("Calming mood", "a soft, serene floral that lives up to its dreamy name."),
           ("Office-friendly", "light and close to the skin, never overpowering."),
           ("Easy to wear", "a fresh, uncomplicated scent for every day."),
           ("Thoughtful gift", "a gentle floral that suits almost anyone.")],
     faqs=[("What does Dreamy Day smell like?", "Fresh and softly floral – a bright start, a polished floral heart and a light, comforting finish."),
           ("Is it a strong fragrance?", "No. It is designed to sit close to the skin, making it a subtle choice for work and daytime."),
           ("Who would enjoy Dreamy Day?", "Anyone who likes fresh, easy-going florals; it is sold as unisex and suits both men and women.")],
     note="NEEDS REVIEW: no named notes. EAN 6291105874472 = Welzo (Dreamy Day EDP 100ml GTIN; unisex, calming floral, sits close to the skin). "
          "TJ Hughes (Dreamy Day EDP 100ml) describes citrus & soft fruits / florals / white musk & creamy woods (no named notes, calls it feminine); Cosmetify: floral & fresh, serene-morning theme (men). "
          "Floral/fresh = all three. Unisex = supplier + Welzo.",
     seo_t="Orchid Dreamy Day Eau de Parfum 100ml – Unisex Floral",
     seo_d="Shop Orchid Dreamy Day 100ml Eau de Parfum, unisex. A calm, fresh floral that sits softly on the skin, ideal for every day. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Dreamy Day Eau de Parfum")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e06")
