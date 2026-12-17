import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def feats(*x): return ("Key Features", ul(list(x)))
EA, BB, YL = "Elizabeth Arden", "Bobbi Brown", "Yardley"
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Green Tea Lotus EDT 100ml
frag(bc="0085805076450", vendor=EA, title="Elizabeth Arden Green Tea Lotus Eau de Toilette 100ml", gender="Women", size="100",
     price="18.99", qty=5,
     pyr=[("Top", "Yuzu, Cherry Blossom, Plum"), ("Heart", "Lotus, Green Tea, Osmanthus"), ("Base", "White Birch, Musk")],
     family="Floral · Fruity · Green", best_for="Daytime and relaxed weekends, spring and summer",
     hook="A calm, airy floral that feels like a quiet garden walk – tangy yuzu, watery lotus and soft green tea.",
     opening="Elizabeth Arden Green Tea Lotus Eau de Toilette 100ml is a light, serene women's fragrance from the much-loved Green Tea family, first introduced in 2008. "
             "It opens with a bright squeeze of yuzu softened by cherry blossom and juicy plum, then settles into a heart where lotus flower and osmanthus float over the brand's signature green tea. "
             "As it dries down, pale white birch and clean musk give it a soft, skin-close finish. "
             "The lotus in the name is the star of the heart: watery and gently floral rather than sweet, it gives the scent its peaceful, almost meditative mood.",
     love=[("A breath of calm", "the soft, watery character is relaxing to wear on busy days."),
           ("Easy, office-friendly freshness", "light enough to spritz generously without overpowering anyone nearby."),
           ("Part of a classic family", "a gentler, more floral take for fans of the original Green Tea."),
           ("Generous 100ml bottle", "plenty to keep on the dressing table for everyday wear.")],
     faqs=[("What does Green Tea Lotus smell like?", "Fresh and tranquil – a zing of citrus and blossom first, then a cool, watery floral heart with a hint of tea, settling into soft woods and musk."),
           ("How is it different from the original Green Tea?", "The original is brighter and more citrus-led. Green Tea Lotus is softer and more floral, with lotus, osmanthus and cherry blossom alongside the tea."),
           ("How long does it last?", "As a light eau de toilette it is made for easy, refreshing wear rather than heavy projection; many people top it up during the day, which suits its relaxed character.")],
     note="EAN 0085805076450 = eBay UK catalogue (Green Tea Lotus EDT 100ml) + tendance-parfums image file. Pyramid Fragrantica + perfume.com + Chemist Warehouse agree (Lily only Fragrantica/perfume.com – left out). Launch 2008 Fragrantica + perfume.com. Women = supplier.",
     seo_t="Elizabeth Arden Green Tea Lotus Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Elizabeth Arden Green Tea Lotus 100ml Eau de Toilette for women. A calm floral with yuzu, lotus, green tea and white birch. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Fresh"], fr=["Floral", "Fresh", "Citrus"], pname="Green Tea Lotus", **EDT)

# ---------------------------------------------------------------- 2 Green Tea Lychee Lime EDT 100ml
frag(bc="0085805248734", vendor=EA, title="Elizabeth Arden Green Tea Lychee Lime Eau de Toilette 100ml", gender="Women", size="100",
     price="20.49", qty=5,
     pyr=[("Top", "Lychee, Lime, Lemon, Bergamot"), ("Heart", "Water Lily, Magnolia, Geranium"), ("Base", "Green Tea, Lychee")],
     family="Fruity · Citrus · Floral", best_for="Sunny days, holidays and daytime wear, spring and summer",
     hook="Sparkling and sun-drenched – juicy lychee, zesty lime and a cool splash of green tea.",
     opening="Elizabeth Arden Green Tea Lychee Lime Eau de Toilette 100ml is an uplifting women's fragrance, a 2022 addition to the Green Tea collection. "
             "It bursts open with dewy lychee and lime, brightened further by lemon and bergamot for a mouth-watering, fizzy start. "
             "Water lily, magnolia and a touch of geranium give the heart a fresh, petal-soft feel, before green tea and a lingering juicy lychee note carry it into a clean, gently fruity dry-down. "
             "True to its name, lychee and lime lead from the first spray, and the lychee returns in the base so the fruit never fades away completely.",
     love=[("Instant mood-lifter", "the fizzy citrus-and-fruit opening feels like a cold drink on a hot day."),
           ("Fruity without being sugary", "green tea and water lily keep the sweetness light and refreshing."),
           ("Holiday in a bottle", "made for summer days, beach bags and spontaneous plans."),
           ("Bright, cheerful gift", "an easy present for anyone who loves fresh, fruity scents.")],
     faqs=[("What does Green Tea Lychee Lime smell like?", "Like a freshly sliced lychee squeezed with lime – juicy and zesty at first, then softly floral with water lily and magnolia, finishing clean with green tea."),
           ("Is it a good choice for summer?", "Yes. Its sparkling citrus and light, watery florals are made for warm weather, and it feels refreshing rather than heavy in the heat."),
           ("Is it very sweet?", "It is fruity rather than sugary. The lychee gives a juicy sweetness, but lime, lemon and bergamot keep it tangy and green tea keeps it fresh.")],
     note="EAN 85805248734 on Elizabeth Arden UK brand page (SKU A0130645; page sells 50/100ml, size of barcode not stated) – no second barcode page. Pyramid brand + Fragrantica + Lookfantastic + Notino agree (brand also Mate Absolute – left out). EDT 100ml = Lookfantastic + Notino. 2022 Fragrantica. Women = supplier.",
     seo_t="Elizabeth Arden Green Tea Lychee Lime Eau de Toilette 100ml – Women's",
     seo_d="Shop Elizabeth Arden Green Tea Lychee Lime 100ml Eau de Toilette for women. A sparkling fruity fragrance of lychee, lime, water lily and green tea.",
     of=["Fruity", "Citrus", "Floral"], fr=["Fruity", "Citrus", "Fresh"], pname="Green Tea Lychee Lime", **EDT)

# ---------------------------------------------------------------- 3 Green Tea Mimosa EDT 100ml
frag(bc="0085805199425", vendor=EA, title="Elizabeth Arden Green Tea Mimosa Eau de Toilette 100ml", gender="Women", size="100",
     price="19.99", qty=5,
     pyr=[("Top", "Green Tea, Citrus"), ("Heart", "Mimosa"), ("Base", "Heliotrope, Ambrette Seed")],
     family="Floral · Green · Citrus", best_for="Everyday and daytime wear, especially spring",
     hook="Sunshine-yellow and soft – fresh green tea and citrus melting into powdery mimosa.",
     opening="Elizabeth Arden Green Tea Mimosa Eau de Toilette 100ml is a light, uplifting women's fragrance, launched in 2016 as a floral twist on the original Green Tea. "
             "It opens crisp and bright, with the brand's green tea accord lifted by a burst of citrus. "
             "The heart then turns to mimosa, the fluffy yellow spring blossom, which brings a soft, slightly powdery floral warmth. "
             "Heliotrope and ambrette seed round off the dry-down with a gentle, almond-soft and musky finish, so the scent fades from fresh to cosy without ever feeling heavy.",
     love=[("Spring in a spritz", "mimosa gives it the cheerful, golden feel of the first warm days of the year."),
           ("Fresh meets soft", "zesty tea and citrus on top, a tender powdery floral underneath."),
           ("Easy to wear every day", "light and unfussy, ideal for work, errands and weekends."),
           ("A thoughtful little gift", "a pretty choice for anyone who already loves the Green Tea family.")],
     faqs=[("What does Green Tea Mimosa smell like?", "Fresh and sunny at first, with green tea and citrus, then softly floral and slightly powdery as the mimosa comes through, finishing with a gentle, musky warmth."),
           ("What is mimosa in a fragrance?", "Mimosa is a fluffy yellow spring flower. In perfume it gives a soft, powdery, lightly honeyed floral note that feels warm and comforting."),
           ("When is the best time to wear it?", "It is lovely by day all year, but it really shines in spring, when its fresh, sunny florals match the season.")],
     note="EAN 0085805199425 = eBay.de catalogue (100ml EDT) + drogeria.nl URL. Pyramid Fragrantica + Fragrancenet + Lookfantastic.de agree on green tea, citrus / mimosa / heliotrope, ambrette (violet, osmanthus, musk only Lookfantastic – left out). 2016 Fragrantica + Fragrancenet. Not on UK brand site. Women = supplier.",
     seo_t="Elizabeth Arden Green Tea Mimosa Eau de Toilette 100ml – Women's",
     seo_d="Shop Elizabeth Arden Green Tea Mimosa 100ml Eau de Toilette for women. A fresh floral of green tea, citrus, mimosa and heliotrope. Free UK delivery.",
     of=["Floral", "Fresh", "Citrus"], fr=["Floral", "Fresh", "Citrus"], pname="Green Tea Mimosa", **EDT)

# ---------------------------------------------------------------- 4 Green Tea Tropical EDT 100ml
frag(bc="0085805069308", vendor=EA, title="Elizabeth Arden Green Tea Tropical Eau de Toilette 100ml", gender="Women", size="100",
     price="20.49", qty=5,
     pyr=[("Top", "Lychee, Passion Flower"), ("Heart", "Green Tea, Magnolia"), ("Base", "Tropical Fruits, Musk")],
     family="Fruity · Aromatic · Floral", best_for="Summer days, holidays and casual wear",
     hook="A juicy island escape – lychee and passion flower over green tea and sun-ripe tropical fruits.",
     opening="Elizabeth Arden Green Tea Tropical Eau de Toilette 100ml is a sweet, juicy women's fragrance from the Green Tea collection, first released in 2007. "
             "It opens with lychee and passion flower for a bright, exotic first impression, then moves into a heart of green tea and creamy magnolia that keeps it fresh and light. "
             "The dry-down brings a warm blend of tropical fruits with soft musk, so the scent stays fruity and sunny right to the end. "
             "It delivers on the 'Tropical' name by wrapping the classic green tea accord in ripe, holiday-style fruit rather than the original's crisp citrus.",
     love=[("Holiday mood any day", "the juicy, exotic fruit notes bring a feeling of sunshine even in winter."),
           ("Fresh, not heavy", "green tea and magnolia stop the fruit from becoming cloying."),
           ("Carefree everyday scent", "light enough to wear casually, from morning coffee to evening plans."),
           ("Fun to give", "a cheerful present for anyone who loves sweet, fruity fragrances.")],
     faqs=[("What does Green Tea Tropical smell like?", "Sweet and juicy – think lychee and exotic blossom first, a fresh tea-and-magnolia middle, then warm tropical fruit and soft musk on the skin."),
           ("How is it different from Green Tea Coconut Breeze?", "They are separate scents in the same family. Green Tea Tropical is built around lychee, passion flower and tropical fruits, while Coconut Breeze is a coconut-led fragrance."),
           ("Is it suitable for daytime wear?", "Yes. As a light eau de toilette with a fresh green tea heart, it is easy to wear during the day, especially in warm weather.")],
     note="EAN 0085805069308 = eBay.de catalogue (Green Tea Tropical 100ml EDT) – no second barcode page. Pyramid: lychee + passion flower top = Fragrantica + Fragrancenet + QVC (FragranceX/Lloyds/Alza say passionfruit); green tea + magnolia heart = Fragrantica + Fragrancenet + Lloyds + Alza (QVC lotus/tea); tropical fruits + musk base = 2-3 sources each. 2007 Fragrantica + FragranceX. Women = supplier.",
     seo_t="Elizabeth Arden Green Tea Tropical Eau de Toilette 100ml – Women's",
     seo_d="Shop Elizabeth Arden Green Tea Tropical 100ml Eau de Toilette for women. A juicy fruity scent with lychee, passion flower, green tea and magnolia.",
     of=["Fruity", "Aromatic", "Floral"], fr=["Fruity", "Fresh", "Floral"], pname="Green Tea Tropical", **EDT)

# ---------------------------------------------------------------- 5 Mediterranean EDP 100ml
frag(bc="0085805063665", vendor=EA, title="Elizabeth Arden Mediterranean Eau de Parfum 100ml", gender="Women", size="100",
     price="25.49", qty=5,
     pyr=[("Top", "Mandarin, Plum, Peach"), ("Heart", "Wisteria, Magnolia, Orchid"), ("Base", "Sandalwood, Musk, Amber")],
     family="Floral · Fruity · Woody", best_for="Summer evenings, holidays and special days out, spring and summer",
     hook="A sparkling floral with a sun-warmed glow – mandarin and peach, creamy magnolia and soft sandalwood.",
     opening="Elizabeth Arden Mediterranean Eau de Parfum 100ml is a modern, radiant women's fragrance inspired by the light and colour of the Mediterranean coast, launched in 2007. "
             "It opens with sparkling mandarin and luscious plum and peach, bright and fruity like a seaside terrace in the sun. "
             "The heart blossoms with wisteria, magnolia and orchid for an elegant, creamy floral bouquet, before sandalwood, musk and amber settle it into a warm, smooth dry-down. "
             "The name comes through in that mix of sunny fruit, open-air florals and warm woods, evoking long, golden Mediterranean days.",
     love=[("Sunshine you can wear", "fruity brightness and warm woods capture that holiday glow."),
           ("Grown-up and feminine", "a creamy floral heart that feels polished without being formal."),
           ("Eau de Parfum depth", "a richer concentration than a light splash, for a fuller scent on the skin."),
           ("A bottle to display", "the deep blue glass, inspired by the sea, looks beautiful on a dressing table.")],
     faqs=[("What does Mediterranean smell like?", "Bright and sunny – juicy mandarin, plum and peach first, then a soft bouquet of wisteria, magnolia and orchid, drying down to creamy sandalwood, musk and amber."),
           ("Is it a summer fragrance?", "It suits spring and summer best, especially warm evenings and holidays, though its woody, amber base also gives it enough warmth for milder autumn days."),
           ("Would it make a good gift?", "Yes. It is a well-loved, easy-to-wear floral in an eye-catching blue bottle, making it a safe and elegant choice for someone who enjoys fruity florals.")],
     note="EAN 0085805063665 = Perfumes Club UK + Argos UK (085805063665, EDP 100ml). Pyramid Fragrantica + Perfumes Club + Argos agree in all tiers (Argos origin words Sicilian/damask/Madagascar not used). 2007 Fragrantica. Blue oval bottle inspired by the sea = Perfumes Club (+ Fragrantica users). Women = supplier.",
     seo_t="Elizabeth Arden Mediterranean Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Elizabeth Arden Mediterranean 100ml Eau de Parfum for women. A sunny fruity floral with mandarin, peach, magnolia and sandalwood. Free UK delivery.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Sandalwood"], pname="Mediterranean", **EDP)

# ---------------------------------------------------------------- 6 My 5th Avenue EDP 100ml
frag(bc="0085805219741", vendor=EA, title="Elizabeth Arden My 5th Avenue Eau de Parfum 100ml", gender="Women", size="100",
     price="30.49", qty=5,
     pyr=[("Top", "Violet Leaves, Lemon, Mandarin"), ("Heart", "Lotus, Jasmine"), ("Base", "Musk, Amber Woods, Orris, Cedarwood")],
     family="Floral · Woody · Musky", best_for="Work, city days and evenings out, all year round",
     hook="Confident and sparkling – green violet leaves and citrus, luminous jasmine and a soft, woody musk.",
     opening="Elizabeth Arden My 5th Avenue Eau de Parfum 100ml is an invigorating women's floral, launched in 2018 as a celebration of ambition and limitless possibilities. "
             "It opens fresh and vivid with violet leaves, lemon and mandarin, then reveals a radiant heart of lotus and jasmine. "
             "The dry-down is smooth and modern, with musk, amber woods, orris and cedarwood giving it a polished, lasting finish. "
             "The '5th Avenue' in the name is reflected in its city-chic attitude and in the bottle, a sensual twist on a New York skyscraper.",
     love=[("Made for go-getters", "a bright, self-assured scent that suits busy days and big moments."),
           ("Fresh to refined", "sparkling green citrus softens into a sophisticated woody-musk trail."),
           ("A skyscraper-inspired bottle", "the faceted, twisting design makes it a statement on any dressing table."),
           ("Elegant gift", "a stylish present for a friend starting something new.")],
     faqs=[("What does My 5th Avenue smell like?", "Crisp and sparkling at first, with green violet leaves and citrus, then a luminous floral heart of lotus and jasmine, settling into smooth musk, woods and orris."),
           ("Is it the same as the original 5th Avenue?", "No. My 5th Avenue is a separate 2018 fragrance in the 5th Avenue family. It is fresher and greener than the 1996 original, which is a classic floral."),
           ("Can I wear it to work?", "Yes. Its fresh, clean florals and soft woody finish feel polished rather than overpowering, making it a good choice for the office as well as evenings.")],
     status="needs-review",
     note="NEEDS REVIEW: notes conflict – Fragrantica + John Lewis + Escentual agree (used); the Elizabeth Arden UK brand page lists different notes in every tier (mandarin, bergamot, lemon, exotic fruits / orange flower, jasmine, neroli, white tea / musks, cedar, osmanthus, Ambrox) while its copy mentions violet leaves – check box. "
          "EAN 85805219741 = brand page 100ml (SKU A0115075). EDP = brand + John Lewis + Escentual + Lookfantastic. Skyscraper bottle + 'ambition' copy = brand. Sold out at brand + John Lewis. Women = supplier.",
     seo_t="Elizabeth Arden My 5th Avenue Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Elizabeth Arden My 5th Avenue 100ml Eau de Parfum for women. A sparkling floral woody scent with violet leaves, jasmine, lotus and musk.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Jasmine", "Woody"], pname="My 5th Avenue", **EDP)

# ---------------------------------------------------------------- 7 Bobbi Brown Luxe Shine Intense Lipstick Red Stiletto
item("Makeup", "0716170225531", "Bobbi Brown Luxe Shine Intense Lipstick 3.4g – Red Stiletto", BB, "Unisex", "25.49", 1,
     "Lipstick", "3.4", "g", "lipstick", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lipstick", "Luxe Shine Intense", "Red Stiletto", "High Shine", "Red Lipstick"],
     ("Bobbi Brown Luxe Shine Intense Lipstick 3.4g – Red Stiletto",
      "Shop Bobbi Brown Luxe Shine Intense Lipstick in Red Stiletto: a vivid red, high-shine lipstick with hyaluronic acid and vitamin E for hydrated lips."),
     "A vivid, glossy red in one sweep – intense colour and mirror-like shine that leaves lips looking fuller.",
     "Bobbi Brown Luxe Shine Intense Lipstick 3.4g in Red Stiletto is a high-shine lipstick in a vivid red, made to sculpt the lips and deliver luminous colour in a single stroke. "
     "Its Dimensional Shine Magnifier Complex amplifies the shine for a sculpted, fuller-looking pout, while the emollient-rich formula glides on comfortably. "
     "Hyaluronic acid and vitamin E help keep lips hydrated, both instantly and over time, so a bold red never has to feel dry.",
     [keys(("Hyaluronic acid", "helps lips hold on to moisture for a smooth, comfortable feel."),
           ("Vitamin E", "a nourishing antioxidant that helps keep lips soft."),
           ("Dimensional Shine Magnifier Complex", "boosts the high-shine finish for a fuller look.")),
      how("Apply directly to the lips, starting at the centre and working outwards.",
          "For a more defined, longer-lasting look, line the lips first with a lip pencil and apply the lipstick over it.",
          "Layer a second coat for even more intense colour.")],
     [("Brand", BB), ("Product Name", "Luxe Shine Intense Lipstick"), ("Shade", "Red Stiletto – a vivid red"),
      ("Finish", "High shine"), ("Weight", "3.4g / 0.11oz"), ("Gender", "Unisex"),
      ("Best For", "Evenings, parties and festive occasions, all year round")],
     [("Show-stopping red", "Red Stiletto is a vivid, confident red that makes an instant statement."),
      ("Shine with comfort", "the emollient formula with hyaluronic acid feels hydrating, not drying."),
      ("Fuller-looking lips", "the shine-amplifying complex gives a sculpted, voluptuous effect."),
      ("A luxe little gift", "a classic red lipstick from Bobbi Brown is a treat for any make-up lover.")],
     [("What kind of red is Red Stiletto?", "It is a vivid, bright red with a luminous high-shine finish – a bold, classic red-carpet look rather than a sheer tint."),
      ("Will a high-shine red feel drying?", "It is designed not to. The emollient-rich formula with hyaluronic acid and vitamin E helps keep lips hydrated and comfortable as you wear it."),
      ("How do I make a red lipstick last longer?", "Line and fill the lips with a lip pencil first, then apply the lipstick over the top; this gives a crisper edge and helps the colour stay put.")],
     "done",
     "EAN 0716170225531 = mcgrocer.ca (Red Stiletto, citing Superdrug marketplace) + Macvice ('Red Stiletto EM47-08 / 225531 3.4g'). 3.4g = Macvice + Europacosmetica (range John Lewis + Liberty). Vivid red = Europacosmetica + Zalando (bright red); undertone not stated – none claimed. "
     "Shine complex, emollient, hydration, fuller look = John Lewis + Liberty + Macvice; hyaluronic acid + vitamin E = John Lewis + Liberty + Macvice + Europacosmetica; how to use = John Lewis + Liberty. "
     "Doubt: Zalando + Luxplus list Red Stiletto at 2.3g; shade not in John Lewis's current list (may be discontinued). Unisex = supplier.")

# ---------------------------------------------------------------- 8 Bobbi Brown Natural Brow Shaper & Hair Touch Up Clear
item("Makeup", "0716170292298", "Bobbi Brown Natural Brow Shaper & Hair Touch Up 4.2ml – Clear", BB, "Unisex", "23.49", 2,
     "Brow Gel", "4.2", "ml", "eyebrow", GPC["makeup"], {"product-form": ["Gel"]},
     [BB, "Unisex", "Makeup", "Brow Gel", "Eyebrows", "Natural Brow Shaper", "Clear", "Brow Setting Gel"],
     ("Bobbi Brown Natural Brow Shaper & Hair Touch Up 4.2ml – Clear",
      "Shop Bobbi Brown Natural Brow Shaper & Hair Touch Up in Clear: a lightweight, flexible brow gel that lifts, shapes and sets brows with no added colour."),
     "Invisible hold for brows that stay put – a light, flexible clear gel that lifts, shapes and sets in one stroke.",
     "Bobbi Brown Natural Brow Shaper & Hair Touch Up 4.2ml in Clear is a transparent brow gel for everyone, made for anyone who wants groomed, defined brows without adding any colour. "
     "The lightweight, flexible, conditioning formula lifts and shapes the hairs and sets them in place for a naturally fuller-looking brow that never feels stiff. "
     "Because it is clear, it works with every brow colour, on its own for a natural groomed look or over brow pencil or powder to lock everything in place.",
     [feats("Clear, transparent gel – adds hold and definition, not colour",
            "Lightweight, flexible, conditioning formula",
            "Lifts, shapes and sets brows for a naturally fuller look",
            "Tapered spoolie brush for precise application"),
      how("Brush lightly through the brows with upward and outward strokes.",
          "Use on its own for a natural, groomed finish.",
          "Or apply over brow pencil or powder to set the colour in place.")],
     [("Brand", BB), ("Product Name", "Natural Brow Shaper & Hair Touch Up"), ("Shade", "Clear (transparent)"),
      ("Volume", "4.2ml"), ("Gender", "Unisex"), ("Suits", "All brow colours and types"),
      ("Best For", "Everyday brow grooming, all year round")],
     [("Works for every brow", "the clear shade suits any hair colour, so there is no shade to match."),
      ("Hold without stiffness", "a flexible formula keeps brows in place while still feeling soft."),
      ("Sets your brow make-up", "brush over pencil or powder to keep your look neat all day."),
      ("Quick and easy", "a few strokes of the tapered spoolie give a polished, groomed finish.")],
     [("Does the Clear shade add any colour?", "No. Clear is a transparent gel, so it simply holds and defines your brows without changing their colour."),
      ("Can I use it over brow pencil or powder?", "Yes. Brush it over brow pencil or powder to set the colour in place and keep the hairs neat."),
      ("Will it make my brows feel crunchy?", "It is designed not to – the lightweight, flexible formula holds the hairs in shape while staying soft and natural-looking.")],
     "needs-review",
     "NEEDS REVIEW – size: supplier says 4.2ml ('& Hair Touch Up' name = older version, 0.14oz per Macy's); current Natural Brow Shaper Clear is 4.4ml (John Lewis, Ounass, Lookfantastic, brand 0.15oz) – check the pack. EAN search led to Boots + John Lewis 'Natural Brow Shaper Clear', but no page shows the barcode. "
     "Lightweight, flexible, conditioning, lifts/shapes/sets, tapered spoolie = Boots + brand site + John Lewis. Clear = transparent, any brow colour = brand + Boots + John Lewis. How to use = brand + Boots. Ingredient list not used (older formula may differ). Unisex = supplier.")

# ---------------------------------------------------------------- 9 Yardley Lily of the Valley Body Lotion 250ml
item("Bath & Body", "5060322952376", "Yardley Lily of the Valley Body Lotion 250ml", YL, "Women", "15.99", 5,
     "Body Lotion", "250", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"]},
     [YL, "Women", "Bath & Body", "Body Lotion", "Lily of the Valley", "Shea Butter", "Moisturising"],
     ("Yardley Lily of the Valley Body Lotion 250ml – Women's Body Lotion",
      "Shop Yardley Lily of the Valley Body Lotion 250ml for women. A silky, fast-absorbing lotion with shea butter and moringa oil, lily of the valley scent."),
     "Soft, delicate and comforting – a silky body lotion that leaves skin smooth and lightly scented with lily of the valley.",
     "Yardley Lily of the Valley Body Lotion 250ml is a smoothing, moisturising lotion for women, scented with Yardley's classic Lily of the Valley fragrance. "
     "Its silky, fast-absorbing texture sinks in quickly, giving rich hydration that leaves skin feeling soft, smooth and nourished. "
     "Shea butter, moringa oil, sunflower oil and vitamin E care for the skin, while the light, feminine white-floral scent of pear, lily of the valley, freesia and soft musk lingers gently afterwards.",
     [keys(("Shea butter", "a rich, creamy butter that helps soften and moisturise."),
           ("Moringa and sunflower oils", "light, nourishing plant oils that leave skin smooth."),
           ("Vitamin E", "helps keep skin feeling soft and cared for.")),
      ("Scent", ul(["A light, feminine white floral: pear, lily of the valley and freesia over a soft musk"])),
      how("Pump a little lotion into your palm and warm it between your hands.",
          "Massage into clean skin, paying extra attention to dry areas.",
          "Use daily, ideally after a bath or shower.")],
     [("Brand", YL), ("Product Name", "Lily of the Valley Body Lotion"), ("Product Type", "Body lotion"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Skin Type", "Normal to dry skin in need of softening"),
      ("Best For", "Daily after-shower care, all year round")],
     [("Silky and quick to absorb", "no sticky feel, so you can dress straight away."),
      ("Gently scented skin", "a soft lily of the valley fragrance that stays light and pretty."),
      ("Nourishing butters and oils", "shea butter, moringa oil and vitamin E help leave skin smooth."),
      ("Lovely to layer", "pair it with Yardley Lily of the Valley fragrance for a longer-lasting scent.")],
     [("What does it smell like?", "It has Yardley's classic Lily of the Valley scent – a delicate white floral with a touch of pear and freesia over soft musk, fresh rather than heavy."),
      ("Is it greasy?", "No. It has a silky, fast-absorbing texture that sinks in quickly, leaving skin soft rather than oily."),
      ("Can I wear it with Lily of the Valley perfume?", "Yes. Layering the lotion under the matching Yardley fragrance is a nice way to build the scent softly and make it feel longer-lasting.")],
     "done",
     "EAN 5060322952376 = Superdrug UK marketplace (Yardley Lily of the Valley Body Lotion 250ml); 250ml also Holland & Barrett + Cosmetify. Rich hydration / soft smooth = Superdrug; silky, fast-absorbing, nourished = Cosmetify. Shea, moringa, sunflower oil, vitamin E = Superdrug + Cosmetify. "
     "Scent pear / lily, freesia / musk = Superdrug + Cosmetify + Yardley LOTV EDT page. How to use = Superdrug only. Vegan / % natural not confirmed for this EAN – not used; anti-ageing claim single-source – not used. Women = supplier.")

# ---------------------------------------------------------------- 10 Yardley Lily of the Valley Body Spray 75ml
item("Bath & Body", "5060322952406", "Yardley Lily of the Valley Body Spray 75ml", YL, "Women", "12.99", 5,
     "Body Spray", "75", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral"], "fragrance": ["Floral", "Fresh"]},
     [YL, "Women", "Bath & Body", "Body Spray", "Lily of the Valley", "Floral", "Vegan"],
     ("Yardley Lily of the Valley Body Spray 75ml – Women's Floral Body Spray",
      "Shop Yardley Lily of the Valley Body Spray 75ml for women: a vegan deodorising spray of pear, lily of the valley and freesia. Free UK delivery over £40."),
     "A delicate white floral in a handy can – fresh pear, dewy lily of the valley and freesia over soft musk.",
     "Yardley Lily of the Valley Body Spray 75ml is a women's fragranced deodorising body spray from Yardley's Traditional Classics range. "
     "It opens with a fresh touch of pear, then blooms into the dewy, delicate lily of the valley that gives it its name, brightened with freesia. "
     "A soft musky base keeps the scent gentle and clean on the skin – a light, refreshing way to wear one of Yardley's best-loved florals all over.",
     [("Fragrance Notes", kd([("Top", "Pear"), ("Heart", "Lily of the Valley, Freesia"), ("Base", "Musk")])),
      feats("Fragranced deodorising body spray (aerosol)",
            "With lily of the valley (Convallaria majalis) extract",
            "95% naturally derived ingredients; vegan and cruelty-free (Yardley)",
            "Compact 75ml can for handbag or gym bag"),
      how("Shake the can well.", "Spray at least 15cm away from the body.",
          "For external use only. Extremely flammable aerosol: pressurised container, may burst if heated – keep away from heat, sparks and flames. Keep out of reach of children.")],
     [("Brand", YL), ("Product Name", "Lily of the Valley Body Spray"), ("Product Type", "Fragranced deodorising body spray (aerosol)"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral"),
      ("Best For", "Everyday freshness, spring and summer")],
     [("A timeless floral", "Yardley's lily of the valley is light, clean and quietly pretty."),
      ("Fresh all over", "a deodorising spray that leaves you feeling refreshed and lightly scented."),
      ("Made with care", "95% naturally derived ingredients, vegan and cruelty-free."),
      ("Perfect stocking filler", "a small, affordable treat for lovers of classic florals.")],
     [("What does Lily of the Valley smell like?", "Like a bunch of tiny white bell flowers – fresh, dewy and delicate, with a hint of pear and freesia and a soft, clean musky finish."),
      ("Is it a deodorant or a perfume?", "It is a fragranced deodorising body spray: it freshens and scents the skin all over. It is not an antiperspirant."),
      ("Is it vegan?", "Yes. Yardley says this body spray is suitable for vegans, cruelty-free and made with 95% naturally derived ingredients.")],
     "done",
     "EAN 5060322952406 = Superdrug UK marketplace (Yardley Ladies Lily body spray 75ml). Deodorising aerosol body spray = Yardley brand page + Tesco. Pear / lily, freesia / musk = Yardley (+ Superdrug pear, freesia, lily). 95% naturally derived, vegan, cruelty-free = Yardley + Tesco. "
     "Convallaria extract = Yardley + Superdrug + Tesco. How to use + aerosol warning = Yardley + Superdrug + Tesco. Tesco INCI differs slightly (possible reformulation) – no 24h claim used. Women = supplier.")

write_outputs()
