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
def feats(*x): return ("Key Features", ul(list(x)))
EA, ET, EL, BB, YL = "Elizabeth Arden", "Elizabeth Taylor", "Elle", "Bobbi Brown", "Yardley"
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 1 Provocative Woman EDP 100ml
frag(bc="0085805004675", vendor=EA, title="Elizabeth Arden Provocative Woman Eau de Parfum 100ml", gender="Women", size="100",
     price="27.99", qty=5,
     pyr=[("Top", "Quince, Ginger Lily, Water Lotus"), ("Heart", "Midnight Orchid, Papaya Blossom, Pink Freesia"),
          ("Base", "Hinoki Wood, Red Amber, White Sand")],
     family="Oriental · Floral", best_for="Evenings out and date nights, autumn and winter",
     hook="Sultry and mysterious – juicy quince, a velvety midnight orchid and the warm glow of red amber.",
     opening="Elizabeth Arden Provocative Woman Eau de Parfum 100ml is a seductive oriental floral for women, launched in 2004. "
             "It opens with ripe quince lifted by ginger lily and a cool touch of water lotus, then deepens into a heart of exotic midnight orchid, papaya blossom and pink freesia. "
             "As it settles, hinoki wood, red amber and a soft, sandy accord give the dry-down a warm, skin-close sensuality. "
             "The name sets the mood: rather than shouting, it draws people in with a dark, glowing floral warmth that feels made for after dark.",
     love=[("Evening confidence", "a warm, alluring scent that feels made for dinners, parties and nights out."),
           ("Exotic yet wearable", "unusual notes such as quince and papaya blossom, softened by a cosy amber base."),
           ("Striking bottle", "the curvy deep-purple bottle looks beautiful on the dressing table."),
           ("Great-value gift", "a generous 100ml Eau de Parfum from a much-loved heritage brand.")],
     faqs=[("What does Provocative Woman smell like?", "Like a ripe, exotic fruit bowl beside a vase of dark orchids – juicy and slightly spicy at first, then lush and floral, finishing in warm amber and smooth wood."),
           ("When is the best time to wear it?", "Its warm amber base and rich floral heart make it best suited to evenings and the cooler months, though a light spray works for special daytime occasions too."),
           ("Is it a good gift?", "Yes. It is an easy present for anyone who loves warm, feminine florals with a hint of mystery, and the 100ml bottle gives plenty of wear.")],
     note="EAN 0085805004675 = eBay catalogue (Provocative Woman EDP 100ml) + arreglatelo.es URL. EDP 100ml = eBay + Escentual + arreglatelo. 2004 = Osmoz + eBay. Oriental floral = Osmoz + eBay. Pyramid = Osmoz + Escentual + eBay (arreglatelo differs – not used). Bottle description single-source (Osmoz) – described lightly. Women = supplier.",
     seo_t="Elizabeth Arden Provocative Woman Eau de Parfum 100ml – Women's",
     seo_d="Shop Elizabeth Arden Provocative Woman 100ml Eau de Parfum for women. A sultry oriental floral of quince, orchid and amber. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Fruity"], fr=["Oriental", "Floral"], pname="Provocative Woman", **EDP)

# ---------------------------------------------------------------- 2 Red Door EDT 100ml (new look)
frag(bc="0085805558420", vendor=EA, title="Elizabeth Arden Red Door Eau de Toilette 100ml", gender="Women", size="100",
     price="30.49", qty=2,
     pyr=[("Top", "Lily of the Valley, Freesia, Wild Violets"), ("Heart", "Red Rose, Moroccan Orange Flower, Jasmine, Ylang-Ylang"),
          ("Base", "Honey, Oakmoss, Sandalwood")],
     family="Floral · Chypre", best_for="Special occasions and elegant everyday wear, autumn and winter",
     hook="A rich, confident bouquet – velvety red rose, heady orange flower and a warm hint of honey.",
     opening="Elizabeth Arden Red Door Eau de Toilette 100ml is the house's classic women's floral, created by perfumer Carlos Benaïm and first launched in 1989, here in its new-look red gloss bottle. "
             "It opens with delicate lily of the valley, freesia and wild violets before blooming into a full, opulent heart of red rose, Moroccan orange flower, jasmine and ylang-ylang. "
             "The dry-down is warm and polished, with golden honey over oakmoss and creamy sandalwood. "
             "Named after the famous Red Door Spa on Fifth Avenue, it captures the same sense of glamour – a bold, elegant floral that has stayed unchanged inside its updated bottle.",
     love=[("A true classic", "a much-loved signature floral that has been worn for over three decades."),
           ("Same scent, new look", "the familiar fragrance in an elegant, modern red gloss bottle."),
           ("Polished and grown-up", "rich florals with honeyed warmth – perfect when you want to feel put-together."),
           ("Thoughtful gift", "a recognisable, timeless fragrance for mums, grandmothers and classic-scent lovers.")],
     faqs=[("Has the Red Door scent changed with the new bottle?", "No. The new edition is a packaging update – a modern red gloss bottle and carton – and Elizabeth Arden describes it as the same classic scent."),
           ("What does Red Door smell like?", "A full, romantic bouquet: fresh lily of the valley and violet first, then a lush heart of red rose, orange flower and jasmine, finishing warm and smooth with honey, oakmoss and sandalwood."),
           ("When should I wear it?", "Its rich floral heart and warm base suit special occasions and the cooler months, but many women wear it as an elegant everyday signature.")],
     note="UPC 085805558420 = Elizabeth Arden UK + US product pages (100ml EDT) + eBay catalogue. 'New edition' = new red gloss bottle/carton, same scent (brand UK page 'Elegant new look, same classic scent' + John Lewis + Beauty Bulletin 2011). 1989 = John Lewis + eBay + Notino + NST; Carlos Benaïm = Notino + ScentVerdict. "
          "Pyramid = brand UK + US + John Lewis + eBay (Notino/ScentVerdict give a different longer pyramid). Family chypre floral = brand (Notino says oriental floral). Title without 'Spray – New Edition' per listing standard. Women = supplier.",
     seo_t="Elizabeth Arden Red Door Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Elizabeth Arden Red Door 100ml Eau de Toilette for women. The classic floral of red rose, orange flower, jasmine and honey, in a new red bottle.",
     of=["Floral"], fr=["Floral", "Rose", "Jasmine"], pname="Red Door", **EDT)

# ---------------------------------------------------------------- 3 Sunflowers Deodorant Spray 150ml
item("Bath & Body", "0085805784546", "Elizabeth Arden Sunflowers Deodorant Spray 150ml", EA, "Women", "13.99", 5,
     "Deodorant Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     [EA, "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "Sunflowers", "Fruity Floral"],
     ("Elizabeth Arden Sunflowers Deodorant Spray 150ml – Women's Deodorant",
      "Shop Elizabeth Arden Sunflowers Deodorant Spray 150ml for women. The sunny fruity floral scent with melon, peach and jasmine. Free UK delivery over £40."),
     "The bright, sunny scent of Sunflowers in an all-over deodorant spray – juicy melon, soft peach and jasmine.",
     "Elizabeth Arden Sunflowers Deodorant Spray 150ml is a women's perfumed deodorant that carries the cheerful fruity floral scent of Sunflowers. "
     "It keeps you feeling fresh while leaving a light veil of fragrance: juicy melon and mandarin up front, a soft heart of peach and jasmine, and a clean musky finish. "
     "It is a deodorant rather than an antiperspirant, so it works on odour and freshness, and it is an easy way to layer with the Sunflowers Eau de Toilette for a longer-lasting scent.",
     [("Scent", kd([("Fruity", "Melon, Mandarin, Peach"), ("Floral", "Jasmine"), ("Finish", "Musk")])),
      how("Spray onto clean, dry underarms from about 15cm away.",
          "Allow to dry before dressing. Avoid the eyes and do not use on broken or irritated skin.")],
     [("Brand", EA), ("Product Name", "Sunflowers Deodorant Spray"), ("Product Type", "Perfumed deodorant spray (not an antiperspirant)"),
      ("Volume", "150ml"), ("Gender", "Women"), ("Fragrance Family", "Fruity Floral"),
      ("Best For", "Everyday freshness, spring and summer")],
     [("Sunshine in a spray", "the uplifting Sunflowers scent makes getting ready feel brighter."),
      ("Fresh all day", "a light, fragrant way to stay feeling clean and fresh."),
      ("Layer your fragrance", "pair it with Sunflowers Eau de Toilette to build the scent softly."),
      ("Gym-bag friendly", "a handy 150ml size for your bag, desk drawer or bathroom shelf.")],
     [("Is Sunflowers Deodorant Spray an antiperspirant?", "No. It is a perfumed deodorant – it keeps you smelling fresh, but it is not designed to stop sweating."),
      ("Does it smell like Sunflowers perfume?", "Yes – it carries the same sunny, fruity floral character, with melon, mandarin, peach and jasmine over soft musk."),
      ("Can I use it with the Eau de Toilette?", "Absolutely. Using the deodorant spray alongside the Sunflowers Eau de Toilette is a nice way to layer the scent and keep it with you for longer.")],
     "done",
     "Supplier lists it in the Fragrance Clean Variant tab; listed as Bath & Body (deodorant, like earlier deodorant sprays). EAN 0085805784546 = Shop-Apotheke AT + Galaxus + Welzo. Deodorant (not antiperspirant) = Shop-Apotheke, Welzo, Galaxus, PriceSpy. "
     "Scent melon, mandarin, peach, jasmine, musk = Shop-Apotheke + PriceSpy; floral/uplifting = Welzo + Cosmetify + Galaxus. Aerosol vs pump not confirmed (ingredient list shows no propellant) – how-to kept general; 'no aluminium' single-source – not claimed. Women = supplier.")

# ---------------------------------------------------------------- 4 Sunflowers EDT 100ml
frag(bc="0085805757748", vendor=EA, title="Elizabeth Arden Sunflowers Eau de Toilette 100ml", gender="Women", size="100",
     price="19.49", qty=5,
     pyr=[("Top", "Bergamot, Melon, Peach, Lemon, Mandarin"), ("Heart", "Cyclamen, Jasmine, Rose, Osmanthus"),
          ("Base", "Sandalwood, Oakmoss, Musk, Cedar")],
     family="Fruity · Floral · Fresh", best_for="Daytime, holidays and weekends, spring and summer",
     hook="Pure summer optimism – sparkling citrus, juicy melon and peach over a soft floral heart.",
     opening="Elizabeth Arden Sunflowers Eau de Toilette 100ml is a bright, fruity floral for women, created by perfumer David Apel and launched in 1993. "
             "It bursts open with bergamot, lemon and mandarin alongside juicy melon and peach, then softens into a fresh floral heart of cyclamen, jasmine, rose and osmanthus. "
             "Sandalwood, oakmoss, cedar and musk give it a clean, gently woody finish. "
             "Like the flower it is named after, it is all about warmth and sunshine – a cheerful, easy scent that lifts the mood from the first spray.",
     love=[("Instantly uplifting", "a happy, sunny scent that brightens even a grey day."),
           ("Light and easy to wear", "fresh enough for the office, school run or a long summer day."),
           ("A modern classic", "a fruity floral that has stayed a favourite since the 1990s."),
           ("Generous and great value", "a 100ml bottle that makes a lovely gift or everyday signature.")],
     faqs=[("What does Sunflowers smell like?", "Like a sunny morning in a summer garden – zesty citrus and ripe melon and peach first, then soft florals, drying down to clean woods and musk."),
           ("Is it a good scent for summer?", "Yes. Its fresh citrus and fruity notes make it a natural choice for warm weather, holidays and daytime wear."),
           ("Is it suitable for everyday wear?", "Definitely. As a light, cheerful eau de toilette it is easy to wear daily without overpowering anyone around you.")],
     note="EAN 0085805757748 = The Perfume Shop + Qogita (brand mislabelled) + Carrefour UAE URL. EDT 100ml = TPS, Escentual, Carrefour, Qogita. 1993 = TPS + ScentVerdict + ScentAdvice; David Apel = ScentVerdict + ScentAdvice. "
          "Pyramid: notes each confirmed by 3+ sources (TPS, Carrefour, ScentVerdict/Escentual); orange blossom, rosewood, iris, amber (2 sources but fewer) left out. Women = supplier.",
     seo_t="Elizabeth Arden Sunflowers Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Elizabeth Arden Sunflowers 100ml Eau de Toilette for women. A sunny fruity floral of melon, peach, jasmine and sandalwood. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Citrus"], fr=["Fruity", "Floral", "Citrus"], pname="Sunflowers", **EDT)

# ---------------------------------------------------------------- 5 Diamonds & Emeralds EDT 100ml
frag(bc="0719346450508", vendor=ET, title="Elizabeth Taylor Diamonds & Emeralds Eau de Toilette 100ml", gender="Women", size="100",
     price="23.49", qty=5,
     pyr=[("Top", "White Rose, Gardenia, Apricot, Mandarin, Peach, Hyacinth, Orange Blossom, Sage"),
          ("Heart", "Jasmine, Lily of the Valley, Tuberose, Carnation, Magnolia, Lily, Rose"),
          ("Base", "Vanilla, Amber, Musk, Patchouli, Tonka Bean")],
     family="Floral · Oriental", best_for="Evenings and special occasions, autumn and winter",
     hook="A lavish, jewel-bright bouquet – white rose and gardenia, creamy tuberose and a warm glow of vanilla and amber.",
     opening="Elizabeth Taylor Diamonds & Emeralds Eau de Toilette 100ml is a rich floral oriental for women, launched in 1993 as part of the star's glamorous jewel-inspired fragrance collection. "
             "It opens with a bright, fruity-floral sparkle of white rose, gardenia, apricot, mandarin and peach, lifted by hyacinth, orange blossom and a herbal hint of sage. "
             "The heart is a lush white bouquet of jasmine, tuberose, lily of the valley, magnolia and carnation, before vanilla, amber, musk, patchouli and tonka bean warm the dry-down. "
             "True to its name, it feels like vintage Hollywood glamour – a generous, jewel-box floral with a soft, sensual sparkle.",
     love=[("Old-Hollywood glamour", "a luxurious, full floral inspired by one of film's great icons."),
           ("Warm, comforting finish", "vanilla, amber and tonka give the florals a soft, lasting glow."),
           ("Made for dressing up", "lovely for evenings, celebrations and festive gatherings."),
           ("A gift with nostalgia", "a classic 1990s favourite at a very giftable price.")],
     faqs=[("What does Diamonds & Emeralds smell like?", "Like a big bouquet of white flowers sprinkled with ripe fruit – bright and sparkling at first, then creamy and floral, settling into warm vanilla, amber and musk."),
           ("Is it similar to White Diamonds?", "They share the same glamorous, floral spirit, but Diamonds & Emeralds is fruitier at the opening and finishes warmer, with vanilla, amber and tonka bean."),
           ("When is it best worn?", "Its rich florals and warm base suit evenings, special occasions and the cooler months; a light touch also works for daytime.")],
     note="EAN 0719346450508 = eBay UK catalogue (100ml EDT) + Dr.Max CZ. EDT 100ml = eBay, Dr.Max, Superdrug, Notino. 1993 = perfume.com + Dr.Max + Mighty Ape + Cleopatra's Boudoir. Floral oriental = Notino + perfume.com + Cleopatra's Boudoir (Superdrug says floral-green). "
          "Pyramid = Notino + Dr.Max + Mighty Ape (mostly also perfume.com; perfume.com puts peach in the heart); water lily only some – left out. Women = supplier.",
     seo_t="Elizabeth Taylor Diamonds & Emeralds Eau de Toilette 100ml – Women's",
     seo_d="Shop Elizabeth Taylor Diamonds & Emeralds 100ml Eau de Toilette for women. A rich floral oriental with gardenia, tuberose, vanilla and amber.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Vanilla", "Jasmine", "Rose"], pname="Diamonds & Emeralds", **EDT)

# ---------------------------------------------------------------- 6 Elle Fleur Gift Set
frag(bc="5060539182344", vendor=EL, title="Elle Fleur Eau de Parfum 100ml Gift Set with 100ml Body Lotion", gender="Women", size="100",
     price="28.49", qty=1,
     pyr=[("Top", "Bergamot, Pear, Freesia, Bamboo"), ("Heart", "Jasmine, Lily of the Valley, Orange Blossom, Red Apple, Raspberry"),
          ("Base", "Plum, Patchouli, Sandalwood, Vanilla")],
     family="Floral · Fruity", best_for="Everyday wear and gifting, spring and summer",
     hook="A fresh, pretty floral gift – juicy pear and freesia, a heart of jasmine and lily of the valley, and a soft vanilla finish.",
     opening="The Elle Fleur Gift Set pairs a 100ml Eau de Parfum for women with a 100ml body lotion in the same scent, from the fashion magazine's own fragrance line. "
             "The fragrance opens with bergamot, crisp pear, freesia and a green touch of bamboo, then blooms into a floral-fruity heart of jasmine, lily of the valley and orange blossom with red apple and raspberry. "
             "Plum, patchouli, sandalwood and vanilla round it off with a soft, warm finish. "
             "As the name promises, flowers lead the way – a light, modern bouquet that feels fresh rather than heavy, made easy to layer with the matching lotion.",
     love=[("Ready-made present", "a perfume and matching lotion together, ideal for birthdays and Christmas."),
           ("Layer for longer wear", "smooth on the lotion, then spray the Eau de Parfum for a softer, fuller scent."),
           ("Fresh, feminine floral", "pretty flowers and juicy fruit with a cosy vanilla base."),
           ("Generous sizes", "a full 100ml perfume and 100ml body lotion.")],
     faqs=[("What is in the Elle Fleur Gift Set?", "A 100ml Elle Fleur Eau de Parfum and a 100ml Elle Fleur body lotion."),
           ("What does Elle Fleur smell like?", "Light and floral with a fruity sparkle – fresh pear, freesia and bergamot first, then jasmine, lily of the valley and orange blossom with red berries, drying down to soft woods and vanilla."),
           ("Who is it a good gift for?", "Anyone who enjoys fresh, feminine florals – it is an easy, complete present, with the lotion helping the fragrance stay close to the skin.")],
     note="EAN 5060539182344 only found on Superdrug Marketplace (Elle Fleur Gift Set 100ml EDP + 100ml Body Lotion). Contents = Superdrug + Tesco Marketplace + Red Label Outlet. Floral = Superdrug, Tesco, Red Label, Well, Cloud 10. "
          "Pyramid = Cloud 10 Beauty + Tesco (Well.co.uk matches top + heart); Superdrug lists different notes – not used. Manufacturer/licensee and launch year not confirmed. Women = supplier.",
     seo_t="Elle Fleur Eau de Parfum 100ml Gift Set with Body Lotion – Women's",
     seo_d="Shop the Elle Fleur Gift Set for women: 100ml Eau de Parfum + 100ml body lotion. A fresh floral with pear, jasmine and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Jasmine", "Vanilla"], pname="Fleur Gift Set", volume="100ml EDP + 100ml Body Lotion", **EDP)

# ---------------------------------------------------------------- 7 Bobbi Brown Natural Brow Shaper 4.4ml Slate
item("Makeup", "0716170286648", "Bobbi Brown Natural Brow Shaper 4.4ml – Slate", BB, "Unisex", "23.49", 2,
     "Brow Gel", "4.4", "ml", "eyebrow", GPC["makeup"], {"product-form": ["Gel"]},
     [BB, "Unisex", "Makeup", "Brow Gel", "Eyebrows", "Natural Brow Shaper", "Slate", "Tinted Brow Gel"],
     ("Bobbi Brown Natural Brow Shaper 4.4ml – Slate Tinted Brow Gel",
      "Shop Bobbi Brown Natural Brow Shaper 4.4ml in Slate: a warm grey tinted brow gel that tames, shapes and sets brows. Free UK delivery over £40."),
     "Groomed, fuller-looking brows in one sweep – a warm grey tinted gel that tames, lifts and sets.",
     "Bobbi Brown Natural Brow Shaper 4.4ml in Slate is a tinted brow gel for everyone, in a warm grey shade. "
     "It tames, lifts and shapes the brow hairs and sets them in place, adding a touch of colour for a natural-looking, fuller finish. "
     "A Brow Conditioning Complex with rice bran protein, coconut oil and castor oil helps care for the hairs, and the colour is designed to stay true and resist fading for up to 24 hours. "
     "Wear it alone for an easy groomed look, or brush it over brow pencil or powder as the final step to lock everything in place.",
     [keys(("Brow Conditioning Complex", "rice bran protein, coconut oil and castor oil to help condition brow hairs."),
           ("Carnauba wax", "helps hold the hairs in shape."),
           ("Panthenol and caffeine", "included in the conditioning formula.")),
      how("Brush through the brows with upward and outward strokes.",
          "Wear on its own for a soft, natural definition.",
          "Or apply over brow pencil or powder as the final step to set your look.")],
     [("Brand", BB), ("Product Name", "Natural Brow Shaper"), ("Shade", "Slate (warm grey)"),
      ("Volume", "4.4ml"), ("Gender", "Unisex"), ("Suits", "Grey and lighter brows; all brow types"),
      ("Best For", "Everyday brow grooming, all year round")],
     [("Shape and colour in one", "tints, tames and sets in a single step."),
      ("Lasting definition", "colour-true, fade-resistant wear for up to 24 hours."),
      ("Caring formula", "conditioning oils and rice bran protein help keep brows soft."),
      ("Natural finish", "brows look fuller and groomed, never heavy.")],
     [("Who is the Slate shade for?", "Slate is a warm grey. Bobbi Brown suggests it for grey and white brows, and it can also soften ashy, lighter brows – it is not meant for black or very dark hair."),
      ("Can I use it over brow pencil or powder?", "Yes. Brush it over your pencil or powder as the last step to set the shape and colour in place."),
      ("How long does it last?", "Bobbi Brown says it gives colour-true, fade-resistant fullness for up to 24 hours.")],
     "needs-review",
     "NEEDS REVIEW – identity: supplier name '& Hair Touch Up' is the older 4.2ml gel (no Slate shade found for it); 4.4ml + Slate = current Natural Brow Shaper (brand UK, John Lewis Slate, Lookfantastic, Liberty) – titled as current version, hair touch-up claim left out. EAN 0716170286648 not found online – check pack. "
     "Warm grey = brand + Lookfantastic; grey/white hair = brand FAQ. Tames/lifts/sets, Brow Conditioning Complex, 24h fade-resistant = brand + John Lewis + Liberty. Ingredients = brand + Lookfantastic. How to use = brand + Lookfantastic + Liberty. No water-resistance claim. Unisex = supplier.")

# ---------------------------------------------------------------- 8 Bobbi Brown Perfectly Defined Gel Eyeliner Chocolate Truffle
item("Makeup", "0716170132273", "Bobbi Brown Perfectly Defined Gel Eyeliner 0.35g – Chocolate Truffle", BB, "Unisex", "21.49", 1,
     "Eyeliner", "0.35", "g", "eyeliner", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Eyeliner", "Gel Eyeliner", "Perfectly Defined", "Chocolate Truffle", "Waterproof"],
     ("Bobbi Brown Perfectly Defined Gel Eyeliner – Chocolate Truffle",
      "Shop Bobbi Brown Perfectly Defined Gel Eyeliner in Chocolate Truffle, a rich brown twist-up gel pencil with up to 12 hours of waterproof wear."),
     "Soft, precise definition in a rich brown – a gel-based pencil that glides on and stays put.",
     "Bobbi Brown Perfectly Defined Gel Eyeliner 0.35g in Chocolate Truffle is a twist-up, gel-based eye pencil for everyone, in a rich brown shade. "
     "Its creamy, richly pigmented formula glides close to the lash line for precise lining, then sets for up to 12 hours of waterproof, non-flaking wear. "
     "A sharpener built into the end cap keeps the tip fine, so you can go from a subtle lash-line definition to a bolder line with one pencil. "
     "Brown is a softer alternative to black that suits everyday make-up and warm, natural looks.",
     [feats("Gel-based twist-up pencil with rich pigment",
            "Up to 12 hours of waterproof, non-flaking wear",
            "Built-in sharpener in the end cap",
            "Free from parabens, phthalates, sulphates and gluten"),
      how("Twist up a little of the pencil.",
          "Apply as close to the lash line as possible, lining the whole lid or just the outer corners.",
          "Remove the end cap to use the built-in sharpener whenever you need a finer point.")],
     [("Brand", BB), ("Product Name", "Perfectly Defined Gel Eyeliner"), ("Shade", "Chocolate Truffle (rich brown)"),
      ("Weight", "0.35g"), ("Gender", "Unisex"), ("Finish", "Gel, waterproof"),
      ("Best For", "Everyday definition and long days out, all year round")],
     [("Precise but easy", "the gel texture glides on smoothly for a clean, defined line."),
      ("Long-wearing", "waterproof, non-flaking wear for up to 12 hours."),
      ("Softer than black", "a rich chocolate brown that defines without looking harsh."),
      ("Always sharp", "the built-in sharpener keeps the tip neat for detailed lining.")],
     [("Is Perfectly Defined Gel Eyeliner waterproof?", "Yes. It is designed for up to 12 hours of waterproof, non-flaking wear."),
      ("Is Chocolate Truffle a good everyday shade?", "Yes. It is a rich brown that gives softer definition than black, so it suits natural daytime looks as well as smoky evening eyes."),
      ("Does it need a separate sharpener?", "No. There is a sharpener built into the end cap, so you can keep a fine tip wherever you are.")],
     "needs-review",
     "NEEDS REVIEW – UPC 0716170132273 only seen in Tira Beauty image file names (no labelled barcode); shade number: supplier '02', Ulta '#1' – number left out of title; discontinued at John Lewis/Lyko/brand UK – check stock/pack. "
     "0.35g = Lyko + Tira + Ulta (John Lewis '3.5g' typo). Gel pencil, rich pigment = Ulta, Lyko, Sephora India, Bluemercury; 12h waterproof = Ulta + Sephora India + Bluemercury; non-flaking = Ulta + Bluemercury; free-from list = Ulta, Lyko, Sephora India; sharpener in cap = 4 sources. "
     "'Rich brown' single source (Sephora India). How to use = Ulta + Sephora India. Not 'smudge-proof'. Unisex = supplier.")

# ---------------------------------------------------------------- 9 Yardley Lily of the Valley Fragrance Mist 200ml
item("Bath & Body", "5060322953922", "Yardley Lily of the Valley Fragrance Mist 200ml", YL, "Women", "15.99", 4,
     "Body Mist", "200", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral"], "fragrance": ["Floral", "Fresh"]},
     [YL, "Women", "Bath & Body", "Body Mist", "Lily of the Valley", "Floral", "Vegan"],
     ("Yardley Lily of the Valley Fragrance Mist 200ml – Women's Body Mist",
      "Shop Yardley Lily of the Valley Fragrance Mist 200ml for women: a vegan moisturising body mist of pear, lily and freesia. Free UK delivery over £40."),
     "A soft cloud of white flowers – fresh pear, delicate lily of the valley and freesia over gentle musk.",
     "Yardley Lily of the Valley Fragrance Mist 200ml is a moisturising perfumed body mist for women, carrying one of Yardley's best-loved floral scents. "
     "It opens with a fresh pear accord, then blooms into a heart of dewy lily of the valley brightened with freesia, settling into a soft, musky base. "
     "The light, all-over mist is enriched with glycerin and sweet almond to leave skin feeling cared for, and it is vegan and cruelty-free. "
     "A generous 200ml bottle makes it easy to refresh your scent after a shower or throughout the day.",
     [("Fragrance Notes", kd([("Top", "Pear"), ("Heart", "Lily of the Valley, Freesia"), ("Base", "Musk")])),
      feats("Moisturising perfumed body mist",
            "With glycerin and sweet almond",
            "Vegan and cruelty-free",
            "Large 200ml spray bottle"),
      how("Spritz all over the body after a shower or bath.",
          "Reapply through the day whenever you want a fresh lift of fragrance.")],
     [("Brand", YL), ("Product Name", "Lily of the Valley Fragrance Mist"), ("Product Type", "Moisturising body mist"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral"),
      ("Best For", "Everyday freshness, warm days, spring and summer")],
     [("Light and refreshing", "an airy floral mist you can spritz generously."),
      ("Kind to skin", "glycerin and sweet almond help skin feel soft as you scent it."),
      ("Classic Yardley floral", "delicate lily of the valley from a heritage British house."),
      ("Big bottle, small price", "200ml of all-over fragrance for everyday use.")],
     [("What does it smell like?", "Fresh, dewy and gently sweet – like a posy of tiny white bell flowers with a hint of pear, finishing soft and clean with musk."),
      ("How is a body mist different from perfume?", "A body mist is lighter and made to be sprayed all over and reapplied freely, so it gives a softer, more casual scent than an eau de toilette."),
      ("Is it vegan?", "Yes. Yardley describes this mist as vegan and cruelty-free.")],
     "done",
     "EAN 5060322953922 = Superdrug ('Yardley Lily Moisturising Body Mist for Women 200ml') + eBay catalogue (2-pack). Moisturising body mist 200ml = brand + Superdrug + eBay + Cosmetify. Pear / lily + freesia / musk = brand (+ Superdrug title pear, freesia). "
     "Vegan + cruelty-free = brand + eBay. Glycerin + sweet almond = brand + Superdrug INCI; vitamin E not in Superdrug INCI – not claimed. 97% natural / recycled plastic single-source – not used. How to use = Cosmetify + Superdrug. Women = supplier.")

# ---------------------------------------------------------------- 10 Yardley Lily of the Valley Hand Cream 75ml
item("Bath & Body", "5056179307759", "Yardley Lily of the Valley Hand Cream 75ml", YL, "Unisex", "14.49", 5,
     "Hand Cream", "75", "ml", "hand-cream", GPC["skin-care"], {},
     [YL, "Unisex", "Bath & Body", "Hand Cream", "Lily of the Valley", "Moisturising", "Shea Butter", "Nail Care"],
     ("Yardley Lily of the Valley Hand Cream 75ml – Nourishing Hand & Nail",
      "Shop Yardley Lily of the Valley Hand Cream 75ml. A fast-absorbing, non-greasy hand cream with shea butter and moringa oil. Free UK delivery over £40."),
     "Soft hands and cared-for nails – a quick-absorbing cream with shea butter and a delicate lily of the valley scent.",
     "Yardley Lily of the Valley Hand Cream 75ml is a nourishing hand and nail cream, lightly scented with Yardley's classic Lily of the Valley. "
     "Shea butter, sunflower oil and moringa oil moisturise dry hands, with glycerin and panthenol to help them feel soft and comfortable, and lily extract in the formula. "
     "It absorbs quickly with no greasy feel and helps condition nails and cuticles, while leaving a soft white-floral scent of pear, lily of the valley and musk.",
     [keys(("Shea butter", "rich nourishment for dry hands."),
           ("Sunflower and moringa oils", "help soften skin and condition nails."),
           ("Glycerin and panthenol", "help hands feel moisturised and comfortable."),
           ("Lily extract", "part of the botanical formula.")),
      ("Scent", "<p>A light white floral of pear, lily of the valley and soft musk.</p>"),
      how("Smooth onto clean, dry hands as often as needed through the day.",
          "Massage in until absorbed, paying attention to nails and cuticles.")],
     [("Brand", YL), ("Product Name", "Lily of the Valley Hand Cream"), ("Product Type", "Nourishing hand and nail cream"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry hands"),
      ("Best For", "Everyday use, cold weather and keeping in a bag or by the sink")],
     [("No greasy hands", "absorbs fast, so you can get straight back to your phone or keyboard."),
      ("Hands and nails together", "nourishing oils help condition nails and cuticles too."),
      ("Gentle floral scent", "a soft, classic lily of the valley that is never overpowering."),
      ("Handy little treat", "a 75ml tube that is ideal for stockings and thank-you gifts.")],
     [("Is it greasy?", "No. It is designed to absorb quickly and leave hands soft without a greasy finish."),
      ("Will it help dry winter hands?", "Yes – shea butter and nourishing sunflower and moringa oils help moisturise dry hands. Reapply as often as you need."),
      ("Does it smell strongly?", "No, the scent is light – a delicate lily of the valley with pear and musk that fades softly on the skin.")],
     "done",
     "EAN 5056179307759 = Superdrug only ('Yardley London Lily of the Valley Hand Cream For Women 75ml'); 75ml also BeautyBase + Cosmetify. Shea, sunflower, moringa, lily extract = Superdrug + BeautyBase (glycerin, panthenol = Superdrug INCI). Fast-absorbing, non-greasy, nails = Superdrug + Cosmetify + BeautyBase. "
     "Scent pear / lily / musk = Superdrug + BeautyBase. Vegan / 95% natural single-source – not used. How to use generic (no source gives directions). Unisex = supplier (Superdrug titles it 'For Women').")

write_outputs()
