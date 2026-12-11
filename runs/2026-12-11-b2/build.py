import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def scent(*pairs): return ("Scent", kd(list(pairs)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
DEO = ("deodorant", GPC["personal-care"], {})
GEL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]})
HCREAM = ("hand-cream", GPC["skin-care"], {})
def SOAP(fr): return ("bar-soap", GPC["body-wash"], {"age-group": ["Adults"], "fragrance": fr})
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
RG = "Roger & Gallet"; RB = "Rue Broca"; SC = "Sabrina Carpenter"
SOAP_HOW = how("Lather between wet hands or directly on wet skin.",
               "Rinse thoroughly.",
               "Leave the bar on a draining soap dish between uses so it stays firm and lasts longer.")
GEL_HOW = how("Apply to wet skin, work into a lather and rinse.",
              "Avoid contact with the eyes.")
MIST_HOW = how("Spray onto pulse points – wrists, neck and behind the ears – or mist lightly over the body after showering.",
               "Refresh whenever you like through the day.",
               "Keep away from the eyes and face; flammable – keep away from heat and flames.")

# 1 Roger & Gallet Fleur de Figuier Wellbeing Shower Gel 200ml
item("3701436908065", "Roger & Gallet Fleur de Figuier Wellbeing Shower Gel 200ml", RG, "Unisex", "15.49", 3,
     "Shower Gel", "200", "ml", *GEL,
     [RG, "Unisex", "Bath & Body", "Shower Gel", "Body Wash", "Fleur de Figuier", "Aloe Vera"],
     ("Roger & Gallet Fleur de Figuier Shower Gel 200ml – Fig Shower Gel",
      "Shop Roger & Gallet Fleur de Figuier Wellbeing Shower Gel 200ml. A fig and grapefruit shower gel with aloe vera, made in France. Free UK delivery over £40."),
     "A sunny Mediterranean shower – juicy fig brightened with a bittersweet twist of grapefruit.",
     "Roger & Gallet Fleur de Figuier Wellbeing Shower Gel 200ml is a unisex shower gel scented with Fleur de Figuier, the house's tribute to the fig tree. "
     "The first lather releases a soft, milky fig note, lifted by a bittersweet zest of grapefruit that keeps it fresh rather than sugary. "
     "With a washing base of 100% plant origin, aloe vera and fig extract, it cleanses gently and rinses away cleanly, leaving the skin comfortable and lightly scented with fig.",
     [scent(("Character", "Fruity and fresh"), ("Key notes", "Fig, Grapefruit")),
      keys(("Plant-origin washing base", "A gentle cleansing base of 100% plant origin"),
           ("Aloe vera", "Helps skin feel soft and refreshed"),
           ("Fig extract", "Gives the gel its signature Fleur de Figuier character")),
      how("Apply to wet skin, work into a lather and rinse.",
          "For a fragrant bath, pour a little under running water.",
          "Avoid contact with the eyes.")],
     [("Brand", RG), ("Product Name", "Fleur de Figuier Wellbeing Shower Gel"), ("Product Type", "Shower gel"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; dermatologically tested"),
      ("Best For", "Daily showers and relaxing evening baths; spring and summer especially")],
     [("Holiday in a bottle", "the fig and grapefruit scent brings a little Mediterranean warmth to grey mornings."),
      ("Kind to skin", "dermatologically tested and suitable for all skin types."),
      ("Shareable scent", "a soft fruity freshness the whole household can enjoy."),
      ("Made in France", "from the Parisian house of Roger & Gallet, known for its wellbeing fragrances.")],
     [("What does Fleur de Figuier smell like?", "Soft and sunny – the creamy sweetness of ripe fig, sharpened by a bittersweet hint of grapefruit, so it smells fresh rather than sweet."),
      ("Is it suitable for the whole family?", "Yes. It is unisex and suitable for all skin types, so it works well as a shared shower gel for adults and older children."),
      ("Does it match other Fleur de Figuier products?", "Yes. It carries the same fig scent as the Fleur de Figuier soap and fragrant water, so you can layer them for a longer-lasting trail.")],
     "done",
     "EAN 3701436908065 on Superdrug (mp-00504229), Redcare FR (BE04435772) + Pharma-GDD. Name 'Wellbeing Shower Gel' (Escentual) / 'Gel Douche Bienfaisant'. Scent fig + grapefruit (GDD, Redcare, Escentual); GDD-only pyramid and Redcare-only perfumer not used. 100% plant-origin washing base: Redcare + Escentual. Aloe vera + fig extract: Escentual + INCI on Redcare/GDD. Derm. tested + all skin types: GDD + Escentual. Made in France: GDD + Escentual. NOT claimed sulphate-free (SLES in INCI); soap/paraben-free (Escentual only) not used. Unisex (supplier; retailers give no gender).")

# 2 Roger & Gallet Gingembre Rouge Hand Cream 30ml
item("3701436916527", "Roger & Gallet Gingembre Rouge Hand Cream 30ml", RG, "Women", "13.99", 2,
     "Hand Cream", "30", "ml", *HCREAM,
     [RG, "Women", "Bath & Body", "Hand Cream", "Gingembre Rouge", "Shea Butter", "Hyaluronic Acid"],
     ("Roger & Gallet Gingembre Rouge Hand Cream 30ml – Ginger Hand Cream",
      "Shop Roger & Gallet Gingembre Rouge Hand Cream 30ml. A non-greasy hand cream with shea butter and ginger extract, scented with ginger and mandarin."),
     "A warming, fruity treat for dry hands – lively ginger with sparkling mandarin and pomegranate.",
     "Roger & Gallet Gingembre Rouge Hand Cream 30ml is a women's hand cream scented with Gingembre Rouge, the house's vibrant red ginger fragrance. "
     "True to its name, ginger leads the scent with a gentle, warming spice, brightened by juicy mandarin and pomegranate and softened by a touch of orange blossom. "
     "The formula, around 95% natural origin, blends shea butter, sweet almond oil, ginger root extract and hyaluronic acid (sodium hyaluronate) to soften dry hands, and it sinks in quickly without a greasy film.",
     [keys(("Shea butter", "Nourishes and comforts dry hands"),
           ("Sweet almond oil", "Helps keep skin soft and supple"),
           ("Sodium hyaluronate", "A form of hyaluronic acid that helps skin hold moisture"),
           ("Ginger root extract", "The signature ingredient of the Gingembre Rouge line")),
      scent(("Character", "Spicy, fruity and floral"), ("Key notes", "Ginger, Mandarin, Pomegranate, Orange Blossom")),
      how("Massage a small amount into clean, dry hands.",
          "Work any extra into nails and cuticles.",
          "Reapply whenever hands feel dry.")],
     [("Brand", RG), ("Product Name", "Gingembre Rouge Hand Cream"), ("Product Type", "Hand cream"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, especially dry hands"),
      ("Natural Origin", "Around 95%"), ("Best For", "Handbag, desk and travel; cold, dry winter days")],
     [("Absorbs fast", "a non-greasy texture, so you can get back to typing or scrolling straight away."),
      ("A warming lift", "the spicy-fruity ginger scent feels cheering on a cold day."),
      ("Pocket-sized", "a 30ml tube that slips into a coat pocket, handbag or desk drawer."),
      ("Made in France", "a small luxury from Roger & Gallet that also makes a thoughtful stocking filler.")],
     [("What does Gingembre Rouge smell like?", "Lively and warming – fresh ginger with a juicy burst of mandarin and pomegranate and a soft floral touch of orange blossom. Spicy, but never harsh."),
      ("Will it leave my hands greasy?", "No. It is made to absorb quickly and leave hands soft without a sticky or oily feel."),
      ("Is it a good gift?", "Yes. Its cheerful scent and handy size make it an easy, affordable present, especially in winter when hands get dry.")],
     "done",
     "EAN 3701436916527 on Superdrug (mp-00502325), Cocooncenter UK (89107) + Redcare FR (BE04634424). Name 'Hand Cream' / 'Crème Mains Bienfaisante' (older name hand & nail cream). Notes ginger, mandarin, pomegranate (Superdrug + Redcare), orange blossom (Superdrug + Escentual); no pyramid confirmed. ~95% natural origin: Cocoon + Redcare. Shea, almond oil, ginger root extract, sodium hyaluronate: INCI on Escentual, Cocoon, Redcare. Non-greasy/fast absorbing: Superdrug, Cocoon, Redcare. All skin types: Superdrug + Escentual. Made in France: Cocoon + Redcare. Vegan (Redcare only) and pomegranate oil (Escentual only) not used. Women (supplier; retailers give no gender).")

# 3 Roger & Gallet Gingembre Rouge Soap 100g
item("3701436910013", "Roger & Gallet Gingembre Rouge Wellbeing Soap 100g", RG, "Unisex", "14.49", 5,
     "Soap", "100", "g", *SOAP(["Spicy"]),
     [RG, "Unisex", "Bath & Body", "Soap", "Bar Soap", "Gingembre Rouge"],
     ("Roger & Gallet Gingembre Rouge Wellbeing Soap 100g – Spicy Ginger Soap",
      "Shop Roger & Gallet Gingembre Rouge Wellbeing Soap 100g. A cauldron-made French soap with ginger root extract and a spicy ginger and pink pepper scent."),
     "A spicy wake-up for the senses – zingy ginger with a peppery sparkle of pink berries.",
     "Roger & Gallet Gingembre Rouge Wellbeing Soap 100g is a unisex perfumed bar soap scented with Gingembre Rouge, the house's red ginger fragrance by Alberto Morillas. "
     "Its name promises ginger and the scent delivers: spicy, slightly candied ginger meets the crackle of pink berries for a fresh, energising lather. "
     "Made in France by Roger & Gallet's traditional cauldron method on a vegetable soap base with glycerin and ginger root extract, it cleanses hands and body and leaves a light, spicy scent behind.",
     [scent(("Character", "Spicy and invigorating"), ("Key notes", "Ginger, Pink Berries")),
      keys(("Vegetable soap base", "Sodium palmate and sodium cocoate, made the traditional cauldron way"),
           ("Glycerin", "Helps leave skin feeling comfortable after washing"),
           ("Ginger root extract", "The heart of the Gingembre Rouge line")),
      SOAP_HOW],
     [("Brand", RG), ("Product Name", "Gingembre Rouge Wellbeing Soap"), ("Product Type", "Perfumed bar soap"),
      ("Size", "100g"), ("Gender", "Unisex"), ("Scent Family", "Spicy · Fresh"),
      ("Best For", "Morning hand and body washing, guest bathrooms and gifting; autumn and winter")],
     [("An energising ritual", "the spicy ginger lather is a quick pick-me-up at the sink or in the shower."),
      ("Cauldron-made", "crafted in France using Roger & Gallet's slow, traditional soap-making method."),
      ("Dermatologically tested", "gentle enough for everyday use on hands and body."),
      ("Easy gift", "a small French luxury that makes a lovely stocking filler or thank-you present.")],
     [("What does Gingembre Rouge soap smell like?", "Fresh and spicy – zesty, slightly sugared ginger with a peppery lift of pink berries. Energising rather than sweet."),
      ("Is it suitable for men?", "Yes. The spicy ginger scent is unisex and works just as well in a men's grooming routine."),
      ("Can I use it on my body?", "Yes. Lather it between wet hands or directly on the body, then rinse well.")],
     "done",
     "EAN 3701436910013 on Cocooncenter UK (85165, 'Wellbeing Soap 100g') + Redcare FR (BE04505665). Title uses 'Wellbeing Soap' like b1 (supplier: 'Soap'). Scent ginger + pink pepper/pink berries: Escentual + Redcare; mandarin/pomegranate (Redcare only) not used. Perfumer Morillas: Redcare + Gurkerl. Cauldron-made: Escentual + Redcare (+ Gurkerl). Derm. tested: Cocoon + Escentual. Made in France: Cocoon + Redcare. Vegetable base: Escentual + Gurkerl. INCI (Sodium Palmate, Sodium Cocoate, Glycerin, ginger root extract) agreed by 4 sites – not palm-free. % natural origin conflicts (95/96/97%) – left out. Pleated paper wrap = R&G house style (b1 sources). Unisex.")

# 4 Roger & Gallet Gingembre Rouge Wellbeing Shower Gel 200ml
item("3701436908096", "Roger & Gallet Gingembre Rouge Wellbeing Shower Gel 200ml", RG, "Unisex", "15.49", 2,
     "Shower Gel", "200", "ml", *GEL,
     [RG, "Unisex", "Bath & Body", "Shower Gel", "Body Wash", "Gingembre Rouge", "Aloe Vera"],
     ("Roger & Gallet Gingembre Rouge Shower Gel 200ml – Ginger Body Wash",
      "Shop Roger & Gallet Gingembre Rouge Wellbeing Shower Gel 200ml. A spicy ginger shower gel with aloe vera and a plant-origin washing base, made in France."),
     "A tangy, spicy shower that wakes you up – bright ginger with a fruity, sparkling edge.",
     "Roger & Gallet Gingembre Rouge Wellbeing Shower Gel 200ml is a unisex shower gel that turns the daily shower into a burst of energy. "
     "Ginger is the star, as the name suggests: spicy and tangy, with a juicy fruitiness that makes it feel vibrant rather than fiery. "
     "The plant-origin washing base with aloe vera and ginger extract foams generously and rinses clean, leaving skin soft and gently scented. Use it in the shower or pour a little into the bath.",
     [scent(("Character", "Spicy and fruity"), ("Key notes", "Ginger with fruity, tangy accents")),
      keys(("Plant-origin washing base", "A gentle cleansing base of vegetable origin"),
           ("Aloe vera", "Helps skin feel soft and refreshed"),
           ("Ginger extract", "The signature ingredient of the Gingembre Rouge line")),
      how("Apply to wet skin, work into a lather and rinse.",
          "In the bath, pour a little under running water for a scented foam.",
          "Avoid contact with the eyes.")],
     [("Brand", RG), ("Product Name", "Gingembre Rouge Wellbeing Shower Gel"), ("Product Type", "Shower gel / bath foam"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; dermatologically tested"),
      ("Best For", "Morning showers and post-gym refreshes; all year round")],
     [("Morning boost", "the zingy ginger scent helps shake off sleepiness."),
      ("Shower or bath", "one bottle works as a shower gel and a bubble bath."),
      ("Gentle formula", "dermatologically tested and suitable for all skin types."),
      ("Pairs beautifully", "layer it with the Gingembre Rouge soap or hand cream for a matching ritual.")],
     [("Is Gingembre Rouge very spicy?", "It is lively rather than hot – fresh ginger with a juicy, tangy fruitiness, so it feels energising without being overpowering."),
      ("Can I use it as a bubble bath?", "Yes. Pour a little under running water for a fragrant foam, or use it in the shower as normal."),
      ("Who is it for?", "Everyone. It is a unisex shower gel suitable for all skin types, so it is easy to share.")],
     "done",
     "EAN 3701436908096 on Cocooncenter UK (80178), Pharma-GDD + Superdrug (mp-00504269, delisted). Escentual image filename shows 3701436907792 (older pack or 500ml?) – check barcode on stock. Ginger + fruity/tangy character: GDD + Cocoon (+ Escentual 'Gourmand, Spicy'); mandarin/pomegranate GDD-only for this item – not listed; Superdrug pyramid conflicts – not used. Plant-origin base: Cocoon, GDD, Escentual. Aloe vera: Cocoon, GDD, Escentual. Ginger extract: INCI Cocoon + Escentual. Derm. tested: Cocoon + Escentual. All skin types: GDD + Escentual. Bath use: Escentual + Cocoon. Made in France: Cocoon + GDD. NOT sulphate-free (SLES). Unisex.")

# 5 Roger & Gallet Jean Marie Farina Deodorant Spray 150ml
item("3701436912383", "Roger & Gallet Jean Marie Farina Deodorant Spray 150ml", RG, "Unisex", "17.49", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     [RG, "Unisex", "Bath & Body", "Deodorant", "Deodorant Spray", "Jean Marie Farina", "Eau de Cologne"],
     ("Roger & Gallet Jean Marie Farina Deodorant Spray 150ml – Unisex Citrus",
      "Shop Roger & Gallet Jean Marie Farina Deodorant Spray 150ml. A long-lasting unisex deodorant with the citrus-rosemary scent of the classic eau de cologne."),
     "The classic eau de cologne as a deodorant – sparkling lemon and orange with aromatic rosemary and lavender.",
     "Roger & Gallet Jean Marie Farina Deodorant Spray 150ml is a unisex deodorant inspired by Jean Marie Farina Extra Vieille, the house's historic eau de cologne. "
     "It opens with a bright splash of lemon and orange, then turns crisp and herbal with rosemary and a soft touch of lavender – the clean, timeless cologne character in an everyday spray. "
     "Made in France with 97% natural-origin ingredients including rosemary extract, it keeps you feeling fresh throughout the day.",
     [scent(("Character", "Citrus aromatic cologne"), ("Key notes", "Lemon, Orange, Rosemary, Lavender")),
      keys(("Rosemary extract", "Part of the fresh, aromatic cologne character"),
           ("97% natural origin", "A formula built mostly from ingredients of natural origin")),
      how("Shake before use.",
          "Hold about 15cm away and spray onto clean, dry underarms.",
          "Reapply as needed.",
          "Contains alcohol: do not use on broken or irritated skin, keep away from the eyes and from heat and flames.")],
     [("Brand", RG), ("Product Name", "Jean Marie Farina Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Citrus · Aromatic"),
      ("Best For", "Everyday freshness, warm days and after the gym; spring and summer especially")],
     [("A legendary cologne", "the crisp citrus-herb scent of one of the world's classic eaux de cologne."),
      ("Fresh all day", "long-lasting deodorant protection for busy days."),
      ("Made for sharing", "a clean, gender-neutral scent that suits anyone in the house."),
      ("Mostly natural", "97% natural-origin ingredients, made in France.")],
     [("What does Jean Marie Farina smell like?", "Clean and bright – like a classic barbershop cologne: zesty lemon and orange, a herbal snap of rosemary and a soft hint of lavender."),
      ("Is it an antiperspirant?", "No. It is a deodorant that keeps you smelling fresh; it is not sold as an antiperspirant that stops sweat."),
      ("Is it alcohol-free?", "No. Like the eau de cologne that inspired it, the formula is alcohol-based, so avoid using it on freshly shaved or irritated skin.")],
     "done",
     "EAN 3701436912383 on Superdrug (mp-00504257), Redcare FR (BE04506408), Pharma-GDD + Soin-et-Nature. Inspired by JMF Eau de Cologne: Redcare + Soin-et-Nature. Notes lemon, orange (Escentual + GDD), rosemary (Escentual, GDD, S-et-N), lavender (Escentual + S-et-N); petitgrain/bergamot single-source not used. 97% natural origin + Made in France: Escentual, GDD, S-et-N. Rosemary extract: INCI (GDD, Redcare, S-et-N, Notino). Long-lasting: Redcare + S-et-N. NOT claimed: alcohol-free (Alcohol is 1st INCI), 24h, aluminium-free (Escentual only), derm. tested, aerosol (no propellant in INCI vs Notino aerosol warning – check the can). Unisex (supplier; Superdrug files under men).")

# 6 Roger & Gallet Vanille Soleil Soap 100g
item("3701436929510", "Roger & Gallet Vanille Soleil Wellbeing Soap 100g", RG, "Unisex", "15.49", 2,
     "Soap", "100", "g", *SOAP(["Vanilla", "Jasmine"]),
     [RG, "Unisex", "Bath & Body", "Soap", "Bar Soap", "Vanille Soleil"],
     ("Roger & Gallet Vanille Soleil Wellbeing Soap 100g – Vanilla Soap",
      "Shop Roger & Gallet Vanille Soleil Wellbeing Soap 100g. A cauldron-made soap with Tahitian vanilla extract and a warm vanilla and jasmine scent."),
     "Sunshine in a soap bar – warm, creamy vanilla wrapped in luminous jasmine.",
     "Roger & Gallet Vanille Soleil Wellbeing Soap 100g is a unisex perfumed bar soap that brings a warm amber-floral glow to everyday washing. "
     "As the name promises, vanilla is the heart of it: smooth and comforting rather than sugary, lit up by radiant jasmine for a sunny, gently floral feel. "
     "Cauldron-made in France on a vegetable soap base with Tahitian vanilla extract, the bar is 96% natural origin, dermatologically tested, and lathers into a soft foam that leaves skin delicately scented.",
     [scent(("Character", "Warm amber floral"), ("Key notes", "Vanilla, Jasmine")),
      keys(("Vanilla extract", "Tahitian vanilla (Vanilla tahitensis) extract"),
           ("Vegetable soap base", "Sodium palmate and sodium cocoate, made the traditional cauldron way"),
           ("96% natural origin", "A formula built mostly from ingredients of natural origin")),
      SOAP_HOW],
     [("Brand", RG), ("Product Name", "Vanille Soleil Wellbeing Soap"), ("Product Type", "Perfumed bar soap"),
      ("Size", "100g"), ("Gender", "Unisex"), ("Scent Family", "Amber · Floral · Vanilla"),
      ("Best For", "Cosy evening washes, guest bathrooms and gifting; autumn and winter")],
     [("Comforting warmth", "the soft vanilla scent turns hand-washing into a small moment of calm."),
      ("Long-lasting bar", "a 100g cauldron-made soap gives around 100 uses."),
      ("Gentle on skin", "dermatologically tested and suitable for all skin types."),
      ("A lovely little gift", "beautifully presented and an easy add-on for vanilla lovers.")],
     [("What does Vanille Soleil smell like?", "Warm and luminous – creamy vanilla with a bright floral glow of jasmine. Cosy, like sunshine on skin, but not sugary."),
      ("Is it suitable for sensitive skin?", "It is dermatologically tested and described as suitable for all skin types; if your skin is very reactive, try it on a small area first."),
      ("How long does a bar last?", "Kept dry on a draining soap dish between uses, a 100g bar gives around 100 washes.")],
     "done",
     "EAN 3701436929510 on Cocooncenter UK (119006), Superdrug (mp-00504231), lojaglamourosa + Notino image path. Title uses 'Wellbeing Soap' (retailers). Notes vanilla + jasmine: Escentual + Notino (tiers Escentual only – not used; ylang/salty single-source). Amber floral: Escentual + Gurkerl. 96% natural origin: Cocoon + Escentual. Derm. tested: Cocoon, Escentual, Notino. All skin types: Escentual + Notino. Made in France: Cocoon + Notino. Cauldron-made: Escentual, Notino, Gurkerl. ~100 uses: Cocoon, Notino, Gurkerl. Vanilla tahitensis extract: INCI Cocoon, Escentual, Gurkerl. NOT claimed palm-free (Sodium Palmate) or shea (not in INCI). Unisex.")

# 7 Rue Broca Théorème Femme Deodorant Spray 250ml
item("6290171070689", "Rue Broca Théorème Pour Femme Deodorant Spray 250ml", RB, "Women", "15.49", 1,
     "Deodorant Spray", "250", "ml", *DEO,
     [RB, "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "Body Spray", "Théorème"],
     ("Rue Broca Théorème Pour Femme Deodorant Spray 250ml – Women's Floral",
      "Shop Rue Broca Théorème Pour Femme Deodorant Spray 250ml for women. A sweet white-floral body spray with bergamot, jasmine, tuberose, vanilla and musk."),
     "A sweet, sunny white floral – bergamot and orange blossom over jasmine and tuberose, resting on vanilla and musk.",
     "Rue Broca Théorème Pour Femme Deodorant Spray 250ml is a women's perfumed deodorant body spray carrying the scent of Théorème Pour Femme, the feminine fragrance from Rue Broca, a house marketed by Afnan. "
     "It opens with sparkling bergamot and delicate orange blossom, blooms into a rich heart of jasmine, tuberose and white flowers, "
     "and settles into a soft, sweet base of vanilla, musk and gentle woods. The large 250ml can makes it easy to spray generously and refresh through the day.",
     [notes(("Top", "Bergamot, Orange Blossom"), ("Heart", "Jasmine, Tuberose, White Flowers"),
            ("Base", "Vanilla, Musk, Woody Notes")),
      how("Shake before use.",
          "Hold about 15–20cm away and spray onto underarms or lightly over the body.",
          "Keep away from the eyes and do not use on broken skin; keep away from heat and flames.")],
     [("Brand", RB), ("Product Name", "Théorème Pour Femme Deodorant Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Sweet"),
      ("Best For", "Everyday wear, after the gym and evenings out; spring and summer")],
     [("Perfume-style scent", "a full white-floral composition rather than a simple deodorant fragrance."),
      ("Big 250ml can", "plenty of product for generous, head-to-toe spritzing."),
      ("Matches the perfume", "layer it under Théorème Pour Femme Eau de Parfum for a longer-lasting trail."),
      ("Everyday luxury", "an affordable way to enjoy a sweet floral signature every day.")],
     [("What does Théorème Pour Femme smell like?", "Bright and feminine – fresh bergamot and orange blossom first, then a creamy bouquet of jasmine and tuberose, finishing soft and sweet with vanilla and musk."),
      ("Is it the same scent as Théorème Pour Femme Eau de Parfum?", "It features the same notes as the Eau de Parfum, so it works well on its own or layered with the perfume; as a body spray it is lighter."),
      ("Is this the women's or men's Théorème?", "This is Théorème Pour Femme, the women's fragrance – not the Théorème Pour Homme deodorant.")],
     "needs-review",
     "NEEDS REVIEW: EAN 6290171070689 not found online (valid check digit; neighbours Rue Broca 250ml deo EANs, e.g. Penthouse Versailles deo 6290171070665 on Superdrug). Supplier form says 'Eau de Parfum' but name says Deodorant Spray 250ml – the 90ml EDP is EAN 6290171070320 (bjutip + Walmart), so listed as the deodorant spray; please check the item (and that it is Pour Femme, not the men's Théorème deo). Product sold as 'Théorème Pour Femme Deodorant Spray 250ml (8.5 fl oz)' on fragranceaura + perfumepalace. Notes agreed by tier by Parfumo, bjutip (EDP) and fragranceaura, perfumepalace (deo): top bergamot/orange blossom, heart jasmine/tuberose/white flowers, base vanilla/musk + woods. No claims (aluminium-/alcohol-free) confirmed – none made. Afnan link: Parfumo + Walmart. Women (supplier + all retailers).")

# 8 Sabrina Carpenter Sweet Tooth Body Mist 236ml
item("0810023678694", "Sabrina Carpenter Sweet Tooth Body Mist 236ml", SC, "Women", "17.99", 5,
     "Body Mist", "236", "ml", *MIST(["Gourmand"], ["Vanilla"]),
     [SC, "Women", "Bath & Body", "Body Mist", "Sweet Tooth", "Gourmand"],
     ("Sabrina Carpenter Sweet Tooth Body Mist 236ml – Women's Gourmand Mist",
      "Shop Sabrina Carpenter Sweet Tooth Body Mist 236ml for women. A dessert-sweet gourmand mist with chocolate marshmallow, coconut milk and vanilla."),
     "Dessert you can wear – chocolate marshmallow and candied ginger melting into coconut milk, vanilla and whipped cream.",
     "Sabrina Carpenter Sweet Tooth Body Mist 236ml is a women's body mist and the light, spray-all-over version of Sweet Tooth, Sabrina Carpenter's signature gourmand fragrance. "
     "It opens with sparkling bergamot, a zing of candied ginger and a fluffy chocolate-marshmallow note, then turns creamy as jasmine petals meet coconut milk and Madagascar vanilla. "
     "The dry-down is soft and cosy – Chantilly cream, cashmere wood and sugared musks – so it lingers like a sweet treat on the skin.",
     [notes(("Top", "Sparkling Bergamot, Candied Ginger, Chocolate Marshmallow"),
            ("Heart", "Jasmine Petals, Coconut Milk, Madagascar Vanilla"),
            ("Base", "Chantilly Cream, Cashmere Wood, Sugared Musks")),
      MIST_HOW],
     [("Brand", SC), ("Product Name", "Sweet Tooth Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Gourmand · Sweet"),
      ("Best For", "Everyday wear, sleepovers and cosy days; autumn and winter especially")],
     [("The signature scent, lighter", "everything fans love about Sweet Tooth in an easy, all-over mist."),
      ("Cosy and creamy", "vanilla, coconut milk and whipped cream give a warm, comforting trail."),
      ("Generous bottle", "236ml means you can spritz freely and top up through the day."),
      ("Fan-favourite gift", "a perfect present for Sabrina Carpenter fans and anyone with a sweet tooth.")],
     [("What does Sweet Tooth smell like?", "Like a dessert counter – fluffy chocolate marshmallow and a hint of candied ginger, softening into creamy coconut milk and vanilla with a whipped-cream finish."),
      ("Is the body mist the same as Sweet Tooth Eau de Parfum?", "It is the body mist version of the same fragrance, with the same notes; as a mist it is lighter and designed to be reapplied through the day."),
      ("Can I layer it with the perfume?", "Yes. Spray the mist all over and add the Eau de Parfum on pulse points for a fuller, longer-lasting sweet scent.")],
     "done",
     "EAN 0810023678694 on Superdrug (839320) + The Perfume Shop (10870BSPYBL). Official name 'Sweet Tooth Body Mist' 8 fl oz/236ml (scentbeauty.com). Notes by tier agreed by scentbeauty, Boots (10346114), The Perfume Shop, Beauty Bay. Body-mist version of the EDP: Boots + TPS. Gourmand: Beauty Bay + Scentbird. How to use: Boots (+ Beauty Bay). Contains alcohol denat. (scentbeauty, Boots). Hair use (Beauty Bay only), vegan/cruelty-free, launch year – not used. Women (supplier, Superdrug, Walmart).")

# 9 Sabrina Carpenter Sweet Tooth Caramel Dream Body Mist 236ml
item("0810023678700", "Sabrina Carpenter Sweet Tooth Caramel Dream Body Mist 236ml", SC, "Women", "16.99", 5,
     "Body Mist", "236", "ml", *MIST(["Gourmand", "Citrus"], ["Vanilla", "Citrus"]),
     [SC, "Women", "Bath & Body", "Body Mist", "Caramel Dream", "Sweet Tooth", "Gourmand"],
     ("Sabrina Carpenter Caramel Dream Body Mist 236ml – Women's Gourmand",
      "Shop Sabrina Carpenter Sweet Tooth Caramel Dream Body Mist 236ml for women. A caramel gourmand mist with sugared lemon, dark chocolate and amber."),
     "A golden caramel gourmand – sugared lemon and orange zest over dark chocolate, vanilla and caramelised amber.",
     "Sabrina Carpenter Sweet Tooth Caramel Dream Body Mist 236ml is a women's body mist and a lighter, all-over rendition of Caramel Dream, from Sabrina Carpenter's Sweet Tooth collection. "
     "It opens bright and zesty with sugared lemon, orange zest, almond milk and freesia, before melting into a heart of orange blossom, tiger orchid, dark chocolate bean and vanilla. "
     "The caramel promised by the name comes through in the dry-down, where caramelised amber, sandalwood, patchouli and fluffy musk leave a warm, golden sweetness on the skin.",
     [notes(("Top", "Sugared Lemon, Orange Zest, Almond Milk, Freesia"),
            ("Heart", "Orange Blossom, Tiger Orchid, Dark Chocolate Bean, Vanilla"),
            ("Base", "Caramelised Amber, Sandalwood, Patchouli, Musk")),
      MIST_HOW],
     [("Brand", SC), ("Product Name", "Caramel Dream Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Gourmand · Amber · Citrus"),
      ("Best For", "Everyday wear and evenings in; autumn and winter")],
     [("Zesty meets cosy", "the citrus sparkle keeps the caramel sweetness light and wearable."),
      ("Warm golden trail", "caramelised amber, sandalwood and musk linger softly after you spray."),
      ("Spray-all-over size", "a generous 236ml bottle for head-to-toe mists."),
      ("Collect the set", "pairs with the Caramel Dream Eau de Parfum and the rest of the Sweet Tooth range.")],
     [("What does Caramel Dream smell like?", "Like a caramel dessert with a squeeze of citrus – sugared lemon and orange first, then chocolate and vanilla, finishing in warm, golden caramelised amber."),
      ("How is it different from the original Sweet Tooth?", "Caramel Dream is brighter and more golden, with citrus, orange blossom and caramelised amber, while the original Sweet Tooth is creamier, built around chocolate marshmallow and coconut milk."),
      ("Is it a good gift?", "Yes. It is an affordable, recognisable treat for Sabrina Carpenter fans and anyone who loves sweet caramel scents.")],
     "done",
     "EAN 0810023678700 on Superdrug (843916), The Perfume Shop (15490BSPYBL) + Apotea. Official name 'Caramel Dream Body Mist' 8 fl oz/236ml (scentbeauty); title keeps supplier/shop 'Sweet Tooth Caramel Dream' wording (shop EDP title). Notes by tier agreed by scentbeauty, Superdrug, Boots (10352977), TPS, Beauty Bay; same as EDP (Ulta). 'Lighter all-over rendition': scentbeauty. Gourmand: Superdrug, TPS, Apotea. How to use: Boots + Superdrug. Contains alcohol denat. Vegan (Apotea only), hair use (Beauty Bay only), launch year – not used. Women (supplier, Superdrug, Walmart).")

# 10 Sabrina Carpenter Sweet Tooth Cherry Baby Body Mist 236ml
item("0810023678717", "Sabrina Carpenter Sweet Tooth Cherry Baby Body Mist 236ml", SC, "Women", "20.99", 5,
     "Body Mist", "236", "ml", *MIST(["Gourmand", "Fruity"], ["Fruity", "Floral"]),
     [SC, "Women", "Bath & Body", "Body Mist", "Cherry Baby", "Sweet Tooth", "Fruity Gourmand"],
     ("Sabrina Carpenter Cherry Baby Body Mist 236ml – Women's Fruity Mist",
      "Shop Sabrina Carpenter Sweet Tooth Cherry Baby Body Mist 236ml for women. A fruity gourmand mist with cherry, glazed apple, dark chocolate and amber."),
     "A flirty cherry gourmand – a cherry cosmo accord and glazed apple over dark chocolate, peony and amber.",
     "Sabrina Carpenter Sweet Tooth Cherry Baby Body Mist 236ml is a women's body mist from the Sweet Tooth collection, carrying the Cherry Baby fragrance in a light, spray-all-over form. "
     "Cherry is front and centre as the name promises: a juicy cherry cosmo accord with glazed apple, plum nectar and brown sugar opens the scent like a cocktail. "
     "Red poppy, peony blossom, dark chocolate and vanilla orchid give it a rich, floral heart, and it dries down to cashmere wood, patchouli, amber resin and musk for a warm, sultry finish.",
     [notes(("Top", "Cherry Cosmo Accord, Glazed Apple, Plum Nectar, Brown Sugar"),
            ("Heart", "Red Poppy, Peony Blossom, Dark Chocolate, Vanilla Orchid"),
            ("Base", "Cashmere Wood, Patchouli, Amber Resin, Musk")),
      MIST_HOW],
     [("Brand", SC), ("Product Name", "Cherry Baby Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Amber · Fruity · Gourmand"),
      ("Best For", "Nights out, parties and date nights; autumn, winter and the festive season")],
     [("Cocktail-hour scent", "the boozy cherry cosmo opening feels fun, flirty and grown-up."),
      ("Rich and sultry finish", "dark chocolate, amber and patchouli give more depth than a typical sweet mist."),
      ("Big 236ml bottle", "plenty for spritzing all over and topping up before a night out."),
      ("A gift for fans", "the playful cherry scent from the Sweet Tooth collection is an instant hit with Sabrina Carpenter fans.")],
     [("What does Cherry Baby smell like?", "Like a cherry cocktail with chocolate on the side – juicy cherry and glazed apple first, then a floral, chocolatey heart and a warm amber and patchouli finish."),
      ("Is Cherry Baby sweeter than the original Sweet Tooth?", "It is fruitier and deeper: the original is creamy and dessert-like, while Cherry Baby leads with cherry and apple and dries down warmer, with amber and patchouli."),
      ("When is the best time to wear it?", "Its rich cherry-and-chocolate character suits evenings, parties and the colder months, though a light spritz works any time you want something playful.")],
     "done",
     "EAN 0810023678717 on Superdrug (846805), The Perfume Shop (15430BSPYBL) + Apotea. Official name 'Cherry Baby Body Mist' 8 fl oz/236ml (scentbeauty, Boots 10352981); title keeps shop's 'Sweet Tooth Cherry Baby' wording. Notes by tier agreed by Boots, TPS, Beauty Bay, scentbeauty, Apotea (identical to EDP on TPS + Business Wire). Amber fruity gourmand: TPS + Beauty Bay. Third Sweet Tooth scent: Superdrug + TPS (not used in copy). How to use: Boots + TPS. Contains alcohol denat. Vegan (Apotea only), launch year for mist (TPS only) – not used. Women (supplier, Superdrug, Walmart).")

write_outputs()
