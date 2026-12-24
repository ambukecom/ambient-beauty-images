import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e42"

# runtime additions (listed in result.json)
TAXON["tanning-oil"] = "hb-3-2-9-16-2"   # Skin Care > Tanning Products > Tanning Oil & Lotions (no target-gender / age-group attribute)
TAXON["body-oil"] = "hb-3-2-9-3"        # Skin Care > Body Oil (no target-gender attribute)

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def inside(*x): return ("What's Inside", ul(list(x)))
BB = "Bath & Body"

# ---------------------------------------------------------------- 1 Bondi Sands Liquid Gold Gradual Tanning Oil 270ml
item(BB, "0850278004336", "Bondi Sands Everyday Liquid Gold Gradual Tanning Oil 270ml", "Bondi Sands", "Unisex", "16.99", 5,
     "Body Oil", "270", "ml", "tanning-oil", GPC["skin-care"], {"product-form": ["Liquid"]},
     ["Bondi Sands", "Unisex", "Bath & Body", "Self Tan", "Gradual Tan", "Tanning Oil", "Liquid Gold", "Dry Oil"],
     ("Bondi Sands Liquid Gold Gradual Tanning Oil 270ml – Self-Tan Dry Oil",
      "Shop Bondi Sands Everyday Liquid Gold Gradual Tanning Oil 270ml, a non-greasy dry oil with argan and coconut oil that builds a natural golden glow."),
     "A lightweight, non-greasy dry oil that builds a natural golden tan day by day while argan and coconut oil keep skin soft.",
     "Bondi Sands Everyday Liquid Gold Gradual Tanning Oil 270ml is a unisex gradual self-tanning dry oil for a sun-kissed glow without the sun. "
     "Rather than giving deep colour in one go, it builds a natural-looking golden tan gradually, with a glow showing after one to three applications. "
     "The dry-oil texture absorbs quickly and is touch dry fast, with no greasy residue and no need to wash it off. "
     "Argan oil and coconut oil help hydrate and soften the skin, and it carries a fresh coconut fragrance.",
     [keys(("Dihydroxyacetone (DHA) and erythrulose", "the tanning actives that gradually develop a golden colour."),
           ("Argan oil", "helps hydrate and soften the skin."),
           ("Coconut oil", "nourishes and gives the oil its coconut scent."),
           ("Vitamin E (tocopheryl acetate)", "a conditioning antioxidant.")),
      how("Make sure skin is clean and dry.",
          "Apply evenly in circular motions over the body.",
          "Wait until touch dry before dressing.",
          "Use daily to build and maintain your tan, and wash your hands after use."),
      ("Good to Know", ul(["This product does not contain sunscreen and does not protect against sunburn – use a separate SPF in the sun.",
                           "For external use only; avoid the eyes. Stop use if redness or itching occurs and do not apply to damaged or irritated skin."]))],
     [("Brand", "Bondi Sands"), ("Product Name", "Everyday Liquid Gold Gradual Tanning Oil"), ("Product Type", "Gradual self-tanning dry oil"),
      ("Volume", "270ml / 9.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "DHA, erythrulose, argan oil, coconut oil, vitamin E"), ("Scent", "Coconut"),
      ("Best For", "Building and topping up a natural-looking tan all year round")],
     [("A tan you control", "colour builds gradually, so you can stop when it looks right for you."),
      ("Dry, not greasy", "the light oil sinks in fast and is touch dry quickly, so you can get dressed sooner."),
      ("Soft, hydrated skin", "argan and coconut oil care for your skin while the tan develops."),
      ("No wash-off needed", "apply, let it dry and get on with your day.")],
     [("How quickly will I see colour?", "It is a gradual tan, so colour builds over time – most people see a natural glow after one to three applications."),
      ("Do I need to wash it off?", "No. It is designed to be left on the skin; just wait until it is touch dry before dressing and wash your hands afterwards."),
      ("Does it protect me from the sun?", "No. It contains no sunscreen, so you still need to apply SPF when you are out in the sun.")],
     "done",
     "Identity/size: Lookfantastic 11568692 + Chemist Direct 0149615 + Ocado (Everyday Liquid Gold Gradual Tanning Oil 270ml); supplier EAN 0850278004336 not shown on any retailer page found – identity from name + size. "
     "Title uses the retail name 'Everyday Liquid Gold Gradual Tanning Oil' (supplier: 'Gradual Tanning Liquid Gold Dry Oil'). "
     "Dry oil, non-greasy, argan + coconut oil = LF + Chemist Direct; glow after 1–3 applications + coconut fragrance = Chemist Direct; DHA = LF + Chemist Direct/Ocado INCI; erythrulose + vitamin E = Chemist Direct + Ocado INCI. "
     "How to use = LF + Chemist Direct + Ocado (identical). No-sunscreen warning = Chemist Direct + Ocado. Supplier gender Unisex kept. Taxonomy Tanning Oil & Lotions (no target-gender/age-group).")

# ---------------------------------------------------------------- 2 Paco Rabanne Invictus EDT gift set
item(BB, "3349668613823", "Paco Rabanne Invictus Eau de Toilette 100ml Gift Set with 150ml Deodorant Spray and 10ml Travel Spray",
     "Paco Rabanne", "Men", "70.99", 5, "Deodorant Spray", "100", "ml", "bath-gift-set", GPC["fragrance"],
     {"age-group": ["Adults"], "fragrance": ["Citrus", "Aquatic", "Woody"]},
     ["Paco Rabanne", "Men", "Bath & Body", "Gift Set", "Invictus", "Eau de Toilette", "Deodorant", "Fresh Woody"],
     ("Paco Rabanne Invictus EDT 100ml Gift Set – Men's Fresh Woody",
      "Shop the Paco Rabanne Invictus gift set for men: 100ml Eau de Toilette, 150ml deodorant spray and 10ml travel spray. Fresh woody aquatic scent."),
     "A fresh, sporty woody-aquatic scent – zesty grapefruit and a salty marine accord over guaiac wood and ambergris – boxed with a matching deodorant and travel spray.",
     "The Paco Rabanne Invictus Gift Set for men brings together a 100ml Invictus Eau de Toilette, a 150ml Invictus deodorant spray and a 10ml Eau de Toilette travel spray. "
     "Invictus is built on a contrast between sharp freshness and a warm, sensual base: it opens with a burst of grapefruit and a cool marine accord that feels like a gust of sea air. "
     "As it settles, the freshness gives way to a woody trail of guaiac wood and ambergris that keeps the scent from being just a splash. "
     "Using the deodorant first lays down a base of the same scent, and the travel spray lets you top up away from home.",
     [("Fragrance Notes", kd([("Top", "Grapefruit, Marine Accord"), ("Base", "Guaiac Wood, Ambergris")])),
      inside("Paco Rabanne Invictus Eau de Toilette spray, 100ml", "Paco Rabanne Invictus deodorant spray, 150ml",
             "Paco Rabanne Invictus Eau de Toilette travel spray, 10ml"),
      how("Spray the Eau de Toilette onto pulse points – neck and wrists – from about 15–20cm.",
          "Apply the deodorant to clean, dry underarms.",
          "Keep the 10ml travel spray in a bag for top-ups during the day.")],
     [("Brand", "Paco Rabanne"), ("Product Name", "Invictus Eau de Toilette Gift Set"), ("Concentration", "Eau de Toilette (EDT)"),
      ("Volume", "100ml / 3.4 fl oz Eau de Toilette + 150ml Deodorant Spray + 10ml Eau de Toilette"), ("Gender", "Men"),
      ("Fragrance Family", "Woody · Fresh · Aquatic"), ("Best For", "Daytime, the gym and weekends – spring and summer especially – and gifting")],
     [("One scent, three steps", "deodorant, full-size spray and a travel spray in the same Invictus signature."),
      ("Fresh with a warm edge", "the bright, salty opening settles into a woody base that feels confident rather than sharp."),
      ("Made to be carried", "the 10ml spray fits a gym bag or jacket pocket, so you can refresh after a workout."),
      ("Ready to give", "a full-size 100ml Eau de Toilette in a gift box, an easy present for Christmas, birthdays or Father's Day.")],
     [("What is in the Invictus gift set?", "A 100ml Invictus Eau de Toilette spray, a 150ml Invictus deodorant spray and a 10ml Invictus Eau de Toilette travel spray."),
      ("Is the travel spray the same fragrance?", "Yes. The 10ml spray is the same Invictus Eau de Toilette, just in a size made for carrying with you."),
      ("Is Invictus too strong for the office?", "As an Eau de Toilette its fresh, clean character is easy to wear in the day; a couple of sprays is enough for work, with the travel spray for a top-up later.")],
     "done",
     "Contents (100ml EDT + 150ml deo spray + 10ml travel spray) = Rabanne US gift set page + Boots 10316797 + Superdrug mp-00497448 + Lookfantastic 17158120. "
     "Supplier EAN 3349668613823 not found online; Superdrug lists the same 3-piece set under EAN 3349668656608, which is also in the stockfile barcodes (yearly editions). "
     "Notes: grapefruit + marine accord (top) and guaiac wood + ambergris (base) = Boots + Lookfantastic (Rabanne site: grapefruit / marine / guaiac). Bay leaf left out (Boots top, LF heart – tiers disagree); oakmoss (LF) and labdanum (Boots) only one source each. "
     "Fresh woody = Rabanne + LF; aquatic-woody = Superdrug. Supplier category Bath & Body kept (taxonomy Bath & Body Gift Sets). Men = supplier + sources.")

# ---------------------------------------------------------------- 3 Roberto Cavalli Signature EDP gift set
item(BB, "8056860213670", "Roberto Cavalli Signature Eau de Parfum 100ml Gift Set with 100ml Body Lotion",
     "Roberto Cavalli", "Women", "44.49", 5, "Eau de Parfum", "100", "ml", "bath-gift-set", GPC["fragrance"],
     {"age-group": ["Adults"], "fragrance": ["Spicy", "Floral", "Vanilla"]},
     ["Roberto Cavalli", "Women", "Bath & Body", "Gift Set", "Signature", "Eau de Parfum", "Body Lotion", "Amber Floral"],
     ("Roberto Cavalli Signature EDP 100ml Gift Set – Women's Amber Floral",
      "Shop the Roberto Cavalli Signature gift set for women: Eau de Parfum and 100ml body lotion. A warm amber floral of pink pepper, orange blossom and vanilla."),
     "A warm, glamorous amber floral – sparkling pink pepper and orange blossom melting into creamy tonka bean and vanilla – paired with a matching body lotion.",
     "The Roberto Cavalli Signature Gift Set for women pairs the Signature Eau de Parfum (100ml as supplied) with a 100ml body lotion in the same scent. "
     "The fragrance opens with a lively, spicy sparkle of pink pepper, then blossoms into a bright, luminous heart of orange blossom. "
     "It dries down warm and creamy on benzoin, tonka bean and vanilla, which give it its sensual, glamorous amber character. "
     "Smoothing the lotion onto dry skin before spraying the perfume on pulse points helps the scent feel richer and more seamless.",
     [("Fragrance Notes", kd([("Top", "Pink Pepper"), ("Heart", "Orange Blossom"), ("Base", "Benzoin, Tonka Bean, Vanilla")])),
      inside("Roberto Cavalli Signature Eau de Parfum spray (100ml as stated by the supplier)", "Roberto Cavalli Signature body lotion, 100ml"),
      how("Smooth the body lotion over clean, dry skin.",
          "Spray the Eau de Parfum onto pulse points such as the wrists and neck.")],
     [("Brand", "Roberto Cavalli"), ("Product Name", "Signature Eau de Parfum Gift Set"), ("Concentration", "Eau de Parfum (EDP)"),
      ("Volume", "100ml / 3.4 fl oz Eau de Parfum + 100ml Body Lotion"), ("Gender", "Women"),
      ("Fragrance Family", "Amber · Floral · Spicy"), ("Best For", "Evenings, dates and special occasions – autumn and winter especially")],
     [("Layer it up", "the body lotion and Eau de Parfum share the Signature scent for a softer, longer-lasting veil."),
      ("Glamour with warmth", "a creamy vanilla-tonka finish gives the fragrance a sensual, grown-up feel."),
      ("Perfect for evenings", "rich enough for dinners and nights out in the cooler months."),
      ("An elegant present", "a two-piece set that is easy to give to someone who loves warm, feminine scents.")],
     [("What does Roberto Cavalli Signature smell like?", "Warm and sensual: a spicy pink pepper opening, a bright orange blossom heart and a creamy base of benzoin, tonka bean and vanilla."),
      ("How should I use the body lotion with the perfume?", "Apply the lotion to dry skin first, then spray the Eau de Parfum on your pulse points – the lotion gives the fragrance something to cling to."),
      ("Is it a daytime or evening fragrance?", "Its warm amber-vanilla character makes it especially lovely for evenings and cooler weather, though a light spritz works in the day too.")],
     "needs-review",
     "NEEDS REVIEW – SIZE: Kruidvat NL 6692712 lists EAN 8056860213670 as 'Cavalli Signature' gift set with 30ml EDP + 100ml body lotion (EUR 24.99), not 100ml EDP as in the supplier name. Please check the EDP size on the pack before publishing (title/specs use the supplier's 100ml). "
     "Notes: pink pepper (top), orange blossom (heart), benzoin + tonka bean + vanilla (base) = Kruidvat + Notino UK ROC01180 (Signature set). Amber floral = Kruidvat; oriental floral = Notino. "
     "Body lotion 100ml = Kruidvat + Notino + Roberto Cavalli CH site (Signature holiday set). Lotion-then-spray use = Kruidvat. Supplier category Bath & Body kept (taxonomy Bath & Body Gift Sets). Women = supplier + sources.")

# ---------------------------------------------------------------- 4 Sol de Janeiro GlowMotions Rio Sunset Bronze 75ml
SDJ = "Sol de Janeiro"
item(BB, "0810912035676", "Sol de Janeiro GlowMotions Rio Sunset Bronze Glow Oil 75ml", SDJ, "Women", "37.49", 5,
     "Body Oil", "75", "ml", "body-oil", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [SDJ, "Women", "Bath & Body", "Body Oil", "Glow Oil", "GlowMotions", "Shimmer", "Cheirosa 62", "Bronze"],
     ("Sol de Janeiro GlowMotions Rio Sunset Bronze Glow Oil 75ml – Shimmer",
      "Shop Sol de Janeiro GlowMotions Rio Sunset Bronze Glow Oil 75ml: a bronze shimmer body oil with cupuaçu butter and açaí oil, scented with Cheirosa '62."),
     "A pearly bronze shimmer oil that lights up shoulders, collarbones and legs, enriched with cupuaçu butter and açaí oil and wrapped in the Cheirosa '62 scent.",
     "Sol de Janeiro GlowMotions Rio Sunset Bronze Glow Oil 75ml is a women's shimmering body oil that leaves skin with a soft, sun-kissed bronze glow. "
     "Its pearly, luminous finish catches the light on the shoulders, collarbones and calves, and you can build it up for more radiance. "
     "Cupuaçu butter, açaí oil and coconut oil nourish and soften the skin as it glows. "
     "It carries Cheirosa '62, the brand's signature gourmand scent of pistachio, almond and salted caramel known from Brazilian Bum Bum Cream.",
     [keys(("Cupuaçu butter", "helps lock in moisture for soft, supple skin."),
           ("Açaí oil", "rich in fatty acids to help keep skin smooth."),
           ("Coconut oil", "moisturises and is rich in vitamin E."),
           ("Mica and iron oxides", "give the pearly bronze shimmer.")),
      ("Scent", "<p>Cheirosa '62 – a warm gourmand: pistachio and almond up top, heliotrope and jasmine petals in the heart, and vanilla, salted caramel and sandalwood at the base.</p>"),
      how("Apply to clean, dry skin.",
          "Pump into your hands and blend over shoulders, collarbones, arms and legs for an even glow.",
          "Add more pumps for more shimmer; for the best finish, skip body moisturiser beforehand.")],
     [("Brand", SDJ), ("Product Name", "GlowMotions Rio Sunset Bronze Glow Oil"), ("Product Type", "Shimmer body oil"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Shade / Finish", "Rio Sunset Bronze – pearly bronze shimmer"),
      ("Key Ingredients", "Cupuaçu butter, açaí oil, coconut oil"), ("Scent", "Cheirosa '62 (gourmand)"),
      ("Best For", "Summer days and nights out, holidays and party season")],
     [("Instant sun-kissed glow", "a soft bronze shimmer that makes skin look radiant in seconds."),
      ("Buildable radiance", "keep it subtle or add another pump for more glow."),
      ("Care as well as colour", "nourishing cupuaçu, açaí and coconut leave skin soft."),
      ("The Cheirosa '62 scent", "the much-loved pistachio-caramel fragrance from Brazilian Bum Bum Cream.")],
     [("Is it a self-tan?", "No. It is a shimmering glow oil, so the bronze glow sits on the skin and washes off – it does not develop a tan."),
      ("Should I moisturise first?", "For the best finish, apply it to clean, dry skin and skip body moisturiser beforehand – the oil itself helps nourish the skin."),
      ("Does it contain SPF?", "No. It has no sun protection, so apply your sunscreen separately when you are in the sun.")],
     "done",
     "Identity/size: Lookfantastic 15782495 + 14265773, Harrods 7294496, ASOS 207772115 (GlowMotions Rio Sunset Bronze Glow Oil 75ml); supplier EAN 0810912035676 not shown on any retailer page found. "
     "Bronze pearly shimmer, shoulders/collarbones/calves, how to use (clean dry skin, skip moisturiser, pump more for more glow) = LF x2 + Sephora US. "
     "Cupuaçu butter + açaí oil + coconut oil = LF + Harrods + Sephora. Cheirosa '62 = LF + Harrods + Sephora + ASOS; Cheirosa '62 notes = LF 15782495 + LF 14265773 (brand copy) – also on other SDJ drafts. "
     "No SPF = not listed anywhere; mica/iron oxides = Harrods + LF INCI. Supplier gender Women kept. Taxonomy Body Oil (no target-gender).")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
