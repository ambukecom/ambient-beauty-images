import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c22"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EA, YA = "Elizabeth Arden", "Yardley"

# ---------------------------------------------------------------- 1 Yardley Lily of the Valley EDT 125ml
frag(bc="5060322952314", vendor=YA, title="Yardley Lily of the Valley Eau de Toilette 125ml", gender="Women", size="125", price="19.99", qty=5,
     pyr=[("Top", "Pear"), ("Heart", "Lily of the Valley, Freesia"), ("Base", "Musk")],
     family="White Floral · Fruity · Musky", best_for="Daytime, the office and spring weekends – spring and summer especially",
     hook="A light, feminine white floral – juicy pear opening onto delicate lily of the valley and freesia over a soft musk.",
     opening="Yardley Lily of the Valley Eau de Toilette 125ml is a women's fragrance from Yardley London's Traditional Classics collection, a light and feminine take on one of the house's best-loved spring flowers. "
             "It opens with a fresh, fruity pear accord that adds a gentle sweetness. "
             "The heart is a bouquet of lily of the valley blended with freesia – this is where the name comes through, with the clean, green and dewy character of the flower itself. "
             "It settles on a soft, musky base that keeps the florals close and comforting on the skin. "
             "As an eau de toilette it is airy and easy to reapply through the day.",
     love=[("A British classic", "a signature floral from Yardley London, one of the oldest British fragrance houses."),
           ("Fresh, never heavy", "a light white floral that feels clean and uplifting from morning to evening."),
           ("Generous 125ml bottle", "a large size made for everyday spritzing."),
           ("Thoughtfully made", "cruelty-free, suitable for vegans and made with a vegetable-derived alcohol base.")],
     faqs=[("What does Yardley Lily of the Valley smell like?", "Like a fresh spring bouquet: a juicy pear opening, a soft, green-floral heart of lily of the valley and freesia, and a gentle musky finish."),
           ("Is it suitable for everyday wear?", "Yes. It is a light eau de toilette, so it suits the office and daytime and can be reapplied whenever you want a refresh."),
           ("Can I layer it with other Yardley Lily of the Valley products?", "Yes. Yardley suggests spraying it on pulse points after using its bath and body products, and refreshing during the day with the matching body spray.")],
     note="EAN 5060322952314 = McGrocer (Yardley London EDT Lily for women 125ml). 125ml EDT = Yardley UK site + Boots 10192629 + McGrocer. "
          "Notes = Yardley UK site + Boots (pear / lily of the valley + freesia / musk); McGrocer adds jasmine, hyacinth and white woods – left out (only one source). "
          "White floral + Traditional Classics = Yardley site + Boots. Cruelty-free, vegan, vegetable-derived alcohol = Yardley site + Boots; naturally-derived % left out (Yardley 94% vs Boots 90%). "
          "Layering/how to use = Yardley site. Women = supplier + sources.",
     seo_t="Yardley Lily of the Valley Eau de Toilette 125ml – Women's Floral",
     seo_d="Shop Yardley Lily of the Valley 125ml Eau de Toilette for women. A light white floral with pear, freesia and soft musk. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Musky"], fr=["Floral", "Fruity"], pname="Lily of the Valley", **EDT)

# ---------------------------------------------------------------- 2 Advanced Light Ceramide Capsules 30
item("Skincare", "0085805211554", "Elizabeth Arden Advanced Light Ceramide Capsules Strengthening & Refining Serum 30 Capsules", EA, "Unisex", "28.49", 5,
     "Face Serum", "", "", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [EA, "Unisex", "Skincare", "Face Serum", "Ceramide Capsules", "Ceramides", "Pore Refining", "Combination Skin", "Oily Skin"],
     ("Elizabeth Arden Advanced Light Ceramide Capsules Serum 30 – Pores",
      "Shop Elizabeth Arden Advanced Light Ceramide Capsules Serum, 30 capsules. A lightweight ceramide serum that strengthens skin and refines the look of pores."),
     "A lightweight, single-dose ceramide serum that strengthens the skin barrier and visibly refines pores for a balanced, radiant look.",
     "Elizabeth Arden Advanced Light Ceramide Capsules Strengthening & Refining Serum comes as 30 single-use capsules and is a unisex face serum made especially for combination and oily skin. "
     "It is the lighter, fast-absorbing version of the brand's famous Ceramide Capsules, designed to strengthen the skin barrier while visibly reducing the look of pores. "
     "Skin-identical phytoceramides work alongside peptides and hemi-squalane, with plant oils such as meadowfoam, macadamia and moringa seed oil, to leave skin balanced, clearer-looking and radiant. "
     "Each capsule holds a pre-measured dose, so the formula stays fresh until the moment you use it.",
     [keys(("Skin-identical phytoceramides (Ceramide NP, phytosphingosine)", "help reinforce the skin's moisture barrier."),
           ("Peptides", "support a smoother, more refined-looking surface."),
           ("Hemi-squalane", "a light emollient that softens without heaviness."),
           ("Meadowfoam, macadamia and moringa seed oils", "plant oils that nourish and condition.")),
      how("Use morning or evening after cleansing.",
          "Twist the tab to open one capsule.",
          "Squeeze the serum onto your fingertips.",
          "Sweep over the face and neck, then follow with your moisturiser.")],
     [("Brand", EA), ("Product Name", "Advanced Light Ceramide Capsules Strengthening & Refining Serum"), ("Product Type", "Face serum in single-dose capsules"),
      ("Quantity", "30 capsules"), ("Gender", "Unisex"), ("Skin Type", "Ideal for combination and oily skin"),
      ("Key Ingredients", "Phytoceramides, peptides, hemi-squalane, plant seed oils"), ("Best For", "Strengthening the skin barrier and refining the look of pores")],
     [("Lighter ceramide care", "all the barrier-strengthening idea of Ceramide Capsules in a faster-absorbing texture for oilier skin."),
      ("Visibly refined pores", "helps skin look smoother and more even."),
      ("Fresh every time", "single-dose capsules keep each application measured and protected."),
      ("Travel-friendly", "capsules are easy to pack for trips and gym bags.")],
     [("How is it different from the original Ceramide Capsules?", "Advanced Light is the lighter, faster-absorbing version, made with combination and oily skin in mind and with an extra focus on refining the look of pores."),
      ("Can I use it morning and night?", "Yes. Apply one capsule after cleansing in the morning or the evening, then follow with moisturiser (and SPF during the day)."),
      ("Is it suitable during pregnancy?", "Boots lists it as not suitable for pregnant women, so check with your doctor or pharmacist before using it if you are pregnant.")],
     "done",
     "Supplier EAN 0085805211554 not found on retailer pages (no EAN shown on Boots/LF) – name + count match. 30 capsules = Boots 10325446 + Lookfantastic 14237625 (+ Sephora UK, M&S titles). "
     "Ceramide NP/phytosphingosine, peptides, hemi-squalane = Boots + LF; meadowfoam/macadamia/moringa = Boots + LF INCI. Combination/oily skin = Boots + LF. Barrier + pores + balanced radiant = Boots + LF. "
     "How to use (twist, squeeze, face and neck) = Boots + LF; morning or night = LF. Not suitable in pregnancy = Boots only (worded as Boots). Fragrance/vegan claims not stated – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Eight Hour Cream Skin Protectant 30ml
item("Skincare", "0085805546649", "Elizabeth Arden Eight Hour Cream Skin Protectant 30ml", EA, "Women", "17.49", 4,
     "Face Balm", "30", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [EA, "Women", "Skincare", "Skin Protectant", "Eight Hour", "Multi-Purpose Balm", "Dry Skin", "Lip & Cuticle Care"],
     ("Elizabeth Arden Eight Hour Cream Skin Protectant 30ml – Multi-Use Balm",
      "Shop Elizabeth Arden Eight Hour Cream Skin Protectant 30ml, the iconic multi-use balm that soothes and protects dry, chapped skin, lips and cuticles."),
     "The cult multi-tasking balm since 1930 – rich petrolatum, vitamin E and a soothing beta-hydroxy compound to rescue dry, chapped skin.",
     "Elizabeth Arden Eight Hour Cream Skin Protectant 30ml is a women's multi-purpose skin balm and the handbag-sized version of the formula Miss Arden created in 1930. "
     "It seals in moisture and helps protect dry, chapped or rough skin, soothing minor irritations and leaving skin soft for hours. "
     "The apricot-coloured balm combines petrolatum with vitamin E and a skin-soothing beta-hydroxy compound, and carries the brand's light, herbal scent. "
     "It works almost anywhere: on lips, cuticles, elbows, knees and feet, as an overnight rescue for very dry patches, or as a touch of sheen on the cheekbones and a brow groomer.",
     [keys(("Petrolatum", "forms a protective layer that seals in moisture."),
           ("Vitamin E", "a conditioning antioxidant."),
           ("Beta-hydroxy compound (salicylic acid)", "helps soothe rough, irritated-feeling skin.")),
      how("Apply a small amount wherever skin feels dry or chapped – lips, hands, cuticles, elbows, knees or feet.",
          "Use as often as needed; a little goes a long way.",
          "For very dry areas, apply a thicker layer and leave on overnight.",
          "Dab a touch onto the cheekbones for sheen or use it to tame brows.")],
     [("Brand", EA), ("Product Name", "Eight Hour Cream Skin Protectant"), ("Product Type", "Multi-purpose skin protectant balm"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry, chapped or rough skin; listed for all skin types"),
      ("Key Ingredients", "Petrolatum, vitamin E, salicylic acid"), ("Best For", "Lips, cuticles, elbows, hands and dry patches – all year round")],
     [("A true beauty icon", "the original 1930 Elizabeth Arden formula, still a handbag essential nearly a century later."),
      ("One tube, many uses", "from chapped lips and cuticles to brows and a dewy cheekbone highlight."),
      ("Handbag-sized", "the 30ml tube fits in any bag, desk drawer or travel kit."),
      ("Winter rescue", "a go-to for wind-chapped skin and dry hands in the colder months.")],
     [("Can I use it on my lips?", "Yes. It is one of the most popular ways to use it – a thin layer seals in moisture on dry or chapped lips."),
      ("Is it scented?", "Yes. The classic formula has a light, herbal fragrance. Elizabeth Arden also makes a separate Lightly Scented version."),
      ("Is the 30ml the same formula as the 50ml?", "Yes. This is the same Eight Hour Cream Skin Protectant in a smaller, handbag-friendly tube.")],
     "done",
     "Supplier EAN 0085805546649 not found online (EA UK shows 085805425234 for the 50ml) – name + 30ml match. 30ml = John Lewis 2407321 + Lookfantastic 11189273 (+ Sephora UK, Gorgeous Shop). "
     "Petrolatum + beta-hydroxy + vitamin E = John Lewis + LF; salicylic acid = EA UK INCI. 1930 = John Lewis + EA UK. Apricot colour = John Lewis + LF. Herbal scent + Lightly Scented version = EA UK site. "
     "Uses (lips, cuticles, elbows, knees, feet, overnight, brows, cheek sheen) = EA UK + LF. All skin types = John Lewis. Supplier gender Women kept (product is marketed unisex).")

# ---------------------------------------------------------------- 4 Retinol + HPR Ceramide Capsules 30
item("Skincare", "0085805525262", "Elizabeth Arden Retinol + HPR Ceramide Capsules Rapid Skin Renewing Serum 30 Capsules", EA, "Unisex", "28.49", 5,
     "Face Serum", "", "", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [EA, "Unisex", "Skincare", "Face Serum", "Retinol", "Ceramide Capsules", "Anti-Ageing", "Peptides"],
     ("Elizabeth Arden Retinol + HPR Ceramide Capsules Serum 30 – Anti-Ageing",
      "Shop Elizabeth Arden Retinol + HPR Ceramide Capsules Serum, 30 capsules. Retinol, HPR, ceramides and peptides to smooth lines and renew skin texture."),
     "A potent yet gentle retinol serum in single-dose capsules – pure retinol and HPR with ceramides and peptides for smoother, renewed-looking skin.",
     "Elizabeth Arden Retinol + HPR Ceramide Capsules Rapid Skin Renewing Serum comes as 30 single-use capsules and is a unisex anti-ageing face serum. "
     "It pairs pure retinol with HPR (hydroxypinacolone retinoate), a next-generation retinoid, to visibly smooth fine lines and wrinkles, refine pores and improve tone and texture. "
     "Moisture barrier-strengthening ceramides, firming peptides and soothing botanicals such as colloidal oatmeal and bisabolol are built in to help keep skin comfortable, which is why the brand calls it gentle enough for first-time retinol users. "
     "Each pre-measured capsule keeps the formula fresh and protected until you use it.",
     [keys(("Retinol and HPR (hydroxypinacolone retinoate)", "two retinoids that work to renew the look of skin and soften fine lines."),
           ("Ceramide NP and phytosphingosine", "help lock in moisture and support the skin barrier."),
           ("Peptides (palmitoyl tetrapeptide-7, palmitoyl tripeptide-1)", "help skin look firmer."),
           ("Colloidal oatmeal and bisabolol", "soothing botanicals that help keep skin comfortable.")),
      how("After cleansing, twist the capsule tab to open it.",
          "Squeeze the serum onto your fingertips and smooth over the face and neck.",
          "Follow with your moisturiser.",
          "Always use SPF during the day, as retinoids make skin more sensitive to the sun.")],
     [("Brand", EA), ("Product Name", "Retinol + HPR Ceramide Capsules Rapid Skin Renewing Serum"), ("Product Type", "Retinol face serum in single-dose capsules"),
      ("Quantity", "30 capsules"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; gentle enough for first-time retinol users"),
      ("Key Ingredients", "Retinol, HPR, ceramides, peptides, colloidal oatmeal, bisabolol"), ("Best For", "Fine lines, wrinkles, uneven texture and tone")],
     [("Double retinoid power", "pure retinol plus next-generation HPR in one formula for visible renewal."),
      ("Comfort built in", "ceramides and soothing botanicals help keep skin calm while it renews."),
      ("Fresh, precise doses", "airtight single-use capsules protect the retinol and give the right amount every time."),
      ("Retinol-beginner friendly", "designed to be gentle enough for first-time retinol users.")],
     [("What is HPR?", "HPR (hydroxypinacolone retinoate) is a next-generation retinoid. Here it works alongside pure retinol to help renew the look of skin with less of the typical retinol discomfort."),
      ("Is it suitable if I have never used retinol before?", "Yes. Elizabeth Arden describes it as gentle enough for first-time retinol users. Start slowly, watch how your skin responds and always wear SPF during the day."),
      ("How is it different from the Advanced Ceramide Capsules?", "The Advanced Ceramide Capsules focus on hydration and the skin barrier, while this serum adds retinol and HPR to target fine lines, wrinkles, pores and texture.")],
     "done",
     "EAN 0085805525262 = Activeskin AU (SKU 85805525262, Retinol + HPR Ceramide Capsules 30 pieces). 30 capsules = Lookfantastic 15147256 + M&S hbp60680317 + Activeskin. "
     "Retinol + HPR + ceramides + peptides + soothing botanicals = LF + M&S + Activeskin; full INCI names (ceramide NP, phytosphingosine, peptides, colloidal oatmeal, bisabolol) = LF. "
     "Gentle enough for first-time users = LF + Activeskin. Fine lines/wrinkles/pores/tone/texture claims = M&S + Activeskin + LF. Day and night use = LF + Activeskin; follow with moisturiser + SPF = LF. "
     "Clinical % claims left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Visible Brightening Bounce Cream 50ml
item("Skincare", "0085805376994", "Elizabeth Arden Visible Brightening Clearly Radiant Bounce Cream 50ml", EA, "Unisex", "31.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [EA, "Unisex", "Skincare", "Moisturiser", "Gel Cream", "Visible Brightening", "Niacinamide", "Dark Spots", "Brightening"],
     ("Elizabeth Arden Visible Brightening Bounce Cream 50ml – Niacinamide",
      "Shop Elizabeth Arden Visible Brightening Clearly Radiant Bounce Cream 50ml, a niacinamide gel cream that brightens, plumps and fades dark spots."),
     "A whipped, bouncy gel cream with pure niacinamide that instantly brightens, smooths and plumps for a clear, radiant complexion.",
     "Elizabeth Arden Visible Brightening Clearly Radiant Bounce Cream 50ml is a unisex brightening moisturiser for all skin types and tones. "
     "Its whipped gel-cream texture feels light and refreshing yet deeply hydrating, and it works straight away to visibly brighten, smooth texture and plump the skin. "
     "With continued use it helps fade the look of several types of dark spots and discolouration for a more even tone. "
     "The formula is built around 99% pure niacinamide, supported by pomegranate seed extract with SymWhite 377, pro-vitamin B5 and the brand's Pigmentfix Technology.",
     [keys(("99% pure niacinamide (vitamin B3)", "helps brighten and even out skin tone."),
           ("Pomegranate seed extract and SymWhite 377", "target the look of dark spots and discolouration."),
           ("Pro-vitamin B5", "helps hydrate and soften."),
           ("Pigmentfix Technology", "Elizabeth Arden's complex for a clearer, more even-looking tone.")),
      how("Apply to cleansed face and neck, morning and evening.",
          "Massage in with upward strokes until absorbed.",
          "Follow with SPF during the day.")],
     [("Brand", EA), ("Product Name", "Visible Brightening Clearly Radiant Bounce Cream"), ("Product Type", "Brightening gel cream moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types and tones"),
      ("Key Ingredients", "Niacinamide, pomegranate seed extract, SymWhite 377, pro-vitamin B5"), ("Best For", "Dullness, dark spots and uneven skin tone – morning and evening")],
     [("Instant radiance", "skin looks brighter and smoother straight after applying."),
      ("Bouncy, whipped texture", "a light gel cream that hydrates without any heavy feel."),
      ("Targets dark spots", "helps fade the look of discolouration for a more even complexion over time."),
      ("For every skin tone", "designed to suit all skin types and tones.")],
     [("Does it contain SPF?", "No. It has no sun protection, so follow with an SPF during the day – this also helps stop dark spots coming back."),
      ("Is it heavy enough for dry skin?", "It is a lightweight gel cream but deeply hydrating, so it suits dry skin as well as oilier types; very dry skin may like a richer cream on top at night."),
      ("Can I use it with other serums?", "Yes. Apply it after your serum as the moisturising step of your morning and evening routine.")],
     "done",
     "EAN 0085805376994 = Elizabeth Arden UK site (barcode 085805376994). 50ml = Adore Beauty AU + Dermstore + Myer + Ballantynes (EA UK image 1.7 oz). "
     "Whipped/bouncy gel cream + instant brighten, smooth, plump + fades dark spots = EA UK + Adore Beauty. 99% pure niacinamide = EA UK + Adore; pomegranate/SymWhite 377, pro-vitamin B5, Pigmentfix = EA UK only (brand site). "
     "All skin types and tones = EA UK + Adore. How to use (AM/PM, upward, SPF after) = EA UK + Adore. No SPF = EA UK. Clinical 14-day claim left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Visible Difference Refining Moisture Cream 75ml
item("Skincare", "0085805445942", "Elizabeth Arden Visible Difference Refining Moisture Cream 75ml", EA, "Women", "21.99", 5,
     "Face Cream", "75", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [EA, "Women", "Skincare", "Moisturiser", "Face Cream", "Visible Difference", "Hydrating", "Fine Lines"],
     ("Elizabeth Arden Visible Difference Refining Moisture Cream 75ml – Face",
      "Shop Elizabeth Arden Visible Difference Refining Moisture Cream 75ml, a classic face cream with squalane and olive oil that smooths fine lines and dryness."),
     "A classic, fast-absorbing face cream that forms a barrier against moisture loss, smoothing dryness and fine lines for supple, glowing skin.",
     "Elizabeth Arden Visible Difference Refining Moisture Cream 75ml is a women's hydrating face and neck cream from the long-running Visible Difference range. "
     "Its emollient yet lightweight, non-greasy formula helps form a barrier against moisture loss, so dull, tired skin feels softer and looks more supple and radiant. "
     "Glycerin, squalane and olive fruit oil provide the moisture, with panthenol, vitamin E and a form of vitamin A (retinyl palmitate) to condition the skin, and the brand says fine lines and dryness look visibly reduced within 14–21 days. "
     "It is delicately scented with freesia, mandarin, rhubarb and pineapple.",
     [keys(("Glycerin and squalane", "draw in and hold moisture for softer skin."),
           ("Olive fruit oil and beeswax", "emollients that help form a barrier against moisture loss."),
           ("Panthenol and vitamin E", "conditioning and antioxidant care."),
           ("Retinyl palmitate", "a gentle form of vitamin A.")),
      how("Apply every morning and/or evening after cleansing.",
          "Smooth over the face and neck with light, upward strokes until absorbed.",
          "Use SPF during the day.")],
     [("Brand", EA), ("Product Name", "Visible Difference Refining Moisture Cream"), ("Product Type", "Hydrating face and neck cream"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; ideal for dry, dull or dehydrated skin"),
      ("Key Ingredients", "Glycerin, squalane, olive fruit oil, panthenol, vitamin E"), ("Best For", "Daily moisture, morning and evening")],
     [("A trusted classic", "the Visible Difference cream that has been a dressing-table staple for decades."),
      ("Rich yet non-greasy", "an emollient feel that absorbs quickly and leaves no greasy film."),
      ("Visible results", "the brand says fine lines and dryness look reduced within 14–21 days of daily use."),
      ("A delicate scent", "a soft fragrance of freesia, mandarin, rhubarb and pineapple.")],
     [("Can I use it day and night?", "Yes. It is designed for daily use in the morning and/or evening on the face and neck."),
      ("Is it fragranced?", "Yes. It has a delicate scent of freesia, mandarin, rhubarb and pineapple, so patch test first if your skin is sensitive to fragrance."),
      ("Does it contain SPF?", "No. It is a moisturiser without sun protection, so add an SPF as the last step of your morning routine.")],
     "done",
     "Supplier EAN 0085805445942 (stockfile also lists 0085805703332) not found on retailer pages – name + 75ml match. 75ml = Lookfantastic 11195549 + Escentual + Zalando + Walmart. "
     "Barrier against moisture loss + lightweight/fast-absorbing = Escentual + LF. Glycerin, squalane, olive oil, beeswax, panthenol, tocopherol, retinyl palmitate = Escentual + LF INCI. "
     "Freesia/mandarin/rhubarb/pineapple scent = Escentual + LF. 14-21 days = Escentual only (worded as brand claim). All skin types = Escentual. How to use (face + neck, AM/PM) = Escentual + LF. "
     "'Refining Moisture Cream' vs 'Moisture Cream Complex' naming varies by retailer (LF has two pages) – not claimed as identical. No SPF in INCI. Supplier gender Women kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
