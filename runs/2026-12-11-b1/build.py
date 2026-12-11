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
PO = "Police"; RG = "Roger & Gallet"
STICK_HOW = how("Twist up a little of the stick and glide it evenly over clean, dry underarms.",
                "Let it set for a moment before dressing.",
                "Avoid broken or irritated skin.")

# 1 Police Sport Deodorant Spray 200ml
item("0679602333160", "Police Sport Deodorant Spray 200ml", PO, "Men", "13.49", 5,
     "Deodorant Spray", "200", "ml", *DEO,
     [PO, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Police Sport"],
     ("Police Sport Deodorant Spray 200ml – Men's Oriental Body Spray",
      "Shop Police Sport Deodorant Spray 200ml for men. A sporty oriental body spray with apple, bergamot, clove, rose, cedarwood, musk and warm vanilla."),
     "Energetic and warm at once – crisp apple and bergamot over spicy clove, settling into cedarwood, amber and vanilla.",
     "Police Sport Deodorant Spray 200ml is a men's deodorant body spray scented with Police Sport, the brand's oriental fragrance from 2019. "
     "It starts with a bright, zesty burst of apple, bergamot and citrus that feels made for an active day. "
     "Clove gives the heart a spicy kick, softened by lily of the valley and rose, before the scent warms into a smooth base of cedarwood, musk, amber and vanilla. "
     "The result is a sporty fragrance with a richer, more grown-up finish than most gym-bag body sprays.",
     [notes(("Top", "Apple, Bergamot, Citrus"), ("Heart", "Clove, Lily of the Valley, Rose"),
            ("Base", "Cedarwood, Musk, Amber, Vanilla")),
      how("Shake well before use.",
          "Hold about 15cm away and spray onto clean, dry underarms or over the body.",
          "Reapply during the day as needed.",
          "Aerosol: keep away from heat and flames and do not spray near the eyes or on broken skin.")],
     [("Brand", PO), ("Product Name", "Sport Deodorant Spray"), ("Product Type", "Deodorant body spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Oriental · Fresh · Spicy"),
      ("Best For", "Gym, sport and busy days; all year round")],
     [("Fresh start, warm finish", "the zesty apple opening gives way to a cosy amber and vanilla trail."),
      ("Built for active days", "a large can that is easy to keep in a sports bag or locker."),
      ("Pairs with the fragrance", "wear it with Police Sport Eau de Toilette for a consistent scent."),
      ("Great value", "a big 200ml can at an everyday price.")],
     [("What does Police Sport smell like?", "Crisp and fruity at first – green apple and citrus – then a spicy clove heart, finishing warm and slightly sweet with amber, cedarwood and vanilla."),
      ("Is this an antiperspirant?", "No. It is a deodorant body spray that keeps you smelling fresh; it is not sold as a sweat-stopping antiperspirant."),
      ("Is it the same scent as Police Sport Eau de Toilette?", "Yes, it carries the Police Sport fragrance, so it works on its own or layered under the Eau de Toilette.")],
     "done",
     "EAN 0679602333160 matched on Qogita + Welzo (679602333160). Notes = Police Sport (2019) pyramid agreed by Rackhams deo page, The Perfume Shop EDT page and Welzo (clove untiered on Welzo). Family oriental (TPS + Rackhams). 2019: TPS + Rackhams. Deodorant, no antiperspirant/alcohol/aluminium claims made (not confirmed). Men (Welzo, Rackhams, Tira).")

# 2 Police To Be Deodorant Stick 75ml
item("0679602604079", "Police To Be Deodorant Stick 75ml", PO, "Men", "16.49", 5,
     "Deodorant Stick", "75", "ml", *DEO,
     [PO, "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "To Be", "Alcohol Free"],
     ("Police To Be Deodorant Stick 75ml – Men's Spicy Woody Deodorant",
      "Shop Police To Be Deodorant Stick 75ml for men. An alcohol-free stick with the spicy woody To Be scent: grapefruit, pepper, violet, cedar and amber."),
     "The edgy, spicy-woody scent of Police To Be – grapefruit and black pepper over violet, cedar, patchouli and amber – in an alcohol-free stick.",
     "Police To Be Deodorant Stick 75ml is a men's deodorant scented with To Be (also known as To Be or Not To Be), the 2011 Police fragrance famous for its skull-shaped bottle. "
     "The scent opens with a sharp twist of grapefruit and peppery spice, moves into a cool, green heart of violet, "
     "and settles on a dry, woody base of cedar, patchouli and amber. In stick form it gives you that same bold signature in a discreet, alcohol-free formula you can use every day.",
     [notes(("Top", "Grapefruit, Pepper"), ("Heart", "Violet"), ("Base", "Cedar, Patchouli, Amber")),
      STICK_HOW],
     [("Brand", PO), ("Product Name", "To Be Deodorant Stick"), ("Product Type", "Deodorant stick (alcohol-free)"),
      ("Size", "75ml"), ("Gender", "Men"), ("Fragrance Family", "Spicy · Woody"),
      ("Best For", "Daily grooming and nights out; autumn and winter especially")],
     [("Alcohol-free formula", "a gentle stick that glides on without the sting of an alcohol-based spray."),
      ("Distinctive signature", "the spicy-woody To Be character is anything but generic."),
      ("Travel-friendly", "a compact, spill-proof stick for the gym bag or cabin luggage."),
      ("Fan favourite", "an easy add-on gift for anyone who wears To Be Eau de Toilette.")],
     [("What does Police To Be smell like?", "Fresh and peppery up front with juicy grapefruit, then a cool violet heart, finishing dry and warm with cedar, patchouli and amber."),
      ("Is this the original To Be for men?", "Yes. It carries the original men's To Be (Or Not To Be) scent, not one of the later flankers such as To Be The King or Camouflage."),
      ("Is it alcohol-free?", "Yes, it is an alcohol-free deodorant stick, which many people find more comfortable on freshly shaved underarms.")],
     "done",
     "EAN 0679602604079 = Galaxus GTIN 679602604079 (Notino image file weak 2nd). Identity: original men's To Be (Or Not To Be) per Rackhams + Ferwer; men per Notino + Galaxus. Size 75ml (Notino, Rackhams, Cosmetify; Ferwer 75g, Galaxus both). Alcohol-free: Galaxus + no alcohol in Ferwer/Notino INCI. Notes only where 2+ agree (Parfumo, Notino, TPS): top grapefruit/pepper, heart violet, base cedar/patchouli/amber; Rackhams' differing stick notes not used. Family spicy woody (Notino + Parfumo accords). 2011 (Parfumo, TPS, Notino). Skull bottle = widely known. Men.")

# 3 Porsche Design Palladium Alcohol Free Deodorant Stick 75ml
item("5060521010228", "Porsche Design Palladium Alcohol Free Deodorant Stick 75ml", "Porsche Design", "Men", "22.49", 5,
     "Deodorant Stick", "75", "ml", *DEO,
     ["Porsche Design", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Palladium", "Alcohol Free"],
     ("Porsche Design Palladium Deodorant Stick 75ml – Men's Woody Aromatic",
      "Shop Porsche Design Palladium Alcohol Free Deodorant Stick 75ml for men. Mandarin, cardamom, lavender and cedar in a refined woody aromatic stick."),
     "Polished and precise – mandarin and cardamom over lavender and geranium, resting on cedar, patchouli and amber.",
     "Porsche Design Palladium Alcohol Free Deodorant Stick 75ml is a men's deodorant carrying Palladium, the sleek 2015 fragrance named after the precious metal. "
     "It opens with juicy mandarin sharpened by aromatic cardamom, then turns clean and airy as lavender, geranium and a breezy ozonic accord come through. "
     "The base is dry and confident – cedar and patchouli warmed by amber – giving the understated, engineered elegance you would expect from Porsche Design, now in an alcohol-free stick.",
     [notes(("Top", "Mandarin, Cardamom"), ("Heart", "Lavender, Geranium, Ozonic Notes"), ("Base", "Cedar, Patchouli, Amber")),
      how("Glide evenly over clean, dry underarms each morning.",
          "Allow a moment to set before dressing.",
          "Avoid broken or irritated skin.")],
     [("Brand", "Porsche Design"), ("Product Name", "Palladium Deodorant Stick"),
      ("Product Type", "Deodorant stick (alcohol-free)"), ("Size", "75ml"), ("Gender", "Men"),
      ("Fragrance Family", "Woody · Aromatic · Spicy"), ("Best For", "Office days and smart occasions; all year round")],
     [("Refined, not loud", "a clean, aromatic scent that suits the office as well as the evening."),
      ("Alcohol-free comfort", "kind to underarms, especially just after shaving."),
      ("Matches the fragrance", "layer it under Palladium Eau de Toilette for a seamless finish."),
      ("A gift with pedigree", "Porsche Design styling for the man who appreciates detail.")],
     [("What does Porsche Design Palladium smell like?", "Fresh and sophisticated – zesty mandarin and warm cardamom, a clean lavender-geranium heart with an airy touch, then smooth cedar, patchouli and amber."),
      ("Does it contain alcohol?", "No. This Palladium stick is an alcohol-free deodorant formula."),
      ("Will it stop me sweating?", "It is a deodorant, designed to keep you smelling fresh rather than to block perspiration like an antiperspirant.")],
     "done",
     "EAN 5060521010228 matched on eBay.de (ePID 5057174107) + Kaufland.pl; Superdrug/Galaxus show older EAN 5050456101306 for the same 75ml stick. Alcohol-free: Superdrug title, Kaufland, eBay; Notino INCI no alcohol. Notes agreed by Galaxus + Kaufland.pl (Superdrug same order); knotgrass single-source left out. Family woody spicy only on Porsche site (1 source) – shown as Woody · Aromatic · Spicy from the notes. 2015 (Galaxus + NST). How to use: Superdrug + Notino. Men.")

# 4 Puma Animagical Man Deodorant 50ml
item("0737052537986", "Puma Animagical Man Deodorant Spray 50ml", "Puma", "Men", "12.99", 5,
     "Deodorant Spray", "50", "ml", *DEO,
     ["Puma", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Animagical"],
     ("Puma Animagical Man Deodorant Spray 50ml – Men's Aromatic Fruity",
      "Shop Puma Animagical Man Deodorant Spray 50ml for men. A lively aromatic fruity deodorant with cardamom, apple, basil, rosemary and pineapple."),
     "Playful and aromatic – cardamom and crisp apple over basil, rosemary and juicy pineapple, with a woody finish.",
     "Puma Animagical Man Deodorant Spray 50ml is a men's deodorant scented with Animagical Man, the upbeat fragrance Puma launched in 2010. "
     "It opens with a spicy-fresh pairing of cardamom and crisp apple, then moves into an unusual herbal-fruity heart where basil and rosemary meet sweet pineapple. "
     "Ironwood gives the dry-down a clean, woody backbone, so the scent stays light and energetic rather than sugary – an easy everyday freshener in a handy 50ml size.",
     [notes(("Top", "Cardamom, Apple"), ("Heart", "Basil, Rosemary, Pineapple"), ("Base", "Ironwood")),
      how("Hold about 15cm from the underarms and spray in short bursts.",
          "Allow to dry before dressing.",
          "For external use only; avoid irritated or broken skin and keep away from the eyes.")],
     [("Brand", "Puma"), ("Product Name", "Animagical Man Deodorant"), ("Product Type", "Deodorant spray"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fruity"),
      ("Best For", "Everyday wear, sport and travel; spring and summer")],
     [("Upbeat and different", "herbs and pineapple give it a fun twist on the usual fresh deodorant."),
      ("Pocket-sized", "the 50ml can slips easily into a gym bag or rucksack."),
      ("Light everyday scent", "fresh enough for daytime without overpowering."),
      ("Budget-friendly", "a well-priced pick-me-up or stocking filler.")],
     [("What does Puma Animagical Man smell like?", "Fresh and a little cheeky – spicy cardamom and green apple first, then herbal basil and rosemary with a juicy pineapple twist, drying down to clean woods."),
      ("Is it good for the gym?", "Yes. Its compact 50ml size and fresh, fruity-aromatic scent make it a handy post-workout refresher."),
      ("Is it suitable as a small gift?", "It makes a fun, affordable stocking filler or add-on for anyone who likes light, fresh men's scents.")],
     "done",
     "EAN 0737052537986 matched on Superdrug + Galaxus.de. Title reordered to 'Puma Animagical Man Deodorant Spray 50ml' (supplier: 'Puma Animagical Man 50ml Deodorant'). Notes = Animagical Man (2010) agreed by Parfum-Centrum + FragranceX (+ moodnose); Superdrug's generic notes not used; mandarin/musk single-source left out. Family aromatic fruity (Parfum-Centrum + NST). Aerosol vs pump not confirmed – how-to kept generic. Superdrug how-to only. Men.")

# 5 Puma Jam Woman Shower Gel 150ml
item("0737052435640", "Puma Jam Woman Shower Gel 150ml", "Puma", "Women", "13.99", 5,
     "Shower Gel", "150", "ml", *GEL,
     ["Puma", "Women", "Bath & Body", "Shower Gel", "Body Wash", "Jam"],
     ("Puma Jam Woman Shower Gel 150ml – Women's Fruity Floral",
      "Shop Puma Jam Woman Shower Gel 150ml for women. A fruity floral shower gel with blackcurrant, pineapple, peach blossom, jasmine and warm vanilla."),
     "A sunny fruity floral – blackcurrant and pineapple over peach blossom and jasmine, with a soft amber-vanilla glow.",
     "Puma Jam Woman Shower Gel 150ml is a women's fragranced shower gel carrying Puma Jam, the 2011 fragrance inspired by the laid-back rhythm of reggae. "
     "Bergamot, tangy blackcurrant and pineapple make the opening bright and holiday-like, before a pretty heart of peach blossom, jasmine, freesia and rose unfolds. "
     "As you rinse, the scent settles into a warm, cosy base of amber, vanilla and soft woods, leaving skin gently cleansed and lightly scented.",
     [notes(("Top", "Bergamot, Blackcurrant, Pineapple"), ("Heart", "Peach Blossom, Jasmine, Freesia, Rose"),
            ("Base", "Amber, Vanilla, Moss, Cedarwood, Sandalwood")),
      how("Apply to wet skin or a sponge and work into a lather.",
          "Rinse thoroughly.",
          "Avoid contact with the eyes.")],
     [("Brand", "Puma"), ("Product Name", "Jam Woman Shower Gel"), ("Product Type", "Shower gel"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Daily showers and summer mornings; spring and summer")],
     [("Holiday mood", "juicy pineapple and blackcurrant bring a sunny lift to your morning shower."),
      ("Gentle cleanse", "a mild, creamy gel for everyday use."),
      ("Layers with the scent", "lays a fruity-floral base for Puma Jam Eau de Toilette."),
      ("Easy gift", "a cheerful, affordable treat or stocking filler.")],
     [("What does Puma Jam Woman smell like?", "Bright and fruity – blackcurrant, pineapple and bergamot – softening into peach blossom and jasmine, with a warm amber and vanilla finish."),
      ("Can I use it every day?", "Yes, it is a gentle shower gel designed for regular use."),
      ("Does it work as a gift?", "Yes. It is an inexpensive, cheerful present on its own or alongside the Puma Jam fragrance.")],
     "done",
     "EAN 0737052435640 matched on Superdrug (mp-00505173, mp-00480910) + Kaufland.at. Notes = Puma Jam Woman (2011) agreed by Kaufland.at + Ferwer shower-gel pages; lemon/lime conflict left out; Superdrug mp-00480910 and FragranceX notes not used. Reggae theme: NST 'Live Reggae' line. Family fruity floral (NST + Ferwer). Gentle/creamy: Kaufland + Ferwer. 'Limited edition' (Kaufland only) not used. Women.")

# 6 Roger & Gallet Bois d'Orange Bar of Soap 100g
item("3701436910020", "Roger & Gallet Bois d'Orange Wellbeing Soap 100g", RG, "Unisex", "15.99", 5,
     "Soap", "100", "g", *SOAP(["Citrus", "Woody"]),
     [RG, "Unisex", "Bath & Body", "Soap", "Bar Soap", "Bois d'Orange"],
     ("Roger & Gallet Bois d'Orange Wellbeing Soap 100g – Unisex Citrus Soap",
      "Shop Roger & Gallet Bois d'Orange Wellbeing Soap 100g. A cauldron-made perfumed soap with bitter orange, petitgrain and woody notes, made in France."),
     "A sunny, sophisticated bar – bitter orange and petitgrain over warm woods and patchouli.",
     "Roger & Gallet Bois d'Orange Wellbeing Soap 100g is a unisex perfumed bar soap from the historic Parisian house, scented with the Bois d'Orange fragrance created by perfumer Dominique Ropion. "
     "The scent is citrus-led and elegant: tangy bitter orange and green, slightly bitter petitgrain, grounded by woody notes and a touch of patchouli. "
     "Made in France by the traditional cauldron method and wrapped in the house's pleated paper, the bar lathers into a soft foam that cleanses and leaves skin delicately scented.",
     [scent(("Character", "Citrus and woody"), ("Key notes", "Bitter Orange, Petitgrain, Woody Notes, Patchouli")),
      keys(("Cleansing base", "Plant-based soap base (sodium palmate, sodium cocoate)"),
           ("Botanical extracts", "Orange, lemon, bilberry, sugar cane and sugar maple extracts"),
           ("Glycerin", "Helps keep skin comfortable after washing")),
      how("Lather between wet hands or directly on the body.",
          "Rinse thoroughly.",
          "Keep the bar on a draining soap dish between uses so it lasts longer.")],
     [("Brand", RG), ("Product Name", "Bois d'Orange Wellbeing Soap"), ("Product Type", "Perfumed bar soap"),
      ("Size", "100g"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Woody"),
      ("Best For", "Daily hand and body washing, guest bathrooms and gifting; all year round")],
     [("Cauldron-made", "crafted the traditional Roger & Gallet way, a slow process that gives a rich, creamy lather."),
      ("A fragrance in soap form", "the full Bois d'Orange character scents the bathroom as well as your skin."),
      ("Beautifully wrapped", "the signature pleated paper makes it a ready-made gift."),
      ("For everyone", "a fresh citrus-wood scent that suits men and women alike.")],
     [("What does Bois d'Orange smell like?", "Like a walk through an orange grove – zesty bitter orange and leafy petitgrain warmed by soft woods and a hint of patchouli."),
      ("Can I use it on my face?", "It is designed for the hands and body; for the face, a dedicated facial cleanser is a better choice."),
      ("Is it a good gift?", "Yes. Its pleated wrapping and refined scent make it a lovely small gift or stocking filler, especially for lovers of citrus colognes.")],
     "done",
     "EAN 3701436910020 labelled on Superdrug (mp-00504249) + Redcare FR (BE04505632); image filenames Escentual, BeautyTheShop. Title uses retailers' 'Wellbeing Soap' (supplier: 'Bar of Soap'). Notes: bitter orange, petitgrain, patchouli (Redcare + TPS), woods (Escentual + Redcare); retailers disagree on tiers so no pyramid. Perfumer Ropion: Redcare + Gurkerl. Cauldron method: Redcare, Gurkerl, BeautyTheShop, TPS. Pleated paper: Escentual + Gurkerl. INCI: Escentual, Redcare, Gurkerl agree. 97% natural origin (Escentual only) not used. Made in France. Unisex.")

# 7 Roger & Gallet Cedrat Hand & Nail Cream 30ml
item("3701436916480", "Roger & Gallet Cedrat Hand & Nail Cream 30ml", RG, "Women", "13.99", 5,
     "Hand Cream", "30", "ml", *HCREAM,
     [RG, "Women", "Bath & Body", "Hand Cream", "Hand & Nail Cream", "Cedrat", "Shea Butter"],
     ("Roger & Gallet Cedrat Hand & Nail Cream 30ml – Citrus Hand Cream",
      "Shop Roger & Gallet Cedrat Hand & Nail Cream 30ml. A non-greasy citrus hand cream with shea butter and sweet almond oil, 96% natural origin."),
     "A zesty, non-greasy hand cream – sparkling citron with fresh woody accents, softened with shea butter.",
     "Roger & Gallet Cedrat Hand & Nail Cream 30ml is a women's hand cream scented with the house's energising Cedrat citrus fragrance. "
     "Its formula is 96% natural origin and combines shea butter and sweet almond oil with citron extract to nourish dry hands and care for nails and cuticles. "
     "It absorbs quickly without a sticky or greasy feel, leaving hands soft and wrapped in a fresh, uplifting citrus scent with a hint of woods.",
     [keys(("Shea butter", "Nourishes and softens dry hands"),
           ("Sweet almond oil", "Helps keep skin supple and comfortable"),
           ("Citron extract", "Gives the cream its fresh Cedrat character")),
      scent(("Character", "Fresh citrus"), ("Key notes", "Citron with woody, aromatic accents")),
      how("Massage a small amount into clean hands, paying attention to dry areas, nails and cuticles.",
          "Use as often as needed throughout the day.")],
     [("Brand", RG), ("Product Name", "Cedrat Hand & Nail Cream"), ("Product Type", "Hand and nail cream"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, especially dry hands"),
      ("Natural Origin", "96%"), ("Best For", "Handbag, desk and travel; winter dryness and year-round care")],
     [("Non-greasy finish", "sinks in quickly, so you can get straight back to your phone or keyboard."),
      ("Nails and cuticles too", "the nourishing formula cares for the whole hand."),
      ("Instant lift", "the zesty citron scent is a mini mood-boost every time you apply it."),
      ("Handbag size", "a 30ml tube that fits in any bag or coat pocket.")],
     [("What does the Cedrat hand cream smell like?", "Bright and zesty, like freshly cut citron, with a light woody-aromatic edge – clean rather than sweet."),
      ("Is it greasy?", "No. It is designed to absorb quickly and leave hands soft without a sticky or oily film."),
      ("Can men use it?", "Yes. Although listed for women, the fresh citrus scent is easily shared and suits anyone with dry hands.")],
     "done",
     "EAN 3701436916480 labelled on Cocooncenter; image filenames Escentual + Notino (Notino name 'Hand & Nail Cream'). 96% natural origin: Cocooncenter, Escentual, Notino. Shea butter: all three; sweet almond oil + citron extract: Cocooncenter + Escentual INCI. Non-greasy (Cocooncenter) / absorbs quickly (Notino). Nails & cuticles: Notino name + Cocooncenter. All skin types: Escentual + Notino. 'Reduces dryness 60%' (Escentual only) not used. Women (supplier).")

# 8 Roger & Gallet Cedrat Wellbeing Shower Gel 200ml
item("3701436908041", "Roger & Gallet Cedrat Wellbeing Shower Gel 200ml", RG, "Women", "15.49", 1,
     "Shower Gel", "200", "ml", *GEL,
     [RG, "Women", "Bath & Body", "Shower Gel", "Body Wash", "Cedrat", "Aloe Vera"],
     ("Roger & Gallet Cedrat Wellbeing Shower Gel 200ml – Citrus Shower Gel",
      "Shop Roger & Gallet Cedrat Wellbeing Shower Gel 200ml. An energising citrus shower gel with aloe vera and citron extract, for shower or bath."),
     "An energising wake-up call – sparkling citron over a soft cedar-wood base.",
     "Roger & Gallet Cedrat Wellbeing Shower Gel 200ml is a women's shower gel that brings the invigorating Cedrat citrus fragrance into your daily routine. "
     "It opens with a bright, sparkling burst of citron that feels instantly refreshing, then settles onto a gentle woody, cedar-like base that keeps it clean rather than sharp. "
     "Enriched with aloe vera, citron extract and glycerin, the gel lathers easily, rinses clean and leaves skin fresh and delicately scented. It can be used in the shower or as a bath foam.",
     [keys(("Aloe vera", "Helps leave skin feeling soft and refreshed"),
           ("Citron extract", "The heart of the Cedrat scent"),
           ("Glycerin", "Helps keep skin comfortable after cleansing")),
      scent(("Character", "Energising citrus"), ("Key notes", "Citron with a woody, cedar-like base")),
      how("Apply to wet skin, work into a lather and rinse.",
          "In the bath, pour a little under running water for a lightly scented foam.",
          "Avoid contact with the eyes.")],
     [("Brand", RG), ("Product Name", "Cedrat Wellbeing Shower Gel"), ("Product Type", "Shower gel / bath foam"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; dermatologically tested"),
      ("Best For", "Morning showers and post-workout refreshes; spring and summer")],
     [("Morning energy", "the zingy citron scent is a natural wake-up in the shower."),
      ("Shower or bath", "one bottle doubles as a gel and a bubble bath."),
      ("Gentle on skin", "dermatologically tested and suitable for all skin types."),
      ("French heritage", "made in France by the historic house of Roger & Gallet.")],
     [("What does Cedrat smell like?", "Sparkling and zesty, like the peel of a fresh citron, with a soft woody background that keeps it smooth."),
      ("Can I use it as a bubble bath?", "Yes. Pour a little under running water for a fragrant foam, or use it in the shower as usual."),
      ("Is it suitable for sensitive skin?", "It is dermatologically tested and described as suitable for all skin types; if your skin is very reactive, patch test first.")],
     "done",
     "EAN 3701436908041 labelled on Cocooncenter; image filename Notino; Escentual same name/size/INCI. Aloe vera + citron extract: Cocooncenter, Escentual, Notino; glycerin: Cocooncenter + Notino. Dermatologically tested: Cocooncenter + Escentual. All skin types: Escentual + Notino. Shower or bath: all three. Woody/cedar base: Notino + Escentual. NOT claimed: sulphate-free (Notino) / 100% plant-based (Escentual) – INCI contains SLES. Made in France. Women (supplier).")

# 9 Roger & Gallet Cologne Twist Deodorant Stick 50g
item("3701436925482", "Roger & Gallet Cologne Twist Deodorant Stick 50g", RG, "Men", "17.99", 5,
     "Deodorant Stick", "50", "g", *DEO,
     [RG, "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Cologne Twist", "Aluminium Free"],
     ("Roger & Gallet Cologne Twist Deodorant Stick 50g – Men's Citrus Woody",
      "Shop Roger & Gallet Cologne Twist Deodorant Stick 50g for men. An aluminium-free 24h stick with Italian citrus, peppery elemi, sage and white woods."),
     "A modern take on cologne – Sicilian and Calabrian citrus, peppery elemi and sage over clean white woods.",
     "Roger & Gallet Cologne Twist Deodorant Stick 50g is a men's deodorant inspired by the house's Cologne Twist, a modern spin on classic eau de cologne. "
     "It opens with a fresh splash of citrus from Sicily and Calabria, turns aromatic and gently peppery with elemi and sage, and dries down to a soft trail of white woods. "
     "The aluminium-free formula, with sunflower oil and sage extract, offers 24-hour deodorant protection without leaving marks on clothes.",
     [scent(("Character", "Fresh citrus cologne with a woody twist"),
            ("Key notes", "Sicilian & Calabrian Citrus, Elemi, Sage, White Woods")),
      keys(("Sage extract", "Part of the fresh, aromatic character"),
           ("Sunflower seed oil", "Helps the stick glide on smoothly"),
           ("Aluminium-free", "Deodorant protection without aluminium salts")),
      how("Apply daily to clean, completely dry underarms, for example after showering.",
          "Let it set for a moment before dressing.",
          "Avoid broken or irritated skin.")],
     [("Brand", RG), ("Product Name", "Cologne Twist Deodorant Stick"), ("Product Type", "Deodorant stick (aluminium-free)"),
      ("Size", "50g"), ("Gender", "Men"), ("Protection", "24 hours"), ("Fragrance Family", "Citrus · Aromatic · Woody"),
      ("Best For", "Everyday wear and warm weather; spring and summer")],
     [("24-hour freshness", "long-lasting deodorant protection from morning to night."),
      ("Aluminium-free", "a deodorant rather than an antiperspirant, with no aluminium salts."),
      ("No marks on clothes", "goes on cleanly, so shirts stay free of white streaks."),
      ("Cologne in a stick", "the crisp citrus-wood Cologne Twist scent, ready for every day.")],
     [("What does Cologne Twist smell like?", "Like a fresh, modern eau de cologne – juicy Italian citrus and a peppery, herbal touch of elemi and sage, finishing with clean white woods."),
      ("Is it aluminium-free?", "Yes. It is an aluminium-free deodorant, so it neutralises odour rather than blocking sweat."),
      ("Is it 50g or 50ml?", "Roger & Gallet's stick is 50g; some retailers list it as 50ml, but it is the same product.")],
     "done",
     "EAN 3701436925482 labelled on Cocooncenter; Escentual + Gurkerl 50g (some list 50ml). Men: Gurkerl. Notes citrus from Sicily/Calabria, elemi, white woods, sage: Cocooncenter, Gurkerl, Escentual (tiers single-source – not used). 24h, aluminium-free, no marks: all three. NOT claimed alcohol-free (Escentual says so but Escentual + Gurkerl INCI contain Alcohol). Sunflower oil + sage extract: INCI (Escentual + Gurkerl). How to use: Gurkerl + Cocooncenter. Made in France.")

# 10 Roger & Gallet Fleur de Figuier Soap 100g
item("3337875201100", "Roger & Gallet Fleur de Figuier Wellbeing Soap 100g", RG, "Women", "14.49", 4,
     "Soap", "100", "g", *SOAP(["Fruity", "Fresh"]),
     [RG, "Women", "Bath & Body", "Soap", "Bar Soap", "Fleur de Figuier"],
     ("Roger & Gallet Fleur de Figuier Wellbeing Soap 100g – Fig Scented Soap",
      "Shop Roger & Gallet Fleur de Figuier Wellbeing Soap 100g. A cauldron-made perfumed soap with a soft, green fig blossom scent, made in France."),
     "A soft, green Mediterranean scent – fig blossom and leafy fig notes in a gentle perfumed soap.",
     "Roger & Gallet Fleur de Figuier Wellbeing Soap 100g is a women's perfumed bar soap scented with Fleur de Figuier, the house's ode to the fig tree. "
     "Its fragrance pairs the milky sweetness of fig and fig blossom with fresh, green fig-leaf notes, giving a calm, natural feel rather than a sugary one. "
     "Made in France using Roger & Gallet's traditional cauldron method, the bar lathers into a creamy foam that gently cleanses hands and body and leaves a delicate fig scent on the skin.",
     [scent(("Character", "Green, softly fruity"), ("Key notes", "Fig Blossom, Fig, Green Fig-Leaf Notes")),
      ("Key Features", ul(["<strong>Cauldron-made:</strong> produced with the house's traditional soap-making method",
                           "<strong>Perfumed soap:</strong> carries the full Fleur de Figuier fragrance",
                           "<strong>Made in France</strong>"])),
      how("Lather between wet hands or directly on the body.",
          "Rinse thoroughly.",
          "Store on a draining soap dish between uses.")],
     [("Brand", RG), ("Product Name", "Fleur de Figuier Wellbeing Soap"), ("Product Type", "Perfumed bar soap"),
      ("Size", "100g"), ("Gender", "Women"), ("Scent Family", "Green · Fruity"),
      ("Best For", "Daily hand and body washing, guest bathrooms and gifting; spring and summer")],
     [("Calming fig scent", "soft, green and natural – a soothing moment at the sink or in the shower."),
      ("Traditional craftsmanship", "cauldron-made in France, as Roger & Gallet soaps have long been."),
      ("Delicate on skin", "leaves a light fig fragrance after rinsing rather than a heavy perfume."),],
     [("What does Fleur de Figuier smell like?", "Fresh and gently sweet – like standing under a fig tree in summer, with soft fig and blossom notes and a green, leafy edge."),
      ("Can I use it on my body as well as my hands?", "Yes. Lather it on wet hands or directly on the body, then rinse."),
      ("Is it a good gift?", "Yes. A cauldron-made Roger & Gallet soap is an elegant small present, especially for someone who loves soft, green fig scents.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 3337875201100 is the older pack (Superdrug marketplace mp-00138525); the current pack is 3701436910006 (Cocooncenter, Soin-et-Nature) with a different INCI (fig extract, 97% natural origin). Check which pack is in stock – new-formula claims (97%, fig extract) deliberately left out. Scent fig/fig blossom + green fig-leaf notes: Superdrug, Soin-et-Nature, Escentual. Cauldron-made: Escentual + Soin-et-Nature. Title uses 'Wellbeing Soap' (retailers). Made in France. Women (supplier).")

write_outputs()
