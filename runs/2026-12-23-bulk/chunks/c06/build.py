import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDC = dict(conc="Eau De Cologne", concl="Eau de Cologne", abbr="EDC")
HL, HB = "Hackett London", "Hugo Boss"

# ---------------------------------------------------------------- 1 Hackett Bespoke EDP 100ml
frag(bc="8436581947281", vendor=HL, title="Hackett London Bespoke Eau de Parfum 100ml", gender="Men", size="100", price="30.99", qty=3,
     pyr=[("Top", "Aged Rum, Coriander Seed"), ("Heart", "Cedar, Cypress, Vetiver"), ("Base", "Leather, Tobacco, Amber")],
     family="Woody · Oriental · Aromatic", best_for="Office days, smart-casual evenings and weekends – autumn, winter and spring",
     hook="A tailored, woody men's scent – a warm splash of aged rum and coriander over cedar, finished with leather and tobacco.",
     opening="Hackett London Bespoke Eau de Parfum 100ml is a men's fragrance from the British tailoring house, created by perfumer Christian Provenzano and launched in 2022. "
             "It opens with the boozy warmth of aged rum, sharpened by the bright, slightly spicy lift of coriander seed. "
             "The heart turns green and woody, with cedar, cypress and vetiver giving it a clean, well-pressed structure. "
             "It dries down on leather, tobacco and amber, adding a richer, slightly rugged edge to the polish – much like a made-to-measure suit, it feels refined but personal. "
             "As an eau de parfum, it is made to stay with you through the working day and into the evening.",
     love=[("Savile Row spirit", "a scent from Hackett's tailoring world, smart enough for the office and relaxed enough for the weekend."),
           ("Polish with character", "rum and leather keep the clean woods from ever feeling plain."),
           ("Three-season wear", "warm enough for autumn and winter, fresh enough in the heart for spring days."),
           ("An easy gift", "a well-priced 100ml eau de parfum for a man who likes classic British style.")],
     faqs=[("What does Hackett Bespoke smell like?", "Warm and woody: a lightly boozy, spicy opening that settles into dry cedar and vetiver, with a soft leather-and-tobacco warmth on the skin."),
           ("Is Bespoke suitable for the office?", "Yes. The clean woody heart keeps it smart and controlled, so it works well for daytime and work, while the leathery base carries it into the evening."),
           ("How is it different from Hackett Essential?", "Essential is a fresher aromatic fougère built around lavender, pink pepper and pineapple, while Bespoke is darker and woodier, with rum, leather and tobacco.")],
     note="EAN 8436581947281 = Superdrug (Hackett Bespoke Men EDP 100ml). EDP 100ml = Superdrug + hackett.com + Harrods. "
          "Notes = hackett.com + Superdrug + ScentVerdict (identical: aged rum, coriander / cedar, cypress, vetiver / leather, tobacco, amber). "
          "Oriental woody = Superdrug; woody = ScentVerdict ('green, woody'), aromatic accord = Superdrug. Perfumer Provenzano + 2022 = Superdrug + ScentVerdict. Men = supplier + sources.",
     seo_t="Hackett London Bespoke Eau de Parfum 100ml – Men's Woody Leather",
     seo_d="Shop Hackett London Bespoke 100ml Eau de Parfum for men. A tailored woody scent with rum, cedar, leather and tobacco. Free UK delivery over £40.",
     of=["Woody", "Leather", "Aromatic"], fr=["Woody", "Spicy"], pname="Bespoke Eau de Parfum")

# ---------------------------------------------------------------- 2 Hackett Essential EDP 100ml
frag(bc="8436581947229", vendor=HL, title="Hackett London Essential Eau de Parfum 100ml", gender="Men", size="100", price="30.99", qty=5,
     pyr=[("Top", "Pink Pepper, Bergamot"), ("Heart", "English Lavender, Pineapple"), ("Base", "Amber, Tonka Bean, Patchouli")],
     family="Aromatic · Fougère", best_for="Everyday wear, day to evening – all year round",
     hook="A modern British fougère – peppery bergamot, English lavender with a juicy twist of pineapple, and a warm tonka-amber base.",
     opening="Hackett London Essential Eau de Parfum 100ml is a men's signature scent that blends heritage and modernity, created by perfumer Christian Provenzano. "
             "Pink pepper and bergamot give it a crisp, sparkling start. "
             "The heart is a fresh take on the classic barbershop fougère: English lavender, brightened by an unexpected note of pineapple. "
             "It settles on amber, tonka bean and patchouli for a smooth, warm and slightly sweet finish. "
             "True to its name, it is designed as an essential, go-to fragrance you can reach for every day.",
     love=[("A classic, refreshed", "the traditional lavender fougère updated with fruit and pepper for a younger, livelier feel."),
           ("Wear it anywhere", "fresh enough for daytime, warm enough in the base for evenings out."),
           ("Tailoring-inspired bottle", "an ink-blue flacon with a cap shaped like an antique thread bobbin, a nod to Hackett's tailoring roots."),
           ("A safe gift", "an easy-to-like everyday scent in a generous 100ml size.")],
     faqs=[("What does Hackett Essential smell like?", "Fresh and aromatic: zesty bergamot and pink pepper, a clean lavender heart with a juicy hint of pineapple, then a soft, warm tonka and amber finish."),
           ("Is it a fougère fragrance?", "Yes. It is an aromatic fougère, the classic men's family built on lavender and warm, tonka-rich bases, given a modern fruity-spicy twist."),
           ("Can I wear Essential every day?", "Yes, that is what it is made for: it is versatile enough for the office, weekends and evenings, in any season.")],
     note="EAN 8436581947229 = Superdrug (Hackett Essential EDP 100ml). EDP 100ml = Superdrug + hackett.com + Harrods + Boots. "
          "Notes = hackett.com + Superdrug (identical); Boots lists a longer pyramid that includes all of them (extra coriander, cypress, geranium, nutmeg, oakmoss, leather left out). "
          "Aromatic fougère = Superdrug + Boots. Perfumer Provenzano = Superdrug + Harrods + Boots (Superdrug also names Tim Gage – left out). Ink-blue bottle with bobbin/thread-spool cap = hackett.com + Harrods. "
          "Superdrug and Harrods show it unavailable online. Men = supplier + sources.",
     seo_t="Hackett London Essential Eau de Parfum 100ml – Men's Aromatic Fougère",
     seo_d="Shop Hackett London Essential 100ml Eau de Parfum for men. A modern aromatic fougère with bergamot, lavender and tonka bean. Free UK delivery over £40.",
     of=["Aromatic", "Fougere"], fr=["Lavender", "Fresh", "Fruity"], pname="Essential Eau de Parfum")

# ---------------------------------------------------------------- 3 Hackett Nightwalk EDP 100ml
frag(bc="8436611104912", vendor=HL, title="Hackett London Nightwalk Eau de Parfum 100ml", gender="Men", size="100", price="26.99", qty=1,
     pyr=[("Top", "Coffee, Cocoa"), ("Heart", "Black Pepper, Cinnamon, Nutmeg"), ("Base", "Patchouli, Amber")],
     family="Oriental · Spicy · Woody", best_for="Evenings out and colder months – autumn and winter",
     hook="A dark, warming evening scent – rich coffee and cocoa, a heart of cinnamon and black pepper, and a smoky amber-patchouli trail.",
     opening="Hackett London Nightwalk Eau de Parfum 100ml is a men's fragrance released in 2025, made for the hours after dark. "
             "It opens with an energising, slightly bitter blend of coffee and sweet cocoa. "
             "The heart turns hot and spicy with black pepper, cinnamon and nutmeg. "
             "It dries down to amber and earthy patchouli, leaving a warm, smoky finish – the kind of cosy, enveloping scent that suits a walk through the city on a cold night, just as its name suggests. "
             "As an eau de parfum, it has the depth to carry you through a long evening.",
     love=[("Made for nights out", "a warm, sophisticated scent that moves easily from late afternoon into the evening."),
           ("Gourmand without the sugar rush", "coffee and cocoa are balanced by dry spice and patchouli, so it stays grown-up."),
           ("Cold-weather comfort", "amber and cinnamon give it a cosy warmth that shines in autumn and winter."),
           ("Great-value gift", "a full 100ml eau de parfum from a heritage British label at an approachable price.")],
     faqs=[("What does Hackett Nightwalk smell like?", "Like a warm, spiced coffee: roasted coffee and dark cocoa first, then cinnamon, nutmeg and pepper, settling into smoky amber and patchouli."),
           ("Is Nightwalk too sweet for daytime?", "It leans warm and spicy rather than sugary, but its depth makes it best for evenings and cooler days; a light spray works in the daytime."),
           ("How does it compare with Hackett Bespoke?", "Bespoke is a woody, leathery scent with rum and cedar; Nightwalk is warmer and more gourmand-spicy, built around coffee, cocoa and cinnamon.")],
     note="EAN 8436611104912 = Superdrug (Hackett Nightwalk 100ml EDP Spray, marketplace seller). EDP 100ml = Superdrug + TJ Hughes; hackett.com lists 50ml EDP. "
          "Notes = Superdrug + TJ Hughes + ScentVerdict (identical); hackett.com adds whisky accord and Irish liquor accord (one source, left out). "
          "Oriental spicy = TJ Hughes; woody-spicy amber = Superdrug. 2025 = TJ Hughes + ScentVerdict. Bottle colour only on brand site (left out). Men = supplier + sources.",
     seo_t="Hackett London Nightwalk Eau de Parfum 100ml – Men's Spicy Oriental",
     seo_d="Shop Hackett London Nightwalk 100ml Eau de Parfum for men. A warm evening scent with coffee, cocoa, cinnamon and amber. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Gourmand"], fr=["Spicy", "Oriental", "Woody"], pname="Nightwalk Eau de Parfum")

# ---------------------------------------------------------------- 4 Halston Classic EDC 100ml
frag(bc="0719346020480", vendor="Halston", title="Halston Classic Eau de Cologne 100ml", gender="Women", size="100", price="23.99", qty=5,
     pyr=[("Top", "Bergamot, Peach, Mint"), ("Heart", "Carnation, Jasmine, Rose, Orris Root, Ylang-Ylang, Cedar"),
          ("Base", "Oakmoss, Vetiver, Sandalwood, Amber, Patchouli, Musk, Incense")],
     family="Chypre · Floral", best_for="Special occasions, dinners and dressing up – autumn and winter especially",
     hook="A grand, old-school chypre – bergamot and soft peach, a lush bouquet of carnation, rose and jasmine, and a mossy, resinous base.",
     opening="Halston Classic Eau de Cologne 100ml is the American fashion house's signature women's fragrance, a true floral chypre in the elegant 1970s style. "
             "It opens with bergamot, ripe peach and a cool hint of mint. "
             "The heart is a rich bouquet of carnation, jasmine, rose, orris root and ylang-ylang, with a touch of cedar that gives the flowers a gently spicy, powdery depth. "
             "It settles into the classic chypre base of oakmoss and vetiver, warmed by sandalwood, amber, patchouli, musk and incense. "
             "Although it is an eau de cologne, the deep floral and mossy structure gives it a fuller presence than the name suggests.",
     love=[("Timeless glamour", "a sophisticated, vintage-style chypre for anyone who loves classic perfumery."),
           ("A real bouquet", "carnation, rose and jasmine layered with orris give it a rich, rounded floral heart."),
           ("Mossy, resinous finish", "oakmoss, incense and woods leave an elegant, grown-up trail."),
           ("Generous and affordable", "a 100ml bottle of a heritage fragrance at an easy price.")],
     faqs=[("What does Halston Classic smell like?", "Elegant and full-bodied: a fresh, peachy citrus opening, a spicy-powdery heart of carnation, rose and jasmine, and a deep, mossy base of oakmoss, woods and incense."),
           ("What is a chypre fragrance?", "A chypre pairs a bright citrus top, usually bergamot, with a mossy, woody base of oakmoss and patchouli. Halston Classic adds a lush floral heart, which makes it a floral chypre."),
           ("Is it the same as Halston Woman?", "This is the original Halston women's fragrance, sold as Halston Classic. Other Halston scents, such as Z-14 for men, are separate fragrances.")],
     note="EAN 0719346020480 not confirmed on an opened retailer page (allbeauty 'Halston Classic EDC Spray 100ml' 14271211 page did not load; Walmart/FragranceX not opened). "
          "EDC 100ml = Ferwer + Notino UK. Notes = Ferwer + Notino UK (agreed notes only; melon, green leaves, marigold = Notino only, left out). Floral chypre = Ferwer + Notino. "
          "1975/Bernard Chant only on Ferwer (left out; '1970s style' kept general). Halston Woman FAQ: general. Women = supplier + sources.",
     seo_t="Halston Classic Eau de Cologne 100ml – Women's Floral Chypre",
     seo_d="Shop Halston Classic 100ml Eau de Cologne for women. An elegant floral chypre with bergamot, carnation, rose and oakmoss. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Jasmine", "Sandalwood"], pname="Halston Classic Eau de Cologne", **EDC)

# ---------------------------------------------------------------- 5 Boss Bottled Beyond EDP 100ml
frag(bc="3616306096202", vendor=HB, title="Hugo Boss Boss Bottled Beyond Eau de Parfum 100ml", gender="Men", size="100", price="70.99", qty=5,
     pyr=[("Top", "Ginger"), ("Heart", "Leather"), ("Base", "Woody Notes")],
     family="Woody · Leather · Spicy", best_for="Day-to-night wear, the office and evenings out – all year round",
     hook="A sleek, modern Boss Bottled – sparkling fresh ginger meeting smooth, sensual leather over a woody base.",
     opening="Hugo Boss Boss Bottled Beyond Eau de Parfum 100ml is a men's addition to the Boss Bottled family that takes the line in a warmer, more sensual direction. "
             "It opens with a burst of fresh, stimulating ginger, bright and lightly spicy. "
             "Leather then comes through in the heart, adding a masculine, carnal warmth that tempers the spark of the opening. "
             "It dries down on woody notes for a clean, confident finish. "
             "Going 'beyond' the classic Bottled, it trades the familiar apple-and-cinnamon signature for this pared-back duet of ginger and leather.",
     love=[("A minimalist duet", "built around just two hero ingredients, ginger and leather, for a clear, modern signature."),
           ("Fresh yet sensual", "the ginger keeps it lively for the day while leather gives it evening depth."),
           ("Dark, sleek bottle", "deep black glass topped with a gunmetal cap."),
           ("Gift for a Bottled fan", "a fresh direction for someone who already loves the Boss Bottled family.")],
     faqs=[("What does Boss Bottled Beyond smell like?", "Fresh and warm at once: a zesty, tingling ginger opening that softens into smooth leather and a dry, woody finish."),
           ("How is it different from the original Boss Bottled?", "The classic Boss Bottled is a fruity-spicy woody scent with apple and cinnamon; Beyond is more pared-back and sensual, focusing on ginger and leather."),
           ("Is it suitable for daytime?", "Yes. The bright ginger keeps it fresh enough for the office, and the leather base makes it just as good for evenings.")],
     note="EAN 3616306096202 not seen on an opened page (TPS lists 3616306096196 on its multi-size page, probably another size); identity by name/size. EDP 100ml = TPS UK + Sephora UK + Sephora US. "
          "Notes = TPS (top ginger, heart leather, base woody notes) + Sephora UK/US (key notes ginger and leather); woody base = TPS + Sephora UK family 'woody'. "
          "Woody/leather = TPS + Sephora UK; spicy = Sephora US ('woody spices'). Black glass bottle + gunmetal cap = TPS + Sephora UK. Launch 2025 only TPS (left out). Men = supplier + sources.",
     seo_t="Hugo Boss Boss Bottled Beyond Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Hugo Boss Boss Bottled Beyond 100ml Eau de Parfum for men. A modern woody leather scent with fresh, spicy ginger. Free UK delivery over £40.",
     of=["Woody", "Leather", "Spicy"], fr=["Spicy", "Woody"], pname="Boss Bottled Beyond Eau de Parfum")

# ---------------------------------------------------------------- 6 Boss Bottled Bold Citrus EDP 100ml
frag(bc="3616305821089", vendor=HB, title="Hugo Boss Boss Bottled Bold Citrus Eau de Parfum 100ml", gender="Men", size="100", price="53.49", qty=5,
     pyr=[("Top", "Primofiore Lemon, Bergamot"), ("Heart", "Elemi, Geranium Bourbon"), ("Base", "Patchouli, Vetiver")],
     family="Citrus · Woody · Fresh", best_for="Sunny days, holidays and daytime wear – spring and summer",
     hook="A zesty summer edition of Boss Bottled – sparkling Primofiore lemon and bergamot over honeyed elemi and a woody patchouli base.",
     opening="Hugo Boss Boss Bottled Bold Citrus Eau de Parfum 100ml is a limited-edition summer fragrance for men, created by Sophie Labbé and Honorine Blanc. "
             "It opens with a bold rush of Primofiore lemon and bergamot, bright and uplifting. "
             "The heart brings honeyed elemi and green, leafy geranium bourbon, adding warmth and a herbal edge to the citrus. "
             "It settles onto patchouli and vetiver, a woody base that nods to the original Boss Bottled. "
             "The 'Bold' in the name shows in how loudly the citrus leads – this is the brightest, sunniest face of the Bottled range.",
     love=[("Summer in a bottle", "a vivid citrus burst designed for warm-weather confidence."),
           ("Citrus with backbone", "elemi, patchouli and vetiver stop the lemon from fading too quickly."),
           ("Eye-catching edition", "a bright green, double-lacquered bottle that stands out on the shelf."),
           ("Limited edition", "a seasonal Boss Bottled that makes a fun gift for collectors of the line.")],
     faqs=[("What does Boss Bottled Bold Citrus smell like?", "Zingy and sunny: sharp lemon and bergamot first, then a softly honeyed, green heart, drying down to clean, earthy woods."),
           ("Is Bold Citrus a limited edition?", "Yes. It was released as a limited summer edition of Boss Bottled, so availability may be limited once stocks sell through."),
           ("Is it a good holiday fragrance?", "Very much so. Its fresh citrus character feels light and uplifting in heat, while the eau de parfum strength gives it more staying power than a typical summer splash.")],
     note="EAN 3616305821089 = hugoboss.com product URL (Bold Citrus EDP 100ml). EDP 100ml = hugoboss.com + TPS + Chemist Warehouse AU. "
          "Notes = hugoboss.com + TPS + Chemist Warehouse (identical). Limited summer edition + bright green double-lacquered bottle = TPS + Chemist Warehouse. "
          "Citrus/woody = Chemist Warehouse + TPS ('citrus-led, woody base'). Perfumers Labbé & Blanc = TPS only (one source, kept – doubt). Supplier name spells 'Pafum' – corrected to Parfum. Men = supplier + sources.",
     seo_t="Hugo Boss Boss Bottled Bold Citrus Eau de Parfum 100ml – Men's Citrus",
     seo_d="Shop Hugo Boss Boss Bottled Bold Citrus 100ml Eau de Parfum for men. A zesty summer edition with lemon, bergamot and patchouli. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Fresh"], fr=["Citrus", "Fresh", "Woody"], pname="Boss Bottled Bold Citrus Eau de Parfum")

# ---------------------------------------------------------------- 7 Boss Bottled EDP 200ml
frag(bc="3614229828542", vendor=HB, title="Hugo Boss Boss Bottled Eau de Parfum 200ml", gender="Men", size="200", price="65.99", qty=1,
     pyr=[("Top", "Bergamot, Apple Accord"), ("Heart", "Cardamom, Sage"), ("Base", "Olive Wood Accord, Vetiver")],
     family="Woody · Spicy · Fruity", best_for="Evenings, special occasions and confident everyday wear – autumn and winter especially",
     hook="The intense side of a modern classic – crisp apple and bergamot, warm cardamom and sage, and a smoky olive-wood base.",
     opening="Hugo Boss Boss Bottled Eau de Parfum 200ml is the richer, more intense eau de parfum version of the iconic men's Boss Bottled, composed by perfumer Honorine Blanc. "
             "It opens bright and fruity, with a crisp apple accord lifted by bergamot. "
             "The heart turns warm and spicy with cardamom and aromatic sage. "
             "It dries down to an olive wood accord and vetiver, giving a smoky, slightly leathery woody finish that is deeper than the original eau de toilette. "
             "This large 200ml size is ideal for anyone who wears it as their signature.",
     love=[("The Bottled DNA, intensified", "the familiar fresh-apple opening leads into a warmer, smokier woody trail."),
           ("Best-value size", "a generous 200ml bottle for daily wearers of Boss Bottled."),
           ("Iconic bottle", "the clean-lined Boss Bottled flacon with warm chestnut-toned juice and a brushed gold cap."),
           ("A confident gift", "a recognisable, crowd-pleasing classic for a man who likes a bold, warm scent.")],
     faqs=[("What does Boss Bottled Eau de Parfum smell like?", "Fresh and warm: juicy apple and bergamot at first, then spicy cardamom and sage, finishing with smoky woods and vetiver."),
           ("How is the Eau de Parfum different from Boss Bottled Eau de Toilette?", "The eau de parfum is more intense and woodier, with a smoky olive-wood base, while the eau de toilette is a lighter, fresher everyday version of the same signature."),
           ("Why choose the 200ml bottle?", "It is the largest size and the best value if Boss Bottled Eau de Parfum is your everyday fragrance.")],
     note="EAN 3614229828542 = hugoboss.com UK product URL (Boss Bottled EDP 200ml) + Very (EAN listed). EDP 200ml = hugoboss.com + Very + Next. "
          "Notes = Very + Next (identical official list; black pepper/cinnamon/musk in marketing text only, left out). Woody = Very. Honorine Blanc = Very + Next. "
          "Brushed gold cap = Very + Next; chestnut tones = Next only (kept with 'chestnut-toned' – minor). Spicy/fruity family from the notes. Men = supplier + sources. Another size (100ml) of this product is already in Shopify – not a duplicate.",
     seo_t="Hugo Boss Boss Bottled Eau de Parfum 200ml – Men's Woody Spicy",
     seo_d="Shop Hugo Boss Boss Bottled 200ml Eau de Parfum for men. An intense woody classic with apple, bergamot, cardamom and vetiver. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Fruity"], fr=["Woody", "Spicy", "Fruity"], pname="Boss Bottled Eau de Parfum")

# ---------------------------------------------------------------- 8 Boss Bottled Night EDT 100ml
frag(bc="0737052352060", vendor=HB, title="Hugo Boss Boss Bottled Night Eau de Toilette 100ml", gender="Men", size="100", price="40.49", qty=5,
     pyr=[("Top", "Lavender, Birch Leaves"), ("Heart", "Cardamom, African Violet, Jasmine"), ("Base", "Louro Amarelo Wood, Sandalwood, Musk")],
     family="Woody · Spicy · Aromatic", best_for="Evenings, dates and dressed-up occasions – autumn and winter especially",
     hook="The evening face of Boss Bottled – aromatic lavender and birch leaves, spicy cardamom and violet, and a deep louro amarelo wood base.",
     opening="Hugo Boss Boss Bottled Night Eau de Toilette 100ml is an intense, spicy men's fragrance designed as the after-dark counterpart to the classic Boss Bottled. "
             "It opens with aromatic lavender and the green bitterness of birch leaves. "
             "The heart brings warm cardamom with soft African violet and jasmine. "
             "Woods take centre stage in the dry-down, led by a scent replica of the rich, exotic louro amarelo wood, with sandalwood and musk – this is what gives Night its darker, more seductive character than the daytime original. "
             "As an eau de toilette, it is easy to wear while still feeling bold.",
     love=[("Built for the evening", "a deeper, more seductive take on Boss Bottled for nights out."),
           ("An unusual wood", "the louro amarelo accord gives it a distinctive, rich woody signature."),
           ("Spicy but smooth", "cardamom and violet add warmth without heaviness."),
           ("Easy date-night gift", "a recognisable designer name with a sophisticated, grown-up feel.")],
     faqs=[("What does Boss Bottled Night smell like?", "Dark and smooth: a herbal lavender opening, a warm cardamom-and-violet heart, then rich, musky woods."),
           ("What is louro amarelo?", "It is an exotic South American wood. Boss uses a scent replica of it in the base, giving Bottled Night its rich, distinctive woody depth."),
           ("Can I wear Bottled Night during the day?", "It is designed for evenings, but as an eau de toilette it is not overpowering, so one or two sprays work well on cooler days too.")],
     note="EAN 0737052352060 = hugoboss.com UK product URL + Superdrug (EDT 100ml). EDT 100ml = hugoboss.com + Superdrug + TPS + Well. "
          "Notes = TPS + Well.co.uk agreed notes (lemon leaves and vanilla = TPS only, left out). Woody = Superdrug + John Lewis + TPS; intense & spicy + louro amarelo replica = hugoboss.com + Superdrug + John Lewis. "
          "'Louro amarelo is South American' is general knowledge, not on opened pages (doubt). Launch 2010 = TPS only (left out). Men = supplier + sources. 200ml of this product is already in Shopify – not a duplicate.",
     seo_t="Hugo Boss Boss Bottled Night Eau de Toilette 100ml – Men's Woody",
     seo_d="Shop Hugo Boss Boss Bottled Night 100ml Eau de Toilette for men. A spicy woody evening scent with lavender, cardamom and violet. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Aromatic"], fr=["Woody", "Spicy", "Lavender"], pname="Boss Bottled Night Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 9 Boss The Scent Magnetic For Him EDP 100ml
frag(bc="3616304247644", vendor=HB, title="Hugo Boss Boss The Scent Magnetic For Him Eau de Parfum 100ml", gender="Men", size="100", price="65.99", qty=5,
     pyr=[("Top", "Maninka Fruit"), ("Heart", "Wheat Bran Absolute"), ("Base", "Black Vanilla Extract")],
     family="Woody · Amber · Leather", best_for="Evenings, dates and nights out – autumn and winter especially",
     hook="A dark, seductive twist on The Scent – exotic maninka fruit, toasty bran absolute and a deep black vanilla finish.",
     opening="Hugo Boss Boss The Scent Magnetic For Him Eau de Parfum 100ml is a richer, more sensual edition of The Scent for men, created by perfumer Delphine Lebeau. "
             "It opens with maninka, the fruity signature of The Scent, here given a juicier, warmer presence. "
             "The heart introduces wheat bran absolute, which adds a toasted, slightly grainy warmth. "
             "It settles into black vanilla extract, wrapping the scent in a dark, ambery-leathery sweetness. "
             "'Magnetic' is all about attraction: the fruit, warmth and vanilla build a close, irresistible aura on the skin.",
     love=[("The Scent, made darker", "a deeper, sweeter take on the famous seduction-themed fragrance."),
           ("Warm and addictive", "bran absolute and black vanilla give it a cosy, sensual dry-down."),
           ("Striking flacon", "a deep-black lacquered bottle with an icy-gold cap."),
           ("Date-night choice", "a natural gift for someone who loves warm, sweet evening scents.")],
     faqs=[("What does The Scent Magnetic For Him smell like?", "Dark, sweet and warm: a juicy fruit opening, a toasty bran heart and a rich, smooth vanilla finish with an ambery, leathery feel."),
           ("How is it different from Boss The Scent Eau de Toilette?", "The original The Scent is a spicier ginger-and-leather scent; Magnetic is deeper and sweeter, with bran absolute and black vanilla in place of the brighter spice."),
           ("What is maninka?", "Maninka is an exotic fruit note that has become the signature of The Scent range, giving a sweet, juicy, slightly tangy opening.")],
     note="EAN 3616304247644 not seen on an opened page; stockfile also lists 3616305040619 = Superdrug + TPS (The Scent Magnetic For Him EDP 100ml). EDP 100ml = Superdrug + TPS + hugoboss.com UK. "
          "Notes = Superdrug + TPS + hugoboss.com (maninka / bran absolute / black vanilla). Ambery, fruity, leathery = hugoboss.com + Superdrug + TPS; woody = TPS. "
          "Delphine Lebeau = Superdrug only (kept – doubt). Black lacquered bottle + icy-gold cap = Superdrug + TPS. Launch 2022 = TPS only (left out). Superdrug/TPS show it unavailable online. "
          "Men = supplier + sources. 50ml of this product is already in Shopify – not a duplicate.",
     seo_t="Hugo Boss Boss The Scent Magnetic For Him Eau de Parfum 100ml – Men's",
     seo_d="Shop Hugo Boss Boss The Scent Magnetic For Him 100ml Eau de Parfum. A dark, sensual amber scent of maninka and black vanilla. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Leather"], fr=["Vanilla", "Fruity", "Oriental"], pname="Boss The Scent Magnetic For Him Eau de Parfum")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c06")
