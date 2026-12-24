import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e22"

# runtime additions (reported in result.json)
TAXON["air-freshener"] = "hg-3-40-1"   # Home & Garden > Decor > Home Fragrances > Air Fresheners (taxonomy childrenOf hg-3-40)
GPC["home-fragrance"] = 592             # Google: Home & Garden > Decor > Home Fragrances (as c13)

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def how(*steps): return ("How to Use", ul(list(steps)))
EDC = dict(conc="Eau De Cologne", concl="Eau de Cologne", abbr="EDC")
RV, RI, RC = "Revlon", "Rituals", "Roberto Cavalli"

# ---------------------------------------------------------------- 1 Revlon Fire & Ice EDC 50ml
frag(bc="0309973112018", vendor=RV, title="Revlon Fire & Ice Eau de Cologne 50ml", gender="Women", size="50", price="19.99", qty=1,
     pyr=[("Top", "Orange Blossom, Tangerine, Osmanthus"), ("Heart", "Orchid, Magnolia, Tuberose, Narcissus"),
          ("Base", "Amber, Musk, Woods, Spices")],
     family="Oriental · Floral", best_for="Daytime and evenings out – spring through autumn",
     hook="A glowing, retro-glamorous oriental floral – juicy tangerine and orange blossom over magnolia and tuberose, warmed by amber and musk.",
     opening="Revlon Fire & Ice Eau de Cologne 50ml is a women's oriental floral fragrance, first launched by Revlon in 1994. "
             "It opens bright and fruity with tangerine, orange blossom and the apricot-like softness of osmanthus. "
             "The heart turns lush and feminine with orchid, magnolia, tuberose and narcissus, before the scent settles into a warm, spiced base of amber, musk and woods. "
             "The name's contrast comes through in the wear: a cool, sparkling citrus start that melts into a sultry, glowing finish. "
             "As an eau de cologne it is light enough to spritz generously and refresh through the day.",
     love=[("Fire meets ice", "a sparkling citrus-floral opening that warms into a sensual amber-musk trail."),
           ("A nineties favourite", "a nostalgic Revlon classic for anyone who remembers its glamour the first time round."),
           ("Easy, generous wear", "the light cologne strength means you can layer on a spritz whenever you want a lift."),
           ("A small treat to give", "a friendly-priced 50ml bottle that makes a fun stocking filler or add-on gift.")],
     faqs=[("Is this the women's or the men's Fire & Ice?", "This is the women's Fire & Ice Eau de Cologne – an oriental floral with citrus, white flowers and amber. Revlon also made a separate men's Fire & Ice cologne with a different, aromatic scent."),
           ("Is Fire & Ice suitable for daytime?", "Yes. Its bright tangerine and orange blossom opening and light cologne strength make it easy to wear in the daytime, while the warm amber and musk base gives it enough glow for an evening out."),
           ("How long does an eau de cologne last?", "Eau de cologne is a lighter concentration than eau de parfum, so it feels fresh and airy and is best reapplied during the day if you want the scent to stay noticeable.")],
     note="EAN 0309973112018 = Superdrug (Fire & Ice EDC 50ml Spray for Her) + OnBuy (Fire & Ice Cologne Spray 50ml). Notes = Superdrug + Healthylife AU agree (orange blossom, tangerine, osmanthus / orchid, magnolia, tuberose, narcissus / amber, musk, woods); "
          "'spices' = Healthylife + OnBuy; incense (Superdrug only) and vanilla (Healthylife only) left out. Oriental floral = Superdrug + Healthylife; 1994 = Superdrug + OnBuy. EDC = Superdrug + Chemist Warehouse + Healthylife. "
          "Parfumo/FragranceX 'Fire & Ice Cologne' pages are the separate MEN's version (different notes) – not used. "
          "Superdrug shows it no longer available online (marketplace only). No Safety Gate/recall notice seen in the sources consulted. Women = supplier + Superdrug.",
     seo_t="Revlon Fire & Ice Eau de Cologne 50ml – Women's Oriental Floral",
     seo_d="Shop Revlon Fire & Ice 50ml Eau de Cologne for women. A classic oriental floral with tangerine, magnolia, amber and musk. Free UK delivery over £40.",
     of=["Oriental", "Floral"], fr=["Floral", "Citrus"], pname="Fire & Ice Eau de Cologne", **EDC)

# ---------------------------------------------------------------- 2 Revlon Jean Naté After Bath Splash 887ml
frag(bc="0309979845507", vendor=RV, title="Revlon Jean Naté After Bath Splash 887ml", gender="Women", size="887", price="23.49", qty=1,
     pyr=[("Top", "Lemon, Bergamot, Lavender"), ("Heart", "Geranium, Jasmine, Rose, Lily of the Valley, Spices"),
          ("Base", "Musk, Sandalwood, Tonka Bean, Cedar")],
     family="Citrus · Floral · Spicy", best_for="After the bath or shower, daytime and warm weather – all year round",
     hook="An all-over refresher with a cult following – zesty lemon and bergamot, a breezy lavender lift and a clean, softly musky finish.",
     opening="Revlon Jean Naté After Bath Splash 887ml is a women's citrus-floral splash cologne, a heritage American favourite first launched in 1935. "
             "It opens with a bright, sparkling burst of lemon and bergamot, sharpened by aromatic lavender. "
             "A light floral heart of geranium, jasmine, rose and lily of the valley follows, with a gentle touch of spice. "
             "It dries down to a soft, clean base of musk, sandalwood, tonka bean and cedar. "
             "Made to be splashed on after a bath or shower, it leaves skin feeling refreshed and lightly scented, and the huge 887ml bottle is designed for generous, everyday use.",
     love=[("Instant freshness", "a cooling splash of citrus that wakes you up after a bath or shower."),
           ("A true classic", "a much-loved scent since 1935, with plenty of nostalgia for long-time fans."),
           ("Enormous 887ml bottle", "a 30 fl oz splash that lasts for months of daily, all-over use."),
           ("Light and clean", "fresh enough to wear every day, at home or out, especially in warm weather.")],
     faqs=[("How do I use an after bath splash?", "After bathing or showering, pour a little into your palm and smooth or splash it over your body. It is a light, refreshing cologne, so you can use it generously and reapply whenever you want to feel fresh."),
           ("Is it a spray or a splash?", "It is a splash: the large 887ml bottle is made to be poured into the palm and smoothed or splashed over the body, rather than sprayed. You can decant a little into a travel atomiser if you prefer to spritz."),
           ("What does Jean Naté smell like?", "Clean and zesty: lemon, bergamot and lavender first, then a soft floral heart, finishing on a gentle musky, woody base. It feels fresh rather than heavy.")],
     note="EAN 0309979845507 = Superdrug (Revlon Jean Nate After Bath Splash 887ml) + OnBuy title; US retailers use UPC 030997984550 (same digits, Harris Teeter 30 fl oz). 887ml = Superdrug + Sugapash + FragranceX size list; 30 fl oz = Walmart + Harris Teeter + FragranceX. "
          "Notes = Parfumo + Sugapash + FragranceX (video) agree (lemon, bergamot, lavender / geranium, jasmine, rose, lily of the valley, spices); base musk, sandalwood, tonka, cedar = Sugapash + FragranceX video + Walmart (Parfumo has amber/musk/patchouli, FX attribute table a different list – majority used). "
          "1935 = Walmart + FragranceX + Sugapash. Citrus floral = FragranceX + Walmart; citrus/spicy/floral = Parfumo. Vitamin E/aloe claim (Walmart only) left out. Splash (no spray) assumed from 'After Bath Splash' – check bottle on arrival. "
          "Category metafields: product-form Liquid, no Spray dispenser. Concentration shown as After Bath Splash (supplier 'Eau de Cologne'); tag Eau De Cologne. No Safety Gate/recall notice seen. Women = supplier + Harris Teeter + Walmart.",
     seo_t="Revlon Jean Naté After Bath Splash 887ml – Women's Citrus Floral",
     seo_d="Shop Revlon Jean Naté After Bath Splash 887ml for women. A refreshing citrus floral cologne with lemon, bergamot and lavender. Free UK delivery over £40.",
     of=["Citrus", "Floral"], fr=["Citrus", "Floral", "Lavender"], pname="Jean Naté After Bath Splash",
     conc="Eau De Cologne", concl="After Bath Splash", abbr="splash-on cologne", volume="887ml / 30 fl oz")
P[-1]["mf"].pop("dispenser-type"); P[-1]["mf"]["product-form"] = ["Liquid"]; P[-1]["form"] = "Eau de Cologne"

# ---------------------------------------------------------------- 3 Rituals Amsterdam Collection Home Perfume 200ml
item("Bath & Body", "8719134194296", "Rituals Amsterdam Collection Home Perfume 200ml", RI, "Unisex", "24.99", 4, "Room Spray", "200", "ml",
     "air-freshener", GPC["home-fragrance"], {},
     [RI, "Unisex", "Bath & Body", "Home Fragrance", "Room Spray", "Amsterdam Collection", "Yuzu", "Tulip"],
     ("Rituals Amsterdam Collection Home Perfume 200ml – Room Spray",
      "Shop Rituals Amsterdam Collection Home Perfume 200ml, a refillable room spray with fresh yuzu and tulip in a Delft Blue bottle. Free UK delivery over £40."),
     "A spring-fresh room spray inspired by Amsterdam – zesty yuzu and soft tulip in a Delft Blue-style glass bottle.",
     "Rituals Amsterdam Collection Home Perfume 200ml is a room spray from Rituals' Amsterdam Collection, a celebration of the brand's home city. "
     "Its fragrance pairs the bright, citrus zest of yuzu with the fresh, delicate floral character of tulips for a floral, gently spicy scent that brings a room to life. "
     "A single spritz is enough to refresh a space, and the glass bottle, decorated in a design inspired by traditional Delft Blue pottery, is refillable once empty.",
     [("Fragrance Notes", kd([("Key notes", "Yuzu, Tulip")])),
      how("Remove the cap and hold the bottle upright.",
          "Spray in circular movements into the open space of the room, away from your face and body.",
          "Store upright; when empty, top the glass bottle up with a Rituals home perfume refill.",
          "Follow the safety warnings on the pack: the spray is flammable and contains fragrance ingredients that may cause an allergic skin reaction, so keep it away from flames and from your skin and eyes.")],
     [("Brand", RI), ("Product Name", "Amsterdam Collection Home Perfume"), ("Product Type", "Home perfume (room spray)"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Citrus · Spicy"),
      ("Bottle", "Refillable glass bottle with a Delft Blue-inspired design"),
      ("Best For", "Living rooms, hallways and bedrooms – especially fresh in spring and summer")],
     [("Instant room refresh", "one spritz of yuzu and tulip lifts the mood of a room in seconds."),
      ("A little piece of Amsterdam", "Delft Blue-style decoration makes the bottle a pretty accent on a shelf or side table."),
      ("Refill, don't replace", "the glass bottle is designed to be topped up with a home perfume refill."),
      ("A thoughtful home gift", "an easy present for anyone who loves Rituals or has a soft spot for Amsterdam.")],
     [("What does the Amsterdam Collection home perfume smell like?", "Fresh and floral: zesty yuzu brightens the soft, green-floral character of tulip, with a light touch of spice."),
      ("Can I spray it on my skin?", "No. Rituals designs it to be sprayed into the open space of a room, away from your face and body, and the pack warns that it may cause an allergic skin reaction."),
      ("Can the bottle be refilled?", "Yes. Rituals designed the glass bottle to be refilled with a matching home perfume refill once it is empty, so you can keep the decorative bottle.")],
     "done",
     "EAN 8719134194296 = Beautypalast CH (Rituals Amsterdam Collection Home Perfume 200ml, scent 'Dutch Tulip & Yuzu'). 200ml + yuzu + tulip + Delft Blue design + refillable glass bottle = rituals.com en-gb product page (ecom-1120780, £26) + Peter Justesen (400ml listing). "
     "Floral and spicy = Rituals. Full pyramid only on rituals.com (mandarin, yuzu / peony, tulip, black pepper / sandalwood, woods, white musk, patchouli) – not confirmed by a second source, so only yuzu + tulip listed as key notes. "
     "How to use = Rituals + Peter Justesen; flammable / may cause allergic skin reaction = Beautypalast hazard text. Listed as Bath & Body (home fragrance precedent c13) with taxonomy Air Fresheners hg-3-40-1 and only Google metafields. No Safety Gate/recall notice seen. Unisex = supplier.",
     ptype="Bath & Body")

# ---------------------------------------------------------------- 4 Roberto Cavalli EDP 75ml (signature, women)
frag(bc="3607345730738", vendor=RC, title="Roberto Cavalli Eau de Parfum 75ml", gender="Women", size="75", price="35.49", qty=5,
     pyr=[("Top", "Pink Pepper"), ("Heart", "Orange Blossom"), ("Base", "Benzoin, Tonka Bean, Vanilla")],
     family="Floral · Oriental (Amber)", best_for="Evenings, date nights and special occasions – autumn and winter especially",
     hook="Roberto Cavalli's signature for women – sparkling pink pepper, sensual orange blossom and a velvety tonka-vanilla glow.",
     opening="Roberto Cavalli Eau de Parfum 75ml is the house's signature fragrance for women, a sensual floral amber that captures the designer's glamorous take on Italian femininity. "
             "It opens with a spark of pink pepper that adds a lively, spicy shimmer. "
             "At its heart is a generous, radiant orange blossom, the defining flower of the scent. "
             "It dries down on a warm, enveloping base of benzoin, roasted tonka bean and vanilla, which gives it a soft, velvety and long-lasting finish. "
             "As an eau de parfum, it has the depth to carry from day into night.",
     love=[("Unmistakably Cavalli", "a bold, sensual floral amber that feels confident and glamorous."),
           ("Warm, velvety finish", "tonka bean, benzoin and vanilla leave a soft, cosy trail on the skin."),
           ("A statement bottle", "the rounded bottle is topped with a tiara-shaped stopper bearing the designer's initials."),
           ("Easy to gift", "a 75ml bottle that makes a luxurious present for a lover of warm, feminine scents.")],
     faqs=[("Is this the Roberto Cavalli Signature fragrance?", "Yes. This is the classic women's Roberto Cavalli Eau de Parfum, often called Roberto Cavalli Signature, with the tiara-shaped stopper – not one of the Paradiso or Just Cavalli flankers."),
           ("Is it a sweet fragrance?", "It is warm rather than sugary: the orange blossom heart is softened by vanilla, tonka bean and benzoin, while pink pepper keeps the opening lively."),
           ("When is it best to wear?", "Its amber warmth suits evenings and cooler months best, though the bright orange blossom makes it wearable in the daytime too.")],
     note="EAN 3607345730738 = Superdrug (Roberto Cavalli EDP Spray 75ml) + eBay UK product page; stockfile also lists 8052464897070 and 8056860212338 (not checked online). "
          "Notes = Superdrug + JustMyLook agree (pink pepper / orange flower / benzoin, tonka bean, vanilla); Fragrance Direct lists the same five notes. 'African' origin not used. Floral amber = Fragrance Direct + JustMyLook; oriental floral = Superdrug. "
          "Tiara-shaped stopper = Superdrug + JustMyLook. Launch year left out (Superdrug says 2003; not confirmed). Store has Roberto Cavalli Signature EDP 100ml (15484585869652) – other size, not a duplicate. No Safety Gate/recall notice seen. Women = supplier + all sources.",
     seo_t="Roberto Cavalli Eau de Parfum 75ml – Women's Floral Amber",
     seo_d="Shop Roberto Cavalli Eau de Parfum 75ml for women. A sensual floral amber with pink pepper, orange blossom, tonka and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Vanilla", "Spicy"], pname="Roberto Cavalli Eau de Parfum")

# ---------------------------------------------------------------- 5 Paradiso Azzurro EDP 75ml
frag(bc="3614220940991", vendor=RC, title="Roberto Cavalli Paradiso Azzurro Eau de Parfum 75ml", gender="Women", size="75", price="35.49", qty=5,
     pyr=[("Top", "Bergamot, Lavender"), ("Heart", "Jasmine"), ("Base", "Cypress, Cashmeran")],
     family="Floral · Aromatic · Fresh", best_for="Daytime, holidays and summer evenings – spring and summer especially",
     hook="A breezy Mediterranean escape – bright bergamot and lavender, dewy jasmine and a soft, woody cypress finish.",
     opening="Roberto Cavalli Paradiso Azzurro Eau de Parfum 75ml is a women's fragrance and the fresh, blue-sky flanker to Roberto Cavalli Paradiso, launched in 2015. "
             "Inspired by the Mediterranean coast, it opens with sparkling bergamot and aromatic lavender that feel like a sea breeze. "
             "The heart is built on luminous jasmine with a dewy, petal-soft freshness. "
             "It settles onto a base of cypress and musky, woody cashmeran that keeps it smooth and airy rather than heavy. "
             "As an eau de parfum, it gives this fresh style a little more presence on the skin.",
     love=[("Holiday in a bottle", "an airy, coastal feel that brings to mind sunshine and sea air."),
           ("Fresh but feminine", "jasmine gives the bright citrus-lavender opening a soft, floral heart."),
           ("Light, woody finish", "cypress and cashmeran add a gentle warmth without weighing it down."),
           ("A summer gift", "a 75ml bottle for anyone who prefers clean, breezy fragrances.")],
     faqs=[("How is Paradiso Azzurro different from the original Paradiso?", "Paradiso Azzurro is the lighter, breezier member of the Paradiso family, with bergamot and lavender up front and a jasmine heart for a fresh, Mediterranean-sea feel."),
           ("Is Paradiso Azzurro a women's fragrance?", "Yes. It was launched as a women's eau de parfum in the Paradiso line, although its fresh lavender and cypress notes can appeal to anyone who enjoys clean scents."),
           ("Is it good for hot weather?", "Very much so: its fresh, aromatic character is made for spring and summer days, holidays and warm evenings.")],
     note="EAN 3614220940991 = Carrefour UAE (Paradiso Azzuro EDP 75ml, women's perfumes); stockfile also lists 8052464896837 + 8056860212093 = Rossmann DE (Paradiso Azzurro Woman EDP 75ml). "
          "Notes = Fragrance Direct (citrus, bergamot, lavender / jasmine / cypress, woods, cashmeran) + NST Perfume (bergamot, lavender, jasmine, cypress, 'cashmere') agree – citrus/woods (FD only) left out. "
          "Mediterranean coast = Fragrance Direct; 2015 flanker of Paradiso = NST. Perfumer (Louise Turner, NST only) left out. Store has Paradiso Azzurro EDP 100ml (15484585017684) – other size, not a duplicate. No Safety Gate/recall notice seen. "
          "Women = supplier + NST + Rossmann + Carrefour.",
     seo_t="Roberto Cavalli Paradiso Azzurro Eau de Parfum 75ml – Women's Fresh",
     seo_d="Shop Roberto Cavalli Paradiso Azzurro 75ml Eau de Parfum for women. A fresh floral with bergamot, lavender, jasmine and cypress. Free UK delivery over £40.",
     of=["Floral", "Aromatic", "Fresh"], fr=["Floral", "Jasmine", "Lavender", "Fresh"], pname="Paradiso Azzurro")

# ---------------------------------------------------------------- 6 Paradiso Rosa EDP 75ml
frag(bc="8052464898206", vendor=RC, title="Roberto Cavalli Paradiso Rosa Eau de Parfum 75ml", gender="Women", size="75", price="35.49", qty=5,
     pyr=[("Top", "Raspberry, Pink Grapefruit, Pink Pepper, Bergamot"), ("Heart", "Pink Peony, Water Jasmine, Plumeria"),
          ("Base", "Musk, Coconut Water, Benzoin, Sandalwood")],
     family="Floral · Fruity", best_for="Daytime, brunches and holidays – spring and summer especially",
     hook="A joyful, rosy-pink burst – juicy raspberry and grapefruit, a bouquet of peony and plumeria, and a creamy coconut-musk finish.",
     opening="Roberto Cavalli Paradiso Rosa Eau de Parfum 75ml is a women's fruity floral fragrance, launched in 2025 as a vibrant new chapter of the Paradiso line and created by perfumer Laurent Le Guernec. "
             "It opens with a juicy, sparkling mix of raspberry, pink grapefruit, pink pepper and bergamot. "
             "The heart blooms with pink peony, watery jasmine and plumeria, giving it a fresh, petal-soft femininity that matches the 'Rosa' of the name. "
             "It dries down on a creamy, warm base of musk, coconut water, benzoin and sandalwood. "
             "As an eau de parfum, it carries its bright character well through the day.",
     love=[("Pure feel-good energy", "bright, fruity and floral, it is a cheerful scent for sunny days."),
           ("Creamy, sun-kissed finish", "coconut water, musk and sandalwood soften the fruit into a smooth trail."),
           ("A modern Paradiso", "a playful, pink take on the Paradiso family for a new generation."),
           ("Lovely to give", "a 75ml bottle that suits anyone who enjoys fruity florals.")],
     faqs=[("Does Paradiso Rosa smell of roses?", "Not mainly. The 'Rosa' refers to its rosy-pink character: the heart centres on pink peony, water jasmine and plumeria, with raspberry and grapefruit adding pink-fruit brightness."),
           ("How does it compare with Paradiso Azzurro?", "Paradiso Azzurro is fresh and aromatic with lavender and cypress, while Paradiso Rosa is fruitier and sweeter, with raspberry, peony and a creamy coconut-musk base."),
           ("When is the best time to wear it?", "It shines in the daytime in spring and summer, from brunches to holidays, but its creamy base keeps it comfortable all year round.")],
     note="EAN 8052464898206 = Superdrug (Paradiso Rosa EDP 75ml Spray for Her) + Rossmann DE (Paradiso Rosa Woman EDP 75ml). Notes = Superdrug + JustMyLook agree exactly (raspberry, pink grapefruit, pink pepper, bergamot / pink peony, water jasmine, plumeria / musk, coconut water, benzoin, sandalwood); NST Perfume lists the same plus rosewater (one source, left out). "
          "Floral fruity + 2025 + Laurent Le Guernec = Superdrug + NST. Spring/summer daytime = Superdrug. Superdrug shows it no longer available online. No Safety Gate/recall notice seen. Women = supplier + all sources.",
     seo_t="Roberto Cavalli Paradiso Rosa Eau de Parfum 75ml – Women's Floral",
     seo_d="Shop Roberto Cavalli Paradiso Rosa 75ml Eau de Parfum for women. A fruity floral with raspberry, peony, plumeria and coconut. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Jasmine"], pname="Paradiso Rosa")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
