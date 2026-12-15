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
BV, CH, CE, CA, FR, BB, ET = "Bvlgari", "Carolina Herrera", "Cerruti", "Christina Aguilera", "Fresh", "Bobbi Brown", "Ellen Tracy"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")

# ---------------------------------------------------------------- 1 Bvlgari Man Wood Neroli EDP 100ml (men)
FS("0783320403897", BV, "Bvlgari Man Wood Neroli Eau de Parfum 100ml", "Men", "100", "61.99", 2,
   [("Top", "Bergamot, Neroli"), ("Heart", "Orange Blossom, Cedarwood"), ("Base", "White Musk, Leather")],
   "Citrus · Woody · Floral", "Daytime, office and warm evenings; spring and summer",
   "A sunny, solar woody scent – zesty bergamot and neroli over cedarwood, finished with soft leather and musk.",
   "Bvlgari Man Wood Neroli Eau de Parfum 100ml is a men's fragrance from the BVLGARI Man collection, inspired by the bitter orange tree and the bright light of the Mediterranean. "
   "It opens with a fresh, zesty burst of bergamot and neroli – the bitter-orange blossom that gives the scent its name and its sparkling, sunlit character. "
   "In the heart, orange blossom adds a soft floral glow while cedarwood brings the 'Wood' of the name, a dry, clean structure under the citrus. "
   "It settles on white musk and a supple touch of leather, a smooth, warm finish that keeps the brightness grounded.",
   [("Bottled sunshine", "a radiant citrus-wood scent that feels like a Mediterranean afternoon."),
    ("Neroli done the masculine way", "the orange blossom is framed by cedar and leather, so it reads fresh and polished, never sweet."),
    ("Easy to wear", "light enough for the office, interesting enough for an evening out."),
    ("A refined gift", "a designer bottle for the man who likes clean, elegant fragrances.")],
   [("What does Bvlgari Man Wood Neroli smell like?", "Bright and sunny at first – sparkling bergamot and bitter-orange neroli – then softly floral and woody with orange blossom and cedar, drying down to clean musk with a hint of smooth leather."),
    ("How is it different from Man Wood Essence?", "Both are woody Bvlgari Man scents, but Wood Neroli is the brighter, more citrus-floral version built around neroli and orange blossom, while Wood Essence is greener and more aromatic, with cypress and coriander."),
    ("When is the best time to wear it?", "Its fresh, solar character is at its best in spring and summer and through the day, from the office to warm evenings out.")],
   "", "Bvlgari Man Wood Neroli Eau de Parfum 100ml – Men's Citrus Woody",
   "Shop Bvlgari Man Wood Neroli 100ml Eau de Parfum for men. A sunny citrus-woody fragrance with bergamot, neroli, orange blossom, cedarwood and musk.",
   ["Citrus", "Woody", "Floral"], ["Citrus", "Woody", "Floral"], "Man Wood Neroli", **EDP)
P[-1]["note"] = ("Notes: only those the sources agree on – Selfridges (Man Wood Neroli EDP: top bergamot, neroli / heart orange blossom, cedarwood / base leather, white musk, ambergris; 'inspired by the bitter orange tree', 'solar wood scent') "
                 "+ perfume.com (3.4oz EDP men: top Italian bergamot, neroli / middle cedar, orange blossom, cypriol / base white musk, leather; 2019, Morillas) "
                 "+ Perfumania (100ml EDP for men, same tiers + amber/ambergris). Ambergris and cypriol not in every source – not used. "
                 "Men = supplier + all sources. EAN 0783320403897 not shown online." + AW)

# ---------------------------------------------------------------- 2 Carolina Herrera EDT 100ml (women) – needs review
FS("8411061934524", CH, "Carolina Herrera Eau de Toilette 100ml", "Women", "100", "59.49", 5,
   [("Top", "Bergamot"), ("Heart", "Tuberose, Jasmine"), ("Base", "Sandalwood, Amber")],
   "Floral · White Floral · Warm", "Evenings, special occasions and office wear; all year",
   "A classic, elegant white floral – heady tuberose and jasmine over warm sandalwood and amber.",
   "Carolina Herrera Eau de Toilette 100ml is a women's fragrance and the house's signature scent – the first perfume created by Carolina Herrera herself, in 1988. "
   "It opens with a fresh lift of bergamot before the heart unfolds: rich, creamy tuberose and luminous jasmine, a bold white-floral bouquet that defines the fragrance. "
   "As it dries down, sandalwood and amber add warmth and depth, leaving a polished, sophisticated trail that has made it a timeless classic.",
   [("A true classic", "the original Carolina Herrera signature, loved for its confident, grown-up elegance."),
    ("White florals at their best", "tuberose and jasmine give it richness and presence without feeling dated."),
    ("Day to evening", "the Eau de Toilette strength makes it easy to wear to work as well as to dinner."),
    ("Timeless gift", "a recognisable designer name and a scent that suits lovers of classic perfumery.")],
   [("What does Carolina Herrera Eau de Toilette smell like?", "Like a lush bouquet of white flowers – creamy tuberose and heady jasmine, brightened by bergamot – settling into a soft, warm base of sandalwood and amber."),
    ("Is this the same as CH Carolina Herrera?", "No. CH is a separate, later fragrance in a red leather-style bottle. This is the original Carolina Herrera signature scent from 1988, a classic white floral."),
    ("Is it suitable for daytime?", "Yes. It is a rich floral, but in the lighter Eau de Toilette concentration it works for the office and daytime as well as evenings – one or two sprays are enough.")],
   "", "Carolina Herrera Eau de Toilette 100ml – Women's Classic White Floral",
   "Shop Carolina Herrera Eau de Toilette 100ml for women. The 1988 signature white floral with bergamot, tuberose, jasmine, sandalwood and amber.",
   ["Floral"], ["Floral", "Jasmine", "Sandalwood"], "Carolina Herrera", status="needs-review", **EDT)
P[-1]["note"] = ("NEEDS REVIEW: identity – supplier calls it 'Carolina Herrera Carolina Eau de Toilette 100ml'. EAN 8411061934524 is shown only on WatchMaxx, as 'Carolina Herrera Eau de Toilette 3.4 oz women' "
                 "(notes of the 1988 original: tuberose, jasmine, civet etc.), so it is listed as the original signature scent. Please check the box: if it says 'Carolina' (the separate 2002 white-bottle scent) or 'CH', the text and notes must change. "
                 "Notes: only tiers both sources agree on – Carolina Herrera BR (100ml EDT; 'the first perfume created by Mrs. Herrera, in 1988'; top bergamot, apricot / heart tuberose, jasmine / base sandalwood, amber; Floral) "
                 "+ WatchMaxx (EAN match; top bergamot, orange blossom, green notes / heart tuberose, jasmine, ylang-ylang… / base sandalwood, amber, musk, cedarwood, vetiver, civet). "
                 "Nahdi and Sephora India '100ml women EDT' pages are CH – not used. Women = supplier + sources." + AW)

# ---------------------------------------------------------------- 3 Cerruti 1881 Pour Homme Deodorant Spray 150ml (men)
item("Bath & Body", "5050456524372", "Cerruti 1881 Pour Homme Deodorant Spray 150ml", CE, "Men", "21.99", 5,
     "Deodorant Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     [CE, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "1881 Pour Homme", "Aromatic Woody"],
     ("Cerruti 1881 Pour Homme Deodorant Spray 150ml – Men's Deodorant",
      "Shop Cerruti 1881 Pour Homme Deodorant Spray 150ml for men. A fresh aromatic woody deodorant scented with cypress and patchouli. Free UK delivery over £40."),
     "A fresh, aromatic woody deodorant – the timeless 1881 Pour Homme scent, with cypress and patchouli.",
     "Cerruti 1881 Pour Homme Deodorant Spray 150ml is a men's perfumed deodorant spray carrying the scent of Cerruti's classic 1881 Pour Homme. "
     "It keeps you feeling fresh while wrapping the skin in the fragrance's clean, aromatic character: green, slightly resinous cypress over a warm, earthy patchouli base. "
     "The result is understated and refined, ideal on its own for a light trace of scent or as the first layer under the matching Eau de Toilette.",
     [notes(("Key notes", "Cypress, Patchouli")),
      how("Shake well and hold the can about 15cm from the skin.",
          "Spray onto clean, dry underarms or the body.",
          "Do not use on irritated or broken skin. Aerosol: keep away from heat and flames and do not spray near the face.")],
     [("Brand", CE), ("Product Name", "1881 Pour Homme Deodorant Spray"), ("Product Type", "Perfumed deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Woody · Fougère"),
      ("Best For", "Everyday freshness; layering with 1881 Pour Homme Eau de Toilette")],
     [("A classic in deodorant form", "the refined 1881 Pour Homme scent, every morning."),
      ("Fresh but grown-up", "aromatic and woody rather than sporty or sweet."),
      ("Perfect for layering", "spray it first, then add the Eau de Toilette for a fuller, longer-lasting trail."),
      ("Simple gift", "an affordable add-on for any 1881 fan.")],
     [("What does 1881 Pour Homme deodorant smell like?", "Clean and aromatic – green, slightly resinous cypress with a warm, earthy patchouli undertone. It is the same character as the 1881 Pour Homme fragrance, in a lighter form."),
      ("Is it an antiperspirant?", "No. It is a perfumed deodorant spray that helps keep you feeling fresh; it is not sold as an antiperspirant to stop sweating."),
      ("Can I wear it with the 1881 Eau de Toilette?", "Yes – that is the ideal way to use it. Using the deodorant first and the Eau de Toilette over it builds the same scent in layers.")],
     "done",
     "Deodorant spray 150ml for men: Ferwer (1881 Pour Homme deodorant spray for men 150ml, 'perfumed deodorant spray'; cypress, lavender, patchouli; aromatic woody fougère) "
     "+ Cosmetify ('Cerruti 1881 Deodorant Spray 150ml', Deodorants; top blackcurrant, cypress, bergamot / heart ylang-ylang, patchouli / base sandalwood, pine, oakmoss). "
     "Tiers conflict, so only the notes both share (cypress, patchouli) are listed, without tiers. Neither source calls it an antiperspirant. How-to kept generic. "
     "Supplier tab = Fragrance; listed as Bath & Body (deodorant), as with Acqua di Parma deodorant 13/12. Men = supplier + sources. EAN not shown online.")

# ---------------------------------------------------------------- 4 Christina Aguilera By Night EDP 15ml (women)
FS("0719346218535", CA, "Christina Aguilera By Night Eau de Parfum 15ml", "Women", "15", "16.99", 2,
   [("Top", "Mandarin, Freesia, Rhubarb"), ("Heart", "Peach Blossom, Heliotrope"), ("Base", "Sandalwood, Amber, Vanilla")],
   "Floral · Oriental · Sweet", "Evenings, nights out and dates; autumn and winter",
   "A glamorous after-dark floral – juicy mandarin and rhubarb over peach blossom, melting into vanilla and sandalwood.",
   "Christina Aguilera By Night Eau de Parfum 15ml is a women's fragrance launched in 2009 as the evening companion to the singer's signature scent. "
   "It opens with a sparkle of mandarin and freesia, with tangy rhubarb adding a playful, mouth-watering twist. "
   "The heart turns soft and sensual with peach blossom and powdery heliotrope. "
   "As the night goes on, it settles into a warm, cosy base of sandalwood, amber and vanilla – the glamorous, oriental side that gives 'By Night' its name.",
   [("Made for nights out", "a warm, sensual floral designed for evenings and dates."),
    ("Handbag-friendly", "the compact 15ml bottle slips into a clutch for touch-ups."),
    ("Sweet but grown-up", "vanilla and amber are balanced by fresh fruit and soft florals."),
    ("Perfect little gift", "an affordable stocking filler for any Christina Aguilera fan.")],
   [("What does By Night smell like?", "Fruity and sparkling at first – mandarin, freesia and a tangy touch of rhubarb – then soft peach blossom and powdery heliotrope, settling into warm vanilla, amber and creamy sandalwood."),
    ("Is it different from the original Christina Aguilera perfume?", "Yes. By Night is a separate, warmer and more sensual evening version of the signature scent, with a richer vanilla and amber dry-down."),
    ("Is the 15ml size good for travel?", "Yes. At 15ml it is well under the usual 100ml hand-luggage limit and small enough for a handbag, so it is ideal for travel or for trying the scent.")],
   "", "Christina Aguilera By Night Eau de Parfum 15ml – Women's Floral",
   "Shop Christina Aguilera By Night 15ml Eau de Parfum for women. A glamorous oriental floral with mandarin, rhubarb, peach blossom and warm vanilla.",
   ["Floral", "Oriental", "Fruity"], ["Floral", "Vanilla", "Sandalwood"], "By Night", volume="15ml / 0.5 fl oz", **EDP)
P[-1]["note"] = ("Notes by tier, only those the sources agree on: Ferwer (By Night EDP 15ml in stock; launched 2009, Jérôme Epinette; top mandarin, freesia, rhubarb, red apple, pineapple / heart hawthorn blossom, peach blossom, heliotrope / base sandalwood, amber, moss, vanilla; amber floral) "
                 "+ Notino FR (15ml listed; top mandarin, freesia, rhubarb, pineapple, apple / heart peach, lily of the valley, heliotrope / base moss, sandalwood, amber, vanilla; oriental floral) "
                 "+ Parfumdreams (15/30/50ml; top freesia, mandarin, rhubarb / heart peach, pineapple / base sandalwood, vanilla) + well.co.uk (2009, oriental floral). NST Perfume (2009 launch, 15/30/50ml EDP). "
                 "Women = supplier + sources. EAN 0719346218535 not shown online." + AW)

# ---------------------------------------------------------------- 5/6 Fresh Black Tea Instant Perfecting Mask
BT_SRC = ("Fresh US (Black Tea Instant Perfecting Mask, Travel Size 30ml and Full Size 100ml; 'instantly cooling face mask that visibly smoothes lines & texture and tightens the look of skin'; all skin types; leave 5–10 min, rinse; INCI sodium hyaluronate, camellia sinensis leaf extract) "
          "+ Lookfantastic (30ml and 100ml; hyaluronic acid spheres, polysaccharides, black tea; apply to damp skin avoiding eyes, 5–10 min, rinse, 2–3 times a week; cooling sensation) "
          "+ Ulta travel size (black tea complex for elasticity, hyaluronic acid spheres, polysaccharides; 'cloud-like whipped texture'). Frequency differs (Fresh 3–4 / LF+Ulta 2–3 a week) – written as 'two to four times a week'. "
          "Clinical %s not used. Supplier lists brand as 'Black Tea' – the brand is Fresh (Black Tea is the range), so vendor = Fresh (new brand collection created). Unisex = supplier. EAN not shown online.")
def BT(bc, size, price, qty, love4, faq3, seo_d, extra):
    item("Skincare", bc, f"Fresh Black Tea Instant Perfecting Mask {size}ml", FR, "Unisex", price, qty,
         "Wash-Off Face Mask", size, "ml", "face-mask", GPC["skin-care"], {"product-form": ["Cream"]},
         [FR, "Unisex", "Skincare", "Face Mask", "Wash-Off Mask", "Black Tea", "Hyaluronic Acid", "Hydrating", "Smoothing"],
         (f"Fresh Black Tea Instant Perfecting Mask {size}ml – Wash-Off Face Mask", seo_d),
         "A cooling, whipped wash-off mask – black tea and hyaluronic acid leave skin smoother, softer and refreshed in minutes.",
         f"Fresh Black Tea Instant Perfecting Mask {size}ml is a wash-off face mask for all skin types that gives the complexion an instant reset. "
         "Its light, whipped texture melts onto the skin with a cooling, revitalising sensation. "
         "Fresh's black tea complex helps improve the look of elasticity, hyaluronic acid spheres hydrate and soften, and polysaccharides help smooth the skin's surface. "
         "After just five to ten minutes, skin looks smoother and more refined and feels soft and supple – which is exactly the 'instant perfecting' the name promises." + extra,
         [keys(("Black tea (Camellia sinensis) complex", "helps improve the look of skin elasticity and firmness."),
               ("Hyaluronic acid spheres", "hydrate and soften for a supple, plumped feel."),
               ("Polysaccharides", "help smooth the skin's surface and texture.")),
          how("Cleanse the face and leave the skin slightly damp.",
              "Apply a generous layer over the face, avoiding the eye area.",
              "Leave on for 5–10 minutes, then rinse off with water.",
              "Use two to four times a week, or before a special occasion for an instant boost.")],
         [("Brand", FR), ("Product Name", "Black Tea Instant Perfecting Mask"), ("Product Type", "Wash-off face mask"),
          ("Volume", f"{size}ml / {FLOZ[size]}"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
          ("Best For", "A quick pre-event glow or a weekly smoothing treatment; all year")],
         [("Results in minutes", "a 5–10 minute mask that leaves skin looking smoother straight away."),
          ("Cooling and refreshing", "the whipped texture feels instantly revitalising, perfect on tired mornings."),
          ("Hydration plus smoothing", "hyaluronic acid and polysaccharides work together for soft, refined-looking skin."),
          love4],
         [("Is the Black Tea mask suitable for all skin types?", "Yes, Fresh describes it as great for all skin types. As with any new product, patch test first if your skin is very sensitive, and keep it away from the eyes."),
          ("Do I wash it off or leave it on?", "It is a wash-off mask: apply to clean, damp skin, leave it for 5–10 minutes, then rinse. Follow with your usual serum and moisturiser."),
          faq3],
         "done", BT_SRC)

BT("0809280158483", "100", "41.49", 5,
   ("Full-size value", "a 100ml jar for regular use as part of your weekly routine."),
   ("How often should I use it?", "Two to four times a week works well for most skin, or use it the morning of an event for an instant smoothing boost."),
   "Shop Fresh Black Tea Instant Perfecting Mask 100ml, a cooling wash-off mask with black tea and hyaluronic acid for smoother, softer skin in minutes.",
   " The full-size 100ml jar is made for regular use.")
BT("0809280138720", "30", "19.49", 5,
   ("Travel size", "a 30ml jar that is ideal for trying the mask, travelling or gifting."),
   ("Is the 30ml size good for travel?", "Yes. The 30ml travel size is well under the usual 100ml hand-luggage limit, so it is ideal for trips – or as a way to try the mask before buying the full size."),
   "Shop Fresh Black Tea Instant Perfecting Mask 30ml travel size, a cooling wash-off mask with black tea and hyaluronic acid for smoother, softer skin.",
   " The 30ml travel size is ideal for trying it or taking it away.")

# ---------------------------------------------------------------- 7/8 Bobbi Brown Crushed Liquid Lip (same pattern as 15/12 b1–b2)
CLL_SRC = ("Formula: same Crushed Liquid Lip line facts as 15/12 b2 (Lyko / Temptalia / John Lewis: balm-like liquid lipstick, glossy, superfruit cranberry/blueberry/raspberry extracts) "
           "+ Ounass / John Lewis / Fruugo ('pure colour pigments meet the plumped-up sheen of a gloss'). ")
def CLL(bc, shade, colour, price, hook, opening, love, faqs, seo_d, tag2, note):
    item("Makeup", bc, f"Bobbi Brown Crushed Liquid Lip 5ml – {shade}", BB, "Unisex", price, 2,
         "Liquid Lipstick", "5", "ml", "liquid-lipstick", GPC["lipstick"], {},
         [BB, "Unisex", "Makeup", "Lipstick", "Liquid Lipstick", "Crushed Liquid Lip", shade, tag2],
         (f"Bobbi Brown Crushed Liquid Lip 5ml – {shade}", seo_d), hook, opening,
         [keys(("Superfruit blend", "cranberry, blueberry and raspberry extracts in a nourishing, emollient base."),
               ("Vitamin E and plant oils", "help keep lips feeling soft and comfortable.")),
          how("Swipe on with the applicator, starting at the centre of the lips.",
              "Press your lips together to spread the colour.",
              "Use the tip of the wand to perfect the edges; add a second layer for more intensity.")],
         [("Brand", BB), ("Product Name", "Crushed Liquid Lip"), ("Shade", f"{shade} – {colour}"),
          ("Volume", "5ml"), ("Gender", "Unisex"), ("Finish / Coverage", "Glossy, balm-like / full coverage"),
          ("Best For", "Comfortable everyday colour; buildable from soft to bold")],
         love, faqs, "needs-review", note)

SIZE_NR = ("NEEDS REVIEW: size – supplier says 5ml, but John Lewis, Ounass and The Beauty Look Book give 6ml (0.2 oz) for Crushed Liquid Lip (same issue as the other shades on 15/12 b1–b2); title kept at 5ml, please check the box. ")
CLL("0716170214887", "Main Squeeze", "warm pink-coral", "23.49",
    "A juicy, balm-soft liquid lip in Main Squeeze – a rich, warm pink-coral with a glossy, comfortable finish.",
    "Bobbi Brown Crushed Liquid Lip 5ml in Main Squeeze is a moisturising liquid lipstick that pairs the colour of a liquid lipstick with the comfort of a balm and the plumped-up sheen of a gloss. "
    "Main Squeeze is a rich, warm pink-coral that leans towards red – bright and cheerful, yet easy to wear every day. "
    "The emollient, full-coverage formula is blended with cranberry, blueberry and raspberry extracts, so lips feel nourished while the colour stays vivid and glossy.",
    [("Feel-good colour", "a warm pink-coral that brightens the whole face."),
     ("Balm-like comfort", "an emollient formula that feels soft and cushioning, not tight or dry."),
     ("Glossy, fuller look", "a juicy sheen that makes lips look plumper."),
     ("Stocking-filler sized", "a Bobbi Brown treat that fits any make-up bag.")],
    [("What colour is Main Squeeze?", "A rich, warm pink-coral with a red leaning – bright and juicy rather than pastel – with a glossy, creamy finish."),
     ("Does it suit warm or cool skin tones?", "Its warm undertone is especially flattering on warm and neutral skin tones; apply a sheer layer for a softer, more subtle tint if you prefer."),
     ("Is it long-wearing like a matte liquid lipstick?", "It is designed for comfort rather than all-day matte wear: the glossy, balm-like formula feels soft on the lips, so reapply after eating or drinking.")],
    "Shop Bobbi Brown Crushed Liquid Lip 5ml in Main Squeeze, a warm pink-coral. A glossy, moisturising liquid lipstick with a comfortable, balm-like feel.",
    "Coral",
    SIZE_NR + CLL_SRC + "Shade: Temptalia ('a rich, deeper pink-coral with warm undertones and a glossy, cream finish') + The Beauty Look Book ('a bright pinkish red'). "
    "EAN 716170214887 confirmed on Galaxus (GTIN). Shade widely shown out of stock / discontinued. Taxonomy Liquid Lipsticks (no target-gender attribute).")

CLL("0716170214832", "Mango Mood", "bright coral", "25.99",
    "A sunny, balm-soft liquid lip in Mango Mood – a bright coral with a juicy, glossy finish.",
    "Bobbi Brown Crushed Liquid Lip 5ml in Mango Mood is a moisturising liquid lipstick that pairs the colour of a liquid lipstick with the comfort of a balm and the plumped-up sheen of a gloss. "
    "Mango Mood is a bright, juicy coral – somewhere between pink and red – that instantly lifts the face and feels made for sunshine. "
    "The emollient, full-coverage formula is blended with cranberry, blueberry and raspberry extracts, giving lips a soft, nourished feel and a bold, glossy finish.",
    [("Instant brightness", "a vivid coral that adds a pop of colour to any look."),
     ("Balm-like comfort", "a cushioning, emollient formula that never feels tight."),
     ("Glossy, plumped finish", "pure colour with the shine of a gloss."),
     ("Fun little gift", "a cheerful Bobbi Brown shade for any make-up lover.")],
    [("What colour is Mango Mood?", "A bright coral that sits between pink and red – fresh and summery, with a glossy finish."),
     ("Can I wear it for a natural look?", "Yes. Dab a little on and press it in with a fingertip for a sheer wash of coral, or swipe on a full layer for bold colour."),
     ("Will it dry out my lips?", "It is designed not to: the emollient, balm-like formula with fruit extracts keeps lips feeling comfortable. For very dry lips, apply a balm first and let it sink in.")],
    "Shop Bobbi Brown Crushed Liquid Lip 5ml in Mango Mood, a bright coral. A glossy, moisturising liquid lipstick with pure colour and a balm-like feel.",
    "Coral",
    SIZE_NR + CLL_SRC + "Shade: Ounass ('Mango mood, a bright coral pink'; 6ml) + The Beauty Look Book ('a bright coral red'). "
    "EAN 0716170214832 not shown online. Shade shown as no longer available / out of stock at John Lewis and Ounass. Taxonomy Liquid Lipsticks (no target-gender attribute).")

# ---------------------------------------------------------------- 9 Christina Aguilera Xtina Fragrance Mist 236ml – needs review (notes general)
item("Bath & Body", "0719346265270", "Christina Aguilera Xtina Fragrance Mist 236ml", CA, "Women", "17.99", 5,
     "Body Mist", "236", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Fruity", "Floral", "Musky"], "fragrance": ["Fruity", "Floral", "Woody"]},
     [CA, "Women", "Bath & Body", "Body Mist", "Xtina", "Fruity Floral"],
     ("Christina Aguilera Xtina Fragrance Mist 236ml – Women's Body Mist",
      "Shop Christina Aguilera Xtina Fragrance Mist 236ml for women. A light fruity floral body mist with soft woody notes and musk. Free UK delivery over £40."),
     "A light, playful fruity floral mist – juicy fruit and pretty florals over soft woods and musk.",
     "Christina Aguilera Xtina Fragrance Mist 236ml is a women's body mist carrying the Xtina scent in a light, all-over spray. "
     "It opens with a burst of juicy, fruity notes that feel bright and fun, before a heart of floral accords gives it a soft, feminine bloom. "
     "Woody notes and musk round it off, leaving a smooth, skin-close veil of fragrance that you can top up whenever you like.",
     [notes(("Top", "Fruity Notes"), ("Heart", "Floral Accords"), ("Base", "Woody Notes, Musk")),
      how("Shake gently and spray all over the body from arm's length.",
          "Mist onto skin, hair or clothes whenever you want a refresh.",
          "Reapply through the day; avoid the eyes and broken skin.")],
     [("Brand", CA), ("Product Name", "Xtina Fragrance Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Musky"),
      ("Best For", "Everyday freshening, the gym bag and holidays; spring and summer")],
     [("Spritz-and-go", "a big 236ml bottle you can spray generously all over."),
      ("Light and cheerful", "fruity and floral without being heavy, so it suits every day."),
      ("Top up anywhere", "perfect for refreshing after the gym or on a warm afternoon."),
      ("Affordable treat", "an easy gift for fans of Christina Aguilera fragrances.")],
     [("What does Xtina smell like?", "Fresh and playful: juicy fruit at first, then a soft floral heart, drying down to gentle woods and musk."),
      ("How is a fragrance mist different from a perfume?", "A mist is lighter, so you can spray it more generously and reapply through the day. It fades sooner than an Eau de Parfum but is ideal for refreshing or layering."),
      ("Is it the same as Xtina After Dark or Infinite Xtina?", "No. Those are separate scents in the range. This is the original Xtina fragrance mist.")],
     "needs-review",
     "NEEDS REVIEW: notes kept general – Proshop (Xtina Fine Fragrance Mist 236ml, EAN 0719346265270 match; top fruity / heart floral accords / base woody notes and musk; marked discontinued) "
     "and Cosmetify (Xtina Fragrance Mist 236ml; raspberry, blackcurrant, pear / rose, jasmine, violet leaf / amber, patchouli, oakmoss, musk; fruity floral sweet) agree only at the general level. "
     "Perfume.com gives other notes for the Xtina EDP (2022) – not used. Please check the box for notes. 236ml: Proshop, Cosmetify, Notino. Women = supplier + sources.")

# ---------------------------------------------------------------- 10 Ellen Tracy Body Mist Gift Set Courageous + Radiant – needs review (no notes)
item("Bath & Body", "0849017007554", "Ellen Tracy Body Mist Gift Set 236ml Courageous + 236ml Radiant", ET, "Women", "18.49", 4,
     "Body Mist", "236", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral"], "fragrance": ["Floral"]},
     [ET, "Women", "Bath & Body", "Body Mist", "Gift Set", "Courageous", "Radiant", "Floral"],
     ("Ellen Tracy Body Mist Gift Set – Courageous + Radiant 2 x 236ml",
      "Shop the Ellen Tracy Body Mist Gift Set for women: Courageous and Radiant 236ml body mists. Two light floral scents to spray all over, gift ready."),
     "Two body mists in one set – bold, energising Courageous and warm, glowing Radiant, to spritz all over.",
     "The Ellen Tracy Body Mist Gift Set for women pairs two full 236ml body mists: Courageous and Radiant. "
     "Courageous brings a sense of boldness and energy, while Radiant creates a warm, luminous aura – so you can choose the mood for the day, or alternate between them. "
     "Both are light, floral body mists designed to be sprayed generously over the body and clothes and refreshed throughout the day.",
     [("What's Inside", ul(["Ellen Tracy Courageous Body Mist 236ml", "Ellen Tracy Radiant Body Mist 236ml"])),
      how("Hold at arm's length and mist over the body and clothes.",
          "Reapply throughout the day whenever you want a refresh.",
          "Avoid the eyes and broken or irritated skin.")],
     [("Brand", ET), ("Product Name", "Body Mist Gift Set – Courageous + Radiant"), ("Product Type", "Body mist gift set"),
      ("Volume", "2 x 236ml / 2 x 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral"),
      ("Best For", "Everyday freshening and gifting; all year")],
     [("Two moods, one set", "an energising mist and a warm, glowing one to suit how you feel."),
      ("Generous sizes", "two full 236ml bottles to spray all over, every day."),
      ("Light and easy", "body mists are softer than perfume, perfect for topping up through the day."),
      ("Ready to give", "a great-value gift set for birthdays, Christmas or Secret Santa.")],
     [("What is in the Ellen Tracy Body Mist Gift Set?", "Two 236ml body mists: Courageous and Radiant."),
      ("What do Courageous and Radiant smell like?", "Both are light floral body mists. Courageous is the bolder, more energising of the two, while Radiant has a warmer, glowing character."),
      ("Is it a good gift?", "Yes. Two full-size mists at an affordable price make it an easy present for friends, family or colleagues.")],
     "needs-review",
     "NEEDS REVIEW: no fragrance notes found for either mist, so none are listed – please add from the box if shown. Contents 2 x 236ml Courageous + Radiant: Cosmetify (full set name; Courageous 'a sense of boldness and energy', Radiant 'a warm and luminous aura'; citrus/floral/woody/fresh) "
     "+ Red Label Outlet ('Ellen Tracy Floral 2-Piece Gift Set', 2 x body mist 236ml Courageous, Radiant; Floral, Amber & Spicy; mist over body and clothes from arm's length) "
     "+ Superdrug (set name, 'fragrant duo featuring two of the brand's much-loved body mists'). Only 'Floral' used (both sources). New brand collection Ellen Tracy created. Women = supplier. EAN not shown online.")

write_outputs()
