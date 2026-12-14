import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
AG, AT, BOJ, AC, BB, ATC = "Ariana Grande", "Atralia", "Beauty of Joseon", "American Crew", "Bobbi Brown", "Atelier Cologne"

# ---------------------------------------------------------------- 1 Ariana Grande Thank U, Next EDP 100ml
FS("0812256024279", AG, "Ariana Grande Thank U, Next Eau de Parfum 100ml", "Women", "100", "51.49", 2,
   [("Top", "White pear, wild raspberry"), ("Heart", "Crème de coconut, pink rose petals"), ("Base", "Macaroon sugar, velvet musk")],
   "Floral · Gourmand · Fruity", "Daytime, dates and casual wear; lovely in spring and summer",
   "A playful floral gourmand – juicy white pear and wild raspberry over creamy coconut and sweet macaroon.",
   "Ariana Grande Thank U, Next Eau de Parfum 100ml is a women's fragrance launched in 2019 and created by perfumer Jérôme Epinette. "
   "It opens with a bright, fruity sparkle of white pear and wild raspberry that feels fun and carefree. "
   "At the heart, creamy coconut melts into soft pink rose petals, giving the scent its smooth, dreamy middle. "
   "The dry-down turns cosy and sweet, with sugary macaroon wrapped in velvety musk for a warm, comforting trail that stays close to the skin.",
   [("Sweet without being sugary", "fresh fruit and soft rose keep the creamy coconut and macaroon light and wearable."),
    ("A mood-lifter", "a cheerful, feel-good scent that suits everyday wear as much as a night out."),
    ("Bottle you'll want on display", "a sleek pink heart-shaped bottle topped with a glowing pink XOXO cap."),
    ("A fan-favourite gift", "a generous 100ml bottle that is a sure hit with Ariana fans and lovers of sweet scents.")],
   [("What does Thank U, Next smell like?", "Like a pastel-coloured treat: juicy pear and raspberry first, then creamy coconut and soft rose, finishing with a sweet, cosy blend of macaroon sugar and musk."),
    ("Is it the same as Thank U, Next 2.0?", "No. Thank U, Next 2.0 is a later flanker with its own scent. This is the original 2019 Thank U, Next eau de parfum, with its signature pear, coconut and macaroon accord."),
    ("Is it a good gift?", "Yes. Its fun, sweet character and eye-catching pink bottle make it a popular present for birthdays and Christmas, especially for fans of Ariana Grande or gourmand scents.")],
   "EAN 0812256024279 matched Superdrug 100ml page (EAN shown; 'no longer available online', store collection offered). Name/EDP/women: Notino, Lookfantastic, Happi. 100ml: Happi, The Perfume Shop, Notino, John Lewis. (TPS shows EAN ...286 on its 50ml view – not used.) Notes: Superdrug, Boots, Happi launch press, Notino agree on all 3 tiers (TPS info box puts them in other tiers – outlier). Family: Floral (TPS, John Lewis), floral gourmand (Boots), fruity floral gourmand (Notino). 2019: Notino, John Lewis, TPS, Happi. Perfumer Jérôme Epinette: Happi + NST Perfume. Bottle: Superdrug + TPS wording; Notino 'glowing pink cap'. Spring/summer only Notino (used softly as 'lovely in'). Not to be confused with Thank U, Next 2.0. Store already has the 50ml (ACTIVE) – different size, not a duplicate. Women = supplier + retailers.",
   "Ariana Grande Thank U, Next Eau de Parfum 100ml – Women's Floral",
   "Shop Ariana Grande Thank U, Next 100ml Eau de Parfum for women. A sweet floral gourmand with white pear, raspberry, coconut, rose and macaroon.",
   ["Floral", "Gourmand", "Fruity"], ["Floral", "Fruity", "Rose"], "Thank U, Next")

# ---------------------------------------------------------------- 2 Atralia Equest Gallop EDP 100ml
FS("0850051296101", AT, "Atralia Equest Gallop Eau de Parfum 100ml", "Unisex", "100", "29.49", 5,
   [("Top", "Saffron, juniper"), ("Heart", "Violet, leather"), ("Base", "Raspberry, cashmere wood, vetiver")],
   "Leather · Spicy · Woody", "Evenings and smart-casual wear; autumn and winter",
   "A spiced leather scent – warm saffron and juniper, soft violet and leather, settling on cashmere wood and vetiver.",
   "Atralia Equest Gallop Eau de Parfum 100ml is a unisex fragrance, introduced in 2024 as part of Atralia's equestrian-themed Equest collection. "
   "It opens warm and aromatic, with golden saffron and a crisp, resinous edge of juniper. "
   "The heart pairs powdery violet with supple leather, giving the scent its polished, saddle-room character. "
   "As it dries down, a touch of raspberry softens smooth cashmere wood and earthy vetiver, leaving a warm, slightly smoky trail.",
   [("Leather with polish", "violet and saffron make the leather feel refined and smooth rather than rugged."),
    ("Made to share", "a balanced unisex scent that works just as well on him as on her."),
    ("Cool-weather companion", "its warm spice and woods are at their best on autumn and winter evenings."),
    ("Niche character, friendly price", "a distinctive 100ml eau de parfum that stands apart from mainstream scents.")],
   [("What does Equest Gallop smell like?", "Like a well-kept tack room on a crisp evening: warm saffron and juniper first, then soft violet and smooth leather, drying down to creamy cashmere wood and vetiver with a hint of raspberry."),
    ("Can men and women both wear it?", "Yes. Equest Gallop is a unisex fragrance – the leather and woods give it depth, while violet and raspberry keep it soft enough for anyone."),
    ("How long does it last?", "As an eau de parfum it has a higher concentration than an eau de toilette, so it is made to last well through the day; leather and woody bases like this one tend to linger on skin and clothes.")],
   "EAN 0850051296101 = UPC 850051296101 on Galaxus ('Atralia Equest Gallop Eau de parfum, 100 ml', all genders) + eCosmetics image filename (3.4oz EDP). EDP 100ml: FragranceNet, Galaxus, ArabicParfums. Notes – only tiers both FragranceNet and ArabicParfums agree on: top saffron, juniper (citrus differs: pomelo vs grapefruit – left out); heart violet, leather; base raspberry, cashmere wood, vetiver. Nearstore's different note list looks auto-generated – not used. 2024: FragranceNet + ArabicParfums. Unisex: FragranceNet, Galaxus, ArabicParfums (= supplier). Family: no 2 sources name one – 'Leather · Spicy · Woody' derived from the agreed notes (FragranceNet: powdery, warm, smoky; ArabicParfums: spicy, leather, warm woods). 'Inspired by Byredo Black Saffron' only on ArabicParfums – not stated. Sister scents Equest Canter (already on store) and Equest Trot (planned b3).",
   "Atralia Equest Gallop Eau de Parfum 100ml – Unisex Leather Fragrance",
   "Shop Atralia Equest Gallop 100ml Eau de Parfum, a unisex spiced leather fragrance with saffron, juniper, violet, leather, cashmere wood and vetiver.",
   ["Leather", "Spicy", "Woody"], ["Spicy", "Woody"], "Equest Gallop")

# ---------------------------------------------------------------- 3 BoJ Green Plum Refreshing Cleanser 100ml
item("Skincare", "8809738314678", "Beauty of Joseon Green Plum Refreshing Cleanser 100ml", BOJ, "Unisex", "19.49", 5,
     "Cleansing Gel", "100", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Gel"]},
     [BOJ, "Unisex", "Skincare", "Face Cleanser", "Gel Cleanser", "Green Plum", "Gentle Cleanser", "Korean Skincare"],
     ("Beauty of Joseon Green Plum Refreshing Cleanser 100ml – Gel Cleanser",
      "Shop Beauty of Joseon Green Plum Refreshing Cleanser 100ml. A gentle, slightly acidic gel cleanser with plum water and mung bean for fresh, soft skin."),
     "A gentle, refreshing gel cleanser – green plum water and mung bean cleanse without leaving skin tight.",
     "Beauty of Joseon Green Plum Refreshing Cleanser 100ml is a Korean daily face cleanser for everyone, suitable for all skin types. "
     "Its refreshing gel lathers lightly on damp skin, lifting away sebum and everyday impurities while keeping the skin's moisture barrier comfortable. "
     "The slightly acidic, pH-balanced formula is built around green plum (Prunus mume) fruit water, whose natural fruit acids help soften dead skin cells, and mung bean seed extract, whose saponins help keep skin moisturised. "
     "Skin is left clean, fresh and soft rather than stripped – ideal as the second step after an oil or balm cleanser.",
     [keys(("Green plum (Prunus mume) fruit water", "natural fruit acids help gently soften dead skin cells"),
           ("Mung bean seed extract", "natural saponins help cleanse while keeping skin moisturised"),
           ("Slightly acidic, pH-balanced gel", "cleanses without disrupting the skin's moisture barrier")),
      how("Wet your hands and face, then work a small amount into a light lather.",
          "Gently massage over the face.",
          "Rinse with lukewarm water. For a deeper clean or to remove make-up, use it after an oil or balm cleanser.")],
     [("Brand", BOJ), ("Product Name", "Green Plum Refreshing Cleanser"), ("Product Type", "Gentle gel face cleanser"),
      ("Volume", "100ml / 3.38 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Best For", "Daily morning and evening cleansing; the second step of a double cleanse")],
     [("Clean without the squeak", "removes oil and grime while leaving skin soft and comfortable, never tight."),
      ("Barrier-friendly", "a slightly acidic, pH-balanced gel that respects the skin's natural moisture barrier."),
      ("A fresh start", "the light, refreshing gel makes it a pleasant wake-up step in the morning."),
      ("Perfect double-cleanse partner", "pairs with Beauty of Joseon's cleansing oil or balm for a thorough evening cleanse.")],
     [("Does it remove make-up?", "It is not designed to remove make-up on its own. For make-up and sunscreen, cleanse first with an oil or balm cleanser, then follow with this gel to leave skin fresh."),
      ("Is it suitable for sensitive or dry skin?", "It is made for all skin types: the slightly acidic, pH-balanced gel cleanses gently and helps keep the moisture barrier comfortable, so it does not leave skin feeling dry or tight."),
      ("Can I use it twice a day?", "Yes. It is gentle enough for daily use morning and evening – just massage over damp skin and rinse with lukewarm water.")],
     "done",
     "EAN 8809738314678 matched Superdrug (EAN shown) + Space NK (UK200062553 8809738314678). What it is / gel / pH-balanced, slightly acidic / plum water + mung bean / doesn't strip / barrier: brand site, Superdrug, Space NK. All skin types: brand FAQ + Space NK. How to use + 'after Ginseng Cleansing Oil or Radiance Balm': brand + Space NK; not for make-up removal on its own: brand. No % or pH number published – none stated. Brand-only claims (clinical test, cruelty-free) not used. (Brand page carried hidden non-product text – ignored.)")

# ---------------------------------------------------------------- 4 BoJ Green Plum Refreshing Toner AHA + BHA 150ml
item("Skincare", "8809968130123", "Beauty of Joseon Green Plum Refreshing Toner AHA + BHA 150ml", BOJ, "Unisex", "22.99", 5,
     "Face Toner", "150", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BOJ, "Unisex", "Skincare", "Face Toner", "Exfoliating Toner", "AHA BHA", "Green Plum", "Korean Skincare"],
     ("Beauty of Joseon Green Plum Refreshing Toner AHA + BHA 150ml",
      "Shop Beauty of Joseon Green Plum Refreshing Toner 150ml. A gentle AHA + BHA exfoliating toner with 25% plum water to smooth texture and refine pores."),
     "A gentle daily exfoliating toner – glycolic and salicylic acids with green plum water for smoother, clearer-looking skin.",
     "Beauty of Joseon Green Plum Refreshing Toner: AHA + BHA 150ml is a lightweight Korean exfoliating toner for everyone. "
     "Used after cleansing, it sweeps away dead skin cells and leftover residue so skin feels smoother and pores look more refined. "
     "Glycolic acid (AHA) works on the surface to soften rough texture, while 0.5% salicylic acid (BHA) helps clear pores. "
     "25% green plum water and 2% mung bean extract keep the formula gentle and hydrating, so skin is left fresh, soft and ready for the rest of your routine.",
     [keys(("Green plum (Prunus mume) fruit water, 25%", "a hydrating base rich in natural fruit acids"),
           ("Glycolic acid (AHA)", "gently exfoliates to smooth and soften skin texture"),
           ("Salicylic acid (BHA), 0.5%", "helps clear and refine the look of pores"),
           ("Mung bean seed extract, 2%", "helps soothe and keep skin moisturised")),
      how("After cleansing, use morning and/or evening.",
          "Press a few drops into the skin with clean hands, or soak a cotton pad and sweep it outwards from the centre of the face.",
          "Follow with serum and moisturiser, and always use sunscreen during the day.")],
     [("Brand", BOJ), ("Product Name", "Green Plum Refreshing Toner: AHA + BHA"), ("Product Type", "Gentle exfoliating toner"),
      ("Volume", "150ml / 5.07 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; patch test if new to acids or very sensitive"),
      ("Best For", "Smoother texture and clearer-looking pores; daily use after cleansing")],
     [("Smoother skin, gently", "a dual AHA + BHA exfoliation that softens texture without harsh scrubbing."),
      ("Clearer-looking pores", "salicylic acid helps keep pores clean and refined."),
      ("Hydrating, not drying", "green plum water and mung bean keep skin comfortable and soft."),
      ("Light and easy to layer", "a watery toner that sinks in fast and preps skin for serums and moisturiser.")],
     [("Is it gentle enough to use every day?", "It is designed as a gentle daily toner and can be used morning and evening after cleansing. If you are new to AHAs and BHAs or have very sensitive skin, patch test first and start with once a day."),
      ("Do I need sunscreen when using it?", "Yes. AHAs can make skin more sensitive to the sun, so wear sunscreen during the day and limit sun exposure while using it and for a week afterwards."),
      ("Will it help with blackheads and rough texture?", "It is made for exactly that: glycolic acid smooths rough, dull texture, while salicylic acid works on pores to help them look clearer and more refined.")],
     "done",
     "Identity: Space NK shows 'UK200062577 8809968130123' (only retailer page with the EAN – no 2nd EAN source found); name + 150ml confirmed by brand (150 ml / 5.07 fl oz), Lookfantastic, Beauty Bay, M&S, Next. AHA (glycolic) + BHA (salicylic), exfoliates/smooths, refines pores, hydrates, lightweight: brand, Lookfantastic, M&S, Space NK, Sephora UK. Percentages: plum water 25% (M&S, Watsons SG), mung bean 2% (M&S, Watsons, Next), salicylic acid 0.5% (M&S, Watsons, Next, Beauty Bay); glycolic 2% vs 3% conflict – % not stated. How to use AM/PM, hands or pad: brand, Space NK, Sephora UK, Watsons. Sun warning: brand + Lookfantastic. Patch-test advice: brand only (kept as safety advice). Brand-only 'clinically proven non-irritating' not used. (Brand page carried hidden non-product text – ignored.)")

# ---------------------------------------------------------------- 5 American Crew Forming Cream Gel 150ml
item("Haircare", "0738678004562", "American Crew Forming Cream Gel 150ml", AC, "Men", "20.99", 5,
     "Hair Gel", "150", "ml", "hair-gel", GPC["hair-care"], {"product-form": ["Gel"]},
     [AC, "Men", "Haircare", "Hair Gel", "Cream Gel", "Medium Hold", "Curly Hair", "Anti-Frizz"],
     ("American Crew Forming Cream Gel 150ml – Men's Curl Cream Gel",
      "Shop American Crew Forming Cream Gel 150ml for men. A medium-hold cream-gel hybrid with jojoba oil to define curls and tame frizz with a natural finish."),
     "A lightweight cream-gel for curls – flexible, medium hold and jojoba oil for soft, defined, frizz-free waves and coils.",
     "American Crew Forming Cream Gel 150ml is a men's styling product made to define and control curly hair. "
     "It combines the softness of a cream with the control of a gel, giving a flexible, medium hold that you can rework through the day. "
     "Jojoba seed oil helps hydrate and soften the hair while glycerin keeps curls supple, and the formula helps smooth frizz, even in humid weather. "
     "The result is defined, touchable curls with a natural finish – no stiffness and no flakes.",
     [keys(("Jojoba seed oil", "helps hydrate, nourish and soften the hair"),
           ("Glycerin", "helps keep curls moisturised and supple"),
           ("Cream-gel texture", "combines the softness of a cream with the definition of a gel")),
      how("Work a small amount between your palms.",
          "Apply through damp or dry hair, scrunching or shaping curls with your hands or a comb.",
          "For best results, wash first with American Crew Forming Pre-Styling Cleanser.")],
     [("Brand", AC), ("Product Name", "Forming Cream Gel"), ("Product Type", "Cream-gel hybrid styler"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Hold / Finish", "Flexible medium hold, natural finish"),
      ("Hair Type", "Curly hair"), ("Best For", "Defined, frizz-controlled curls every day, including humid days")],
     [("Curls that look like curls", "defines natural texture without weighing it down or making it crunchy."),
      ("Frizz under control", "helps smooth flyaways, even when the weather turns humid."),
      ("Restyle any time", "a flexible medium hold that you can rework with your hands through the day."),
      ("Soft to the touch", "jojoba oil leaves curls feeling soft, with no stiffness or flakes.")],
     [("Is Forming Cream Gel the same as American Crew Forming Cream?", "No. Forming Cream is the brand's long-standing styling cream in a jar. Forming Cream Gel is a separate cream-gel hybrid made specifically to define and control curly hair."),
      ("Will it make my curls crunchy?", "No. It gives a flexible, medium hold with a natural finish, so curls stay defined but soft, without stiffness or flakes."),
      ("Can I use it on wet or dry hair?", "Both. Apply it to damp hair to set curls as they dry, or to dry hair to refresh and tame frizz during the day.")],
     "done",
     "EAN 0738678004562: brand page americancrew.com/products/forming-cream-gel (UPC 738678004562, 5 oz) + Kicks.se + Moquer.de (150 ml). Separate product from the 85g 'Forming Cream' jar. Cream-gel hybrid for curls, flexible medium hold, jojoba seed oil, glycerin, smooths frizz (brand incl. humidity; Moquer): brand + Moquer. Natural finish: brand (Moquer 'medium shine' single – not used). How to use damp/dry + Forming Pre-Styling Cleanser: brand + Moquer. Vegan/paraben/sulfate-free only on Moquer – not used. Men = supplier + brand.")

# ---------------------------------------------------------------- 6 American Crew Medium Hold Pomade 85g
item("Haircare", "0738678002735", "American Crew Medium Hold Pomade 85g", AC, "Unisex", "20.49", 5,
     "Pomade", "85", "g", "hair-wax", GPC["hair-care"], {},
     [AC, "Unisex", "Haircare", "Pomade", "Medium Hold", "High Shine", "Water-Based", "Classic Styling"],
     ("American Crew Medium Hold Pomade 85g – High Shine Hair Pomade",
      "Shop American Crew Medium Hold Pomade 85g. A classic water-based pomade with lanolin for pliable, medium hold and high shine that washes out easily."),
     "The classic water-based pomade – pliable medium hold and a high-shine finish for slick, polished styles.",
     "American Crew Medium Hold Pomade 85g is the brand's original pomade, a water-based styler for anyone who wants polished, glossy hair. "
     "It gives a pliable, medium hold with high shine, making it a more flexible alternative to a styling gel for slick-backs, side partings and pompadours. "
     "Lanolin keeps the hold movable, glycerin adds moisture and safflower seed oil helps condition, so hair stays manageable rather than stiff. "
     "It works on straight to curly hair and, being water-based, shampoos out easily without leaving residue.",
     [keys(("Lanolin", "gives a pliable, movable hold"),
           ("Glycerin", "helps keep hair moisturised"),
           ("Safflower seed oil", "helps condition the hair"),
           ("Water-based formula", "shampoos out easily without leaving residue")),
      how("Rub a small amount between your palms.",
          "Work it evenly through damp or dry hair.",
          "Comb or shape into place; add a little more for extra shine.")],
     [("Brand", AC), ("Product Name", "Pomade"), ("Product Type", "Water-based hair pomade"),
      ("Size", "85g / 3 oz"), ("Gender", "Unisex"), ("Hold / Shine", "Medium hold, high shine"),
      ("Hair Type", "Straight to curly hair"), ("Best For", "Slick-backs, side partings and classic polished styles")],
     [("Timeless shine", "a glossy, well-groomed finish for classic barbershop styles."),
      ("Hold that stays flexible", "pliable medium hold that keeps its shape but can be restyled with a comb."),
      ("No stubborn build-up", "water-based, so it rinses out with shampoo – no residue."),
      ("Works on most hair types", "from straight hair to defined curls.")],
     [("Is it a water-based or oil-based pomade?", "It is water-based, which means it gives shine and hold like a traditional pomade but washes out easily with shampoo, without leaving residue."),
      ("What styles is it best for?", "Its medium hold and high shine are ideal for slick-backs, side partings, pompadours and other classic, polished looks, as well as defining curls."),
      ("Should I apply it to wet or dry hair?", "Either. Apply to damp hair for a sleeker, wetter look, or to dry hair for more control and a slightly softer shine.")],
     "done",
     "EAN 0738678002735: brand page americancrew.com/products/pomade lists UPC 738678002735 (3 oz) + Mat&Max (UPC, Pomade 3oz) + Beauty Brands (Item# 738678002735). Brand's current 3oz code is 738678151761 (also Superdrug 85g) – 002735 is the older/alternate code for the same product. Medium hold, high shine: brand, Mat&Max, Beauty Brands, Myer. Water-based, alternative to gel, shampoos out without residue: brand, Beauty Brands, Mat&Max. Lanolin: brand + Beauty Brands; glycerin, safflower oil: brand + INCI (Beauty Brands/Superdrug). Straight to curly: brand + Superdrug. 85g: Superdrug, Myer. Gender kept as supplier 'Unisex' – NB brand markets it as a men's pomade.")

# ---------------------------------------------------------------- 7 Bobbi Brown Art Stick Liquid Lip Azalea 5ml
item("Makeup", "0716170176819", "Bobbi Brown Art Stick Liquid Lip 5ml – Azalea", BB, "Unisex", "23.49", 2,
     "Liquid Lipstick", "5", "ml", "liquid-lipstick", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lipstick", "Liquid Lipstick", "Art Stick", "Azalea", "Semi-Matte"],
     ("Bobbi Brown Art Stick Liquid Lip 5ml – Azalea",
      "Shop Bobbi Brown Art Stick Liquid Lip 5ml in Azalea. A super-pigmented, creamy liquid lipstick with full coverage and a long-wearing semi-matte finish."),
     "A super-pigmented, squeezable liquid lipstick – full-coverage colour with a creamy, comfortable semi-matte finish.",
     "Bobbi Brown Art Stick Liquid Lip 5ml in Azalea is a liquid lipstick for anyone who loves bold, full-coverage colour without a dry, tight feel. "
     "The squeezable tube delivers a super-pigmented, creamy formula that glides on and sets to a semi-matte finish. "
     "It is lightweight and moisturising on the lips, and long-wearing, staying true to colour throughout the day.",
     [how("Squeeze gently as you apply, starting on the bottom lip.",
          "Blot your lips together, then apply to the top lip.",
          "Layer to fill in any gaps for even, full coverage.")],
     [("Brand", BB), ("Product Name", "Art Stick Liquid Lip"), ("Shade", "Azalea"),
      ("Volume", "5ml"), ("Gender", "Unisex"), ("Finish / Coverage", "Semi-matte / full coverage"),
      ("Texture", "Creamy, lightweight, moisturising"), ("Best For", "Long-wearing colour for everyday and evening looks")],
     [("Colour in one swipe", "super-pigmented, full-coverage colour that looks rich from the first layer."),
      ("Matte without the dryness", "a creamy, moisturising formula with a soft semi-matte finish."),
      ("True to colour all day", "long-wearing colour that stays put and doesn't change tone."),
      ("Precise and mess-free", "the squeezable tube lets you control exactly how much colour you apply.")],
     [("What finish does Art Stick Liquid Lip have?", "It sets to a semi-matte finish with full coverage – the depth of a matte lipstick, but creamy and comfortable rather than flat or dry."),
      ("Does it dry out your lips?", "No. The formula is lightweight and moisturising, so it feels comfortable on the lips while giving long-wearing colour."),
      ("How do I get an even application?", "Squeeze gently as you apply to the bottom lip, press your lips together, then apply to the top lip and fill in any gaps with a second layer.")],
     "needs-review",
     "NEEDS REVIEW: EAN 0716170176819 only on smaller resellers (Zabiva UPC 'Art Stick Liquid Lipstick, Azalea, 0.17 oz'; Jomashop URL/title) – no brand or major UK retailer page shows it. Shade colour: no written description in any source (swatches only) – please check the colour on the box and add it; none written. Likely discontinued (John Lewis 'no longer available online', Lookfantastic Azalea sold out, Macy's unavailable). Product facts 2+: super-pigmented squeezable liquid lipstick, semi-matte, full coverage, creamy/moisturising/lightweight/long-wearing/colour-true (John Lewis, Temptalia, Macy's, Lookfantastic, Zabiva); how to use word for word on John Lewis, Lookfantastic, Macy's; 5ml: John Lewis + eBay UK. '8-hour wear'/'fine lines' Temptalia only – not used. Taxonomy Liquid Lipsticks (no target-gender attribute).")

# ---------------------------------------------------------------- 8 Bobbi Brown Autumn Avenue Eye Shadow Palette 10.5g
item("Makeup", "0716170227290", "Bobbi Brown Autumn Avenue Eye Shadow Palette 10.5g", BB, "Unisex", "31.49", 5,
     "Eye Shadow Palette", "10.5", "g", "eyeshadow-palette", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Eye Shadow", "Eye Shadow Palette", "Autumn Avenue", "Metallic", "Green Eye Shadow"],
     ("Bobbi Brown Autumn Avenue Eye Shadow Palette 10.5g – 5 Shades",
      "Shop Bobbi Brown Autumn Avenue Eye Shadow Palette 10.5g. Five autumnal shades from soft bone and nude to golden sage, olive metallic and deep ivy."),
     "An autumn-inspired eye palette – five shades from soft bone and nude brown to golden sage, olive metallic and deep ivy green.",
     "Bobbi Brown Autumn Avenue Eye Shadow Palette 10.5g brings together five eye shadows inspired by the colours of autumn, for anyone who wants an easy way into green-toned eye looks. "
     "Two everyday neutrals – off-white Bone and light-medium nude-brown Nude Bark – make a soft base for the lid and brow bone. "
     "Two metallics, Golden Sage and Blackened Olive, add a golden-green and a rich green shimmer, while Nightfall, a rich ivy shade, deepens the crease and lash line. "
     "Wear the neutrals alone for a natural daytime look, or build up the greens for a smoky evening eye.",
     [("What's Inside", kd([("Bone", "off-white"), ("Nude Bark", "light-medium nude brown"),
                            ("Golden Sage Metallic", "golden green metallic"), ("Blackened Olive Metallic", "rich green metallic"),
                            ("Nightfall", "rich ivy")])),
      how("Sweep Bone or Nude Bark across the lid as a base.",
          "Press Golden Sage or Blackened Olive onto the centre of the lid for a metallic sheen.",
          "Smudge Nightfall along the crease and lash line to add depth, then blend the edges.")],
     [("Brand", BB), ("Product Name", "Autumn Avenue Eye Shadow Palette"), ("Shades", "5 (Bone, Nude Bark, Golden Sage Metallic, Blackened Olive Metallic, Nightfall)"),
      ("Weight", "10.5g"), ("Gender", "Unisex"), ("Finish", "Two metallic shades plus three neutral and deep tones"),
      ("Best For", "Soft daytime neutrals to smoky green evening eyes; autumn and winter")],
     [("A green palette you'll actually wear", "golden sage, olive and ivy are softened by easy everyday neutrals."),
      ("Day to night in one compact", "neutrals for the office, metallics and deep ivy for the evening."),
      ("Flattering metallic shine", "two metallic greens that catch the light beautifully, especially on brown and hazel eyes."),
      ("A lovely seasonal gift", "a compact, ready-made palette for anyone who loves autumn colours.")],
     [("What shades are in the Autumn Avenue palette?", "Five: Bone (off-white), Nude Bark (light-medium nude brown), Golden Sage Metallic (golden green), Blackened Olive Metallic (rich green) and Nightfall (rich ivy)."),
      ("Is it wearable for beginners?", "Yes. Bone and Nude Bark make an easy, natural base on their own, and you can add a touch of Golden Sage for subtle shimmer before building up to the deeper greens."),
      ("Which eye colours suit green shades?", "Greens and golden-greens make brown and hazel eyes look warmer and brighter, and the deeper ivy and olive tones add soft definition to blue and grey eyes too.")],
     "done",
     "EAN 0716170227290: eBay UK catalogue (UPC/GTIN, 'Autumn Avenue Eye Shadow Palette 5 Shades') + eBay.de (UPC) – no brand/major retailer page shows the EAN (supplier also lists alt 0716170227351). Name + 10.5g + 5 shades: Selfridges, Cosmetify, eBay UK. Shade names + descriptions: Selfridges + Cosmetify (same five); names also Musings of a Muse (Fall 2019 Bobbi Brown Autumn palette). Golden Sage + Blackened Olive metallic: Selfridges + Cosmetify; other three finishes not stated – none claimed. Limited edition Fall 2019 per eBay + Musings – not stated on listing. Out of stock at Selfridges (probably discontinued). How-to adapted as general application steps. Taxonomy Eye Shadow Palettes (no target-gender attribute).")

# ---------------------------------------------------------------- 9 Atelier Cologne Orange Toscana Candle 180g
item("Bath & Body", "3614273475730", "Atelier Cologne Orange Toscana Candle 180g", ATC, "Unisex", "37.49", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Citrus", "Orange"],
     ("Atelier Cologne Orange Toscana Candle 180g – Citrus Scented Candle",
      "Shop Atelier Cologne Orange Toscana Candle 180g. A sunny citrus scented candle of sweet orange, bitter orange and musky elemi, made in France."),
     "A sun-warmed citrus candle – sweet orange and bitter orange lifted by a soft, musky touch of elemi.",
     "Atelier Cologne Orange Toscana Candle 180g is a unisex scented candle that brings the house's love of citrus into the home. "
     "Lit, it fills the room with the juicy sweetness of orange, sharpened by the zesty, slightly bitter edge of bitter orange. "
     "Elemi, a resin with a fresh, lemony and gently musky character, rounds the citrus off and gives the scent a warm, lingering depth. "
     "Made in France, it creates a bright, welcoming atmosphere that feels like late afternoon sun in an Italian orchard.",
     [("Scent", kd([("Character", "Citrus · Fresh · Musky"), ("Signature notes", "Orange, bitter orange and elemi")])),
      ("Candle Care", ul(["On the first burn, let the wax melt to the edges of the jar before blowing it out (about 1–1.5 hours).",
                          "Burn for no more than 4 hours at a time and trim the wick before each use.",
                          "Never leave a burning candle unattended; keep away from children, pets and anything flammable."]))],
     [("Brand", ATC), ("Product Name", "Orange Toscana Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.4 oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Fresh · Musky"),
      ("Made In", "France"), ("Best For", "Kitchens, living rooms and entrance halls; bright, uplifting scent all year round")],
     [("Bottled sunshine", "a juicy orange scent that instantly brightens grey days."),
      ("More than just citrus", "bitter orange and elemi give it a sophisticated, gently musky depth."),
      ("French savoir-faire", "made in France by a Parisian fragrance house famous for its citrus colognes."),
      ("An easy gift", "a fresh, universally likeable scent in a stylish 180g candle.")],
     [("What does Orange Toscana smell like?", "Like peeling a ripe orange in the Tuscan sun: sweet, juicy orange and zesty bitter orange, softened by a warm, slightly musky resin of elemi."),
      ("Is it a sweet candle?", "Not overly. The sweetness of orange is balanced by the sharper bitter orange and the fresh, resinous elemi, so it smells bright and clean rather than sugary."),
      ("Which room suits it best?", "Its fresh, uplifting citrus is lovely in kitchens, living rooms and hallways – anywhere you want the space to feel bright and welcoming.")],
     "done",
     "EAN 3614273475730: Perfume Shops (barcode) + Jomashop ('Orange Toscana 6.4 oz Scented Candle'). Name 'Orange Toscana' confirmed (not Orange Sanguine). 180g: John Lewis, Selfridges, Space NK. Notes orange, bitter orange, elemi: Space NK, Cult Beauty, Beautylish (Selfridges/John Lewis list geranium/blood orange/tonka – conflicting, not used; origin countries not used). Made in France: Selfridges, Cult Beauty, Beautylish. First burn 1–1.5h, max 4h: John Lewis burn guidance + standard care. Burn time (50h), vegetable wax, glass: Perfume Shops only – not stated.")

# ---------------------------------------------------------------- 10 Atelier Cologne Osmanthus Shanghai Candle 180g
item("Bath & Body", "3614273669702", "Atelier Cologne Osmanthus Shanghai Candle 180g", ATC, "Unisex", "37.49", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Floral", "Osmanthus"],
     ("Atelier Cologne Osmanthus Shanghai Candle 180g – Floral Candle",
      "Shop Atelier Cologne Osmanthus Shanghai Candle 180g. A luminous floral scented candle of apricot-tinged osmanthus, bright lemon and soft cedarwood."),
     "A luminous floral candle – apricot-tinged osmanthus brightened with lemon and grounded by soft cedarwood.",
     "Atelier Cologne Osmanthus Shanghai Candle 180g is a unisex scented candle built around osmanthus, the delicate blossom prized in China for its fruity, apricot-like scent. "
     "As it burns, a fresh burst of lemon and citrus lifts the room before the osmanthus unfolds, soft, floral and gently fruity. "
     "Cedarwood underneath adds a smooth, dry warmth that keeps the floral note elegant rather than sweet. "
     "Presented in a glass vessel, it creates a calm, refined atmosphere for relaxing at home.",
     [("Scent", kd([("Character", "Floral · Fruity · Woody"), ("Signature notes", "Osmanthus, lemon and cedarwood")])),
      ("Candle Care", ul(["On the first burn, let the wax melt to the edges of the glass before blowing it out.",
                          "Burn for no more than 4 hours at a time and trim the wick before each use.",
                          "Never leave a burning candle unattended; keep away from children, pets and anything flammable."]))],
     [("Brand", ATC), ("Product Name", "Osmanthus Shanghai Candle"), ("Product Type", "Scented candle in a glass vessel"),
      ("Weight", "180g / 6.4 oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Fruity · Woody"),
      ("Best For", "Living rooms and bedrooms; calm, elegant evenings all year round")],
     [("A rare floral", "osmanthus brings a soft, apricot-like floral note that feels different from rose or jasmine."),
      ("Fresh and balanced", "lemon and citrus keep it bright, cedarwood keeps it grounded."),
      ("Quiet elegance", "a refined scent that makes a room feel calm and considered."),
      ("Gift-ready", "a beautiful 180g glass candle for anyone who loves floral scents.")],
     [("What does osmanthus smell like?", "Osmanthus is a small blossom with a soft floral scent and a distinctive fruity facet often compared to ripe apricot. In this candle it is brightened with lemon and warmed by cedarwood."),
      ("Is it a heavy floral scent?", "No. The fresh citrus opening and dry cedarwood keep it light and airy, so it is floral without being powdery or overwhelming."),
      ("Is it a good gift?", "Yes. Its elegant, unusual floral scent and glass vessel make it a thoughtful present for housewarmings, birthdays or anyone who enjoys refined home fragrance.")],
     "done",
     "EAN 3614273669702: Bigshopper (EAN + MPN L926318), eBay UK, Perfume Shops, Solippy; Glow Empire SKU L926318 = MPN (no major retailer/brand page found). Name 'Osmanthus Shanghai' confirmed. 180g: all above + The Beauty Store, Cosmetify. Notes: osmanthus (all), citrus (Glow Empire, Beauty Store, eBay, Bigshopper), lemon (Glow Empire, Solippy), cedarwood (Glow Empire, Solippy), apricot facet of osmanthus (Beauty Store, Perfume Shops, Solippy). Single-source notes (neroli, suede, bergamot, green tea, musk) not used. Glass vessel: Glow Empire, Perfume Shops, Solippy. Burn time conflicts (40h vs 50h) – not stated; made in France only Cosmetify – not stated.")

write_outputs(".")
