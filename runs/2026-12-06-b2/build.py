import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# 1 Dunhill Desire (Red) EDT 100ml
t = "Dunhill Desire Red Eau de Toilette 100ml"
FS("0085715801067", "Dunhill", t, "Men", "100", "34.49", 4,
   [("Top", "Apple, Bergamot, Lemon, Neroli"), ("Heart", "Rose, Teakwood, Patchouli"), ("Base", "Labdanum, Vanilla, Musk")],
   "Woody · Amber · Fruity", "Evenings, dates and nights out; autumn and winter",
   "A warm, confident amber-woody classic of crisp apple and citrus over rose, teakwood and smooth vanilla.",
   "Dunhill Desire Red Eau de Toilette 100ml is the original Desire for a Man, the men's fragrance Alfred Dunhill launched in 2000 and still one of the house's best-known scents. It opens bright and juicy, with crunchy apple, bergamot, lemon and a touch of neroli. As it warms on the skin, a darker heart of rose, teakwood and patchouli gives it depth and a slightly spicy edge, before it dries down to a sweet, resinous base of labdanum, vanilla and musk that lingers comfortably into the evening.",
   [("A modern classic", "more than two decades on, Desire is still a go-to for men who like a warm, fruity-woody signature."),
    ("Built for the evening", "the vanilla and labdanum base gives a smooth, sensual trail for dinners and nights out."),
    ("Unmistakable bottle", "the ruby-red glass flask is instantly recognisable on any shelf."),
    ("A safe gift", "a well-loved, easy-to-like scent that suits most men who enjoy something warm and confident.")],
   [("What does Dunhill Desire Red smell like?", "Fresh-cut apple and zesty citrus at first, then a rosy, woody heart, settling into a sweet, warm amber and vanilla finish – fruity, smooth and grown-up."),
    ("Is Desire Red the same as Desire for a Man?", "Yes. The original 2000 Desire for a Man comes in the red bottle and is widely sold as Desire Red, to tell it apart from later versions such as Desire Blue and Desire Black."),
    ("When is it best worn?", "Its warmth suits cooler months and evenings best, although the fresh apple opening keeps it wearable on milder days too.")],
   "Identity: EAN 0085715801067 matched on Superdrug ('Dunhill Desire Red Men 100ml EDT') and McGrocer ('Desire for a Man', 2000). Pyramid agreed by Parfumo, Osmoz and McGrocer (citrus given as lemon/green lemon/lime – written Lemon). Family amber/oriental woody (Osmoz, McGrocer). Ruby red bottle (Osmoz). Title uses 'Desire Red' as retailers do and to match the store's Desire Red 150ml listing. Men." + AW,
   "Dunhill Desire Red Eau de Toilette 100ml – Men's Amber Woody",
   "Shop Dunhill Desire Red 100ml Eau de Toilette for men. A timeless amber woody classic with apple, bergamot, rose, teakwood, labdanum and vanilla.",
   ["Woody", "Oriental", "Fruity"], ["Woody", "Fruity", "Vanilla"], "Desire Red (Desire for a Man)", **EDT)

# 2 Dunhill Driven gift set
t = "Dunhill Driven Eau de Toilette 100ml Gift Set with 15ml Spray and 90ml Shower Gel"
FS("0085715809964", "Dunhill", t, "Men", "100", "29.49", 2,
   [("Top", "Lemon, Green Apple, Black Pepper"), ("Heart", "Juniper, Orange Blossom, Sage"), ("Base", "Teakwood, Vetiver, Ambroxan")],
   "Woody · Aromatic · Fresh", "Office, everyday wear and travel; spring and summer, worn all year",
   "A fresh, energetic woody aromatic with zesty lemon and green apple, a kick of black pepper and clean teakwood.",
   "Dunhill Driven Eau de Toilette 100ml Gift Set is a men's fragrance set built around Dunhill Driven – often called Driven Blue for its deep blue bottle – launched in 2021 by perfumer Catherine Selig. The scent starts with a lively burst of lemon and crisp green apple, sharpened by black pepper. Aromatic juniper and sage then mingle with a touch of orange blossom, and it dries down to a clean, modern base of teakwood, vetiver and ambroxan. The set adds a 15ml travel spray and a matching shower gel.",
   [("Three ways to wear it", "shower with the gel, spray the 100ml at home and keep the 15ml spray in your bag for top-ups."),
    ("Fresh with character", "black pepper and juniper give the citrus opening more bite than a typical fresh scent."),
    ("Ambitious spirit", "Dunhill created Driven around daring, self-belief and a taste for excitement."),
    ("Great value gift", "a full-size bottle plus extras, boxed and ready to give.")],
   [("What's in the Dunhill Driven gift set?", "Dunhill Driven Eau de Toilette 100ml, a 15ml Eau de Toilette travel spray and a 90ml shower gel."),
    ("What does Dunhill Driven smell like?", "Clean and energising: sharp lemon and green apple with a peppery spark, a herbal juniper and sage heart, then a smooth, woody finish."),
    ("Is the travel spray the same scent?", "Yes. The 15ml spray is the same Driven Eau de Toilette in a pocket-sized bottle, ideal for the gym bag, car or holidays.")],
   "EAN 0085715809964 matched on Superdrug ('Dunhill Driven EDT Gift Set': 100ml EDT + '150ml' travel spray (typo) + 90ml shower gel) and Jashanmal Bahrain (100ml EDT + 15ml EDT + 90ml Shower Gel). Pyramid agreed by Parfumo and Interparfums (licensee). 2021, perfumer Catherine Selig (Parfumo, Jashanmal). Family woody aromatic (Interparfums, Jashanmal). Supplier calls it 'Driven Blue'; store's single bottle is titled 'Dunhill Driven Eau de Toilette 100ml', so title matches that. FragranceNet 'Driven Blue' notes contradict – ignored. Men." + AW,
   "Dunhill Driven Eau de Toilette 100ml Gift Set – Men's Woody Aromatic",
   "Shop the Dunhill Driven 100ml Eau de Toilette gift set for men with 15ml spray and shower gel. A fresh woody aromatic with lemon, apple and teakwood.",
   ["Woody", "Aromatic", "Fresh"], ["Woody", "Citrus", "Fresh"], "Driven Gift Set",
   extra_blocks=[("What's Inside", ul(["Dunhill Driven Eau de Toilette 100ml", "Dunhill Driven Eau de Toilette 15ml travel spray", "Dunhill Driven Shower Gel 90ml"]))],
   volume="100ml + 15ml Eau de Toilette, 90ml Shower Gel", **EDT)

# 3 Issey Miyake L'Eau d'Issey Pour Homme gift set with deodorant stick
t = "Issey Miyake L'Eau d'Issey Pour Homme Eau de Toilette 75ml Gift Set with 75g Deodorant Stick"
FS("3423222089337", "Issey Miyake", t, "Men", "75", "41.49", 5,
   [("Top", "Yuzu, Mandarin"), ("Heart", "Water Lily, Nutmeg, Cinnamon"), ("Base", "Sandalwood, Vetiver, Amber, Tobacco")],
   "Woody · Aquatic · Spicy", "Daytime, office and warm weather; spring and summer",
   "A cool, sparkling citrus-woody icon: tangy yuzu and water lily over warm spices and sandalwood.",
   "Issey Miyake L'Eau d'Issey Pour Homme Eau de Toilette 75ml Gift Set pairs the 1994 men's classic with a matching deodorant stick. The fragrance opens with a sharp, refreshing splash of yuzu and mandarin. A watery water-lily heart, warmed by nutmeg and cinnamon, gives it its famous fresh-yet-spicy character, and it dries down to a smooth base of sandalwood, vetiver, amber and a hint of tobacco. Issey Miyake describes it as evoking active waterfalls and energetic currents.",
   [("A true original", "one of the fragrances that defined fresh men's scents in the 1990s, and still widely loved today."),
    ("Fresh with warmth", "the spices and woods stop the citrus from feeling thin, so it stays interesting all day."),
    ("Matching routine", "the deodorant stick carries the same scent for a consistent, layered finish."),
    ("Ready to give", "boxed with a full 75ml bottle – an easy present for a partner, dad or brother.")],
   [("What's in this gift set?", "L'Eau d'Issey Pour Homme Eau de Toilette 75ml and a 75g L'Eau d'Issey Pour Homme deodorant stick."),
    ("What does L'Eau d'Issey Pour Homme smell like?", "Like a cool splash of citrus on a summer's day – zesty yuzu and mandarin, then a watery floral note with a gentle spice, finishing on warm, dry woods."),
    ("Is it suitable for the office?", "Yes. It is clean and fresh rather than heavy, which makes it an easy, inoffensive choice for work and daytime.")],
   "EAN 3423222089337 matched on Galaxus CH (75ml EDT spray + 75g deodorant stick); contents also on Cosmetify IE. Pyramid agreed by Parfumo and Issey Miyake UK (brand page untiered; tiers per Parfumo). 1994 (Parfumo). Family woody/spicy/aquatic (The Perfume Shop, Lookfantastic, Parfumo accords). 'Waterfalls and energetic currents' from Issey Miyake UK. Not to be confused with the 75ml + 50ml shower gel set already in store. Men." + AW,
   "Issey Miyake L'Eau d'Issey Pour Homme EDT 75ml Gift Set – Men's",
   "Shop the Issey Miyake L'Eau d'Issey Pour Homme 75ml Eau de Toilette gift set with deodorant stick. A fresh woody classic with yuzu and sandalwood.",
   ["Woody", "Aquatic", "Spicy"], ["Woody", "Citrus", "Aquatic", "Spicy"], "L'Eau d'Issey Pour Homme Gift Set",
   extra_blocks=[("What's Inside", ul(["L'Eau d'Issey Pour Homme Eau de Toilette 75ml", "L'Eau d'Issey Pour Homme Deodorant Stick 75g"]))],
   volume="75ml Eau de Toilette + 75g Deodorant Stick", **EDT)

# 4 Jimmy Choo (original) EDP 60ml gift set
t = "Jimmy Choo Eau de Parfum 60ml Gift Set with 100ml Body Lotion"
FS("3386460148566", "Jimmy Choo", t, "Women", "60", "50.99", 5,
   [("Top", "Green Notes"), ("Heart", "Tiger Orchid"), ("Base", "Toffee, Patchouli")],
   "Fruity · Chypre · Floral", "Evenings, celebrations and special occasions; autumn and winter, worn all year",
   "A glamorous, modern fruity chypre where exotic tiger orchid meets sweet toffee and earthy patchouli.",
   "Jimmy Choo Eau de Parfum 60ml Gift Set is a women's set built around the original Jimmy Choo fragrance, the brand's debut scent launched in 2011. It opens with a fresh, green sparkle that quickly gives way to a lush heart of tiger orchid, sensual and gently fruity. The dry-down is where it becomes unmistakably Jimmy Choo: a sweet, golden toffee accord wrapped in rich patchouli, giving the classic chypre structure a modern, gourmand glow. A matching body lotion completes the set.",
   [("Confident and polished", "a scent with the same sleek glamour as the brand's famous shoes."),
    ("Layer for longer wear", "apply the body lotion first, then spray the Eau de Parfum for a richer, more lasting trail."),
    ("Jewel-like bottle", "the bottle design was inspired by Murano glass – a pretty piece for any dressing table."),
    ("Ready to gift", "presented in a box with a full 60ml bottle – a luxurious present for birthdays and celebrations.")],
   [("What's in the Jimmy Choo gift set?", "Jimmy Choo Eau de Parfum 60ml and Jimmy Choo Body Lotion 100ml."),
    ("What does the original Jimmy Choo smell like?", "Fresh greenery at first, then a lush, exotic orchid, drying down to a warm, caramel-like toffee and patchouli finish – sweet, chic and a little bit daring."),
    ("Is this the original Jimmy Choo perfume?", "Yes. This is the 2011 Jimmy Choo Eau de Parfum, often sold as Jimmy Choo Original, not one of its flankers such as Flash, Blossom or Illicit.")],
   "EAN 3386460148566 matched on Harvey Nichols ('Original EDP Gift Set 60ml': EDP 60ml + Body Lotion 100ml) and Drogerie Natura PL (same contents, fruity chypre, 2011). Pyramid agreed by Harvey Nichols, Drogerie Natura, The Perfume Shop and NST (pear / Italian orange only on The Perfume Shop – left out; 'Indonesian' patchouli not used). Family fruity chypre (5 sources). Murano-glass bottle inspiration from NST (1 source, Tamara Mellon quote). Women." + AW,
   "Jimmy Choo Eau de Parfum 60ml Gift Set – Women's Fruity Chypre",
   "Shop the Jimmy Choo 60ml Eau de Parfum gift set with 100ml body lotion. The original women's fruity chypre with tiger orchid, toffee and patchouli.",
   ["Fruity", "Floral", "Woody"], ["Fruity", "Floral", "Woody"], "Jimmy Choo (Original) Gift Set",
   extra_blocks=[("What's Inside", ul(["Jimmy Choo Eau de Parfum 60ml", "Jimmy Choo Body Lotion 100ml"]))],
   volume="60ml Eau de Parfum + 100ml Body Lotion", **EDP)

# 5 Kate Spade Chérie gift set
t = "Kate Spade Chérie Eau de Parfum 100ml Gift Set with 7.5ml Spray and 100ml Body Lotion"
FS("3386460148269", "Kate Spade", t, "Women", "100", "36.99", 5,
   [("Top", "Redcurrant, Raspberry, Mandarin"), ("Heart", "Sweet Pea, Jasmine Sambac"), ("Base", "White Woods, Ambrofix, Musk")],
   "Fruity · Floral · Musky", "Daytime, dates and weekends; spring and summer",
   "A joyful, berry-bright fruity floral of tart redcurrant and raspberry on sweet pea and soft musk.",
   "Kate Spade Chérie Eau de Parfum 100ml Gift Set is a women's fragrance set built around Chérie, the 2023 scent from Kate Spade New York created by perfumer Louise Turner. Named after the French word for 'sweetheart', it is pitched as New York energy meeting Parisian romance. Juicy redcurrant, raspberry and mandarin open it with a playful sparkle; a delicate heart of sweet pea and jasmine sambac follows, and it settles into a clean, cosy base of white woods, ambery Ambrofix and musk. A travel spray and body lotion complete the set.",
   [("Feel-good fragrance", "bright berries and airy florals that feel cheerful and romantic from the first spray."),
    ("Pop-art bottle", "a round, glossy bottle in red and hot pink, as fun to display as it is to wear."),
    ("Take it anywhere", "the 7.5ml travel spray slips into a handbag for top-ups on the go."),
    ("A sweet gift", "a complete, beautifully boxed set – perfect for birthdays, Valentine's Day or Christmas.")],
   [("What's in the Kate Spade Chérie gift set?", "Chérie Eau de Parfum 100ml, a 7.5ml Eau de Parfum travel spray and a 100ml body lotion."),
    ("What does Chérie smell like?", "Like a bowl of fresh berries beside a bunch of spring flowers – tangy redcurrant and raspberry, then soft sweet pea and jasmine, drying down to a clean, musky warmth."),
    ("Who would enjoy it as a gift?", "Anyone who loves fresh, fruity florals with a romantic, playful mood. It is light enough for everyday wear and pretty enough for special days.")],
   "EAN 3386460148269 matched on Superdrug ('Kate Spade Cherie Gift 100ml EDP – 7.5ml – 100ml Lotion'); same 3-piece contents on katespade.com. Pyramid agreed by katespade.com, NST and Beauty Packaging (mandarin from NST + Beauty Packaging). 2023, perfumer Louise Turner (NST, Beauty Packaging). Family fruity floral (NST, Superdrug). Bottle red/hot pink pop-art (Beauty Packaging; 1 source, described simply). Superdrug's note list (pear, peony, vanilla) contradicts the brand – ignored. New brand collection needed: Kate Spade. Women." + AW,
   "Kate Spade Chérie Eau de Parfum 100ml Gift Set – Women's Fruity Floral",
   "Shop the Kate Spade Chérie 100ml Eau de Parfum gift set with travel spray and body lotion. A fruity floral with redcurrant, raspberry and sweet pea.",
   ["Fruity", "Floral", "Musky"], ["Fruity", "Floral", "Jasmine"], "Chérie Gift Set",
   extra_blocks=[("What's Inside", ul(["Kate Spade Chérie Eau de Parfum 100ml", "Kate Spade Chérie Eau de Parfum 7.5ml travel spray", "Kate Spade Chérie Body Lotion 100ml"]))],
   volume="100ml + 7.5ml Eau de Parfum, 100ml Body Lotion", **EDP)

# 6 Narciso Rodriguez Narciso Radiante gift set
t = "Narciso Rodriguez Narciso Radiante Eau de Parfum 50ml Gift Set with Body Lotion and Shower Gel"
FS("3423222142261", "Narciso Rodriguez", t, "Women", "50", "50.49", 5,
   [("Top", "Aldehydes, Lily of the Valley"), ("Heart", "Cotton Flower, Orange Blossom, Clove Blossom"),
    ("Base", "Musk, White Vetiver, Cedarwood, Amber")],
   "Floral · Woody · Musky", "Everyday elegance, office and daytime; spring and summer, worn all year",
   "A luminous, airy floral musk of sparkling aldehydes, cotton flower and orange blossom over clean woods.",
   "Narciso Rodriguez Narciso Radiante Eau de Parfum 50ml Gift Set is a women's set built around Narciso Eau de Parfum Radiante, the 2025 addition to the NARCISO family. True to its name, it opens with a bright, glowing burst of aldehydes and lily of the valley. The heart is soft and luminous, with cotton flower and orange blossom given a delicate spiced edge by clove blossom, and it settles into the musky signature the house is known for, layered with white vetiver, cedarwood and amber. A matching body lotion and shower gel complete the set.",
   [("Light-filled musk", "a radiant, clean take on Narciso Rodriguez's famous musk – polished and easy to wear."),
    ("Complete ritual", "shower gel, body lotion and Eau de Parfum to layer the scent from shower to finish."),
    ("Lilac cube bottle", "the signature NARCISO cube in transparent lilac glass, a beautiful piece on any dressing table."),
    ("Elegant gift", "a refined, beautifully presented set for someone who loves soft, sophisticated scents.")],
   [("What's in the Narciso Radiante gift set?", "Narciso Eau de Parfum Radiante 50ml, a 50ml body lotion and a 50ml shower gel."),
    ("What does Narciso Radiante smell like?", "Fresh laundry and sunlit flowers – a sparkling, airy opening, then soft cotton flower and orange blossom, drying down to a clean, comforting musk and wood."),
    ("Can I wear it every day?", "Yes. Its clean, airy musk is soft and polished rather than heavy, so it suits the office and daytime as well as special occasions.")],
   "EAN 3423222142261 matched on Onlys (Israel): 'RADIANTE EDP 50ml + body lotion 50ml + shower gel 50ml' (only EAN source; contents match supplier). Pyramid agreed exactly by brand site and Parfumo (John Lewis/Onlys use simpler tiers). 2025 (Parfumo). Family floral woody / musky woody (John Lewis, Onlys). Lilac cube bottle (brand, John Lewis). 'Virginia' cedar not used. Women." + AW,
   "Narciso Rodriguez Narciso Radiante EDP 50ml Gift Set – Women's Floral",
   "Shop the Narciso Rodriguez Narciso Radiante 50ml Eau de Parfum gift set with lotion and shower gel. A radiant floral musk with cotton flower and cedar.",
   ["Floral", "Musky", "Woody"], ["Floral", "Woody"], "Narciso Radiante Gift Set",
   extra_blocks=[("What's Inside", ul(["Narciso Eau de Parfum Radiante 50ml", "Narciso Body Lotion 50ml", "Narciso Shower Gel 50ml"]))],
   volume="50ml Eau de Parfum + 50ml Body Lotion + 50ml Shower Gel", **EDP)

# 7 Police Potion Power gift set
t = "Police Potion Power Eau de Parfum 30ml Gift Set with 100ml Shower Gel"
FS("0679602148962", "Police", t, "Men", "30", "20.99", 5,
   [("Top", "Bergamot, Cinnamon, Lavender, Orange Blossom"), ("Heart", "Amber, Violet, Apple, Solar Notes"),
    ("Base", "Musk, Precious Woods, Tonka Bean")],
   "Oriental · Spicy · Woody", "Evenings and nights out; autumn and winter",
   "A warm, spicy men's scent of cinnamon and lavender wrapped in amber, apple and smooth tonka.",
   "Police Potion Power Eau de Parfum 30ml Gift Set is a men's set built around Potion Power, the 2021 addition to the Police Potion range. It opens with a lively contrast of bergamot and lavender against warm cinnamon and orange blossom. The heart turns rounder and more seductive with amber, violet, a juicy touch of apple and sunny solar notes, before drying down to a cosy base of musk, precious woods and tonka bean. A matching shower gel completes the set.",
   [("Warm and magnetic", "cinnamon, amber and tonka give it a confident, inviting trail for evenings."),
    ("Potion-style bottle", "part of the Police Potion collection, known for its striking, flask-like bottles."),
    ("Starter-friendly size", "a 30ml Eau de Parfum is a great way to try the scent or carry it with you."),
    ("Budget-friendly gift", "a smart, affordable present for birthdays, stocking fillers or Secret Santa.")],
   [("What's in the Police Potion Power gift set?", "Police Potion Power Eau de Parfum 30ml and a 100ml shower gel."),
    ("What does Potion Power smell like?", "Warm and spicy-sweet: cinnamon and lavender with a fresh hint of bergamot, then amber and apple, drying down to soft woods and creamy tonka."),
    ("Is it a good evening fragrance?", "Yes. Its amber, spice and tonka make it well suited to nights out and cooler weather, while the citrus opening keeps it from feeling heavy.")],
   "EAN 0679602148962 matched on envie2parfum.fr ('Potion Power for Man EDP 30ml + shampooing', oriental, 2021); EAN search also listed perfumebox.gr and Welzo as 'EDP 30ml + Shower Gel 100ml' (pages did not load). Second item kept as shower gel per supplier – check box (may be a shower shampoo). Pyramid agreed by The Perfume Shop and FragranceNet (vanilla, gardenia, jasmine single-source – left out). 2021 (FragranceNet, envie2parfum). Family warm spicy / oriental (FragranceNet, envie2parfum). Store already has Potion Power EDP 100ml (different product). Men." + AW,
   "Police Potion Power Eau de Parfum 30ml Gift Set – Men's Spicy Oriental",
   "Shop the Police Potion Power 30ml Eau de Parfum gift set with shower gel for men. A warm spicy oriental with cinnamon, lavender, amber and tonka bean.",
   ["Oriental", "Spicy", "Woody"], ["Spicy", "Oriental", "Lavender"], "Potion Power Gift Set",
   extra_blocks=[("What's Inside", ul(["Police Potion Power Eau de Parfum 30ml", "Police Potion Power Shower Gel 100ml"]))],
   volume="30ml Eau de Parfum + 100ml Shower Gel", **EDP)

# 8 Salvatore Ferragamo Uomo Urban Feel gift set
t = "Salvatore Ferragamo Uomo Urban Feel Eau de Toilette 50ml Gift Set with 100ml Shower Gel"
FS("8052086377516", "Salvatore Ferragamo", t, "Men", "50", "34.99", 5,
   [("Top", "Bergamot, Clary Sage, Sea Salt Accord"), ("Heart", "Cumin, Driftwood, Cedarwood"),
    ("Base", "Ambrox, Labdanum, Incense, Patchouli")],
   "Woody · Mineral · Aromatic", "Day to evening, city wear; spring and autumn, worn all year",
   "A cool, mineral woody scent where salty sea air and clary sage meet driftwood, cumin and smoky incense.",
   "Salvatore Ferragamo Uomo Urban Feel Eau de Toilette 50ml Gift Set is a men's set built around Uomo Urban Feel, the 2019 flanker of Ferragamo Uomo created by Alberto Morillas and Marie Salamagne. It opens with bright bergamot and herbal clary sage over a fresh, salty mineral accord. The heart brings a warm, slightly spicy texture of cumin with driftwood and cedarwood, and the base deepens into ambrox, labdanum, incense and patchouli – modern, textured and quietly confident. A matching shower gel completes the set.",
   [("Different from the usual fresh", "the salty, mineral twist and smoky woods give it a more distinctive feel than a standard citrus scent."),
    ("Made by masters", "composed by Alberto Morillas and Marie Salamagne, two of perfumery's most respected noses."),
    ("City-ready", "polished enough for the office, with enough depth for an evening out."),
    ("A stylish present", "Italian luxury in a boxed set with a matching shower gel.")],
   [("What's in the Uomo Urban Feel gift set?", "Salvatore Ferragamo Uomo Urban Feel Eau de Toilette 50ml and a 100ml shower gel."),
    ("What does Urban Feel smell like?", "Like a breezy walk by the sea that ends in a wood-panelled bar – fresh bergamot and salty air, then warm driftwood and cumin, finishing smoky and ambery."),
    ("Is it a good gift for him?", "Yes. It is a distinctive but easy-to-wear woody scent from a luxury Italian house, and the matching shower gel makes it a complete, ready-to-give present.")],
   "EAN 8052086377516 matched on Superdrug (Uomo Urban Feel EDT 50ml Gift Set: 50ml EDT + 100ml shower gel, men). Pyramid agreed by Inter Parfums (licensee), Parfumo and NST (coffee only on Inter Parfums – left out). 2019, perfumers Alberto Morillas & Marie Salamagne (Parfumo, NST). Family mineral woody (Inter Parfums, NST). Superdrug's note list (violet leaf, ginger, nutmeg) contradicts all three sources – ignored. Men." + AW,
   "Salvatore Ferragamo Uomo Urban Feel EDT 50ml Gift Set – Men's Woody",
   "Shop the Salvatore Ferragamo Uomo Urban Feel 50ml Eau de Toilette gift set with shower gel. A mineral woody scent with bergamot, sage and incense.",
   ["Woody", "Aromatic", "Fresh"], ["Woody", "Spicy", "Fresh"], "Uomo Urban Feel Gift Set",
   extra_blocks=[("What's Inside", ul(["Salvatore Ferragamo Uomo Urban Feel Eau de Toilette 50ml", "Salvatore Ferragamo Uomo Urban Feel Shower Gel 100ml"]))],
   volume="50ml Eau de Toilette + 100ml Shower Gel", **EDT)

# 9 Adidas Fresh Endurance 72H anti-perspirant 150ml
t = "Adidas Fresh Endurance 72H Anti-Perspirant Spray 150ml"
add(cat_name="Bath & Body", bc="3616303443474", title=t, vendor="Adidas", type="Bath & Body", gender="Men",
    cat=TAXON["deodorant"], price="13.49", cmp=None, qty=3, form="Deodorant Spray", size="150", unit="ml",
    gpc=GPC["personal-care"],
    tags=["Adidas", "Men", "Bath & Body", "Anti-Perspirant", "Deodorant Spray", "Fresh Endurance", "72h Protection", "Alcohol Free", "Vegan"],
    seo=("Adidas Fresh Endurance 72H Anti-Perspirant Spray 150ml – Men's",
         "Shop Adidas Fresh Endurance 72H Anti-Perspirant Spray 150ml for men. Alcohol-free, vegan sweat and odour protection with a fresh, aromatic woody scent."),
    mf={},
    desc=std_body(
        "A hard-working, alcohol-free anti-perspirant with a fresh, aromatic scent and an elegant woody base.",
        "Adidas Fresh Endurance 72H Anti-Perspirant Spray 150ml is a men's anti-perspirant made for long, active days, with protection against sweat and odour for up to 72 hours. Its Smart Body Response technology releases the fragrance as your body temperature rises, so you get a fresh lift exactly when you need it. The scent itself is clean and aromatic over a smooth woody base, and the formula is alcohol-free, vegan and dermatologically tested.",
        [("Key Features", ul([
            "<strong>72-hour protection:</strong> helps control sweat and odour",
            "<strong>Smart Body Response:</strong> fragrance released as you heat up",
            "<strong>Alcohol-free and vegan</strong>",
            "<strong>Dermatologically tested</strong>"])),
         ("Scent", "<p>Fresh and aromatic with an elegant woody base.</p>"),
         ("How to Use", ul([
            "Shake well before use.",
            "Hold about 15cm from clean, dry underarms and spray.",
            "Do not use on irritated or broken skin, and keep away from the eyes."]))],
        [("Brand", "Adidas"), ("Product Name", "Fresh Endurance"), ("Product Type", "Anti-perspirant spray"),
         ("Size", "150ml"), ("Scent", "Fresh · Aromatic · Woody"), ("Gender", "Men"),
         ("Best For", "Sport, busy workdays and warm weather; all year")],
        [("Serious staying power", "up to 72 hours of sweat and odour protection for training days and long shifts."),
         ("Freshness on demand", "Smart Body Response technology releases more scent as you warm up."),
         ("Gentler formula", "alcohol-free, vegan and dermatologically tested for everyday use.")],
        [("Is Fresh Endurance a deodorant or an anti-perspirant?", "It is an anti-perspirant: it contains aluminium chlorohydrate to help reduce sweating as well as protecting against odour, for up to 72 hours."),
         ("What does it smell like?", "Fresh and aromatic, settling into a smooth, woody base – clean and sporty without being overpowering."),
         ("Can I use it on sensitive skin?", "It is alcohol-free and dermatologically tested, but as with any anti-perspirant, avoid using it on freshly shaved, irritated or broken skin.")]),
    status="done",
    note="Supplier calls it 'Deodorant Spray', but EAN 3616303443474 matched on Houra.fr and Galaxus as the 72H anti-perspirant (aluminium chlorohydrate in INCI per Houra, Flaconi, Nocibé) – titled Anti-Perspirant accordingly; NOT aluminium-free. 72h, alcohol-free, vegan, dermatologically tested, Smart Body Response agreed by Houra, Nocibé, Flaconi. Scent 'fresh aromatic, elegant woody base' (Houra, Nocibé). 15cm how-to Nocibé (standard aerosol wording). Google category Personal Care (2915). Men." + AW)

# 10 Adidas Ice Dive deo body spray 150ml (needs-review: formula version not confirmed for this EAN)
t = "Adidas Ice Dive Deodorant Body Spray 150ml"
add(cat_name="Bath & Body", bc="3616303440787", title=t, vendor="Adidas", type="Bath & Body", gender="Men",
    cat=TAXON["deodorant"], price="13.49", cmp=None, qty=5, form="Deodorant Spray", size="150", unit="ml",
    gpc=GPC["personal-care"],
    tags=["Adidas", "Men", "Bath & Body", "Deodorant", "Body Spray", "Ice Dive", "Aquatic", "Fresh"],
    seo=("Adidas Ice Dive Deodorant Body Spray 150ml – Men's Cool Aquatic",
         "Shop Adidas Ice Dive Deodorant Body Spray 150ml for men. A cool, refreshing aquatic body spray with a zesty lemon lift, made to match the Ice Dive range."),
    mf={},
    desc=std_body(
        "A cool, refreshing aquatic body spray with a zesty lemon lift – the classic Ice Dive freshness in a can.",
        "Adidas Ice Dive Deodorant Body Spray 150ml is a men's deodorant body spray carrying the scent of Ice Dive, one of Adidas's best-loved fresh fragrances. It is cool and aquatic, brightened by lemon, for a clean, just-showered feeling after sport or first thing in the morning. A quick all-over spray keeps you feeling fresh, and it pairs naturally with the Ice Dive Eau de Toilette and shower gel.",
        [("Scent", "<p>Cool and aquatic, with a refreshing lemon note.</p>"),
         ("How to Use", ul([
            "Shake the can well before use.",
            "Hold about 15cm from the body and spray evenly over clean, dry skin.",
            "Do not use on irritated or broken skin, and keep away from the eyes."]))],
        [("Brand", "Adidas"), ("Product Name", "Ice Dive"), ("Product Type", "Deodorant body spray"),
         ("Size", "150ml"), ("Scent", "Aquatic · Fresh · Citrus"), ("Gender", "Men"),
         ("Best For", "Gym, sport and everyday freshness; spring and summer")],
        [("Instant cool-down", "a crisp, watery freshness that feels great after a workout."),
         ("A fan favourite", "the much-loved Ice Dive scent in an easy, everyday body spray."),
         ("Match your routine", "layer it with Ice Dive shower gel or Eau de Toilette for a consistent scent.")],
        [("What does Ice Dive smell like?", "Like a splash of cold water – clean, cool aquatic freshness with a bright, zesty lemon note."),
         ("Is it a deodorant or an anti-perspirant?", "It is a deodorant body spray for freshness and fragrance rather than an anti-perspirant designed to reduce sweating."),
         ("Does it go with the Ice Dive aftershave?", "Yes. It shares the Ice Dive scent, so you can use it alongside the Eau de Toilette or shower gel to make the fragrance last.")]),
    status="needs-review",
    note="needs-review: EAN 3616303440787 only found on eBay catalogue pages (no major retailer); retailers use 3616307110730 (Galaxus, Rossmann) and 3607345266190 (older Coty formula, Superdrug). Current-formula claims (48h fragrance, 0% aluminium, vegan, no stains) agreed by Galaxus + Watsons but NOT claimed, as the formula version for this EAN is unconfirmed (Sainsbury's sells a '24H Fresh Power' version) – check can and add claims if they apply. Contains alcohol (Watsons, Sainsbury's INCI) – not described as alcohol-free. Scent 'refreshing aquatic with lemon' (Galaxus, Watsons). 15cm + shake (Watsons, Sainsbury's). Google category Personal Care (2915). Men." + AW)

write_outputs()
