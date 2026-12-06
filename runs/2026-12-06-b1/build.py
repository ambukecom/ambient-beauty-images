import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# 1 DKNY Be Delicious Ice Pop Citrus Splash EDP 50ml
t = "DKNY Be Delicious Ice Pop Citrus Splash Eau de Parfum 50ml"
FS("0085715952424", "DKNY", t, "Women", "50", "25.49", 5,
   [("Top", "Grapefruit, Peach Sorbet, Blackcurrant Bud"), ("Heart", "Peony, Freesia, Gentian"),
    ("Base", "Sandalwood, Musk, Amber, Benzoin, Juniper Berry")],
   "Fruity · Floral · Citrus", "Sunny days, holidays and casual daytime wear; spring and summer",
   "A zingy, ice-lolly bright fruity floral of tangy grapefruit and sweet peach sorbet over soft peony.",
   "DKNY Be Delicious Ice Pop Citrus Splash Eau de Parfum 50ml is a limited-edition women's fragrance from the 2025 Be Delicious Ice Pop collection. True to its name, it opens like a frozen summer treat: sharp grapefruit and juicy peach sorbet with a tart edge of blackcurrant bud. As it settles, a fresh floral heart of peony, freesia and gentian comes through, and the scent dries down to a warm, sunny base of sandalwood, amber and musk, lifted by a hint of juniper.",
   [("Summer in a bottle", "a cheerful citrus-and-peach opening that feels instantly refreshing on a warm day."),
    ("Playful, not sugary", "the sorbet sweetness is balanced by grapefruit and juniper, so it stays light and bright."),
    ("Limited edition", "part of the colourful Ice Pop trio – a fun one to collect or gift while it lasts."),
    ("Handbag-friendly size", "the 50ml bottle is easy to carry for top-ups on holiday or a day out.")],
   [("What does Citrus Splash smell like?", "Like a citrus ice lolly on a hot afternoon: zesty grapefruit and creamy peach first, then fresh petals, finishing soft and warm with sandalwood and amber."),
    ("Is it very sweet?", "It is fruity and playful rather than heavy. The grapefruit and blackcurrant keep the peach sorbet crisp, so it reads as fresh and sunny more than sugary."),
    ("When is the best time to wear it?", "It shines in spring and summer – daytime, weekends, festivals and holidays – whenever you want something light and uplifting.")],
   "Pyramid agreed by Interparfums (licensee page) and Parfumo; FragranceNet and NST short lists match. 2025 limited edition, Interparfums. EDP 50ml confirmed (FragranceNet, NST). EAN 0085715952424 not found on any web page (085715 = Interparfums prefix) – check box barcode. Women." + AW,
   "DKNY Be Delicious Ice Pop Citrus Splash EDP 50ml – Women's Fruity",
   "Shop DKNY Be Delicious Ice Pop Citrus Splash 50ml Eau de Parfum for women. A sunny fruity floral of grapefruit, peach sorbet, peony and sandalwood.",
   ["Fruity", "Floral", "Citrus"], ["Fruity", "Citrus", "Floral"], "Be Delicious Ice Pop Citrus Splash", **EDP)

# 2 DKNY Be Delicious Orchard St EDP 50ml
t = "DKNY Be Delicious Orchard St Eau de Parfum 50ml"
FS("0085715950420", "DKNY", t, "Women", "50", "26.49", 5,
   [("Top", "Pink Lady Apple, Pink Grapefruit, Blackcurrant, Pink Pepper"),
    ("Heart", "Jasmine Sambac, Orris, Black Raspberry, Pomegranate"),
    ("Base", "Leather, Cedarwood, Amber Woods")],
   "Fruity · Floral · Woody", "Daytime, city wear and evenings out; all year, especially spring",
   "A bold, juicy fruity floral of crisp Pink Lady apple and pink pepper on a creamy cedar and soft leather base.",
   "DKNY Be Delicious Orchard St Eau de Parfum 50ml is a women's fragrance inspired by the streets of New York's Lower East Side, created in 2023 by perfumer Natasha Côté. It opens with a crunchy bite of Pink Lady apple and pink grapefruit, given a spicy kick by pink pepper and blackcurrant. The heart blooms with jasmine sambac and powdery orris, juiced up with black raspberry and pomegranate, before the scent dries down to a smooth base of cedarwood, amber woods and a touch of soft leather that gives it a cool, urban edge.",
   [("Energy in a spray", "the apple, grapefruit and pink pepper opening feels lively and upbeat from the first spritz."),
    ("A grown-up twist", "soft leather and cedarwood in the base make it more interesting than a simple fruity scent."),
    ("Street-art bottle", "the iconic Be Delicious apple in hot pink with a neon graffiti-style print."),
    ("Easy to gift", "a fun, fashionable choice for anyone who loves the Be Delicious family.")],
   [("What does Orchard St smell like?", "Fresh-cut apple and pink grapefruit with a peppery sparkle, a jasmine and berry heart, then a creamy cedar and soft leather finish – sweet, fresh and a little edgy."),
    ("How is it different from the original Be Delicious?", "The original is a cool green apple and cucumber scent. Orchard St uses pink apple, berries and pink pepper and adds a leather and cedar base, so it feels juicier and more urban."),
    ("Is it suitable for evenings?", "Yes. It is bright enough for daytime, but the jasmine, amber woods and leather give it enough depth for dinners and nights out.")],
   "EAN 0085715950420 matched on The Perfume Shop (50ml EDP; key notes Pink Lady apple / jasmine / cedarwood). Full pyramid agreed by Parfumo and Drug Store News (brand launch copy). 2023, perfumer Natasha Côté (IFF) – Parfumo + Drug Store News. Bottle: hot pink apple with neon graffiti print (Drug Store News). Women." + AW,
   "DKNY Be Delicious Orchard St Eau de Parfum 50ml – Women's Fruity",
   "Shop DKNY Be Delicious Orchard St 50ml Eau de Parfum for women. A juicy fruity floral with Pink Lady apple, pink pepper, jasmine, cedar and leather.",
   ["Fruity", "Floral", "Woody"], ["Fruity", "Floral", "Jasmine", "Woody"], "Be Delicious Orchard St", **EDP)

# 3 DKNY Be 100% Delicious EDP 100ml
t = "DKNY Be 100% Delicious Eau de Parfum 100ml"
FS("0022548155073", "DKNY", t, "Women", "100", "28.99", 5,
   [("Top", "Pear, Pistachio, Mandarin, Blackcurrant Bud"), ("Heart", "Magnolia, Orange Blossom, Rose Water"),
    ("Base", "Blond Woods, Sandalwood, Tonka Bean")],
   "Fruity · Floral · Woody", "Everyday wear, office and weekends; spring and summer, worn all year",
   "A soft, juicy fruity floral of pear and pistachio sorbet melting into orange blossom and creamy sandalwood.",
   "DKNY Be 100% Delicious Eau de Parfum 100ml is a women's fragrance launched in 2021 as a fresh take on the Be Delicious family. It opens with a cool, sorbet-like mix of pear, pistachio, mandarin and blackcurrant bud. The heart turns gently floral with magnolia, orange blossom and rose water, and the scent dries down to a smooth, comforting base of blond woods, sandalwood and tonka bean. DKNY highlights responsibly sourced blackcurrant, orange flower and sandalwood as its key ingredients.",
   [("Fresh but cosy", "a light, fruity opening that settles into a creamy, woody skin scent."),
    ("Thoughtfully made", "DKNY highlights responsibly sourced blackcurrant, orange flower and sandalwood, with a recyclable FSC-certified carton."),
    ("Signature apple bottle", "the much-loved apple shape with a metallic top and an apple-core spray button."),
    ("Great value size", "the 100ml bottle is ideal if this is your everyday scent.")],
   [("What does Be 100% Delicious smell like?", "Juicy pear and a nutty pistachio sorbet at first, softening into orange blossom and magnolia, then a warm, creamy finish of sandalwood and tonka."),
    ("Is it a strong fragrance?", "It is a soft, close-to-the-skin Eau de Parfum rather than a loud one, which makes it easy to wear every day and to layer."),
    ("Is it a good gift?", "Yes – it is a gentle, crowd-pleasing fruity floral in the recognisable Be Delicious apple bottle, a safe choice for someone who likes fresh, feminine scents.")],
   "Pyramid agreed by Beauty Bay and NST (brand note list); Scentadvice same groups. Family fruity floral (Beauty Bay, Escentual). 2021 (NST, Scentadvice). Bottle + FSC carton per Escentual. EAN 0022548155073 not found online: UK/EU retailers list this 100ml EDP as 0085715950055 (Interparfums code); 022548 is probably the older Estée Lauder-era barcode – check box. Superdrug page notes (green apple/bergamot/musk) ignored as templated. Women." + AW,
   "DKNY Be 100% Delicious Eau de Parfum 100ml – Women's Fruity Floral",
   "Shop DKNY Be 100% Delicious 100ml Eau de Parfum for women. A soft, juicy fruity floral of pear, pistachio, orange blossom and creamy sandalwood.",
   ["Fruity", "Floral", "Woody"], ["Fruity", "Floral", "Sandalwood"], "Be 100% Delicious", **EDP)

# 4 DKNY Energizing EDT 100ml (DKNY Women Energizing, 2011)
t = "DKNY Energizing Eau de Toilette 100ml"
FS("0022548230930", "DKNY", t, "Women", "100", "31.99", 5,
   [("Top", "Blood Orange, Vodka"), ("Heart", "Orchid, Narcissus"), ("Base", "White Birch, Tulip Wood")],
   "Citrus · Floral · Fresh", "Daytime, office and everyday wear; spring and summer",
   "A crisp, urban citrus floral with a zing of blood orange and chilled vodka over clean white birch.",
   "DKNY Energizing Eau de Toilette 100ml is the 2011 version of the original DKNY Women fragrance, made to capture the buzz of New York. It opens bright and cool with blood orange and a chilled vodka accord, a fresh, almost effervescent start. The heart is a sheer floral of orchid and narcissus, and it dries down to a clean, transparent base of white birch and tulip wood. The name says it all: it is designed to feel uplifting and wide awake rather than heavy or sweet.",
   [("Wake-up freshness", "the blood orange and vodka opening is a genuine pick-me-up first thing in the morning."),
    ("Office-friendly", "a light, clean Eau de Toilette that never overwhelms a room."),
    ("Effortless all day", "easy to reapply, so you can refresh it after lunch or before going out."),
    ("Big 100ml bottle", "plenty for daily spraying through spring and summer.")],
   [("What does DKNY Energizing smell like?", "Like a cool glass of something citrusy in the city: tangy blood orange and a crisp vodka note, soft florals in the middle, then a clean, sheer woody finish."),
    ("Is it the same as DKNY Women?", "It is the 2011 'Energizing' edition of DKNY Women, sometimes sold simply as DKNY Women Eau de Toilette. DKNY Energizing Eau de Parfum is a separate, more concentrated version."),
    ("Is it good for hot weather?", "Very. Its citrus top and transparent woods stay fresh and airy in warm weather, which makes it a natural spring and summer choice.")],
   "EAN 0022548230930 matched on The Perfume Spot (DKNY Energizing EDT 3.4oz women) and 99perfume (DKNY Women Energising EDT 100ml). Notes: all sources agree on blood orange, vodka, orchid, narcissus, white birch, tulip wood (Perfume Spot + Notino.ie tiers; Very key notes). Water lily left out (Notino gives lotus instead). Family citrus floral (Very). 2011 (Parfumo, NST). Very now sells it under Interparfums EAN 0085715950284. Not a duplicate of store's DKNY Energizing EDP (different EAN/concentration). Women." + AW,
   "DKNY Energizing Eau de Toilette 100ml – Women's Citrus Floral",
   "Shop DKNY Energizing 100ml Eau de Toilette for women. A fresh, urban citrus floral with zesty blood orange, chilled vodka, orchid and white birch.",
   ["Citrus", "Floral", "Fresh"], ["Citrus", "Floral", "Fresh"], "Energizing", **EDT)

# 5 DKNY Mini Gift Set 2 x 7ml Be Delicious EDP + 2 x 7ml 24/7 EDP
t = "DKNY Be Delicious & 24/7 Eau de Parfum Mini Gift Set 4 x 7ml"
FS("0085715962195", "DKNY", t, "Women", "7", "32.49", 5,
   [("Be Delicious – Top", "Apple, Cucumber, Grapefruit"), ("Be Delicious – Heart", "Magnolia, Violet, Rose"),
    ("Be Delicious – Base", "Sandalwood, White Amber"),
    ("DKNY 24/7 – Top", "Pink Pepper, Rhubarb, Quince"), ("DKNY 24/7 – Heart", "Rose, Jasmine Sambac, Tuberose"),
    ("DKNY 24/7 – Base", "Cedarwood, Sandalwood, Musk, Ambrox")],
   "Fruity · Floral · Woody", "Travel, handbag top-ups and gifting; all year",
   "Two DKNY favourites in miniature: the crisp green apple of Be Delicious and the rosy, woody glow of DKNY 24/7.",
   "The DKNY Be Delicious & 24/7 Eau de Parfum Mini Gift Set 4 x 7ml is a women's fragrance collection with two 7ml bottles of Be Delicious and two 7ml bottles of DKNY 24/7. Be Delicious, the 2004 classic, opens with a cool bite of apple, cucumber and grapefruit, softens into magnolia, violet and rose and dries down to sandalwood and white amber. DKNY 24/7, launched in 2024, starts with a sparkle of pink pepper, rhubarb and quince, blooms into rose, jasmine sambac and tuberose, and settles on cedarwood, sandalwood, musk and ambrox. One is fresh and fruity, the other warmer and more floral-woody, so there is a scent for day and one for evening.",
   [("Two moods in one box", "fresh, fruity Be Delicious for daytime and the richer floral-woody DKNY 24/7 for evenings."),
    ("Made for travel", "four 7ml minis slip into a handbag, gym bag or wash bag with ease."),
    ("Try before the full size", "a lovely way to discover which DKNY scent suits you best."),
    ("Stocking-filler ready", "a neat, giftable set for Christmas, birthdays or Secret Santa.")],
   [("What's in the DKNY mini gift set?", "Four 7ml Eau de Parfum minis: two of DKNY Be Delicious and two of DKNY 24/7, 28ml in total."),
    ("How are the two fragrances different?", "Be Delicious is crisp and fresh – green apple, cucumber and grapefruit with soft florals. DKNY 24/7 is warmer and more sophisticated – pink pepper and rhubarb, then rose, jasmine and tuberose on cedar, sandalwood and musk."),
    ("Is it a good gift?", "Yes. It lets her try two of DKNY's best-known scents in travel sizes, which makes it a thoughtful present or stocking filler for anyone who loves the brand.")],
   "needs-review: set contents (2 x Be Delicious EDP 7ml + 2 x DKNY 24/7 EDP 7ml) confirmed by only one real source – Scentsational (85715962195 appears in its page metadata); Cosmetify resells the same listing. A different DKNY 4x7ml coffret exists (Be/Extra/Golden/100% Delicious, Helgoland no. 85715952196) – check the box. Be Delicious version assumed original (not named on source pages). Be Delicious pyramid: The Perfume Shop + Next agree (Parfumo swaps magnolia/apple tiers). DKNY 24/7 pyramid: Parfumo + Lookfantastic agree (Escentual supports); 2024. Women." + AW,
   "DKNY Be Delicious & 24/7 Eau de Parfum Mini Set 4 x 7ml – Women's Gift",
   "Shop the DKNY mini gift set: 2 x 7ml Be Delicious and 2 x 7ml DKNY 24/7 Eau de Parfum for women. Fresh apple meets rose, jasmine and cedarwood.",
   ["Fruity", "Floral", "Woody"], ["Fruity", "Floral", "Rose", "Woody"], "Be Delicious & DKNY 24/7 Mini Gift Set",
   volume="4 x 7ml (2 x Be Delicious EDP, 2 x DKNY 24/7 EDP)", status="needs-review", **EDP,
   extra_blocks=[("What's Inside", ul(["DKNY Be Delicious Eau de Parfum 7ml x 2", "DKNY 24/7 Eau de Parfum 7ml x 2"]))])

# 6 DKNY Nectar Love EDP 50ml
t = "DKNY Nectar Love Eau de Parfum 50ml"
FS("0022548386910", "DKNY", t, "Women", "50", "34.49", 5,
   [("Top", "Freesia, Mandarin, Grapefruit"), ("Heart", "Jasmine, Mirabelle Plum, Lily of the Valley"),
    ("Base", "Beeswax, Vanilla, Musk, Neroli, Cedarwood")],
   "Floral · Fruity · Gourmand", "Daytime and date nights; spring and summer, cosy enough for autumn",
   "A honey-sweet floral of sunny freesia and mirabelle plum melting into golden beeswax and vanilla.",
   "DKNY Nectar Love Eau de Parfum 50ml is a women's fragrance launched in 2017, inspired by a bee's attraction to a flower in full bloom. It opens bright and sunny with yellow freesia, mandarin and grapefruit. The heart is a soft, juicy bouquet of jasmine, lily of the valley and mirabelle plum, and the scent dries down to a warm, honeyed base of beeswax, vanilla and musk, with neroli and cedarwood keeping it light. The 'nectar' of the name comes through in that golden, honeycomb-like finish.",
   [("Golden and glowing", "the honey-like beeswax and vanilla base feels warm and comforting on skin."),
    ("Sweet but fresh", "citrus and freesia on top stop the honeyed notes from feeling heavy."),
    ("Romantic mood", "a soft, feminine scent that suits brunches, dates and special days."),
    ("Charming gift", "a sunny, joyful fragrance that is easy to love.")],
   [("What does Nectar Love smell like?", "Like a sunny garden with bees at work: bright freesia and citrus, a juicy plum and jasmine heart, then a warm, honeycomb sweetness of beeswax and vanilla."),
    ("Is Nectar Love a gourmand?", "Partly. It is a floral fruity scent at heart, but the beeswax and vanilla base gives it a gourmand, honeyed sweetness."),
    ("When should I wear it?", "It is lovely on warm spring and summer days, and the honeyed base also makes it a cosy choice for autumn afternoons.")],
   "EAN 0022548386910 matched on The Perfume Spot (1.7oz/50ml EDP). Pyramid agreed by Parfumo and Notino UK (Escentual + Perfume Spot same tiers); nectarine (listed by some) left out. Family floral fruity gourmand (Notino, NST). 2017; bee-and-flower inspiration per Escentual. Bottle decoration not described (unconfirmed). Women." + AW,
   "DKNY Nectar Love Eau de Parfum 50ml – Women's Floral Fruity Gourmand",
   "Shop DKNY Nectar Love 50ml Eau de Parfum for women. A honey-sweet floral fruity scent with freesia, mirabelle plum, jasmine, beeswax and vanilla.",
   ["Floral", "Fruity", "Gourmand"], ["Floral", "Fruity", "Vanilla"], "Nectar Love", **EDP)

# 7 Elizabeth Arden Eight Hour Cream Skin Protectant Lightly Scented 50ml
t = "Elizabeth Arden Eight Hour Cream Skin Protectant Lightly Scented 50ml"
add(cat_name="Skincare", bc="0085805132026", title=t, vendor="Elizabeth Arden", type="Skincare", gender="Women",
    cat=TAXON["body-balm"], price="22.49", cmp=None, qty=5, form="Skin Protectant Balm", size="50", unit="ml",
    gpc=GPC["skin-care"],
    tags=["Elizabeth Arden", "Women", "Skincare", "Skin Protectant", "Eight Hour", "Multi-Use Balm", "Dry Skin", "Lip Care"],
    seo=("Elizabeth Arden Eight Hour Cream Lightly Scented 50ml – Skin Balm",
         "Shop Elizabeth Arden Eight Hour Cream Skin Protectant Lightly Scented 50ml: the multi-use balm for dry lips, hands, cuticles and elbows, softly scented."),
    mf={"age-group": ["Adults"], "product-form": ["Cream"]},
    desc=std_body(
        "The cult multi-tasking balm that rescues dry lips, hands and elbows – now with a softer, lighter scent.",
        "Elizabeth Arden Eight Hour Cream Skin Protectant Lightly Scented 50ml is a women's skincare essential and the lightly scented version of the famous Eight Hour Cream, first created in 1930. It keeps the same core formula of petrolatum, lanolin, salicylic acid and vitamin E, so it calms, protects and hydrates skin for up to eight hours, but with a softer, warmer scent than the original's stronger herbal note. Use it wherever skin feels dry or rough: chapped lips, hands, cuticles, elbows, knees and feet, or as a quick highlighter on cheeks and to groom brows.",
        [("Key Ingredients", ul([
            "<strong>Petrolatum, lanolin and mineral oil:</strong> form a protective, moisture-sealing layer on dry skin",
            "<strong>Salicylic acid:</strong> part of the classic Eight Hour formula",
            "<strong>Vitamin E (tocopherol):</strong> an antioxidant that helps condition skin",
            "<strong>Castor seed and corn oil:</strong> nourishing plant oils for softness"])),
         ("How to Use", ul([
            "Smooth a little onto clean skin with your fingertips wherever it feels dry, chapped or rough.",
            "Apply as often as needed – on lips, cuticles, elbows, knees, heels and hands.",
            "Dab a touch on cheekbones for a dewy glow, or brush through brows to tame them.",
            "Avoid contact with the eyes."]))],
        [("Brand", "Elizabeth Arden"), ("Product Name", "Eight Hour Cream Skin Protectant – Lightly Scented"),
         ("Product Type", "Multi-use skin protectant balm"), ("Size", "50ml"),
         ("Skin Type", "Dry, rough or chapped skin"), ("Gender", "Women"),
         ("Best For", "Lips, cuticles, elbows, hands and feet; winter and travel")],
        [("One balm, many jobs", "lips, cuticles, elbows, heels, windburned cheeks and brows – one tube covers it all."),
         ("A gentler scent", "the same trusted formula as the original, with a softer, warmer fragrance."),
         ("Winter rescue", "a rich, protective layer for skin battered by cold wind and central heating."),
         ("A classic gift", "a beauty icon since 1930 that makes a reliable stocking filler.")],
        [("How is the lightly scented version different from the original?", "The core formula is the same, but the scent is softer and warmer. The original Eight Hour Cream has a stronger herbal fragrance."),
         ("Is it fragrance-free?", "No. It is lightly scented, not fragrance-free, so if you need an unscented balm look for a fragrance-free formula instead."),
         ("Can I use it on my lips and face?", "Yes. It is made to soothe chapped lips and dry patches, and many people use a small amount on cheekbones for a glow or to set brows. Keep it away from the eyes.")]),
    note="EAN 085805132026 matched on Elizabeth Arden UK (SKU A0139212) and Shoppers Drug Mart. Uses, 'up to eight hours' claim and core ingredients agreed by EA UK, Boots, Sephora, Escentual, M&S. INCI differs between EA UK and Sephora/Escentual (possible reformulation) – only shared core ingredients listed. Some pages wrongly say 'fragrance free' – it is scented. 'All skin types incl. sensitive' is EA UK only – not used. Not a duplicate of the store's original Eight Hour Cream 50ml (EAN 085805425234). Supplier gender Women (product is unisex in practice)." + AW)

# 8 Clarins Hand & Nail Treatment Cream 100ml (supplier Makeup tab; listed as Skincare)
t = "Clarins Hand & Nail Treatment Cream 100ml"
add(cat_name="Skincare", bc="3380810469585", title=t, vendor="Clarins", type="Skincare", gender="Women",
    cat=TAXON["hand-cream"], price="24.99", cmp=None, qty=5, form="Hand Cream", size="100", unit="ml",
    gpc=GPC["skin-care"],
    tags=["Clarins", "Women", "Skincare", "Hand Cream", "Nail Care", "Shea Butter", "Dry Hands"],
    seo=("Clarins Hand & Nail Treatment Cream 100ml – Nourishing Hand Cream",
         "Shop Clarins Hand & Nail Treatment Cream 100ml. A non-sticky hand cream with shea butter and sesame oil that softens hands and strengthens nails."),
    mf={"age-group": ["Adults"], "product-form": ["Cream"]},
    desc=std_body(
        "A silky, fast-absorbing hand cream that softens dry hands and helps strengthen nails.",
        "Clarins Hand & Nail Treatment Cream 100ml is a nourishing women's hand cream that cares for skin and nails at the same time. Shea butter, sesame seed oil and baobab seed oil soften and hydrate hands left dry by cold weather, sun or hard water, while Japanese mulberry extract helps reduce the look of dark spots. It spreads easily and absorbs quickly without a sticky feel, so you can apply it throughout the day and get straight back to what you were doing.",
        [("Key Ingredients", ul([
            "<strong>Shea butter:</strong> rich nourishment for dry, rough hands",
            "<strong>Sesame seed oil:</strong> helps soothe and soften skin",
            "<strong>Baobab seed oil:</strong> helps keep hands supple",
            "<strong>Japanese mulberry root extract:</strong> helps diminish the look of dark spots"])),
         ("How to Use", ul([
            "Apply morning and throughout the day, whenever hands feel dry.",
            "Massage from the fingertips to the wrist until absorbed.",
            "Work a little extra into the cuticles and around the nails."]))],
        [("Brand", "Clarins"), ("Product Name", "Hand & Nail Treatment Cream"), ("Product Type", "Hand and nail cream"),
         ("Size", "100ml"), ("Skin Type", "All skin types – normal, dry, combination and oily"), ("Gender", "Women"),
         ("Best For", "Daily hand care, winter and after hand-washing")],
        [("Hands and nails together", "softens skin while helping to strengthen and condition nails."),
         ("No greasy hands", "a light, non-sticky texture that absorbs in moments – easy to use at your desk."),
         ("Everyday protection", "helps protect against chapping from cold, sun and hard water."),
         ("Generous 100ml tube", "a larger size for keeping by the sink or sharing at home.")],
        [("Is it greasy?", "No. Clarins describes it as non-sticky and quick to absorb, so you can use your phone or keyboard straight after applying."),
         ("Will it help weak or brittle nails?", "It is designed to strengthen and condition nails as well as hands. Massaging it into the cuticles and nail beds daily gives the best results."),
         ("Does it have a scent?", "Yes, it contains fragrance, so it is lightly scented rather than fragrance-free.")]),
    note="Supplier lists it in the Makeup Clean Variant tab; listed here as Skincare (hand cream, category Hand Creams). EAN 3380810469585 matched on Superdrug. Key ingredients, claims and skin types agreed by Clarins UK and Boots. How to use: Boots (fingertips to wrist) + Clarins (morning and through the day). Contains parfum (Clarins INCI); scent character not described – kept general. Women." + AW)

# 9 Adidas Adipure for Men Deodorant Spray 150ml
t = "Adidas Adipure for Men Deodorant Spray 150ml"
add(cat_name="Bath & Body", bc="3614223736003", title=t, vendor="Adidas", type="Bath & Body", gender="Men",
    cat=TAXON["deodorant"], price="13.49", cmp=None, qty=2, form="Deodorant Spray", size="150", unit="ml",
    gpc=GPC["personal-care"],
    tags=["Adidas", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Aluminium Free", "Alcohol Free", "48h Protection"],
    seo=("Adidas Adipure for Men Deodorant Spray 150ml – Aluminium-Free",
         "Shop Adidas Adipure for Men Deodorant Spray 150ml. An aluminium- and alcohol-free deodorant with 48h protection and a citrus, lavender and wood scent."),
    mf={"age-group": ["Adults"]},
    desc=std_body(
        "A gentle, aluminium-free men's deodorant with a clean scent of citrus zest and lavender over warm woods.",
        "Adidas Adipure for Men Deodorant Spray 150ml is a men's deodorant made without aluminium salts or alcohol, for 48-hour odour protection that is kind to skin and lets it breathe. Its Cotton-Tech complex helps absorb moisture, and the scent is fresh and uncomplicated: a burst of citrus zest and aromatic lavender over a warm, woody base. It is a simple everyday choice for the gym bag, the office or the bathroom shelf.",
        [("Key Features", ul([
            "<strong>0% aluminium salts:</strong> a deodorant rather than an anti-perspirant",
            "<strong>Alcohol-free:</strong> a gentler formula for daily use",
            "<strong>48-hour protection:</strong> long-lasting odour protection",
            "<strong>Cotton-Tech complex:</strong> helps absorb moisture"])),
         ("Scent", "<p>Fresh citrus zest and lavender over warm woody notes.</p>"),
         ("How to Use", ul([
            "Shake well before use.",
            "Hold the can about 15cm from clean, dry underarms and spray evenly.",
            "Let it dry before dressing. Do not spray near the face or eyes."]))],
        [("Brand", "Adidas"), ("Product Name", "Adipure for Men"), ("Product Type", "Deodorant spray (aluminium-free)"),
         ("Size", "150ml"), ("Scent", "Citrus · Lavender · Woody"), ("Gender", "Men"),
         ("Best For", "Everyday use, gym and sport; all year")],
        [("Kind to skin", "no aluminium salts and no alcohol, for a gentler daily routine."),
         ("Lasts the day", "48-hour odour protection from morning commute to evening training."),
         ("Clean, easy scent", "citrus and lavender over soft woods – fresh without being overpowering."),
         ("Gym-bag essential", "a 150ml can that is ready to go wherever you are.")],
        [("Is Adipure an anti-perspirant?", "No. It contains no aluminium salts, so it does not block sweat. It is a deodorant that protects against odour for up to 48 hours, with a Cotton-Tech complex to help absorb moisture."),
         ("What does it smell like?", "Fresh and clean: citrus zest and lavender up front over a warm, woody base."),
         ("Is it suitable for sensitive skin?", "It is formulated without aluminium salts and alcohol to be gentle, but everyone's skin is different – avoid using it on broken or irritated skin.")]),
    note="Aluminium-free + alcohol-free (Cosmetify x2, Medino 200ml), 48h (Superdrug, Cosmetify, Medino), Cotton-Tech (Cosmetify, Medino) and scent citrus zest/lavender/warm woods (Superdrug, Medino, Cosmetify) agreed by 2+ sources. How-to-use is generic aerosol guidance (no source lists it). EAN 3614223736003 not found online – Superdrug lists Adipure for Men 150ml as 3614221072530; check can barcode. Google category set to Personal Care (2915). Men." + AW)

# 10 Adidas Dynamic Pulse Deo Body Spray 150ml
t = "Adidas Dynamic Pulse Deo Body Spray 150ml"
add(cat_name="Bath & Body", bc="3616303441173", title=t, vendor="Adidas", type="Bath & Body", gender="Men",
    cat=TAXON["deodorant"], price="13.49", cmp=None, qty=5, form="Deodorant Spray", size="150", unit="ml",
    gpc=GPC["personal-care"],
    tags=["Adidas", "Men", "Bath & Body", "Deodorant", "Body Spray", "Dynamic Pulse", "Vegan", "Fresh Woody"],
    seo=("Adidas Dynamic Pulse Deo Body Spray 150ml – Men's Fresh Woody",
         "Shop Adidas Dynamic Pulse Deo Body Spray 150ml for men. A fresh, woody citrus body spray with up to 48 hours of fragrance. Vegan and stain-free."),
    mf={"age-group": ["Adults"]},
    desc=std_body(
        "An energising fresh-woody body spray with a cool citrus kick, made to keep up with an active day.",
        "Adidas Dynamic Pulse Deo Body Spray 150ml is a men's deodorant body spray that matches the upbeat Dynamic Pulse fragrance. The scent is fresh and woody with a bright citrus, aquatic edge – clean and sporty rather than heavy. Adidas promises up to 48 hours of fragrance, a vegan formula and no stains on your clothes, so you can spray and get dressed without worrying about marks on your shirt.",
        [("Key Features", ul([
            "<strong>Up to 48 hours of fragrance:</strong> long-lasting freshness",
            "<strong>Vegan formula</strong>",
            "<strong>No stains:</strong> designed not to mark clothes"])),
         ("Scent", "<p>Fresh and woody, with citrus and aquatic notes.</p>"),
         ("How to Use", ul([
            "Shake well before use.",
            "Hold about 15cm from the body and spray evenly over clean, dry skin.",
            "Allow to dry before dressing. Do not spray near the face or eyes."]))],
        [("Brand", "Adidas"), ("Product Name", "Dynamic Pulse"), ("Product Type", "Deodorant body spray"),
         ("Size", "150ml"), ("Scent", "Fresh · Woody · Citrus"), ("Gender", "Men"),
         ("Best For", "Sport, gym and everyday wear; spring and summer")],
        [("Sporty freshness", "a clean, fresh-woody scent that suits training days and busy schedules."),
         ("Long-lasting", "up to 48 hours of fragrance from a quick spray."),
         ("No marks", "a stain-free formula that is kind to your favourite tops."),
         ("Pairs with the range", "layer it with Dynamic Pulse shower gel or Eau de Toilette for a matching scent.")],
        [("What does Dynamic Pulse smell like?", "Fresh, clean and energetic – crisp citrus and a cool, watery freshness over a woody base."),
         ("Will it leave marks on my clothes?", "Adidas describes the formula as stain-free, so it is designed not to leave marks. Let it dry for a moment before getting dressed."),
         ("Can I use it after the gym?", "Yes. It is made for active days – spray it on after a shower to feel fresh again, and enjoy up to 48 hours of fragrance.")]),
    note="Fresh & woody (Lyko, Watsons product name), 48h fragrance (Lyko, Watsons; FragranceNet), vegan (Lyko, Watsons), stain-free (Lyko, Watsons) and 15cm how-to (Lyko, Watsons) agreed by 2 sources. Citrus/aquatic from Watsons + Cosmetify. 0% aluminium only Watsons (1 source) – not claimed. EAN 3616303441173 not found online – Galaxus lists Dynamic Pulse 150ml as 3616303441166; check can barcode. Google category Personal Care (2915). Men." + AW)

write_outputs()
