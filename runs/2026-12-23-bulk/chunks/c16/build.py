import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
FM, NR = "Ford Mustang", "Narciso Rodriguez"

# ---------------------------------------------------------------- 1 Mugler Angel Elixir EDP 50ml Refillable
frag(bc="3614273764933", vendor="Mugler", title="Mugler Angel Elixir Eau de Parfum 50ml Refillable", gender="Women", size="50", price="46.99", qty=5,
     pyr=[("Top", "Pink Pepper"), ("Heart", "Ylang-Ylang, Orange Blossom, Jasmine"), ("Base", "Bourbon Vanilla, Amber Xtreme, Sandalwood")],
     family="Woody · Floral · Gourmand", best_for="Evenings, date nights and occasions – autumn and winter especially",
     hook="A luminous, sensual reinvention of Angel – a flash of pink pepper, a sunlit bouquet of ylang-ylang and orange blossom, and a creamy vanilla-sandalwood glow.",
     opening="Mugler Angel Elixir Eau de Parfum 50ml Refillable is a woody floral gourmand fragrance for women, launched in 2023 as a new chapter in the Angel family. "
             "It opens with a bright, slightly metallic sparkle of pink pepper. "
             "The heart then blooms into a solar trio of ylang-ylang, orange blossom and jasmine, softer and more floral than the famously sweet original Angel. "
             "It settles on bourbon vanilla, the woody-amber Amber Xtreme and sandalwood, a smooth, enveloping base that gives the 'Elixir' its warm, addictive depth. "
             "As an eau de parfum, it is made to linger and leave a noticeable trail.",
     love=[("Angel, reimagined", "keeps the iconic star spirit of Angel but trades the original's patchouli-rich gourmand signature for radiant white flowers and creamy woods."),
           ("Refill, don't replace", "the star bottle is refillable, so you can keep it and top it up with a Mugler refill instead of buying a new flacon."),
           ("A collectable star", "the deep blue star-shaped bottle looks beautiful on a dressing table."),
           ("A grown-up gift", "a 50ml size that makes a generous present for anyone who loves warm, floral-gourmand scents.")],
     faqs=[("How is Angel Elixir different from the original Angel?", "The original Angel is a bold gourmand built around patchouli and sweet notes. Angel Elixir is floral-led: ylang-ylang, orange blossom and jasmine over vanilla and sandalwood, so it feels softer, brighter and more luminous."),
           ("How do I refill the bottle?", "Mugler's refill is designed to fit the bottle: unscrew the cap, insert the refill, let it fill, then remove it and replace the pump and cap."),
           ("Is it too sweet for daytime?", "It is warm and creamy rather than sugary, so a light application works in the day, but its vanilla-sandalwood base really comes alive in the evening and in cooler weather.")],
     note="EAN 3614273764933 not found on any retailer page (web search no hit) – supplier name + Kruidvat NL/LF/Boots IE/Next list Angel Elixir EDP 50ml; Sephora UK lists 'Angel Elixir EDP Refillable Star 50ml'. "
          "Notes = Mugler UK site + Parfumo + Boots IE (pink pepper / ylang-ylang, orange blossom, jasmine / bourbon vanilla, Amber Xtreme, sandalwood; Mugler + Boots also put sandalwood in the heart). "
          "Woody floral gourmand = Mugler UK + Boots IE. 2023 = Mugler UK + Parfumo. Refillable (refill fits bottle, refill steps) = Mugler UK + Sephora UK title. Blue star bottle = Boots IE. "
          "Perfumers (Michalon-Bertier, Flipo) only on Mugler site – left out. NB existing 100ml listing (15492955472212) shows different notes (cotton candy etc.) that do not match Mugler's pyramid – worth checking. Women = supplier + sources.",
     seo_t="Mugler Angel Elixir Eau de Parfum 50ml Refillable – Women's Floral",
     seo_d="Shop Mugler Angel Elixir 50ml Eau de Parfum for women. A refillable woody floral gourmand with ylang-ylang, jasmine and vanilla. Free UK delivery over £40.",
     of=["Woody", "Floral", "Gourmand"], fr=["Floral", "Jasmine", "Vanilla", "Sandalwood"], pname="Angel Elixir Eau de Parfum (Refillable)")

# ---------------------------------------------------------------- 2 Mustang 3 x 30ml Red / White / Blue
frag(bc="0849017007776", vendor=FM, title="Ford Mustang Red, White and Blue Eau de Toilette Gift Set 3 x 30ml", gender="Men", size="30", price="23.49", qty=5,
     pyr=[], family="Aromatic · Woody · Fresh", best_for="Everyday wear from office to weekend – all year round, and an easy Christmas or birthday gift",
     hook="Three Mustang signatures in one box – Red, White and Blue eaux de toilette, each 30ml, for a different fresh, masculine mood every day.",
     opening="The Ford Mustang Red, White and Blue Eau de Toilette Gift Set 3 x 30ml is a men's fragrance trio with three 30ml sprays: Mustang Red, Mustang White and Mustang Blue. "
             "Rather than one scent, it gives you a small wardrobe of them, all in the fresh, aromatic-woody style the Mustang line is known for. "
             "Red is the bolder, more energetic of the three, White is the clean, polished choice for daytime and smarter occasions, and Blue is the breezy, relaxed option for casual days. "
             "The compact 30ml bottles make it easy to rotate scents or keep one in a gym bag or glovebox.",
     extra_blocks=[("What's Inside", ul(["Ford Mustang Red Eau de Toilette spray, 30ml",
                                         "Ford Mustang White Eau de Toilette spray, 30ml",
                                         "Ford Mustang Blue Eau de Toilette spray, 30ml"]))],
     love=[("Three scents, one gift", "Red, White and Blue let him pick a fragrance to suit the day rather than wearing the same one every time."),
           ("Easy to carry", "30ml sprays are light and compact for the car, a work bag or a weekend away."),
           ("Fresh and wearable", "clean, aromatic-woody scents that suit work, weekends and evenings out."),
           ("Great-value present", "a ready-boxed set that makes a simple, affordable gift for men and teens alike.")],
     faqs=[("Which fragrances are in this set?", "Three 30ml eau de toilette sprays: Mustang Red, Mustang White and Mustang Blue."),
           ("Which one should he wear when?", "Blue is the most laid-back, for casual days; White is the fresh, polished choice for daytime and work; Red is the boldest, for when he wants more energy and presence."),
           ("Are the bottles travel friendly?", "Yes. Each 30ml spray is small enough for a wash bag, and well under the usual 100ml hand-luggage limit.")],
     status="needs-review",
     note="NEEDS REVIEW: notes per scent not confirmed – TJ Hughes gives pyramids (Red/White identical, Blue a fougère), Cosmetify one combined list (citrus, woody, fresh, aqua), Superdrug one shared profile (citrus / spicy aromatic / woody-leather); they disagree, so no notes listed. "
          "EAN 0849017007776 not found online. Contents 3 x 30ml EDT Red, White, Blue = Cosmetify + TJ Hughes + Superdrug (3 x 30ml) + supplier name. "
          "Mood per scent (Red bold/energetic, White fresh/elegant daytime, Blue refreshing/casual) = Cosmetify; day-to-night masculine = Superdrug. Family is general. Men = supplier + sources.",
     seo_t="Ford Mustang Red, White and Blue Eau de Toilette Gift Set 3 x 30ml",
     seo_d="Shop the Ford Mustang gift set for men: Red, White and Blue Eau de Toilette, 3 x 30ml sprays. Fresh, masculine scents to rotate. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Fresh"], fr=["Fresh", "Woody"], pname="Mustang Red, White and Blue Eau de Toilette Gift Set",
     volume="3 x 30ml / 1 fl oz Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Mustang Black + White 2 x 50ml
frag(bc="0849017016037", vendor=FM, title="Ford Mustang Black and White Eau de Toilette Gift Set 2 x 50ml", gender="Men", size="50", price="24.49", qty=5,
     pyr=[], family="Woody · Spicy · Fresh", best_for="Day-to-night wear – White for the office and weekends, Black for evenings out",
     hook="A day-and-night duo – fresh, clean Mustang White for the daytime and darker, warmer Mustang Black with amber and musk for after dark.",
     opening="The Ford Mustang Black and White Eau de Toilette Gift Set 2 x 50ml is a men's fragrance pairing with two 50ml sprays that sit at opposite ends of the day. "
             "Mustang White is the fresh one: bright and citrusy at first, settling on soft woods and musk, so it feels clean and easy for the office or a casual weekend. "
             "Mustang Black is the bolder partner, a woody-spicy scent that warms into amber and musk, made for evenings and smarter outfits. "
             "Together they cover almost every occasion, and the 50ml sizes last well without taking up much room.",
     extra_blocks=[("What's Inside", ul(["Ford Mustang Black Eau de Toilette spray, 50ml",
                                         "Ford Mustang White Eau de Toilette spray, 50ml"]))],
     love=[("Light and dark", "a fresh daytime scent and a warmer evening scent in one box, so there is always the right one to hand."),
           ("Two full 50ml sprays", "100ml of fragrance in total – plenty for regular wear."),
           ("Shared musky finish", "both scents dry down on musk, so they feel like a matching pair."),
           ("Gift-ready", "a boxed set that is an easy choice for birthdays, Father's Day or Christmas.")],
     faqs=[("What is the difference between Mustang Black and Mustang White?", "White is fresh and citrus-floral with soft woods and musk – an easy daytime scent. Black is woody and spicy with amber and musk, deeper and better suited to evenings."),
           ("Can I layer the two?", "You can. Both are eau de toilette sprays that finish on musk, so a light spray of each can be combined – try it on skin first to see if you like the result."),
           ("How much fragrance is in the set?", "Two 50ml eau de toilette sprays, 100ml in total.")],
     status="needs-review",
     note="NEEDS REVIEW: full pyramids only from TJ Hughes (Black: black pepper, bergamot / lavender, nutmeg / amber, musk; White: lemon zest, green apple / lavender, geranium / sandalwood, musk) – Superdrug gives profiles only, so no notes list; "
          "description uses only what both agree on (Black woody-spicy with amber + musk; White fresh/citrus with woods + musk). EAN 0849017016037 not found online. "
          "Contents 2 x 50ml EDT Black + White = Superdrug + TJ Hughes + Flannels title + supplier name. Day/evening use = Superdrug. Men = supplier + sources.",
     seo_t="Ford Mustang Black and White Eau de Toilette Gift Set 2 x 50ml – Men",
     seo_d="Shop the Ford Mustang Black and White gift set for men: two 50ml Eau de Toilette sprays, a fresh day scent and a warm evening scent. Free UK delivery.",
     of=["Woody", "Spicy", "Fresh"], fr=["Woody", "Spicy", "Fresh"], pname="Mustang Black and White Eau de Toilette Gift Set",
     volume="2 x 50ml / 1.7 fl oz Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Mustang GT 100ml + 150ml Hair & Body Wash
frag(bc="0849017015436", vendor=FM, title="Ford Mustang GT Eau de Toilette 100ml Gift Set with 150ml Hair & Body Wash", gender="Men", size="100", price="23.49", qty=5,
     pyr=[], family="Woody · Spicy · Citrus", best_for="Everyday wear and weekends – all year round, and a ready-made gift for car lovers",
     hook="A muscle-car-inspired gift set – Mustang GT eau de toilette with a fresh citrus start and a warm woody-spicy character, plus a matching hair and body wash.",
     opening="The Ford Mustang GT Eau de Toilette 100ml Gift Set with 150ml Hair & Body Wash is a two-piece men's set inspired by the Mustang GT. "
             "The fragrance opens with a bright citrus lift before warming into a woody, gently spicy heart and a smooth, lasting base. "
             "The 150ml hair and body wash lets him start the day in the same scent, so the eau de toilette sits on a clean, lightly fragranced base. "
             "It comes in a photo-style gift box, ready to wrap.",
     extra_blocks=[("What's Inside", ul(["Ford Mustang GT Eau de Toilette spray, 100ml",
                                         "Ford Mustang GT Hair & Body Wash, 150ml"])),
                   ("How to Use", ul(["Lather the hair and body wash over wet hair and skin in the shower, then rinse well.",
                                      "Spray the eau de toilette onto the neck and chest from about 15cm away."]))],
     love=[("Shower to spray", "a hair and body wash and an eau de toilette in the same GT scent for an easy two-step routine."),
           ("Full-size 100ml bottle", "a generous eau de toilette for everyday wear."),
           ("For car fans", "a set inspired by the Mustang GT – a fun gift for anyone who loves the car."),
           ("Ready to give", "packed in a photobox gift box, so there is nothing to wrap but the outside.")],
     faqs=[("What is in the Mustang GT gift set?", "A 100ml Mustang GT Eau de Toilette spray and a 150ml Mustang GT Hair & Body Wash."),
           ("What does Mustang GT smell like?", "Fresh and citrusy at first, then warm and woody-spicy – a confident, easy-to-wear masculine scent."),
           ("Can the wash be used on hair and body?", "Yes. It is a two-in-one hair and body wash, so one bottle covers the whole shower.")],
     status="needs-review",
     note="NEEDS REVIEW: notes not confirmed – Superdrug: citrus top, warm suede-like base with leather and amber, woody-spicy; TJ Hughes: bergamot, lemon, black pepper / lavender, geranium, nutmeg / cedarwood, sandalwood, musk. Only citrus opening + woody-spicy agree, so no notes list. "
          "EAN 0849017015436 not found online. Contents 100ml EDT + 150ml Hair & Body Wash = Superdrug + McGrocer titles + TJ Hughes (wash size not given) + supplier name; 'photobox' gift box = Superdrug + Flannels + TJ Hughes titles. "
          "Mustang GT inspiration = TJ Hughes; automotive-inspired = Superdrug. Wash scent assumed GT (set item) – check on pack. Men = supplier + sources.",
     seo_t="Ford Mustang GT Eau de Toilette 100ml Gift Set with Hair & Body Wash",
     seo_d="Shop the Ford Mustang GT gift set for men: 100ml Eau de Toilette and 150ml Hair & Body Wash. A fresh, woody-spicy scent in a gift box. Free UK delivery.",
     of=["Woody", "Spicy", "Citrus"], fr=["Woody", "Spicy", "Citrus"], pname="Mustang GT Eau de Toilette Gift Set",
     volume="100ml / 3.4 fl oz Eau de Toilette + 150ml Hair & Body Wash", **EDT)

# ---------------------------------------------------------------- 5 All of Me 50ml EDP + 50ml Body Lotion
frag(bc="3423222108380", vendor=NR, title="Narciso Rodriguez All of Me Eau de Parfum 50ml Gift Set with 50ml Body Lotion", gender="Women", size="50", price="39.99", qty=2,
     pyr=[("Top", "Magnolia"), ("Heart", "Rose Centifolia, Geranium Bourbon"), ("Base", "Musk, Sandalwood")],
     family="Floral · Musky", best_for="Daytime, work and special moments all year round – and gifting",
     hook="A bold, prismatic floral – rose and geranium wrapped in Narciso Rodriguez's signature musk – with a body lotion to layer it.",
     opening="The Narciso Rodriguez All of Me Eau de Parfum 50ml Gift Set with 50ml Body Lotion is a two-piece women's set built around All of Me, the house's daring floral launched in 2023. "
             "The fragrance opens with a soft, luminous touch of magnolia. "
             "Its heart is an unexpected pairing of rose centifolia with geranium bourbon, a green, slightly spicy note more often found in men's fragrances, which gives the rose a modern, faceted edge. "
             "It dries down on the brand's heart of musk and creamy sandalwood, the clean, skin-close finish Narciso Rodriguez is known for. "
             "Smoothing on the body lotion first gives the eau de parfum a soft base to sit on.",
     extra_blocks=[("What's Inside", ul(["Narciso Rodriguez All of Me Eau de Parfum spray, 50ml",
                                         "Narciso Rodriguez body lotion, 50ml"])),
                   ("How to Use", ul(["Smooth the body lotion over clean, dry skin.",
                                      "Spray the eau de parfum onto pulse points such as the neck and wrists."]))],
     love=[("Rose with a twist", "geranium gives the rose heart an unexpected, modern character that sets it apart from classic rose perfumes."),
           ("Signature Narciso musk", "the soft, sensual musk-and-sandalwood finish the brand is famous for."),
           ("Thoughtfully made", "All of Me is a vegan formula with 88% ingredients of natural origin."),
           ("A ready-made gift", "a 50ml eau de parfum plus a body lotion, boxed and ready to give.")],
     faqs=[("What is in this All of Me gift set?", "A 50ml All of Me Eau de Parfum spray and a 50ml body lotion."),
           ("Is All of Me the same as All of Me Intense?", "No. This is the original All of Me Eau de Parfum – a brighter, rose-and-geranium floral. The Intense is a separate, deeper version."),
           ("Is it a strong fragrance?", "It is an eau de parfum, so it has good presence, but its musky floral character feels soft and close rather than heavy, which makes it easy to wear every day.")],
     note="EAN 3423222108380 = Superdrug (All Of Me Gift Set 50ml EDP + 50ml Body Lotion); stockfile also lists 3423222121860 (not checked). Contents 50ml EDP + 50ml body lotion = Superdrug + supplier name; "
          "LF 14882661 sells a 50ml All of Me set whose lotion is named 'For Her Body Lotion 50ml', so the lotion's scent is not named in the listing – please check the pack. "
          "Notes = LF + Nordstrom (magnolia / rose centifolia, geranium bourbon / musk, sandalwood); John Lewis lists the same minus magnolia. Floral musky = LF + John Lewis. 2023, vegan, 88% natural origin = John Lewis (+ LF for vegan/88%). "
          "Geranium usually in men's fragrances = John Lewis. Women = supplier + sources.",
     seo_t="Narciso Rodriguez All of Me Eau de Parfum 50ml Gift Set – Women's",
     seo_d="Shop the Narciso Rodriguez All of Me gift set for women: 50ml Eau de Parfum and 50ml body lotion. A musky floral with rose and geranium. Free UK delivery.",
     of=["Floral", "Musky"], fr=["Floral", "Rose", "Sandalwood"], pname="All of Me Eau de Parfum Gift Set",
     volume="50ml / 1.7 fl oz Eau de Parfum + 50ml Body Lotion")

# ---------------------------------------------------------------- 6 Narciso Poudree 50ml + 10ml EDP
frag(bc="3423222147082", vendor=NR, title="Narciso Rodriguez Narciso Poudrée Eau de Parfum 50ml Gift Set with 10ml Travel Spray", gender="Women", size="50", price="51.99", qty=5,
     pyr=[("Top", "Jasmine, Rose"), ("Heart", "Musk"), ("Base", "Cedar, Vetiver")],
     family="Floral · Musky · Woody", best_for="Everyday elegance, the office and evenings – all year round",
     hook="A soft-focus powdery musk – velvety jasmine and rose over the house's signature musk and warm cedar – with a 10ml spray to carry.",
     opening="The Narciso Rodriguez Narciso Poudrée Eau de Parfum 50ml Gift Set with 10ml Travel Spray is a women's set that pairs a 50ml bottle of Narciso Poudrée with a 10ml spray of the same eau de parfum. "
             "It opens with delicate white jasmine petals and rose, soft rather than sweet. "
             "At the heart is musk, the Narciso Rodriguez signature, and here it is given a velvety, powdery texture that lives up to the name 'Poudrée'. "
             "It dries down on cedar and vetiver, adding a warm, woody elegance underneath. "
             "The 10ml spray means you can keep it in your bag and refresh it through the day.",
     extra_blocks=[("What's Inside", ul(["Narciso Rodriguez Narciso Poudrée Eau de Parfum spray, 50ml",
                                         "Narciso Rodriguez Narciso Poudrée Eau de Parfum travel spray, 10ml"]))],
     love=[("Powdery, not old-fashioned", "a modern, clean powder effect from musk and soft florals rather than heavy cosmetic notes."),
           ("One for home, one for your bag", "the 50ml stays on the dressing table while the 10ml spray goes with you."),
           ("Blush-pink signature bottle", "the Narciso range's sleek, minimal bottle in a soft pink tone."),
           ("An elegant gift", "a two-piece set of a much-loved Narciso Rodriguez fragrance, ready to give.")],
     faqs=[("What does Narciso Poudrée smell like?", "Soft and elegant: jasmine and rose at first, a velvety powdery musk at the heart, and a warm woody finish of cedar and vetiver."),
           ("How is Poudrée different from the original Narciso Eau de Parfum?", "Both share the Narciso musk heart, but Poudrée adds jasmine and rose for a softer, more powdery and floral feel."),
           ("Is the 10ml spray the same fragrance?", "Yes. Both bottles in this set are Narciso Poudrée Eau de Parfum – the 10ml is simply a smaller size for travel and touch-ups.")],
     note="EAN 3423222147082 = Kruidvat NL (Narciso Poudrée 50ml EDP + 10ml EDP Spray Geschenkset). Contents 50ml + 10ml EDP = Kruidvat + Cosmetify/Rackhams titles (gift set 50ml + 10ml) + supplier name. "
          "Notes = Lookfantastic (white jasmine, rose / musk / white + black cedar, vetiver) + Escentual (jasmine, rose / musk / vetiver, cedar) + Kruidvat (jasmine, rose, orange blossom / musk / cedar, coumarin); orange blossom + coumarin Kruidvat only – left out; 'Bulgarian' origin left out. "
          "Floral/musk/woody = Escentual; woody = LF; musky-floral woody = LF set page. Blush-pink bottle = LF. Perfumer conflict (Guichard vs Lorson) – left out. Women = supplier + sources.",
     seo_t="Narciso Rodriguez Narciso Poudrée Eau de Parfum 50ml Gift Set – Women",
     seo_d="Shop the Narciso Rodriguez Narciso Poudrée gift set for women: 50ml and 10ml Eau de Parfum. A powdery musk with jasmine, rose and cedar. Free UK delivery.",
     of=["Floral", "Musky", "Woody"], fr=["Floral", "Jasmine", "Rose", "Woody"], pname="Narciso Poudrée Eau de Parfum Gift Set",
     volume="50ml / 1.7 fl oz + 10ml Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c16")
