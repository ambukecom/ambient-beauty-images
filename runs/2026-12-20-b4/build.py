import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
AP = "Antonio Puig"

# ---------------------------------------------------------------- 1 Angel Schlesser Mysterious Amber EDP 100ml
frag(bc="8059049001518", vendor="Angel Schlesser", title="Angel Schlesser Mysterious Amber Eau de Parfum 100ml", gender="Women",
     size="100", price="41.49", qty=2,
     pyr=[("Top", "Raspberry, Pink Grapefruit"), ("Heart", "Osmanthus, Jasmine, Sugar Cane"), ("Base", "Cedarwood, Amber, Oakmoss")],
     family="Amber · Fruity · Woody", best_for="Evenings out and special occasions, autumn and winter",
     hook="A warm, softly sweet amber where tart raspberry and sugar cane melt into cedar and oakmoss.",
     opening="Angel Schlesser Mysterious Amber Eau de Parfum 100ml is a women's amber fragrance from the Les Eaux d'un Instant Absolu collection, pairing juicy fruit with a deep, resinous base. "
             "It opens bright and slightly tangy, with raspberry and pink grapefruit giving a lively first impression. "
             "The heart turns floral and gently sweet as osmanthus and jasmine meet a touch of sugar cane. "
             "As it dries down, amber takes the lead, grounded by dry cedarwood and earthy oakmoss, so the 'mysterious' side of the name comes through as a shadowy, enveloping warmth rather than heavy sweetness. "
             "As an eau de parfum it wears with good presence and a lasting, cosy trail.",
     love=[("Amber with a fruity glow", "the raspberry and grapefruit lift keeps a rich amber feeling bright instead of dense."),
           ("An evening signature", "warm and enveloping, it suits dinners, nights out and colder months."),
           ("Part of the Absolu line", "a deeper, more intense take on Angel Schlesser's Les Eaux d'un Instant collection."),
           ("A sophisticated gift", "a refined amber in a striking, opaque bottle that looks special on a dressing table.")],
     faqs=[("What does Mysterious Amber smell like?", "Like ripe raspberries and a twist of grapefruit drifting over a warm amber glow; floral and lightly sugared in the middle, then dry, woody and mossy as it settles."),
           ("Is it too sweet for everyday wear?", "Not really. The sweetness comes mainly from fruit and sugar cane in the opening and heart, and the cedar and oakmoss base keeps it balanced, so it can be worn by day in cooler weather as well as in the evening."),
           ("Can men wear it too?", "We list it as a women's fragrance, following our supplier, but many retailers describe the collection as unisex, so anyone who enjoys warm amber scents may like it.")],
     note="NEEDS REVIEW – gender: supplier 'Women' kept, but Fragrantica (collection), Fragrantsouq, Mapleprime and Pari Gallery all market it as unisex; please confirm. "
          "Official name 'Les Eaux d'un Instant Absolu Mysterious Amber' = Fragrantica + Fragrantsouq + Mapleprime. Pyramid = Fragrantica + Fragrantsouq (identical; 'Virginia' cedar origin left out). "
          "Fruity amber = Fragrantica; amber/woody = Fragrantsouq. Opaque bottle = Pari Gallery + Fragrantica. Perfumer and launch year single-source – left out. EAN only in a Mapleprime image file name (weak).",
     seo_t="Angel Schlesser Mysterious Amber Eau de Parfum 100ml – Women's Amber",
     seo_d="Shop Angel Schlesser Mysterious Amber 100ml Eau de Parfum for women. A warm amber with raspberry, osmanthus, cedar and oakmoss. Free UK delivery over £40.",
     of=["Oriental", "Fruity", "Woody"], fr=["Oriental", "Fruity", "Woody"], pname="Mysterious Amber (Les Eaux d'un Instant Absolu)", status="needs-review", **EDP)

# ---------------------------------------------------------------- 2 Antonio Banderas Blue Seduction Summer Essence EDT 100ml
frag(bc="8411061084052", vendor="Antonio Banderas", title="Antonio Banderas Blue Seduction Summer Essence Eau de Toilette 100ml", gender="Women",
     size="100", price="24.49", qty=4,
     pyr=[("Top", "Bergamot, Green Apple, Raspberry, Pineapple Sorbet"), ("Heart", "Rose, Marigold, Cinnamon"), ("Base", "Patchouli, Amber Woods, Musk")],
     family="Floral · Fruity", best_for="Daytime, holidays and casual summer days, spring and summer",
     hook="A sunny, sorbet-fresh floral fruity – crisp green apple and pineapple sorbet over rose and soft musk.",
     opening="Antonio Banderas Blue Seduction Summer Essence Eau de Toilette 100ml is a limited summer edition for women, giving the much-loved Blue Seduction for Women a juicier, holiday mood. "
             "It opens with a fizz of bergamot, green apple and raspberry, cooled by a pineapple sorbet note that gives the 'summer' in its name. "
             "The heart brings rose and marigold with a gentle warmth of cinnamon, adding a little depth to the fruit. "
             "It dries down to patchouli, amber woods and clean musk, which keep it soft and fresh on the skin rather than sugary. "
             "As an eau de toilette it feels light and easy, ideal for a quick refresh through warm days.",
     love=[("Bottled holiday feeling", "fruity, sparkling and cheerful, it captures the easy mood of summer."),
           ("Light enough for hot days", "an eau de toilette that feels fresh rather than heavy in the heat."),
           ("A summer twist on a favourite", "perfect for fans of Blue Seduction for Women who want a brighter seasonal version."),
           ("Great-value gift", "a generous 100ml bottle at a friendly price, ideal for birthdays or a summer treat.")],
     faqs=[("How is Summer Essence different from the original Blue Seduction for Women?", "It keeps the fresh, fruity spirit of the original but leans juicier and more playful, with green apple, raspberry and a pineapple sorbet note, plus a soft rose and cinnamon heart."),
           ("Is it a limited edition?", "Yes. Summer Essence was released as a limited summer edition, so availability can be limited once stocks run out."),
           ("When is the best time to wear it?", "It shines on warm days, at the beach, on holiday or for relaxed daytime plans in spring and summer, where its light, fruity freshness feels most natural.")],
     note="NEEDS REVIEW – EAN: Qogita labels 8411061084052 'Blue Seduction For Her EDT 100ml'; Notino.fr 100ml page uses this EAN in image names and its text/notes are Summer Essence. Most likely Summer Essence for Women 100ml but not stated outright – please check the box. "
          "Pyramid = Ferwer + Paris.cl (identical) + Farmacity + Notino.fr (subsets); tagetes written as marigold. Limited edition = Ferwer + Paris.cl + Farmacity. Floral fruity = Ferwer + Farmacity. Women = supplier + all sources. Men's Summer Essence (fougère) exists – its notes not used. Perfumer single-source – left out.",
     seo_t="Antonio Banderas Blue Seduction Summer Essence EDT 100ml – Women's",
     seo_d="Shop Antonio Banderas Blue Seduction Summer Essence 100ml Eau de Toilette for women. Fruity floral with apple and rose. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Fruity", "Floral", "Fresh"], pname="Blue Seduction Summer Essence for Women", status="needs-review", **EDT)

# ---------------------------------------------------------------- 3 Antonio Puig Aqua Quorum EDT 100ml
frag(bc="8411061934227", vendor=AP, title="Antonio Puig Aqua Quorum Eau de Toilette 100ml", gender="Men",
     size="100", price="21.49", qty=3,
     pyr=[("Top", "Freesia, Lavender"), ("Heart", "Geranium, Grapefruit"), ("Base", "Oakmoss, Leather, Amber")],
     family="Aromatic · Fresh", best_for="Everyday wear, the office and weekends, spring and summer",
     hook="A clean, aromatic freshness – airy lavender and geranium settling onto mossy, lightly leathery woods.",
     opening="Antonio Puig Aqua Quorum Eau de Toilette 100ml is a men's aromatic fragrance, first launched in 1994 as the lighter, breezier companion to the classic Quorum. "
             "It opens with an airy mix of freesia and lavender that feels instantly clean. "
             "The heart adds green geranium with a bright touch of grapefruit, keeping the scent crisp and lively. "
             "Underneath, oakmoss, a soft leather accord and warm amber give it a quietly masculine finish, a nod to the original Quorum's character, but with far more air and freshness. "
             "As an eau de toilette it is easy to wear and refresh through the day.",
     love=[("Fresh but grown-up", "the lavender and grapefruit freshness sits on a mossy, leathery base that gives it real character."),
           ("A true all-rounder", "smart enough for the office, relaxed enough for weekends."),
           ("Quorum's lighter side", "ideal for anyone who likes the Quorum style but wants something brighter for warmer days."),
           ("Excellent value", "a large 100ml bottle of a long-standing classic at an easy price.")],
     faqs=[("What does Aqua Quorum smell like?", "Like a fresh shave and a clean shirt: airy lavender and florals first, a green, citrusy middle, then a soft, mossy and slightly leathery finish."),
           ("How is it different from the original Quorum?", "The original Quorum is a rich, leathery woody scent; Aqua Quorum keeps a touch of that leather and moss in the base but is much lighter, fresher and more aromatic."),
           ("Is it a good scent for summer?", "Yes. Its clean, aromatic freshness works well in warm weather and for everyday wear, while the mossy base gives it enough depth for cooler days too.")],
     note="EAN 8411061934227 = Qogita (Aqua Quorum EDT 100ml for men). Pyramid = Notino UK + FragranceNet + ScentVerdict (grapefruit heart = FragranceNet + ScentVerdict; leather/amber = Notino + ScentVerdict). "
          "Aromatic = Notino + FragranceNet. Launch 1994 = FragranceNet + ScentVerdict. Men = supplier + all sources. Notino UK shows 100ml as discontinued there. Perfumers single-source – left out.",
     seo_t="Antonio Puig Aqua Quorum Eau de Toilette 100ml – Men's Aromatic",
     seo_d="Shop Antonio Puig Aqua Quorum 100ml Eau de Toilette for men. A fresh aromatic with lavender, geranium, oakmoss and leather. Free UK delivery over £40.",
     of=["Aromatic", "Fresh"], fr=["Lavender", "Fresh", "Woody"], pname="Aqua Quorum", **EDT)

# ---------------------------------------------------------------- 4 Antonio Puig Quorum EDT 100ml
frag(bc="8411061923221", vendor=AP, title="Antonio Puig Quorum Eau de Toilette 100ml", gender="Men",
     size="100", price="19.49", qty=5,
     pyr=[("Top", "Artemisia, Caraway, Grapefruit, Bergamot, Lemon"), ("Heart", "Cyclamen, Pine, Carnation, Sandalwood, Patchouli, Jasmine"),
          ("Base", "Leather, Amber, Oakmoss, Tobacco")],
     family="Woody · Leather · Aromatic", best_for="Evenings, smart occasions and cooler days, autumn and winter",
     hook="A bold, classic masculine – herbal citrus and pine over a deep base of leather, tobacco and oakmoss.",
     opening="Antonio Puig Quorum Eau de Toilette 100ml is a men's woody leather fragrance and a true classic, created in 1981 by Carlos Benaïm, Max Gavarry and Rosendo Mateu. "
             "It opens with an aromatic, slightly bitter burst of artemisia and caraway, brightened by grapefruit, bergamot and lemon. "
             "The heart is rich and complex, with pine, carnation and cyclamen woven through sandalwood, patchouli and jasmine. "
             "It dries down to the signature Quorum finish: smooth leather, warm amber, mossy oakmoss and a hint of tobacco that give it a confident, old-school elegance. "
             "Despite being an eau de toilette, its rich base gives it a strong presence on the skin.",
     love=[("A genuine classic", "a fragrance with decades of history and a loyal following."),
           ("Full of character", "herbal, woody and leathery, it stands apart from today's sweeter scents."),
           ("Made for cooler days", "its warm leather and tobacco base feels at its best in autumn and winter."),
           ("A thoughtful gift", "ideal for anyone who loves traditional masculine fragrances, or who wore Quorum years ago.")],
     faqs=[("What does Quorum smell like?", "Like a well-worn leather jacket in a pine wood: herbal and citrusy at first, then spicy carnation and woods, finishing with rich leather, tobacco and moss."),
           ("Is Quorum an old-fashioned scent?", "It is a classic from 1981 with a traditional woody-leather style, which is exactly what its fans love; it suits anyone who prefers a bold, mature fragrance to modern sweet or aquatic scents."),
           ("When should I wear it?", "Its depth makes it best for evenings, smart occasions and cooler weather; one or two sprays are enough, as it has a strong presence.")],
     note="EAN 8411061923221 = Perfumes Club UK (Quorum EDT 100ml, men). Pyramid = Perfumes Club + ScentVerdict (identical; FragranceNet subset bergamot/patchouli/pine/leather – cumin left out). "
          "Launch 1981 + perfumers Benaïm/Gavarry/Mateu = Perfumes Club + ScentVerdict (+ FragranceNet year). Woody = Perfumes Club; leather/moss family from agreed notes. Men = supplier + Perfumes Club + FragranceNet + ScentVerdict (Parfumo unisex, no notes). Bottle description single-source – left out.",
     seo_t="Antonio Puig Quorum Eau de Toilette 100ml – Men's Woody Leather",
     seo_d="Shop Antonio Puig Quorum 100ml Eau de Toilette for men. A classic woody leather scent with pine, carnation, tobacco and oakmoss. Free UK delivery over £40.",
     of=["Woody", "Leather", "Aromatic"], fr=["Woody", "Spicy"], pname="Quorum", **EDT)

# ---------------------------------------------------------------- 5 Antonio Puig Quorum Silver EDT 100ml
frag(bc="8411061582350", vendor=AP, title="Antonio Puig Quorum Silver Eau de Toilette 100ml", gender="Men",
     size="100", price="21.49", qty=3,
     pyr=[("Top", "Bergamot, Mandarin, Ginger, Cardamom, Lavender"), ("Heart", "Pink Pepper, Nutmeg, Cinnamon"), ("Base", "Patchouli, Guaiac Wood, Cedarwood, Amber")],
     family="Woody · Spicy · Aromatic", best_for="Office, daytime and evenings out, all year round",
     hook="A crisp, spicy woody – zesty citrus and ginger warming into cinnamon, nutmeg and smoky woods.",
     opening="Antonio Puig Quorum Silver Eau de Toilette 100ml is a men's woody spicy fragrance, launched in 2005 as a modern, more polished member of the Quorum family. "
             "It opens with bergamot and mandarin sharpened by fresh ginger, cardamom and lavender, giving a bright, energising start. "
             "The heart turns warm and spicy with pink pepper, nutmeg and cinnamon. "
             "It settles into a smooth base of patchouli, smoky guaiac wood, cedarwood and amber, which keeps the spice grounded and masculine. "
             "As an eau de toilette it is versatile and easy to wear from morning to evening.",
     love=[("Fresh spice done well", "citrus and ginger keep the warm spices bright and clean rather than heavy."),
           ("Wear it anywhere", "polished enough for work, warm enough for evenings out."),
           ("A modern Quorum", "a lighter, more contemporary take for anyone who knows the classic Quorum."),
           ("Easy to gift", "a smart, crowd-pleasing men's scent at an affordable price.")],
     faqs=[("What does Quorum Silver smell like?", "It starts zesty and fresh with citrus and ginger, turns warm and peppery with cinnamon and nutmeg, and finishes with dry, slightly smoky woods and a soft amber warmth."),
           ("Is it like the original Quorum?", "No – the original is a deep leather and tobacco classic, while Quorum Silver is fresher, spicier and more modern, with no heavy leather."),
           ("Is it suitable for every season?", "Yes. The citrus opening keeps it fresh in warmer months and the spicy, woody base gives it warmth in autumn and winter.")],
     note="Pyramid = FragranceNet + Fragplace + makeup.uk (amber/ambergris = Fragplace + makeup.uk; 'Virginia' cedar origin left out). Woody spicy = makeup.uk + Fragplace + FragranceNet. "
          "Launch 2005 = FragranceNet + makeup.uk + Fragplace. Men = supplier + makeup.uk + FragranceNet (Parfumo entry clearly wrong – ignored). No page found tied to EAN 8411061582350; 100ml EDT exists (makeup.uk, FragranceNet). Fragplace may be an aggregator.",
     seo_t="Antonio Puig Quorum Silver Eau de Toilette 100ml – Men's Woody Spicy",
     seo_d="Shop Antonio Puig Quorum Silver 100ml Eau de Toilette for men. A woody spicy scent with bergamot, ginger, cinnamon and cedar. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Aromatic"], fr=["Woody", "Spicy", "Citrus"], pname="Quorum Silver", **EDT)

# ---------------------------------------------------------------- 6 Antonio Puig Sport Man EDT 250ml
frag(bc="8414135877673", vendor=AP, title="Antonio Puig Sport Man Eau de Toilette 250ml", gender="Men",
     size="250", price="24.49", qty=3, volume="250ml / 8.5 fl oz",
     pyr=[("Top", "Bergamot, Grapefruit, Green Notes"), ("Heart", "Mint, Nutmeg, Green Tea"), ("Base", "Sandalwood, Musk")],
     family="Fresh · Citrus · Aromatic", best_for="Daily wear, after the gym and warm days, spring and summer",
     hook="A cool, energising fresh scent – bergamot and grapefruit with mint and green tea over soft sandalwood.",
     opening="Antonio Puig Sport Man Eau de Toilette 250ml is a men's fresh citrus-aromatic fragrance from 1997, made for an active, everyday lifestyle and sold here in a generous 250ml bottle. "
             "It opens with a zesty splash of bergamot and grapefruit lifted by green, grassy notes. "
             "The heart is cool and invigorating, with mint and green tea warmed by a pinch of nutmeg. "
             "It dries down to clean musk and smooth sandalwood, leaving a fresh, just-showered feel. "
             "As a light eau de toilette, it is made for generous use and easy top-ups through the day.",
     love=[("Instant freshness", "minty, citrusy and clean, it feels like a cool shower in a bottle."),
           ("Big bottle, low cost per spray", "the 250ml size means you can use it freely every day."),
           ("Easy, no-fuss wear", "uncomplicated and inoffensive, ideal for work, sport or weekends."),
           ("A practical gift", "a fresh, generous bottle that any man who likes clean scents will actually use.")],
     faqs=[("What does Sport Man smell like?", "Fresh and green: zesty citrus and grass first, then cool mint and green tea, settling into a soft, clean musk with a touch of sandalwood."),
           ("Is it good after the gym or for hot weather?", "Yes. Its light, cool and citrusy character is ideal after exercise, on warm days and whenever you want a quick refresh."),
           ("Why choose the 250ml size?", "It is a light eau de toilette best applied generously and topped up during the day, so the large bottle lasts well and works out very economical.")],
     note="Identity: EAN 8414135877673 = Qogita + Galaxus ('Antonio Puig Sportsman EDT 250ml') + Beautyways ('Puig Sportman 250ml'); supplier name 'Sport Man' kept. 250ml = also Promofarma + Nutritienda. "
          "Pyramid = Fragplace + TheScentBase (likely same database) + Promofarma; only notes in all three used (pomelo = grapefruit). Fresh citrus-aromatic/green = Fragplace + TheScentBase + Nutritienda. "
          "Launch 1997 = Fragplace + TheScentBase + Nutritienda. Men = supplier + Promofarma + Nutritienda + Beautyways + BigBuy (Galaxus unisex). Perfumers/sport concept not independently confirmed – left out.",
     seo_t="Antonio Puig Sport Man Eau de Toilette 250ml – Men's Fresh Citrus",
     seo_d="Shop Antonio Puig Sport Man 250ml Eau de Toilette for men. A fresh citrus aromatic with bergamot, mint, green tea and musk. Free UK delivery over £40.",
     of=["Fresh", "Citrus", "Aromatic"], fr=["Fresh", "Citrus", "Sandalwood"], pname="Sport Man (Sportman)", **EDT)

# ---------------------------------------------------------------- 7 Aramis Intuition EDP 50ml
frag(bc="0022548445563", vendor="Aramis", title="Aramis Intuition Eau de Parfum 50ml", gender="Men",
     size="50", price="34.99", qty=5,
     pyr=[("Top", "Grapefruit"), ("Heart", "Lavender"), ("Base", "Vetiver, Cuirissima LXR Leather Accord")],
     family="Woody · Green · Fougère", best_for="Work, daytime and evenings, all year round",
     hook="A modern woody fougère – sparkling grapefruit and lavender over vetiver and Aramis's smooth leather accord.",
     opening="Aramis Intuition Eau de Parfum 50ml is a men's woody, green neo-fougère launched in 2025, a contemporary new direction for the house famous for leather. "
             "It opens with bright, juicy grapefruit that feels fresh and confident. "
             "Lavender gives the heart a clean, aromatic backbone, while hints of orris and patchouli add a smooth, refined texture. "
             "The dry-down pairs earthy vetiver with Cuirissima LXR, Aramis's exclusive leather essence, giving a soft, modern leather rather than a heavy, traditional one. "
             "As an eau de parfum it has lasting presence for a full day.",
     love=[("Aramis leather, reimagined", "the house's signature leather, made lighter and more modern."),
           ("Fresh and polished", "grapefruit and lavender keep it clean and versatile for work or evenings."),
           ("One for the modern man", "a contemporary fougère that feels confident without being loud."),
           ("A premium gift", "a new launch from a heritage brand, in a handy 50ml size.")],
     faqs=[("What does Aramis Intuition smell like?", "Fresh and assured: a burst of grapefruit, a clean lavender heart, then earthy vetiver and a smooth, soft leather that feels close to the skin."),
           ("Is it like the classic Aramis?", "It shares the house's love of leather, but Intuition is much fresher and more modern, built as a green, woody fougère rather than the original's bold leather chypre style."),
           ("Is it suitable for everyday wear?", "Yes. Its clean, versatile character suits the office and daytime, and the woody leather base gives it enough depth for the evening too.")],
     note="EAN 0022548445563 = The Perfume Shop (Intuition EDP). 50ml = TPS + M&S. Notes grapefruit / lavender / vetiver + Cuirissima LXR = TPS + M&S + Ulta (orris, patchouli in TPS + Ulta descriptions, no tier – mentioned in text only). "
          "Woody green neo-fougère = Estée Lauder press release + TPS + Ulta + NST. Launch 2025 = EL press release + TPS + Parfumo. Men = supplier + all. Perfumer/bottle not confirmed – left out.",
     seo_t="Aramis Intuition Eau de Parfum 50ml – Men's Woody Fougère",
     seo_d="Shop Aramis Intuition 50ml Eau de Parfum for men. A modern woody fougère with grapefruit, lavender, vetiver and leather. Free UK delivery over £40.",
     of=["Woody", "Fougere", "Leather"], fr=["Woody", "Lavender", "Citrus"], pname="Intuition", **EDP)

# ---------------------------------------------------------------- 8 Aramis Intuition Intense EDP 50ml
frag(bc="0022548445730", vendor="Aramis", title="Aramis Intuition Intense Eau de Parfum 50ml", gender="Men",
     size="50", price="37.49", qty=5,
     pyr=[("Top", "Juniper Berry, Black Pepper"), ("Heart", "Lavender, Osmanthus"), ("Base", "Vanilla, Oakwood, Cuirissima LXR Leather Accord")],
     family="Woody · Aromatic · Leather", best_for="Evenings, dates and colder months, autumn and winter",
     hook="A deeper, warmer Intuition – peppery juniper and honeyed osmanthus melting into vanilla, oak and leather.",
     opening="Aramis Intuition Intense Eau de Parfum 50ml is a men's woody aromatic fragrance, the richer flanker to the 2025 Intuition. "
             "It opens with crisp juniper berry and a sharp crack of black pepper. "
             "The heart combines clean lavender with honeyed osmanthus, adding warmth and a subtle sweetness. "
             "The base is where the 'Intense' comes through: vanilla and oakwood wrap around Cuirissima LXR, Aramis's exclusive leather essence, for a fuller, darker and more sensual finish than the original. "
             "As an eau de parfum it has rich, lasting presence.",
     love=[("More depth, more warmth", "vanilla, oak and leather make it noticeably richer than the original Intuition."),
           ("Made for the evening", "a sensual, confident scent for dinners, dates and nights out."),
           ("Signature Aramis leather", "the house's exclusive leather essence gives it a smooth, refined finish."),
           ("A standout gift", "ideal for anyone who loves Intuition and wants a bolder version.")],
     faqs=[("What does Intuition Intense smell like?", "It opens fresh and peppery with juniper, turns softly honeyed with osmanthus and lavender, then settles into a warm blend of vanilla, oak and smooth leather."),
           ("How is it different from Aramis Intuition?", "Intuition is a fresh, green fougère led by grapefruit and lavender; Intuition Intense swaps that brightness for juniper, pepper and a warmer, sweeter base of vanilla, oakwood and leather."),
           ("When is the best time to wear it?", "Its warmth makes it ideal for evenings and cooler months, though a light application also works for the office in autumn and winter.")],
     note="EAN 22548445730 = Dis-Chem (Intuition Intense EDP 50ml, men). 50ml = M&S + Lookfantastic + Notino UK. Tiers = NST + Lookfantastic description (agree); Notino places the same notes in different tiers. "
          "Woody = Notino (woody neo-fougère) + Lookfantastic (woody aromatic leather). Flanker of 2025 Intuition = NST; launch year not confirmed by 2 sources – left out. Men = supplier + all. Bottle description single-source – left out.",
     seo_t="Aramis Intuition Intense Eau de Parfum 50ml – Men's Woody Leather",
     seo_d="Shop Aramis Intuition Intense 50ml Eau de Parfum for men. A warm woody scent with juniper, osmanthus, vanilla and leather. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Leather"], fr=["Woody", "Vanilla", "Spicy"], pname="Intuition Intense", **EDP)

# ---------------------------------------------------------------- 9 Atralia Amazonas Solstice EDP 100ml
frag(bc="0850051296019", vendor="Atralia", title="Atralia Amazonas Solstice Eau de Parfum 100ml", gender="Unisex",
     size="100", price="29.49", qty=5,
     pyr=[("Top", "Raspberry"), ("Heart", "Oud, Rose, Geranium"), ("Base", "Incense, Benzoin, Vetiver")],
     family="Oriental · Floral · Woody", best_for="Evenings and special occasions, autumn and winter",
     hook="A rich, smoky oriental – juicy raspberry and rose over oud, incense and warm benzoin.",
     opening="Atralia Amazonas Solstice Eau de Parfum 100ml is a unisex oriental fragrance that pairs bright fruit with a deep, smoky heart. "
             "It opens with a vivid, jammy raspberry. "
             "The heart is where it turns rich: oud brings a dark, woody depth, softened by rose and green geranium. "
             "As it dries down, incense and resinous benzoin add a smoky, balsamic warmth, with vetiver keeping the finish earthy and dry. "
             "As an eau de parfum it has strong presence and lasting warmth.",
     love=[("Fruit meets smoke", "the raspberry opening makes the oud and incense feel inviting rather than heavy."),
           ("Made to share", "a unisex blend that suits anyone who loves rich, resinous scents."),
           ("Perfect for cooler evenings", "its smoky, balsamic base comes alive on autumn and winter nights."),
           ("Luxury feel, sensible price", "an oud-and-incense oriental in a generous 100ml bottle.")],
     faqs=[("What does Amazonas Solstice smell like?", "Like raspberry and rose petals laid over smouldering incense and dark woods: fruity at first, then deep, smoky and warm."),
           ("Is it suitable for men and women?", "Yes. It is made as a unisex fragrance, and its balance of fruit, rose, oud and incense suits anyone who enjoys rich oriental scents."),
           ("Is it too heavy for daytime?", "It is a rich scent, so it is at its best in the evening and in cooler weather; for daytime, one light spray is plenty.")],
     note="UPC 850051296019 = The Perfume Spot (Amazonas Solstice EDP 3.4oz, unisex). 100ml EDP = also Ferwer + ArabicParfums. Pyramid = Perfume Spot + ArabicParfums (identical) + Ferwer (no vetiver). "
          "Perfume.com generic notes and Parfumo 'Solstice' (different pyramid) = outliers, not used. Oriental/amber = Perfume Spot + Ferwer. Unisex = supplier + all. Launch year conflicting (2022/2023) – left out.",
     seo_t="Atralia Amazonas Solstice Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Atralia Amazonas Solstice 100ml Eau de Parfum, unisex. A rich oriental with raspberry, rose, oud, incense and benzoin. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Woody"], fr=["Oriental", "Rose", "Woody"], pname="Amazonas Solstice", **EDP)

# ---------------------------------------------------------------- 10 Atralia Grandeur Oud EDP 100ml (notes unconfirmed)
frag(bc="0850051296361", vendor="Atralia", title="Atralia Grandeur Oud Eau de Parfum 100ml", gender="Men",
     size="100", price="29.49", qty=5,
     pyr=[],
     family="Woody · Oriental", best_for="Evenings and special occasions, autumn and winter",
     hook="A warm, woody oriental built around rich oud, with saffron and bergamot adding glow and lift.",
     opening="Atralia Grandeur Oud Eau de Parfum 100ml is a men's woody oriental fragrance from Atralia's 1878 line, made for those who enjoy the depth of oud. "
             "It opens with a bright citrus lift before saffron brings a warm spice. "
             "Oud sits at its heart, giving the dark, smooth woodiness its name promises, and the scent dries down warm and ambery. "
             "As an eau de parfum it has a confident, lasting presence.",
     love=[("Oud at its centre", "a woody oriental that puts rich oud firmly in the spotlight."),
           ("Warm and refined", "saffron and amber warmth give it a polished, evening-ready feel."),
           ("Made for special moments", "ideal for dinners, celebrations and cooler nights."),
           ("Great value", "an oud fragrance in a generous 100ml bottle at an accessible price.")],
     faqs=[("What does Grandeur Oud smell like?", "Warm, woody and spiced: a fresh citrus start, then saffron and deep, smooth oud, finishing with a soft, ambery warmth."),
           ("Is it suitable for women as well?", "We list it as a men's fragrance, following our supplier, but several retailers describe it as unisex, so anyone who loves oud may enjoy it."),
           ("When should I wear it?", "Its rich, woody character is best suited to evenings, special occasions and the cooler months.")],
     note="NEEDS REVIEW – notes not confirmed: Perfume.com + AppleMango agree (bergamot, ginger / saffron, oud / musk, patchouli, ambergris) but may be copied; FragranceX gives a different pyramid; Parfumo lists only 'Papua oud' (may be another product). "
          "Pyramid left out; only oud, saffron, bergamot/citrus and amber warmth (shared by all) mentioned. No page tied to EAN 0850051296361; sold as 'Atralia 1878 Grandeur Oud' EDP 100ml (FragranceX, Nearstore, AppleMango – all sold out). "
          "Woody oriental = Perfume.com + FragranceX. Gender: supplier Men kept; Nearstore/AppleMango 'for men (unisex)', Perfume.com/FragranceX men and women. Launch year conflicting – left out.",
     seo_t="Atralia Grandeur Oud Eau de Parfum 100ml – Men's Woody Oriental",
     seo_d="Shop Atralia Grandeur Oud 100ml Eau de Parfum for men. A warm woody oriental built around rich oud, saffron and bergamot. Free UK delivery over £40.",
     of=["Woody", "Oriental"], fr=["Woody", "Oriental", "Spicy"], pname="Grandeur Oud (1878)", status="needs-review", **EDP)

write_outputs()
