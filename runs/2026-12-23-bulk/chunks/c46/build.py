import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
TAXON["hair-oil"] = "hb-3-10-14-2"
TAXON["hair-kit"] = "hb-3-10-1"
MO["product-form"]["Lotion"] = "652383027540"
MO["product-form"]["Foam"] = "186960413012"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def inside(t): return ("What's Inside", f"<p>{t}</p>")
SAFE = "Always read and follow the safety directions and warnings on the pack before use."

# ---------------------------------------------------------------- 1 Twister Curl Shampoo 350ml
item("Haircare", "8432225113920", "Revlon ProYou The Twister Curl Moisturizing Shampoo 350ml", RV, "Unisex", "15.99", 4,
     "Shampoo", "350", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [RV, "Unisex", "Haircare", "Shampoo", "ProYou", "The Twister", "Curly Hair", "Wavy Hair", "Moisturising"],
     ("Revlon ProYou The Twister Curl Moisturizing Shampoo 350ml – Curly Hair",
      "Shop Revlon ProYou The Twister Curl Moisturizing Shampoo 350ml, a gentle cleanser that hydrates and defines curls and waves. Free UK delivery over £40."),
     "A softening, moisture-giving wash for curls and waves, made with coconut and panthenol for bounce and shine.",
     "Revlon ProYou The Twister Curl Moisturizing Shampoo 350ml is a unisex salon shampoo created for curly and wavy hair. "
     "It cleanses gently without disturbing the natural curl pattern, while panthenol and a curl-definition polymer help each ringlet look shaped and springy rather than weighed down. "
     "Coconut helps leave hair soft and glossy, so curls feel moisturised from the very first wash. "
     "Pair it with the matching ProYou The Twister conditioner for a complete curl routine.",
     [keys(("Panthenol (provitamin B5)", "helps hair hold on to moisture and supports elasticity."),
           ("Coconut", "adds softness and shine to dry-feeling curls."),
           ("Curl-definition polymer", "helps give weightless definition to curls and waves.")),
      how("Apply to wet hair.", "Massage gently into the scalp and through the lengths.",
          "Rinse thoroughly and follow with the ProYou The Twister conditioner.",
          "Avoid contact with the eyes; if it gets into the eyes, rinse with water.")],
     [("Brand", RV), ("Product Name", "ProYou The Twister Curl Moisturizing Shampoo"), ("Product Type", "Moisturising shampoo"),
      ("Size", "350ml"), ("Gender", "Unisex"), ("Hair Type", "Curly and wavy hair"), ("Best For", "Everyday cleansing of curls and waves")],
     [("Curl-friendly cleanse", "washes away build-up without flattening your natural pattern."),
      ("Soft, bouncy finish", "coconut and panthenol leave curls supple and shiny."),
      ("Definition without weight", "helps curls look shaped and springy, not heavy."),
      ("Handy everyday size", "a 350ml bottle that fits easily into a shower routine or a gym bag.")],
     [("Is this shampoo suitable for wavy hair as well as curls?", "Yes. Revlon designed The Twister range for both curly and wavy hair, so it suits loose waves through to tighter curls."),
      ("Will it make my curls feel heavy?", "No – it is built to give weightless definition, cleansing gently while adding moisture so curls keep their bounce."),
      ("What should I use after it?", "Revlon recommends following with ProYou The Twister conditioner to complete the moisture and definition routine.")],
     "done",
     "EAN 8432225113920 = Superdrug (mp-00530313, curly & wavy hair, definition polymer + panthenol, definition/shine/softness) + Perfumes Club (EAN, curly hair, coconut + vitamin B5, gentle cleanse, wet hair/massage/rinse, pair with Twister conditioner) + Galaxus DE (GTIN, curly/wavy, hydrated/shiny). "
     "Humidity frizz and 'Curl Boost'/'Insta Bounce' tech names only on single sources – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Nutri Color Filters 1002 200ml (supplier gender Women)
item("Haircare", "8007376073906", "Revlon Nutri Color Filters 3 in 1 Cream 200ml – 1002 Pale Platinum", RV, "Women", "20.99", 5,
     "Hair Colourant", "200", "ml", "hair-color", GPC["hair-care"], {"product-form": ["Cream"]},
     [RV, "Women", "Haircare", "Hair Colour", "Nutri Color Filters", "Semi-Permanent", "Platinum", "Blonde Toning"],
     ("Revlon Nutri Color Filters 200ml 1002 Pale Platinum – Blonde Toner",
      "Shop Revlon Nutri Color Filters 3 in 1 Cream 200ml in 1002 Pale Platinum, a cool toning mask to refresh platinum blonde hair. Free UK delivery over £40."),
     "A cool, silvery platinum toning cream that brightens very light blonde hair while it conditions.",
     "Revlon Nutri Color Filters 3 in 1 Cream 200ml in 1002 Pale Platinum (Platino Clarisimo) is a semi-permanent colour, care and shine treatment for women with platinum or very light blonde hair. "
     "Shade 1002 works as a toning filter, giving a clear, cool silver-blonde with a soft iridescent sheen and helping to calm unwanted warm or yellow tones between colour appointments. "
     "Ionic pigments deposit the tone directly, while provitamin B5 conditions so hair is left smooth, soft and glossy. "
     "The 200ml tube gives plenty of product for regular top-ups on longer hair.",
     [keys(("Provitamin B5 (panthenol)", "nourishes and conditions while the colour develops."),
           ("Ionic pigments", "deposit cool platinum tone straight onto the hair."),
           ("Conditioning cream base", "colour, care and shine in a single step.")),
      how("Wash hair and towel-dry until damp.",
          "Wearing gloves, spread the cream evenly through the hair.",
          "Leave for 3 to 15 minutes, depending on how strong you want the cool tone.",
          "Rinse well until the water runs clear.",
          SAFE)],
     [("Brand", RV), ("Product Name", "Nutri Color Filters 3 in 1 Cream"), ("Shade", "1002 Pale Platinum (Platino Clarisimo)"),
      ("Product Type", "Semi-permanent toning colour cream"), ("Size", "200ml"), ("Gender", "Women"),
      ("Best For", "Refreshing platinum and very light blonde hair")],
     [("Cooler, brighter blonde", "helps neutralise brassy warmth for a clean platinum finish."),
      ("Treatment and toner in one", "conditions with provitamin B5 while it tones."),
      ("You control the result", "a short leave-on gives a subtle refresh, a longer one a deeper silver tone."),
      ("Generous tube", "200ml is ideal for long hair or frequent toning.")],
     [("What hair is 1002 Pale Platinum made for?", "It is designed for platinum and very light blonde hair. On darker blondes or brunettes the cool tone will hardly show."),
      ("Will it remove yellow tones?", "It is a cool toning filter that helps reduce the look of unwanted warm and yellow tones, leaving blonde looking cleaner and brighter."),
      ("How long does the colour last?", "It is a semi-permanent cream, so the tone gradually fades with washing – reapply whenever your blonde starts to look warm again.")],
     "done",
     "Shade 1002 = Pale Platinum in English (Zalando DE + Galaxus CH/AT listings; supplier/Spanish name Platino Clarisimo). Cool silver blonde with slight iridescence, refresh platinum = Zalando; platinum/very light blonde, neutralise yellow/warm tones, conditions, shine, gloves, towel-dried = Cosmetify (200ml listing). "
     "Panthenol + ionic pigments, towel-dried, 3–15 min = Zalando + range sources in c45 (Caretobeauty, Sally UK). 200ml size = Cosmetify + supplier. EAN 8007376073906 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Nutri Nourishing Colour Mask 000 Crystal Clear 200ml
item("Haircare", "8007376075085", "Revlon Nutri Nourishing Colour Mask 200ml – 000 Crystal Clear", RV, "Unisex", "20.99", 4,
     "Hair Mask", "200", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [RV, "Unisex", "Haircare", "Hair Mask", "Nutri Color", "Clear", "Gloss", "Vegan"],
     ("Revlon Nutri Nourishing Colour Mask 200ml 000 Crystal Clear – Gloss",
      "Shop Revlon Nutri Nourishing Colour Mask 200ml in 000 Crystal Clear, a vegan pigment-free mask for glassy shine and softer hair. Free UK delivery over £40."),
     "A pigment-free, vegan gloss mask that adds glass-like shine and conditioning – or softens any Nutri shade.",
     "Revlon Nutri Nourishing Colour Mask 200ml in 000 Crystal Clear is a unisex, semi-permanent conditioning mask from Revlon Professional's Nutri Color family, made without any tint. "
     "Used on its own, it boosts shine and leaves hair feeling nourished, so it suits natural and coloured hair, light or dark. "
     "Mixed into any other shade in the intermixable range, it dilutes the pigment for a softer, more pastel result. "
     "The vegan formula is ammonia- and peroxide-free and contains 89% naturally derived ingredients.",
     [keys(("Provitamin B5", "hydrates and nourishes the hair."),
           ("Behentrimonium chloride", "smooths, conditions and helps detangle."),
           ("Pigment-free base", "pure shine and care with no colour deposit.")),
      how("Apply to clean, damp hair and distribute evenly (wear gloves if mixing with a coloured shade).",
          "Leave on for about 3 minutes, or longer when mixed with a shade for a more vibrant tone on pre-lightened hair (up to 15 minutes).",
          "Rinse thoroughly with water.",
          "Use alone for shine, or blend with any Nutri Color shade to soften its intensity.")],
     [("Brand", RV), ("Product Name", "Nutri Nourishing Colour Mask (formerly Nutri Color Creme)"), ("Shade", "000 Crystal Clear (no pigment)"),
      ("Product Type", "Vegan conditioning gloss mask"), ("Size", "200ml"), ("Gender", "Unisex"), ("Hair Type", "Natural or coloured, light or dark hair"),
      ("Best For", "Shine boosts and diluting other Nutri shades")],
     [("Glass-like shine", "a clear gloss that makes any hair colour look richer."),
      ("Strength-boosting care", "Revlon reports up to 40% less breakage compared with a non-conditioning shampoo."),
      ("Mixing essential", "softens bright shades into gentler pastel tones."),
      ("Clean formula", "vegan, ammonia-free and peroxide-free.")],
     [("Will Crystal Clear change my hair colour?", "No. 000 Crystal Clear contains no pigment, so it simply adds shine and conditioning to whatever colour you already have."),
      ("Does it cover grey hair?", "No. It is a gloss and care mask, not a colouring product, so it will not cover grey."),
      ("Why would I mix it with another shade?", "Adding Crystal Clear to a coloured Nutri shade dilutes the pigment, giving a softer, lighter tone that is easier to control.")],
     "done",
     "Product = JustMyLook UK (Nutri Nourishing Colour Mask 000 Crystal Clear 200ml: vegan, pigment-free, refresh/tones, intermixable, natural or coloured light/dark hair, no grey coverage, damp hair 3 min / up to 15 min, B5 + behentrimonium chloride, 89% natural, ammonia/peroxide-free, up to 40% less breakage) + Lyko (Nutri Color Crystal Clear 200ml: shine without tint, 3 min, mix into any shade, B5 + behentrimonium chloride, vegan 89%, 40% less breakage). "
     "Apotea SE + Kruidvat NL also list 000 Crystal Clear 200ml. EAN 8007376075085 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Orofluido Elixir 85ml (supplier gender Women)
item("Haircare", "8432225146690", "Revlon Orofluido Argan Oil Elixir 85ml", RV, "Women", "20.49", 5,
     "Hair Serum", "85", "ml", "hair-oil", GPC["hair-care"], {"product-form": ["Liquid"]},
     [RV, "Women", "Haircare", "Hair Oil", "Orofluido", "Argan Oil", "Shine", "Leave-In"],
     ("Revlon Orofluido Argan Oil Elixir 85ml – Women's Shine Hair Oil",
      "Shop Revlon Orofluido Argan Oil Elixir 85ml, a lightweight hair oil with argan, cyperus and linseed oils for soft, glossy hair. Free UK delivery over £40."),
     "The iconic golden hair elixir – argan, cyperus and linseed oils for silky softness and a radiant gloss.",
     "Revlon Orofluido Argan Oil Elixir 85ml is a leave-in beauty oil for women that nourishes, softens and adds shine to every hair type. "
     "Its blend of three natural oils – argan, cyperus (tiger nut) and linseed – helps seal and smooth the cuticle, so hair looks more uniform, feels silky and is easier to control. "
     "It absorbs quickly without leaving a heavy or greasy residue, and wraps hair in Orofluido's signature fragrance. "
     "Use it before styling on damp hair or as a finishing touch on dry lengths.",
     [keys(("Argan oil", "the star ingredient, nourishing and softening the hair."),
           ("Cyperus (tiger nut) oil", "adds smoothness and supports a silky feel."),
           ("Linseed oil", "helps seal the cuticle for gloss and control.")),
      how("Warm a few drops between your palms.",
          "Smooth through damp, towel-dried hair before styling, focusing on the lengths and ends.",
          "For extra shine and control, apply a little to dry hair as a finishing step.",
          "Adjust the amount to your hair's length and thickness. Do not rinse.")],
     [("Brand", "Revlon Professional – Orofluido"), ("Product Name", "Orofluido Argan Oil Elixir"), ("Product Type", "Leave-in hair oil / elixir"),
      ("Size", "85ml"), ("Gender", "Women"), ("Hair Type", "All hair types"), ("Best For", "Daily softness, shine and smooth finishing")],
     [("Instant gloss", "smooths the cuticle for a mirror-like shine."),
      ("Weightless feel", "sinks in quickly with no oily film."),
      ("Wet or dry", "works as a pre-styling treatment and as a finishing oil."),
      ("A beauty-shelf favourite", "the golden bottle makes a lovely gift for anyone who loves glossy hair.")],
     [("Can I use Orofluido on fine hair?", "Yes – it suits all hair types. Fine hair needs only a drop or two, focused on the mid-lengths and ends."),
      ("Should I apply it to wet or dry hair?", "Both. Use it on damp hair before blow-drying for softness, or on dry hair for extra shine and control."),
      ("Which oils does it contain?", "It combines argan, cyperus (tiger nut) and linseed oils.")],
     "done",
     "85ml size = Druni ES (Orofluido Elixir capilar 85ml: argan + Cyperus esculentus + linseed oils, nourishes/softens/strengthens/shine, all hair types) + Cosmetis listing 'Revlon Orofluido Elixir 85ml'. "
     "Three oils, seals/smooths cuticle, uniformity/control, damp towel-dried or dry hair, adjust to length/thickness, absorbs without weight, no rinse = LookFantastic UK (100ml). Amber/vanilla scent only on LookFantastic – described generically. "
     "Orofluido is a Revlon Professional brand; vendor kept as Revlon. EAN 8432225146690 not found online (Revlon 8432225 prefix). Supplier gender Women kept.")

# ---------------------------------------------------------------- 5 Uniq One Curls Treatment 230ml
item("Haircare", "8432225137506", "Revlon Uniq One All in One Curls Treatment 230ml", RV, "Unisex", "21.99", 5,
     "Hair Treatment", "230", "ml", "hair-treatment", GPC["hair-care"], {},
     [RV, "Unisex", "Haircare", "Hair Treatment", "Uniq One", "Curly Hair", "Leave-In", "Vegan", "Heat Protection"],
     ("Revlon Uniq One All in One Curls Treatment 230ml – Leave-In for Curls",
      "Shop Revlon Uniq One All in One Curls Treatment 230ml, a vegan leave-in with 10 benefits incl. 96-hour frizz control. Free UK delivery over £40."),
     "One leave-in, ten curl benefits – definition, bounce and 96-hour frizz control in a single step.",
     "Revlon Uniq One All in One Curls Treatment 230ml is a unisex, vegan leave-in treatment developed for every kind of curl, from loose waves to coils. "
     "It packs ten benefits into one product: it nourishes and repairs damaged curls, enhances natural definition, controls frizz for up to 96 hours and restores elasticity and bounce. "
     "It also gives a light, clean hold, conditions and detangles, protects from heat, boosts shine, helps prevent split ends and leaves curls soft and manageable. "
     "Coconut oil, glycerin and panthenol sit at the heart of the formula.",
     [keys(("Coconut oil", "nourishes and softens curls."),
           ("Glycerin", "draws moisture into the hair for bounce."),
           ("Panthenol", "conditions and helps keep curls supple.")),
      how("Pump the treatment into your palm (5–12 pumps depending on length and density) and rub your hands together.",
          "Apply through wet or damp hair in sections for even coverage.",
          "Detangle with a wide-tooth comb, then scrunch.",
          "Blow-dry with a diffuser or leave to air-dry; no rinsing needed.",
          "To refresh curls between washes, mist hair lightly with water and reapply a little product.")],
     [("Brand", RV), ("Product Name", "Uniq One All in One Curls Treatment"), ("Product Type", "Leave-in curl treatment"),
      ("Size", "230ml"), ("Gender", "Unisex"), ("Hair Type", "Wavy, curly and coily hair"), ("Formula", "Vegan"),
      ("Best For", "Daily curl definition and frizz control")],
     [("Ten benefits, one step", "replaces several curl products in your routine."),
      ("Frizz under control", "up to 96 hours of frizz control for longer-lasting definition."),
      ("Heat-ready", "built-in heat protection for diffusing."),
      ("Light, clean hold", "curls stay shaped without crunch or stiffness.")],
     [("Is it a leave-in or a rinse-out treatment?", "It is a leave-in. Apply it to wet or dry hair, before or after styling, and do not rinse it out."),
      ("How much should I use?", "Revlon suggests 5 to 12 pumps, depending on how long and thick your hair is."),
      ("Can I use it to revive second-day curls?", "Yes. Dampen the hair lightly and apply a little more product to refresh and reactivate your curls.")],
     "done",
     "EAN 8432225137506 = Superdrug (mp-00168718: 10 benefits list, wet or dry hair, before/after styling, no rinse, INCI incl. coconut oil, glycerin, panthenol). "
     "Sally Beauty UK (853333): same 10 benefits, vegan, palm/rub/layer/wide comb/scrunch/diffuse or air-dry, 5–12 pumps, refresh on damp hair, ingredients. Zalando DE: leave-in for curly, wavy and coily hair. "
     "No suitable product-form metaobject confirmed – product-form left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Twister Curl Shampoo 1000ml
item("Haircare", "8432225113937", "Revlon ProYou The Twister Curl Moisturizing Shampoo 1000ml", RV, "Unisex", "20.99", 3,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [RV, "Unisex", "Haircare", "Shampoo", "ProYou", "The Twister", "Curly Hair", "Salon Size", "1 Litre"],
     ("Revlon ProYou The Twister Curl Shampoo 1000ml – Curl Moisture Litre",
      "Shop Revlon ProYou The Twister Curl Moisturizing Shampoo 1000ml, salon-size hydrating care for curly and wavy hair. Free UK delivery over £40."),
     "The salon-size litre of Revlon's curl shampoo – hydration and definition for waves and curls, wash after wash.",
     "Revlon ProYou The Twister Curl Moisturizing Shampoo 1000ml is a unisex, professional-size cleanser for curly and wavy hair. "
     "Each wash lifts away dirt and residue while topping up moisture, helping curls stay soft, defined and full of weightless volume. "
     "Panthenol supports moisture retention and elasticity, and coconut brings softness and shine. "
     "The litre bottle is ideal for households with several curly heads, for salons, or simply for never running out.",
     [keys(("Coconut", "helps reduce dryness and adds a soft, shiny finish."),
           ("Panthenol (vitamin B5)", "helps curls retain moisture and stay elastic."),
           ("Citric acid", "balances the formula's pH.")),
      how("Wet hair thoroughly.", "Work a small amount into the scalp and lengths with gentle massaging movements.",
          "Rinse well, repeating if needed, and condition with ProYou The Twister conditioner.",
          "If the product gets into the eyes, rinse them with water.")],
     [("Brand", RV), ("Product Name", "ProYou The Twister Curl Moisturizing Shampoo"), ("Product Type", "Moisturising curl shampoo"),
      ("Size", "1000ml (salon size)"), ("Gender", "Unisex"), ("Hair Type", "Curly and wavy hair"), ("Best For", "Frequent washing and sharing")],
     [("Better value per wash", "the one-litre bottle lasts far longer than a standard-size bottle."),
      ("Soft, defined curls", "moisture and definition without stripping."),
      ("Volume that stays light", "helps curls look full without feeling heavy."),
      ("Salon favourite", "the same professional formula as the 350ml, in a back-bar size.")],
     [("Is the 1000ml the same formula as the 350ml bottle?", "Yes – it is the same ProYou The Twister Curl Moisturizing Shampoo, just in a larger salon size."),
      ("Can I use it every day?", "Yes, it is designed for regular use on curly and wavy hair and cleanses gently while adding moisture."),
      ("Does it work on permed curls?", "It is made for curly and wavy hair in general, so it can be used to care for permed curls as well as natural ones.")],
     "done",
     "EAN 8432225113937 = Superdrug (mp-00530336: curly & wavy hair, deep-cleanses while adding moisture, weightless volume, soft/defined/shiny curls) + Farma2go listing 'Revlon Proyou The Twister Shampoo 1000 ml'. "
     "Ingredients/claims (coconut, panthenol, citric acid pH, wet hair/massage/rinse, eye rinse) = Perfumes Club (350ml page, same formula) + Superdrug 350ml (panthenol). Permed-curl FAQ worded generally. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Twister Waves Beach Style Activator 250ml
item("Haircare", "8432225115023", "Revlon ProYou The Twister Waves Beach Style Activator 250ml", RV, "Unisex", "17.99", 3,
     "Hair Styling", "250", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [RV, "Unisex", "Haircare", "Hair Styling", "ProYou", "The Twister", "Beach Waves", "Texturising Spray", "Sea Salt Spray"],
     ("Revlon ProYou The Twister Waves Beach Style Activator 250ml – Texture",
      "Shop Revlon ProYou The Twister Waves Beach Style Activator 250ml, a sea-water texturising spray for soft, tousled beach waves. Free UK delivery over £40."),
     "A sea-water texturising spray for soft, tousled, just-off-the-beach waves – no heat required.",
     "Revlon ProYou The Twister Waves Beach Style Activator 250ml is a unisex styling spray for relaxed, windswept beach waves. "
     "Made with sea water and magnesium sulfate, it adds instant texture and body, enhancing natural waves and curls as well as permed styles. "
     "Panthenol and glycerin help keep hair soft, so the finish is touchable and flexible rather than stiff, and waves stay defined and frizz-controlled through the day. "
     "It is easy to use on straight hair that needs grip and movement, or on wavy hair that wants more definition.",
     [keys(("Sea water (maris aqua)", "gives the classic salty, beachy texture."),
           ("Magnesium sulfate", "adds grip and body for tousled waves."),
           ("Panthenol and glycerin", "help keep hair soft and conditioned.")),
      how("Shake and spray evenly onto damp hair.",
          "Scrunch upwards with your hands to encourage waves.",
          "Leave to air-dry for an effortless look, or diffuse for more volume.",
          "Spritz onto dry hair to refresh texture through the day.")],
     [("Brand", RV), ("Product Name", "ProYou The Twister Waves Beach Style Activator"), ("Product Type", "Texturising sea-water spray"),
      ("Size", "250ml"), ("Gender", "Unisex"), ("Hold", "Light, flexible"), ("Hair Type", "Straight, wavy, curly or permed hair"),
      ("Best For", "Heat-free beach waves, summer and holiday styling")],
     [("Effortless texture", "beachy body and movement in a few sprays."),
      ("Soft, not crunchy", "a flexible finish that still moves naturally."),
      ("Works for most hair", "creates waves on straight hair and defines natural or permed curls."),
      ("Heat-free styling", "just scrunch and air-dry.")],
     [("Will it make straight hair wavy?", "It adds texture and grip so straight hair can be scrunched into soft, tousled waves; for stronger waves, plait or twist damp hair before letting it dry."),
      ("Does it leave hair stiff or sticky?", "No – it gives a light, flexible hold with a soft, touchable finish."),
      ("Can I use it on curly or permed hair?", "Yes. It is designed to enhance and define natural curls and permed styles as well as waves.")],
     "done",
     "EAN 8432225115023 = Superdrug (mp-00530189: soft tousled beach waves, volume, curl definition) + Trena PL (EAN in listing) + Notino UK (EAN in image path; sea water, magnesium sulfate, PVP, glycerin, panthenol INCI; define natural/permed curls, bounce, frizz control, damp hair + air dry). "
     "Clear Chemist UK: light flexible hold, damp or dry hair then scrunch, straight to wavy hair. SalonsDirect: curly/wavy/permed, daily use. Supplier name 'Wawes' corrected to 'Waves'. Plait/twist tip is general styling advice. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Re/Start Colour gift set
item("Haircare", "8432225146843", "Revlon Re/Start Colour Gift Set – Protective Micellar Shampoo 250ml & Balayage Care Cream 150ml", RV, "Unisex", "25.99", 4,
     "Shampoo", "250", "ml", "hair-kit", GPC["hair-care"], {},
     [RV, "Unisex", "Haircare", "Gift Set", "Re/Start", "Colour Care", "Balayage", "Coloured Hair"],
     ("Revlon Re/Start Colour Gift Set – Micellar Shampoo & Balayage Cream",
      "Shop the Revlon Re/Start Colour Gift Set: Micellar Shampoo 250ml and Balayage Care Cream 150ml to keep coloured hair vibrant. Free UK delivery over £40."),
     "A two-step colour-care duo – an açai micellar shampoo and a bond-strengthening balayage cream – to keep salon colour fresh.",
     "The Revlon Re/Start Colour Gift Set pairs the Protective Micellar Shampoo 250ml with the Balayage Care Cream 150ml in a unisex routine for colour-treated, lightened and balayage hair. "
     "Step one is a creamy micellar shampoo that lifts away residue which can dull colour, helps balance the scalp microbiome and uses antioxidant açai extract to protect against fading. "
     "Step two is a vegan leave-in cream for mid-lengths and ends that helps strengthen inner bonds, equalise porosity, seal the cuticle and protect from heat up to 230°C. "
     "Together they help keep colour bright and hair soft between salon visits.",
     [inside("Revlon Re/Start Color Protective Micellar Shampoo 250ml and Revlon Re/Start Color Balayage Care Cream 150ml."),
      keys(("Açai extract", "an antioxidant used in both steps to help protect colour."),
           ("Rebonding molecule and wheat (phyto) protein", "in the cream, help strengthen hair against breakage."),
           ("Camellia oil and provitamin B5", "in the cream, add softness and hydration.")),
      how("Shampoo: apply to wet hair, massage gently and rinse; repeat if needed.",
          "Care Cream: towel-dry, then apply to mid-lengths and ends only. Do not rinse.",
          "Style as usual – the cream protects against heat up to 230°C.",
          "Avoid contact with the eyes.")],
     [("Brand", RV), ("Product Name", "Re/Start Colour Gift Set"), ("Contents", "Protective Micellar Shampoo 250ml + Balayage Care Cream 150ml"),
      ("Product Type", "Colour-care hair gift set"), ("Gender", "Unisex"), ("Hair Type", "Colour-treated, highlighted and balayage hair"),
      ("Best For", "Christmas and birthday gifting, aftercare after a colour appointment")],
     [("Complete aftercare", "cleanse and treat with two products designed to work together."),
      ("Colour that lasts", "both steps help defend against fading and dullness."),
      ("Stronger, softer lengths", "the cream helps restore bonds and smooth porous ends."),
      ("Ready to give", "a thoughtful gift for anyone who has just had balayage or highlights.")],
     [("Is the Balayage Care Cream a leave-in?", "Yes. Apply it to towel-dried mid-lengths and ends and leave it in – no rinsing needed."),
      ("Can I use the set if I have all-over colour rather than balayage?", "Yes. The shampoo is designed for all colour-treated hair, and the cream suits highlighted or lightened lengths in particular."),
      ("Does the cream protect against heat styling?", "Yes – Revlon states heat protection up to 230°C.")],
     "done",
     "EAN 8432225146843 = Superdrug gift-set page (mp-00530041) returned for an exact EAN search (page itself rate-limited, not read). Contents 250ml + 150ml, two-step, colour fade, balayage lengths = Cosmetify. "
     "Shampoo: açai antioxidant, scalp microbiome, protects against fading, wet hair/massage/rinse/repeat = Sephora UK + Cocoon Center UK. Cream: leave-in mid-lengths to ends, rebonding, porosity, cuticle seal, 230°C heat protection, vegan = revlonprofessional.com + Cocoon Center UK (cream ingredients from brand page). "
     "Category set to Hair Care Kits (hb-3-10-1). Supplier form 'Shampoo' / size 250ml kept. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Revlonissimo Color & Care 6.24 60ml
item("Haircare", "7501073184756", "Revlon Revlonissimo Color & Care Creme Gel Color 60ml – 6.24", RV, "Unisex", "13.49", 1,
     "Hair Colourant", "60", "ml", "hair-color", GPC["hair-care"], {"product-form": ["Cream"]},
     [RV, "Unisex", "Haircare", "Hair Colour", "Revlonissimo", "Color & Care", "Creme Gel", "Dark Blonde"],
     ("Revlon Revlonissimo Color & Care Creme Gel Color 60ml – 6.24",
      "Shop Revlon Revlonissimo Color & Care Creme Gel Color 60ml in shade 6.24, a professional creme gel colour in dark blonde. Free UK delivery over £40."),
     "A professional Revlonissimo creme gel colour in shade 6.24, built on a level 6 dark blonde base.",
     "Revlon Revlonissimo Color & Care Creme Gel Color 60ml in shade 6.24 is a unisex professional hair colour from Revlon's Revlonissimo family. "
     "The creme gel texture is designed for easy, even application, and the shade number places it at level 6, the dark blonde depth, with the reflect shown by the digits after the point. "
     "It comes as a single 60ml tube to be mixed with a developer, as directed in the Revlon instructions inside the pack. "
     "As with any hair colour, follow the pack guidance on mixing, processing and the preliminary skin test before use.",
     [inside("One 60ml tube of Revlon Revlonissimo Color & Care Creme Gel Color, shade 6.24. Developer is not included."),
      how("Mix with the developer and at the ratio stated in the Revlon instructions supplied with the product.",
          "Apply following the pack directions for your hair and the result you want.",
          "Process for the time shown in the instructions, then rinse, shampoo and condition.",
          "Carry out the skin allergy test described on the pack before every use, even if you have used hair colour before.",
          SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color & Care Creme Gel Color"), ("Shade", "6.24 (level 6 – dark blonde base)"),
      ("Product Type", "Creme gel hair colour"), ("Size", "60ml"), ("Gender", "Unisex"), ("Best For", "Professional or experienced home colouring")],
     [("Trusted professional range", "part of Revlon's long-standing Revlonissimo colour family."),
      ("Easy-to-apply texture", "a creme gel that spreads evenly through the hair."),
      ("Dark blonde depth", "a level 6 base for rich dark blonde results."),
      ("Single tube", "buy exactly the shade you need for one application.")],
     [("Is a developer included?", "No. The 60ml tube contains the colour only; mix it with the developer recommended in the Revlon instructions."),
      ("What does 6.24 mean?", "The 6 is the depth – dark blonde. The digits after the point describe the tonal reflect; check the Revlon shade chart on the pack for the exact tone."),
      ("Do I need to do a skin test?", "Yes. Always carry out the skin allergy test described in the pack instructions before colouring, every time.")],
     "needs-review",
     "NEEDS REVIEW: only Cosmetify confirms 'Revlon Revlonissimo Colour & Care Creme Gel Colour 6.24' (coloured hair) – no description, mixing ratio, developer, processing time, reflect name or claims found; EAN 7501073184756 (Mexico prefix) not found online. "
     "Level 6 = dark blonde in Revlonissimo numbering = Naturitas ('Revlonissimo Color Care 6 Dark Blonde 60ml') + Farma2go ('Colorsmetique 006 Rubio Oscuro 60ml'). Reflect of .24 not stated (Galaxus calls Colorsmetique 624 'Dark Blonde Irise Brown' – different line, not used). "
     "All usage refers to pack instructions; please check pack for developer ratio/allergy wording. Supplier stock 10, qty 1. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Color Excel 1 Black 70ml
item("Haircare", "8007376008762", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 1 Black", RV, "Unisex", "13.49", 5,
     "Hair Colourant", "70", "ml", "hair-color", GPC["hair-care"], {"product-form": ["Cream"]},
     [RV, "Unisex", "Haircare", "Hair Colour", "Color Excel", "Revlonissimo", "Ammonia-Free", "Tone on Tone", "Black"],
     ("Revlon Color Excel 70ml 1 Black – Ammonia-Free Tone on Tone Colour",
      "Shop Revlon Revlonissimo Color Excel 70ml in 1 Black, an ammonia-free tone-on-tone colour for deep, glossy black hair. Free UK delivery over £40."),
     "A deep, glossy black from Revlon's ammonia-free Color Excel tone-on-tone range – rich colour with a gentle touch.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 1 Black is a unisex, ammonia-free professional creme gel colour for intense, shiny black without lightening the hair. "
     "Shade 1 is the deepest level on the Revlon chart, ideal for reviving faded black, deepening very dark brown or giving dark hair a high-gloss, inky finish. "
     "Because it works tone on tone, it blends up to 70% grey softly, with no harsh regrowth line as the colour fades over up to 20 washes. "
     "The current formula uses Revlon's GLOWin technology, designed to seal the cuticle for extra shine.",
     [keys(("Ammonia-free creme gel", "gentle, low-lift colour that deposits deep black tone."),
           ("GLOWin technology", "helps seal the cuticle for a high-shine finish."),
           ("Tone-on-tone action", "enhances or deepens the existing base rather than lifting it.")),
      how("Mix 1 part Color Excel with 2 parts Color Excel Energizer.",
          "Apply to dry, unwashed hair.",
          "On natural hair, process for about 20 minutes; to blend grey, use the 15 volume Energizer and process for about 30 minutes.",
          "Emulsify, rinse thoroughly, then shampoo and condition.",
          SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Tone on Tone"), ("Shade", "1 Black (level 1)"),
      ("Product Type", "Ammonia-free tone-on-tone creme gel colour"), ("Size", "70ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:2 with Color Excel Energizer"), ("Best For", "Refreshing black and deepening very dark hair")],
     [("Jet-black richness", "a true level 1 black with a glossy, reflective finish."),
      ("No ammonia", "a gentler alternative to permanent black dye."),
      ("Softer grey blending", "blends up to 70% grey with no stark root line."),
      ("Fades gracefully", "lasts up to 20 washes, so it never feels like a long-term commitment.")],
     [("Can I use 1 Black on light brown hair?", "It will darken light brown hair dramatically, but as a tone-on-tone colour it is best for refreshing black or deepening hair that is already dark. A strand test is recommended first."),
      ("Will 1 Black fully cover my greys?", "It blends rather than fully covers – up to 70% grey – for a softer, more natural result than permanent colour."),
      ("How long will the black last?", "Color Excel is designed to last up to 20 washes, fading gradually without a harsh regrowth line.")],
     "done",
     "Shade 1 Black 70ml = Coifferie (Color Excel by Revlonissimo ammonia-free tone-on-tone 1 Black 70ml: 1:2 with Energizer, 20 min natural, 15 vol 30 min grey, up to 70% grey, 15–20 shampoos, GLOWin seals cuticle, no harsh root line) + Harotec (Color Excel 1 Black 70ml: semi-permanent, ammonia-free, tone-on-tone, 70% white hair, up to 20 shampoos, no root effect). "
     "EAN 8007376008762 search returned Galaxus CH 'Revlon Professional Rev Colour Excel GLOWin 1 70ml new' (not opened). Range facts as in c45 (revlonprofessional.com GLOWin, dry unwashed hair = Solo + Caretobeauty, 20/30 min = Solo). Brand allergy-test wording not found – generic pack-safety line used. Supplier gender Unisex kept.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c46")
