import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MB = "Molton Brown"
V300 = "300ml / 10.1 fl oz"
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})
HCREAM = ("hand-cream", GPC["skin-care"], {})  # hand cream: no age-group attribute
HWASH = ("hand-soap", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Liquid"]})
GEL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]})
MB_NOTE = " Molton Brown site pages could not be read this run; facts from retailers."
GW = " Supplier gender Women kept; retailers state no gender (scent marketed broadly)."
RR = (("Top", "Grapefruit, Yuzu, Lemongrass"), ("Heart", "Rhubarb Leaf, Rose, Spearmint"), ("Base", "Vanilla, Musk, Spun Sugar"))
FPP = (("Top", "Pink Pepper, Elemi, Tangerine"), ("Heart", "Ginger, Nutmeg, Jasmine"), ("Base", "Patchouli, Cedarwood, Oakmoss"))
GL = (("Top", "Cardamom, Ginger, Clove"), ("Heart", "Tuberose, Lily, Tagetes"), ("Base", "Cedarwood, Sandalwood, Musk"))

# 1 Delicious Rhubarb & Rose Body Lotion
item("5030805002904", "Molton Brown Delicious Rhubarb & Rose Body Lotion 300ml", MB, "Women", "30.49", 2,
     "Body Lotion", "300", "ml", *LOTION,
     [MB, "Women", "Bath & Body", "Body Lotion", "Delicious Rhubarb & Rose", "Fruity Floral", "Shea Butter", "Vegan"],
     ("Molton Brown Delicious Rhubarb & Rose Body Lotion 300ml – Women's",
      "Shop Molton Brown Delicious Rhubarb & Rose Body Lotion 300ml. A creamy, fast-absorbing lotion with shea butter and a zesty rhubarb and rose scent."),
     "A zesty, sweet-edged body lotion where tart rhubarb meets fresh rose and a creamy vanilla finish.",
     "Molton Brown Delicious Rhubarb & Rose Body Lotion 300ml is a women's body lotion inspired by zingy fruit tarts, freshly picked roses and sweet pastry crumbs. "
     "The scent opens bright and sparkling with grapefruit and yuzu, turns juicy and green as rhubarb leaf and spearmint meet a fresh rose heart, then softens into a warm trail of vanilla, musk and spun sugar. "
     "The creamy texture, made with shea butter and hyaluronic acid, sinks in quickly without a greasy feel, so skin is left soft with a light veil of fragrance.",
     [notes(*RR),
      keys(("Shea butter", "a rich emollient that helps soften and nourish dry skin"),
           ("Sodium hyaluronate and glycerin", "humectants that help skin hold on to moisture"),
           ("Castor seed oil", "adds slip and a comforting, cushioned feel")),
      how("Smooth over clean, dry skin after your bath or shower and massage in until absorbed.",
          "Pay extra attention to dry areas such as elbows, knees and shins.",
          "Layer after the matching Delicious Rhubarb & Rose Bath & Shower Gel for a longer-lasting scent.")],
     [("Brand", MB), ("Product Name", "Delicious Rhubarb & Rose Body Lotion"), ("Product Type", "Scented body lotion"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "Normal to dry skin"), ("Fragrance Family", "Fruity · Floral · Gourmand"),
      ("Best For", "Everyday after-shower care; spring and summer")],
     [("A scent that makes you smile", "tangy rhubarb and sugared rose feel playful and uplifting, like a summer dessert."),
      ("Soft without the slick", "the creamy lotion absorbs quickly, so you can get dressed straight away."),
      ("Generous 300ml pump bottle", "enough for daily all-over use, and it looks lovely on a bathroom shelf."),
      ("Vegan formula", "retailers list it as vegan and paraben-free.")],
     [("What does Delicious Rhubarb & Rose smell like?", "Bright and mouth-watering at first – sharp citrus and tart rhubarb – before a fresh rose comes through and it settles into a cosy, sugary vanilla warmth."),
      ("Is it suitable for dry skin?", "Yes. Shea butter, glycerin and hyaluronic acid help soften and moisturise normal to dry skin; for very dry patches, reapply as often as you like."),
      ("Does it go with the Rhubarb & Rose fragrance?", "Yes – it shares the same scent as the Delicious Rhubarb & Rose Eau de Toilette and bath gel, so layering them helps the fragrance stay with you for longer.")],
     "done",
     "EAN 5030805002904 matched: Superdrug marketplace (mp-00397793). Notes identical on John Lewis + Selfridges (LookFantastic short list agrees). Shea, glycerin, castor oil, carnauba, sodium hyaluronate: LookFantastic + Superdrug INCI. Fast-absorbing/non-greasy: LookFantastic + Superdrug. Vegan (LookFantastic), paraben-free (John Lewis)." + GW + MB_NOTE)

# 2 Delicious Rhubarb & Rose Fine Liquid Hand Wash
item("5030805003680", "Molton Brown Delicious Rhubarb & Rose Fine Liquid Hand Wash 300ml", MB, "Women", "25.99", 3,
     "Hand Wash", "300", "ml", *HWASH,
     [MB, "Women", "Bath & Body", "Hand Wash", "Liquid Soap", "Delicious Rhubarb & Rose", "Fruity Floral"],
     ("Molton Brown Delicious Rhubarb & Rose Hand Wash 300ml – Women's",
      "Shop Molton Brown Delicious Rhubarb & Rose Fine Liquid Hand Wash 300ml. A silky, rich-lathering wash with a fresh rhubarb, rose and vanilla scent."),
     "A silky hand wash that fills the room with tangy rhubarb, fresh rose and a sweet sugared finish.",
     "Molton Brown Delicious Rhubarb & Rose Fine Liquid Hand Wash 300ml is a women's hand wash that brings the brand's playful fruity-floral scent to the bathroom or kitchen sink. "
     "Each pump releases a burst of grapefruit and lemongrass, followed by green rhubarb leaf, cool spearmint and rose, before a soft trail of vanilla, musk and spun sugar lingers on the hands. "
     "The silky formula works up a soft, rich lather that rinses clean, leaving hands fresh and delicately scented.",
     [notes(("Top", "Grapefruit, Lemongrass"), ("Heart", "Rhubarb Leaf, Rose, Spearmint"), ("Base", "Vanilla, Musk, Spun Sugar")),
      how("Pump a little onto wet hands and work into a lather for at least 20 seconds.",
          "Rinse thoroughly and pat dry.",
          "Follow with the Delicious Rhubarb & Rose Hand Lotion if your hands feel dry.")],
     [("Brand", MB), ("Product Name", "Delicious Rhubarb & Rose Fine Liquid Hand Wash"), ("Product Type", "Liquid hand wash (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Guest bathrooms and kitchens; all year round")],
     [("Brightens a routine moment", "the zesty, sweet scent makes every hand wash feel a little special."),
      ("Soft, rich lather", "a silky liquid that foams easily and rinses away cleanly."),
      ("A basin upgrade", "the signature Molton Brown bottle instantly smartens up a cloakroom."),
      ("Easy housewarming gift", "pair it with the matching hand lotion for a ready-made present.")],
     [("What does it smell like?", "Fresh and fruity – tangy citrus and rhubarb with a hint of mint – softened by rose and a sweet, sugary vanilla trail."),
      ("Is it free from parabens?", "Yes, retailers list it as free from parabens and gluten, and Selfridges notes it is vegan."),
      ("Is it a good gift?", "It makes an easy, thoughtful present for a new home or a host, especially paired with the matching hand lotion.")],
     "needs-review",
     "needs-review: EAN 5030805003680 not matched online (identity clear by name/size; MB prefix). Notes: Selfridges + Cult Beauty agree (yuzu in Selfridges only – left out). Silky/rich lather (Cult Beauty); paraben/gluten free (Selfridges + Cult Beauty); vegan (Selfridges). Directions generic (no source statement)." + GW + MB_NOTE)

# 3 Delicious Rhubarb & Rose Hand Lotion
item("5030805003666", "Molton Brown Delicious Rhubarb & Rose Hand Lotion 300ml", MB, "Women", "26.99", 1,
     "Hand Cream", "300", "ml", *HCREAM,
     [MB, "Women", "Bath & Body", "Hand Lotion", "Hand Cream", "Delicious Rhubarb & Rose", "Fruity Floral", "Shea Butter"],
     ("Molton Brown Delicious Rhubarb & Rose Hand Lotion 300ml – Women's",
      "Shop Molton Brown Delicious Rhubarb & Rose Hand Lotion 300ml. A light, quick-absorbing hand lotion with shea butter and a tart rhubarb-rose scent."),
     "A light hand lotion that leaves a sweet-tart trail of rhubarb, rose and creamy vanilla on your skin.",
     "Molton Brown Delicious Rhubarb & Rose Hand Lotion 300ml is a women's hand lotion with a feminine fruity-floral scent and a lightweight, fast-absorbing feel. "
     "It opens with sparkling grapefruit and yuzu, moves into tart rhubarb leaf, rose and a hint of spearmint, and dries down to a soft gourmand warmth of vanilla and spun sugar. "
     "Shea butter and glycerin help soften hands after washing, while the light texture means no greasy residue on phones, keyboards or door handles.",
     [notes(*RR),
      keys(("Shea butter", "helps soften and condition dry hands"),
           ("Glycerin", "draws moisture into the skin to keep hands feeling supple")),
      how("After washing, massage a small amount into dry hands.",
          "Work it into the cuticles and knuckles, where skin tends to feel driest.",
          "Reapply whenever your hands need it.")],
     [("Brand", MB), ("Product Name", "Delicious Rhubarb & Rose Hand Lotion"), ("Product Type", "Hand lotion (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "All skin types, especially dry hands"), ("Fragrance Family", "Fruity · Floral · Gourmand"),
      ("Best For", "Beside the sink, all year round")],
     [("Feels light, works hard", "it absorbs quickly, so hands feel soft rather than slippery."),
      ("A mood-lifting scent", "the playful rhubarb and rose pairing brings a little brightness to busy days."),
      ("Pump bottle that lasts", "300ml is a generous size for a shared bathroom or kitchen."),
      ("Pairs with the hand wash", "set it beside the matching Delicious Rhubarb & Rose Fine Liquid Hand Wash.")],
     [("Is it greasy?", "No – it is a lightweight lotion that sinks in quickly, so you can carry on with your day straight after applying it."),
      ("What does the scent feel like?", "Juicy and cheerful: zesty citrus and tart rhubarb up front, a fresh rose in the middle, and a soft, sugary vanilla finish that stays close to the skin."),
      ("Can I use it on my body too?", "It is made for hands, but the light formula is gentle enough for elbows or dry patches; for all-over use, the matching Body Lotion is the better choice.")],
     "done",
     "EAN 5030805003666 matched: Superdrug marketplace (mp-00397817). Notes: John Lewis full pyramid; Niche-Beauty short list agrees (grapefruit, rhubarb, rose, vanilla); same range pyramid as body lotion (John Lewis + Selfridges). Shea butter + glycerin, lightweight/quick-absorbing, directions: Superdrug + Niche-Beauty. Niche-Beauty calls the scent feminine (matches supplier Women)." + MB_NOTE)

# 4 Fiery Pink Pepper Bath & Shower Gel
item("5030805002669", "Molton Brown Fiery Pink Pepper Bath & Shower Gel 300ml", MB, "Women", "26.99", 5,
     "Bath & Shower Gel", "300", "ml", *GEL,
     [MB, "Women", "Bath & Body", "Shower Gel", "Bath & Shower Gel", "Fiery Pink Pepper", "Woody Spicy"],
     ("Molton Brown Fiery Pink Pepper Bath & Shower Gel 300ml – Women's",
      "Shop Molton Brown Fiery Pink Pepper Bath & Shower Gel 300ml. A warming woody-spicy body wash with pink pepper, ginger and patchouli. Free UK delivery."),
     "A warming, spiced bath and shower gel with a fiery kick of pink pepper, ginger and earthy patchouli.",
     "Molton Brown Fiery Pink Pepper Bath & Shower Gel 300ml is a women's bath and shower gel with a bold woody-spicy scent – the partner fragrance to Molton Brown's Re-charge Black Pepper. "
     "It opens with a crackle of pink pepper brightened by tangerine and elemi, warms up through ginger and nutmeg with a soft touch of jasmine, and settles on a grounding base of patchouli, cedarwood and oakmoss. "
     "Squeeze it under running water for a fragrant bath or massage it onto damp skin in the shower; it rinses clean and leaves skin lightly perfumed.",
     [notes(*FPP),
      how("Shower: massage into damp skin, then rinse.",
          "Bath: pour a generous amount under warm running water.",
          "For a longer-lasting scent, follow with the Fiery Pink Pepper Hand Lotion or the matching body care.")],
     [("Brand", MB), ("Product Name", "Fiery Pink Pepper Bath & Shower Gel"), ("Product Type", "Bath & shower gel"),
      ("Volume", V300), ("Gender", "Women"), ("Fragrance Family", "Woody · Spicy"),
      ("Best For", "Wake-up morning showers; autumn and winter")],
     [("An energising start", "the peppery, spiced scent is a real wake-up call on a cold morning."),
      ("Two ways to use it", "a lathering shower gel or a fragrant bubble bath – whichever suits the day."),
      ("Warm, not sweet", "a grown-up, spicy-woody scent for anyone who finds florals too sugary."),
      ("Made in the UK", "retailers list it as paraben-free and made in the UK.")],
     [("What does Fiery Pink Pepper smell like?", "Warm and lively – a sparkling, peppery opening, a gingery heart and a smooth, earthy finish of patchouli and woods, with just a whisper of jasmine."),
      ("Is it only for women?", "It is listed here as a women's gel, but the woody-spicy scent is often enjoyed by men too – it is the sister scent to Re-charge Black Pepper."),
      ("Can I use it in the bath?", "Yes. Pour it under running water for a foaming, fragrant bath, or use it as a shower gel.")],
     "done",
     "EAN 5030805002669 matched: Superdrug marketplace ('Pink Pepper Bath & Shower Gel 300ml'). Notes: Parfumo + Selfridges tiers (tangerine/mandarin, elemi, nutmeg); pink pepper, ginger, patchouli in all sources; jasmine, cedarwood, oakmoss Sephora UK + Parfumo. Woody spicy: Sephora UK + Selfridges. Directions: Superdrug + John Lewis; paraben free/made in UK: John Lewis. Parfumo lists the scent 'for women and men' – supplier Women kept." + MB_NOTE)

# 5 Fiery Pink Pepper Hand Lotion
item("5030805003642", "Molton Brown Fiery Pink Pepper Hand Lotion 300ml", MB, "Women", "27.49", 3,
     "Hand Cream", "300", "ml", *HCREAM,
     [MB, "Women", "Bath & Body", "Hand Lotion", "Hand Cream", "Fiery Pink Pepper", "Woody Spicy", "Shea Butter"],
     ("Molton Brown Fiery Pink Pepper Hand Lotion 300ml – Women's Hand Cream",
      "Shop Molton Brown Fiery Pink Pepper Hand Lotion 300ml. A feather-light, fast-absorbing lotion with shea butter and a warm pink pepper and ginger scent."),
     "A feather-light hand lotion with a warm, peppery scent of pink pepper, ginger and smooth woods.",
     "Molton Brown Fiery Pink Pepper Hand Lotion 300ml is a women's hand lotion that pairs nourishing care with a spicy, woody fragrance. "
     "The scent sparkles first with pink pepper and tangerine, glows through a warm heart of ginger and nutmeg, then dries down to patchouli and cedarwood that linger softly on the skin. "
     "Shea butter and glycerin help hydrate and soften hands, and the light, fast-absorbing texture leaves no greasy finish.",
     [notes(*FPP),
      keys(("Shea butter", "helps nourish and soften dry hands"),
           ("Glycerin", "helps keep skin hydrated after washing"),
           ("Tocopherol (vitamin E)", "part of the conditioning formula")),
      how("After washing, or whenever your hands feel dry, massage one pump into hands until absorbed.",
          "Reapply as often as needed.")],
     [("Brand", MB), ("Product Name", "Fiery Pink Pepper Hand Lotion"), ("Product Type", "Hand lotion (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "All skin types, including dry hands"), ("Fragrance Family", "Woody · Spicy"),
      ("Best For", "Daily hand care; cooler months")],
     [("Comfort in cold weather", "the warm, spiced scent and softening shea feel just right when hands are chapped by winter air."),
      ("No sticky finish", "a feather-light lotion that absorbs fast."),
      ("Fragrance that lingers gently", "the woody dry-down stays softly on your hands after applying."),
      ("Completes the set", "pair it with the Fiery Pink Pepper Fine Liquid Hand Wash beside the sink.")],
     [("How does it feel on the skin?", "Light and quick to sink in, leaving hands soft and comfortable rather than slippery."),
      ("Is the scent strong?", "It is noticeable as you apply it – warm pepper and ginger – then settles into a soft, woody trail that stays close to the skin."),
      ("Is it a good gift for someone who doesn't like sweet scents?", "Yes – it is spicy and woody rather than sugary, which makes it a safe choice for people who prefer warmer, less floral fragrances.")],
     "done",
     "EAN 5030805003642 matched: Superdrug marketplace. Notes as for the Fiery Pink Pepper gel (Parfumo + Selfridges tiers; pink pepper/ginger/patchouli in Superdrug + Sephora UK). Shea, glycerin, tocopherol: Superdrug + Sephora UK INCI; light/fast-absorbing: Sephora UK + Superdrug. Directions Superdrug only (generic). Older name 'Pink Pepperpod Hand Lotion' still listed by LookFantastic." + MB_NOTE)

# 6 Fiery Pink Pepper Fine Liquid Hand Wash
item("0008080151780", "Molton Brown Fiery Pink Pepper Fine Liquid Hand Wash 300ml", MB, "Women", "25.99", 2,
     "Hand Wash", "300", "ml", *HWASH,
     [MB, "Women", "Bath & Body", "Hand Wash", "Liquid Soap", "Fiery Pink Pepper", "Woody Spicy"],
     ("Molton Brown Fiery Pink Pepper Fine Liquid Hand Wash 300ml – Women's",
      "Shop Molton Brown Fiery Pink Pepper Fine Liquid Hand Wash 300ml. A silky hand wash with a soft lather and a spicy pink pepper and ginger scent."),
     "A silky hand wash that leaves hands clean and lightly scented with pink pepper, ginger and warm woods.",
     "Molton Brown Fiery Pink Pepper Fine Liquid Hand Wash 300ml is a women's hand wash with a lively woody-spicy character. "
     "The fragrance opens with peppery spark and a hint of tangerine, deepens into ginger, nutmeg and jasmine, and finishes on earthy patchouli and cedarwood – warm and grown-up rather than sweet. "
     "The fine liquid formula foams into a soft lather that cleanses without feeling harsh, leaving hands fresh and revived.",
     [notes(("Top", "Pink Pepper, Elemi, Tangerine"), ("Heart", "Ginger, Nutmeg, Jasmine"), ("Base", "Patchouli, Cedarwood")),
      how("Wet your hands, add one or two pumps and lather for 20 seconds.",
          "Rinse well and dry.",
          "Follow with the Fiery Pink Pepper Hand Lotion to keep hands soft.")],
     [("Brand", MB), ("Product Name", "Fiery Pink Pepper Fine Liquid Hand Wash"), ("Product Type", "Liquid hand wash (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Fragrance Family", "Woody · Spicy"),
      ("Best For", "Kitchens and cloakrooms; autumn and winter")],
     [("Wakes up the senses", "the peppery, gingery scent is bright and energising every time you wash."),
      ("Gentle, soft lather", "cleanses well without leaving hands feeling stripped."),
      ("A stylish basin staple", "the classic Molton Brown bottle looks smart in any bathroom."),
      ("Perfect partner", "it matches the Fiery Pink Pepper Hand Lotion for a complete hand-care duo.")],
     [("What does Fiery Pink Pepper hand wash smell like?", "Spicy and warming – think crushed pink peppercorns and fresh ginger – with a soft floral touch and an earthy, woody finish."),
      ("Is it suitable for frequent hand washing?", "Yes, it is a gentle everyday hand wash; if your hands tend to dry out, follow with a hand lotion."),
      ("Is it the same scent as the Fiery Pink Pepper Eau de Toilette?", "Yes – it shares the Fiery Pink Pepper fragrance, so it is a lovely way to enjoy the scent around the home.")],
     "done",
     "Barcode: supplier EAN 0008080151780 not matched online (likely US code), but the supplier stockfile lists this item with both 0008080151780 and 5030805003628, and Superdrug lists the hand wash as 5030805003628 – identity confirmed. Identity clear (Sephora UK, Selfridges, LookFantastic name 'Fiery Pink Pepper Fine Liquid Hand Wash'). Notes: Selfridges tiers + Parfumo; pink pepper/ginger/patchouli Superdrug + Sephora UK; jasmine/cedarwood Sephora UK + Selfridges. Directions: Superdrug + Selfridges. Gentle/not stripping single-source each." + MB_NOTE)

# 7 Festive Frankincense & Allspice Fine Liquid Hand Wash
item("0008080100047", "Molton Brown Festive Frankincense & Allspice Fine Liquid Hand Wash 300ml", MB, "Women", "28.99", 5,
     "Hand Wash", "300", "ml", *HWASH,
     [MB, "Women", "Bath & Body", "Hand Wash", "Liquid Soap", "Frankincense & Allspice", "Christmas", "Woody Spicy"],
     ("Molton Brown Festive Frankincense & Allspice Hand Wash 300ml",
      "Shop Molton Brown Festive Frankincense & Allspice Fine Liquid Hand Wash 300ml. A warm, spicy-woody wash with frankincense, pimento berry and sandalwood."),
     "A festive hand wash that wraps your hands in spiced frankincense, fiery pimento berry and rich sandalwood.",
     "Molton Brown Festive Frankincense & Allspice Fine Liquid Hand Wash 300ml is a women's hand wash from the brand's seasonal festive range, made to bring a warm, Christmassy feel to the home. "
     "Resinous frankincense gives the scent a calm, almost church-like glow, fiery pimento berry (allspice) adds a warming spice, and rich sandalwood rounds it off with creamy depth. "
     "The fine liquid lathers easily and rinses away, leaving hands clean with a cosy, wintry scent.",
     [notes(("Key notes", "Frankincense, Pimento Berry (Allspice), Sandalwood")),
      how("Massage into wet hands and lather for at least 20 seconds.",
          "Rinse thoroughly and dry.")],
     [("Brand", MB), ("Product Name", "Festive Frankincense & Allspice Fine Liquid Hand Wash"), ("Product Type", "Liquid hand wash (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Fragrance Family", "Woody · Spicy"),
      ("Best For", "The festive season; hosting over Christmas and winter")],
     [("Christmas at the sink", "the frankincense and spice scent sets a festive mood for guests the moment they wash their hands."),
      ("Warm, not sugary", "resin, spice and woods rather than sweet cinnamon-and-candy notes."),
      ("Thoughtful formula", "retailers list it as paraben-free, gluten-free and cruelty-free."),
      ("A seasonal treat to give", "a lovely stocking filler or host gift for December visits.")],
     [("What does Frankincense & Allspice smell like?", "Like a candlelit winter evening: smoky, resinous frankincense, a warming pinch of allspice and smooth, creamy sandalwood."),
      ("Is it only for Christmas?", "It belongs to Molton Brown's festive range, but the warm, spicy-woody scent works right through the colder months."),
      ("Would it make a good gift?", "Yes – it is a seasonal favourite and a thoughtful present for anyone who loves warm, cosy scents at home.")],
     "needs-review",
     "needs-review: BARCODE – supplier EAN 0008080100047 not matched and not a Molton Brown 5030805 code; check the box. Retailers name it 'Festive Frankincense & Allspice Fine Liquid Hand Wash' (LookFantastic 12244031, Brown Thomas, Dermstore); a newer 'Refined Liquid Hand Soap' version (LookFantastic 13953181) has a different pyramid – check which version this is. Only the 3 notes agreed by LookFantastic + Dermstore + Brown Thomas used, no pyramid. Glycerin + Boswellia gum: both LookFantastic pages. Paraben/gluten/cruelty free: Dermstore. Directions: LookFantastic + Brown Thomas." + GW + MB_NOTE)

# 8 Heavenly Gingerlily Body Lotion
item("5030805002621", "Molton Brown Heavenly Gingerlily Body Lotion 300ml", MB, "Women", "30.49", 2,
     "Body Lotion", "300", "ml", *LOTION,
     [MB, "Women", "Bath & Body", "Body Lotion", "Heavenly Gingerlily", "Floral Oriental", "Shea Butter", "Hyaluronic Acid"],
     ("Molton Brown Heavenly Gingerlily Body Lotion 300ml – Women's Floral",
      "Shop Molton Brown Heavenly Gingerlily Body Lotion 300ml. A light lotion with shea butter and hyaluronic acid in a warm lily, tuberose and ginger scent."),
     "An exotic floral body lotion of creamy lily and tuberose, warmed by ginger and cardamom.",
     "Molton Brown Heavenly Gingerlily Body Lotion 300ml is a women's body lotion created by master perfumer Jacques Chabert, inspired by a ginger flower he found in a botanical garden. "
     "The scent opens with a warm spice of cardamom, ginger and clove, blossoms into a heady heart of tuberose and lily, and slowly settles on smooth cedarwood, sandalwood and musk – a floriental that feels escapist and alluring. "
     "The light, fast-absorbing texture combines shea butter and crambe seed oil with hyaluronic acid to moisturise and soften skin, leaving a lasting veil of fragrance.",
     [notes(*GL),
      keys(("Shea butter", "a rich butter that helps nourish and soften dry skin"),
           ("Crambe abyssinica seed oil", "a light plant oil that helps skin feel smooth"),
           ("Sodium hyaluronate and glycerin", "help draw in and hold moisture")),
      how("Massage into freshly cleansed skin after bathing or showering.",
          "Focus on dry areas and use as often as you like.")],
     [("Brand", MB), ("Product Name", "Heavenly Gingerlily Body Lotion"), ("Product Type", "Scented body lotion"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "All skin types"), ("Fragrance Family", "Floral · Oriental"),
      ("Best For", "Evenings and special occasions; all year round")],
     [("A holiday in a bottle", "the lush white flowers and warm spice feel like an escape to somewhere tropical."),
      ("Light-as-air texture", "it absorbs quickly, so skin feels moisturised without stickiness."),
      ("Scent that lingers", "the creamy woods and musk keep a soft fragrance on the skin."),
      ("Paraben-free", "retailers list the formula as paraben-free and suitable for all skin types.")],
     [("What does Heavenly Gingerlily smell like?", "Rich and exotic – heady lily and tuberose, warmed by ginger and cardamom, with a soft, woody-musky finish."),
      ("Is the scent heavy?", "It is a fuller floral than a fresh citrus, but the light lotion wears it softly – a pleasant skin scent rather than an overpowering perfume."),
      ("Is it good for dry skin?", "Yes. Shea butter, plant oil and hyaluronic acid help moisturise and soften, so it suits dry areas as well as normal skin.")],
     "done",
     "Supplier name 'Gingerlily Body Lotion' – current name Heavenly Gingerlily Body Lotion (Superdrug, John Lewis, Sephora UK). EAN 5030805002621 matched: Superdrug marketplace (mp-00397801). Notes: John Lewis + Selfridges + Sephora UK agree. Shea, crambe oil, sodium hyaluronate, glycerin: Sephora + Superdrug + LookFantastic. Jacques Chabert / ginger flower story: Sephora UK. Floriental: Sephora + LookFantastic. Paraben-free, all skin types: John Lewis. MB site has a 'for Her' Gingerlily set (matches supplier Women)." + MB_NOTE)

# 9 Heavenly Gingerlily Hand Lotion
item("5030805003604", "Molton Brown Heavenly Gingerlily Hand Lotion 300ml", MB, "Women", "27.49", 2,
     "Hand Cream", "300", "ml", *HCREAM,
     [MB, "Women", "Bath & Body", "Hand Lotion", "Hand Cream", "Heavenly Gingerlily", "Floral Oriental", "Vegan"],
     ("Molton Brown Heavenly Gingerlily Hand Lotion 300ml – Women's",
      "Shop Molton Brown Heavenly Gingerlily Hand Lotion 300ml. A vegan, non-greasy hand lotion with shea butter and a lily, tuberose and ginger scent."),
     "An enriching hand lotion with an exotic scent of lily and tuberose, spiced with ginger and cardamom.",
     "Molton Brown Heavenly Gingerlily Hand Lotion 300ml is a women's hand lotion carrying the brand's exotic floriental Gingerlily scent. "
     "Cardamom, ginger and clove give a warm, spicy first impression before tuberose and lily bloom at the heart, and cedarwood, sandalwood and musk leave a soft, creamy trail on the skin. "
     "Shea butter, macadamia and tamanu seed oils and hyaluronic acid help nourish and moisturise hands and cuticles, with a non-greasy finish.",
     [notes(*GL),
      keys(("Shea butter", "helps nourish and soften hands"),
           ("Macadamia and tamanu (calophyllum) seed oils", "plant oils that leave skin feeling supple"),
           ("Glycerin and sodium hyaluronate", "help keep hands hydrated")),
      how("Rub one or two pumps into hands and cuticles.",
          "Apply after washing with the Heavenly Gingerlily Fine Liquid Hand Wash, and whenever hands feel dry.")],
     [("Brand", MB), ("Product Name", "Heavenly Gingerlily Hand Lotion"), ("Product Type", "Hand lotion (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "All skin types, especially dry hands"), ("Fragrance Family", "Floral · Oriental"),
      ("Best For", "Daily hand care beside the sink; all year round")],
     [("Cares for cuticles too", "the rich plant oils and shea make it ideal for dry knuckles and cuticles."),
      ("Non-greasy", "hands feel soft, not slick, after applying."),
      ("A little luxury every day", "the warm, exotic floral scent turns a quick moisturise into a treat."),
      ("Vegan and cruelty-free", "retailers list the formula as vegan, cruelty-free and paraben-free.")],
     [("What does it smell like on the hands?", "A soft, exotic floral: lily and tuberose with a warm hint of ginger and cardamom, settling into creamy woods."),
      ("Is it vegan?", "Yes, Sephora UK and Selfridges list it as vegan, gluten-free, cruelty-free and paraben-free."),
      ("Does it match the hand wash?", "Yes – it shares the Heavenly Gingerlily scent with the Fine Liquid Hand Wash, so the two make a natural pair by the sink.")],
     "needs-review",
     "needs-review: EAN 5030805003604 not matched online (identity by name/size and MB prefix); John Lewis says no longer available; LookFantastic notes a reformulation (lilial removed) – check box version. Notes: Sephora UK + Selfridges + LookFantastic. Ingredients: Sephora INCI, glycerin/shea/calophyllum confirmed by LookFantastic. Vegan/gluten/cruelty/paraben free: Sephora + Selfridges. Non-greasy: LookFantastic reviews. Directions LookFantastic + Selfridges." + MB_NOTE)

# 10 Heavenly Gingerlily Fine Liquid Hand Wash
item("5030805003581", "Molton Brown Heavenly Gingerlily Fine Liquid Hand Wash 300ml", MB, "Women", "25.99", 2,
     "Hand Wash", "300", "ml", *HWASH,
     [MB, "Women", "Bath & Body", "Hand Wash", "Liquid Soap", "Heavenly Gingerlily", "Floral Oriental"],
     ("Molton Brown Heavenly Gingerlily Hand Wash 300ml – Women's Floral",
      "Shop Molton Brown Heavenly Gingerlily Fine Liquid Hand Wash 300ml. A rich-lathering hand wash that delicately scents hands with lily, tuberose and ginger."),
     "A fine liquid hand wash that gently cleanses and leaves hands scented with exotic lily, tuberose and spice.",
     "Molton Brown Heavenly Gingerlily Fine Liquid Hand Wash 300ml is a women's hand wash that brings the exotic Heavenly Gingerlily scent to everyday hand washing. "
     "A warm lift of cardamom and ginger leads into a lush, creamy heart of lily and tuberose, with smooth cedarwood underneath to give the floral warmth and depth. "
     "The fine liquid formula lathers generously, gently purifies and delicately scents the hands – at home in a bathroom or kitchen.",
     [notes(("Top", "Cardamom, Ginger"), ("Heart", "Lily, Tuberose"), ("Base", "Cedarwood")),
      how("Massage into wet hands and wash for at least 20 seconds.",
          "Rinse well.",
          "Follow with the Heavenly Gingerlily Hand Lotion to keep hands soft.")],
     [("Brand", MB), ("Product Name", "Heavenly Gingerlily Fine Liquid Hand Wash"), ("Product Type", "Liquid hand wash (pump)"),
      ("Volume", V300), ("Gender", "Women"), ("Fragrance Family", "Floral · Oriental"),
      ("Best For", "Guest bathrooms and kitchens; all year round")],
     [("Generous lather", "a little goes a long way, foaming up quickly for a satisfying wash."),
      ("An exotic floral lift", "lily and tuberose with warm spice make the sink smell like a spa."),
      ("Suits every room", "works as well by the kitchen sink as in a guest cloakroom."),
      ("Gift-ready", "pair with the matching hand lotion for an easy, elegant present.")],
     [("What does Heavenly Gingerlily hand wash smell like?", "Exotic and comforting – creamy white flowers with a gentle warmth of ginger and cardamom and a smooth woody base."),
      ("Will it dry out my hands?", "It is a gentle formula with glycerin; for frequent hand washing, follow with the matching hand lotion."),
      ("Is it paraben-free?", "Yes, John Lewis lists it as paraben-free.")],
     "done",
     "EAN 5030805003581 matched: Superdrug marketplace (mp-00411516, no longer available online there). Notes: lily, tuberose, cardamom Sephora UK + LookFantastic; ginger, cedarwood Sephora UK and the Gingerlily range pyramid (3 sources). John Lewis/Superdrug copy shows Fiery Pink Pepper notes (copy error) – not used. INCI (SLES, betaine, glycerin, tocopherol): Superdrug + Sephora. Directions Superdrug + LookFantastic. Paraben-free: John Lewis." + MB_NOTE)

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-09-b4")
