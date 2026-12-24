import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
V = "Orchid"
ODLR = "Oscar de la Renta"
MAKER = ("Maker: sold under the Orchid brand; the 6291105 EAN prefix is a UAE prefix and other sources list the Orchid range under Gulf Orchid, "
         "so the maker is probably Gulf Orchid (UAE) – vendor kept as 'Orchid' per run instruction. ")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

def frag(maker=False, **k):
    k["note"] = (MAKER if maker else "") + k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Victorious Pour Femme 100ml
frag(maker=True, bc="6291105874311", vendor=V, title="Orchid Victorious Pour Femme Eau de Parfum 100ml", gender="Women", size="100", price="25.49", qty=5,
     pyr=[], family="Floral", best_for="Everyday wear and special occasions – all year round",
     hook="A graceful women's floral with a soft, warm finish – the feminine half of Orchid's Victorious pair.",
     opening="Orchid Victorious Pour Femme Eau de Parfum 100ml is a women's fragrance from Orchid, created as the companion to Victorious Pour Homme. "
             "It is a floral scent that opens with a fresh, lively lift and moves into a smooth, feminine floral heart. "
             "As it settles, it turns softer and warmer, leaving a gentle, comforting trail rather than a sharp one – fitting for a name that promises quiet confidence. "
             "As an eau de parfum, it is made to last well on the skin.",
     love=[("Confident femininity", "a polished floral that feels elegant without being fussy."),
           ("Fresh to warm", "a bright start that softens into a cosy, lingering finish."),
           ("Works anywhere", "easy enough for the office and refined enough for an evening out."),
           ("A matching pair", "gift it alongside Victorious Pour Homme for a his-and-hers present.")],
     faqs=[("What kind of scent is Victorious Pour Femme?", "It is a feminine floral – fresh at the start and softer and warmer as it dries down, with an elegant, balanced feel."),
           ("Is there a men's version?", "Yes. Orchid also makes Victorious Pour Homme, a separate men's eau de parfum with its own character."),
           ("Is it suitable for daytime wear?", "Yes. It is easy to wear during the day, and the eau de parfum strength carries it through into the evening.")],
     status="needs-review",
     note="EAN 6291105874311 = Welzo (GTIN, Victorious Pour Femme EDP 100ml). 100ml EDP women = Rackhams + Cosmetify + Welzo. "
          "Notes NOT confirmed: Rackhams gives pear, mandarin, pink pepper / orange blossom, jasmine, heliotrope / tonka, vanilla, cashmere wood (floral gourmand); "
          "Welzo gives bergamot, jasmine / orchid, amber / sandalwood, vanilla – only jasmine and vanilla overlap, in different tiers. Notes section left out, general wording. "
          "Floral = Rackhams + Cosmetify; 'fresh opening, warm finish' = Welzo + Rackhams. Women = supplier + sources.",
     seo_t="Orchid Victorious Pour Femme Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Victorious Pour Femme 100ml Eau de Parfum for women. An elegant floral with a fresh start and a soft, warm finish. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral"], pname="Victorious Pour Femme Eau de Parfum")

# ---------------------------------------------------------------- 2 Victorious Pour Homme 100ml
frag(maker=True, bc="6291105874328", vendor=V, title="Orchid Victorious Pour Homme Eau de Parfum 100ml", gender="Men", size="100", price="25.49", qty=5,
     pyr=[("Top", "Citrus, Pink Pepper"), ("Heart", "Lavender"), ("Base", "Cedarwood, Amber")],
     family="Aromatic · Spicy · Woody", best_for="Evenings, smart occasions and important meetings – all year round",
     hook="A bold, polished men's scent – citrus and pink pepper, an aromatic lavender heart and a warm cedar-amber base.",
     opening="Orchid Victorious Pour Homme Eau de Parfum 100ml is a men's fragrance built to make a confident, winning impression – just as its name suggests. "
             "It opens bright and lightly spiced, with fresh citrus sharpened by pink pepper. "
             "Lavender brings a clean, aromatic warmth to the heart, before the scent settles on a smooth, lingering base of cedarwood and amber. "
             "As an eau de parfum, it has a strong, lasting presence.",
     love=[("Built for presence", "a confident, grown-up scent for evenings out and days that matter."),
           ("Fresh meets warm", "a crisp, peppery start that deepens into a smooth woody finish."),
           ("Year-round signature", "versatile enough to wear in any season."),
           ("Great-value gift", "a full 100ml eau de parfum that is easy to give.")],
     faqs=[("Is Victorious Pour Homme fresh or warm?", "Both: it starts fresh and spicy with citrus and pink pepper, then becomes warmer and woodier as the cedar and amber come through."),
           ("Is it suitable for the office?", "Yes, applied lightly. It is polished rather than loud, though it really comes into its own for evenings and special occasions."),
           ("Is there a women's version?", "Yes. Victorious Pour Femme is the women's counterpart – a separate floral fragrance, so the pair makes a nice joint gift.")],
     note="Identity/100ml EDP/men = Rackhams + Clear Chemist (both 'Victorious Pour Homme EDP 100ml'). EAN 6291105874328 not found online (Welzo's Victorious page shows only the Femme GTIN). "
          "Notes = agreed subset only: Rackhams (bergamot, grapefruit, pink pepper / lavender, sage, geranium / cedarwood, patchouli, ambergris) and Clear Chemist "
          "(citrus, pink pepper / black orchid, lavender, spice / cedarwood, vetiver, amber, musk) agree on citrus + pink pepper top, lavender heart, cedarwood + amber base. "
          "Family: spicy/woody = Rackhams + Clear Chemist ('woody-oriental'); aromatic from lavender. Evening/meetings = Clear Chemist; year-round = Rackhams. Men = supplier + sources.",
     seo_t="Orchid Victorious Pour Homme Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Orchid Victorious Pour Homme 100ml Eau de Parfum for men. A bold scent with pink pepper, lavender, cedarwood and amber. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Woody"], fr=["Spicy", "Woody", "Lavender", "Citrus"], pname="Victorious Pour Homme Eau de Parfum")

# ---------------------------------------------------------------- 3 Vigilance Pour Femme 100ml
frag(maker=True, bc="6291105874410", vendor=V, title="Orchid Vigilance Pour Femme Eau de Parfum 100ml", gender="Women", size="100", price="24.49", qty=5,
     pyr=[], family="Floral · Woody", best_for="Daily wear moving into evenings – all year round",
     hook="A classic feminine floral wrapped in a soft woody warmth – the women's edition of Orchid Vigilance.",
     opening="Orchid Vigilance Pour Femme Eau de Parfum 100ml is a women's fragrance from Orchid and the counterpart to Vigilance Pour Homme. "
             "It is a floral-woody scent: a graceful floral character comes forward first, then settles over a gentle woody background that gives it depth and polish. "
             "The overall feel is elegant and versatile – composed rather than sugary – so it moves easily from day into evening. "
             "As an eau de parfum, it gives a noticeable, lasting presence.",
     love=[("Classic and composed", "a refined floral with a woody calm that never feels too sweet."),
           ("Day into night", "works for daily wear and still feels right at dinner."),
           ("Layer it", "wear it alone or over an unscented body lotion for a smoother, longer-lasting finish."),
           ("Twin gift idea", "pair it with Vigilance Pour Homme for a coordinated couple's present.")],
     faqs=[("What does Vigilance Pour Femme smell like?", "It is a feminine floral with a soft woody undertone – elegant, balanced and not overly sweet."),
           ("How is it different from Vigilance Pour Homme?", "The Homme is a spicy, aromatic men's scent with leather in the base; the Femme is a softer floral-woody fragrance made for women."),
           ("Will it be too strong for everyday wear?", "Not if applied with a light hand. A spray or two on the pulse points is enough for daily wear, as eau de parfum is more concentrated than eau de toilette.")],
     status="needs-review",
     note="Identity/100ml EDP/women = Rackhams + Cosmetify + Centrepoint UAE (all 'Vigilance Pour Femme EDP 100ml'). EAN 6291105874410 not found online. "
          "Notes NOT confirmed: Rackhams says product info is limited and lists only floral, musk, woody; Cosmetify lists floral, woody, fresh; no pyramid anywhere. "
          "Notes section left out; floral + woody = Rackhams + Cosmetify. Homme comparison from Rackhams + TJ Hughes Homme pages. Women = supplier + sources.",
     seo_t="Orchid Vigilance Pour Femme Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Vigilance Pour Femme 100ml Eau de Parfum for women. A classic, elegant floral with a soft woody warmth. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody"], pname="Vigilance Pour Femme Eau de Parfum")

# ---------------------------------------------------------------- 4 Vigilance Pour Homme 100ml
frag(maker=True, bc="6291105874403", vendor=V, title="Orchid Vigilance Pour Homme Eau de Parfum 100ml", gender="Men", size="100", price="24.49", qty=5,
     pyr=[("Top", "Bergamot, Black Pepper, Clary Sage"), ("Heart", "Cinnamon, Lavender, Geranium"), ("Base", "Cedarwood, Amber, Leather")],
     family="Aromatic · Spicy · Leather", best_for="Evenings, smart occasions and nights out – autumn and winter especially",
     hook="A bold, spicy-aromatic men's scent – peppered bergamot, cinnamon and lavender over a deep cedar, amber and leather trail.",
     opening="Orchid Vigilance Pour Homme Eau de Parfum 100ml is an aromatic-spicy fragrance for men with a confident, after-dark character. "
             "It opens fresh and sharp with bergamot, black pepper and herbal clary sage. "
             "The heart warms up with cinnamon, softened by lavender and a lightly floral touch of geranium. "
             "It dries down to a deep, woody trail of cedarwood, amber and leather that gives the scent its strength and staying power.",
     love=[("Spice with backbone", "warm cinnamon and pepper anchored by a rugged leather-woods base."),
           ("Made for the evening", "a rich, smart scent for dinners, events and nights out."),
           ("Cold-weather favourite", "its warmth really shines in autumn and winter."),
           ("Sleek bottle", "a modern design that looks good on the shelf and makes an easy gift.")],
     faqs=[("What does Vigilance Pour Homme smell like?", "Fresh and peppery to start, then warm and spicy with cinnamon and lavender, finishing on smooth cedar, amber and leather."),
           ("Is it a good choice for summer?", "It is at its best in cooler months and in the evening. On hot days, one light spray is plenty."),
           ("Is there a women's version?", "Yes. Vigilance Pour Femme is the women's counterpart – a softer floral-woody fragrance.")],
     note="EAN 6291105874403 = Welzo (GTIN on Vigilance Pour EDP 100ml page, Homme variant label). Identity/100ml EDP/men = TJ Hughes + Rackhams + Centrepoint + Splash. "
          "Notes = TJ Hughes + Rackhams (identical pyramid, probably shared supplier copy); Welzo's vague 'orchid petals, amber, musk' copy not used. "
          "Aromatic spicy = TJH + Rackhams; leather from base. Evening/cooler seasons = TJH + Rackhams; sleek modern bottle = TJH. Men = supplier + sources.",
     seo_t="Orchid Vigilance Pour Homme Eau de Parfum 100ml – Men's Spicy",
     seo_d="Shop Orchid Vigilance Pour Homme 100ml Eau de Parfum for men. A spicy aromatic with bergamot, cinnamon, lavender and leather. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Leather"], fr=["Spicy", "Lavender", "Woody"], pname="Vigilance Pour Homme Eau de Parfum")

# ---------------------------------------------------------------- 5 Vivid 100ml (Women)
frag(maker=True, bc="6291105874083", vendor=V, title="Orchid Vivid Eau de Parfum 100ml", gender="Women", size="100", price="33.49", qty=5,
     pyr=[], family="Floral · Fresh", best_for="Everyday wear from morning to evening – spring and summer especially",
     hook="A bright, uplifting floral for women – fresh, modern and easy to wear from morning to night.",
     opening="Orchid Vivid Eau de Parfum 100ml is a women's fragrance with a fresh, floral character that lives up to its lively name. "
             "It opens bright and airy, then blossoms into a modern floral heart that feels cheerful rather than heavy. "
             "The dry-down stays elegant and wearable, so it carries smoothly through the day without overwhelming. "
             "As an eau de parfum, it has good staying power.",
     love=[("Instant lift", "a fresh, sunny floral that brightens the mood."),
           ("Morning to evening", "elegant enough to keep wearing after work."),
           ("Not too loud", "a wearable scent that suits offices and shared spaces."),
           ("Gift-ready", "a sleek, stylish bottle that makes a lovely present.")],
     faqs=[("What kind of fragrance is Orchid Vivid?", "It is a fresh floral – bright and uplifting, with a modern, easy-going feel."),
           ("Is Vivid a strong perfume?", "It is an eau de parfum, so it lasts well, but its character is soft and wearable rather than loud."),
           ("Who would enjoy it as a gift?", "Anyone who likes clean, fresh florals for everyday wear – it is a safe, cheerful choice.")],
     status="needs-review",
     note="EAN 6291105874083 = Welzo (GTIN, Vivid EDP 100ml). 100ml EDP = Welzo + Cosmetify. Women = supplier + Cosmetify (Welzo gives no gender). "
          "Notes NOT confirmed: neither source lists any notes; floral = Welzo + Cosmetify, fresh = Cosmetify; 'not loud', 'morning to evening', sleek bottle = Welzo + Cosmetify. "
          "Notes section left out, general wording.",
     seo_t="Orchid Vivid Eau de Parfum 100ml – Women's Fresh Floral",
     seo_d="Shop Orchid Vivid 100ml Eau de Parfum for women. A bright, uplifting fresh floral that is easy to wear from morning to evening. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Vivid Eau de Parfum")

# ---------------------------------------------------------------- 6 Alibi gift set 50ml EDT + 100ml shower gel
frag(bc="0085715592392", vendor=ODLR, title="Oscar de la Renta Alibi Eau de Toilette 50ml Gift Set with Shower Gel", gender="Women", size="50", price="26.99", qty=1,
     pyr=[], family="Floral · Musky", best_for="Everyday wear and birthday or Christmas gifting – all year round",
     hook="A charming, feminine Alibi gift set – a 50ml spray and a matching shower gel for layered, all-over fragrance.",
     opening="The Oscar de la Renta Alibi Gift Set for women pairs a 50ml Alibi Eau de Toilette spray with a 100ml Alibi shower gel. "
             "Alibi is a romantic, playful floral from the house, made for a confident and sophisticated woman. "
             "Starting with the shower gel leaves a soft veil of scent on the skin, and the spray builds on it for a fresher, longer-lasting result. "
             "Together they make a neat, ready-to-give present.",
     extra_blocks=[("What's Inside", ul(["Oscar de la Renta Alibi Eau de Toilette spray, 50ml", "Oscar de la Renta Alibi shower gel, 100ml"])),
                   ("How to Use", ul(["Lather the shower gel on wet skin and rinse.", "Pat dry, then spray the fragrance on pulse points such as wrists and neck."]))],
     love=[("Layer the scent", "the shower gel and spray are made to be worn together for a fuller, longer-lasting veil."),
           ("Travel-friendly 50ml", "a handy size for handbags and weekends away."),
           ("Romantic and feminine", "a floral with an elegant, playful edge."),
           ("Ready to give", "a two-piece set that makes an easy present for birthdays, Christmas or Mother's Day.")],
     faqs=[("What is in the Alibi gift set?", "A 50ml Alibi Eau de Toilette spray and a 100ml Alibi shower gel."),
           ("How should I use the two products together?", "Use the shower gel first, then spray the fragrance on pulse points once your skin is dry – layering helps the scent last longer."),
           ("Is this the Alibi Eau de Parfum?", "This set is listed by the supplier as Alibi Eau de Toilette. Some retailers list the same set as Eau de Parfum, so please check the box details if the concentration matters to you.")],
     status="needs-review",
     note="CONCENTRATION CONFLICT: supplier name = 50ml Eau de Toilette + 100ml Shower Gel (items.json form field said EDP); EAN 0085715592392 = Superdrug mp-00539254 'Alibi EDT 50ml Gift Set' AND Superdrug mp-00531624 'Alibi Gift Set 50ml EDP + 100ml Shower Gel'; "
          "Cosmetify = 50ml EDT + 100ml shower gel. Listed as EDT (supplier + Superdrug EDT + Cosmetify) – please check the box. "
          "Notes NOT used: all three retailer pages give the Alibi EDP pyramid (mandarin, ginger blossom / aquatic accord, vanilla orchid, heliotrope / skin musk, praline, amberwood), "
          "while Interparfums' official Alibi EDT page gives different notes (bergamot, mandarin, pear blossom / peach, lotus, peony / amber, white woods, musk). "
          "Floral = Superdrug + Cosmetify + Interparfums ('floral musk'); romantic/playful/sophisticated = Interparfums. Contents 50ml + 100ml shower gel = Superdrug EDP listing + Cosmetify + supplier. Women = supplier + sources.",
     seo_t="Oscar de la Renta Alibi Eau de Toilette 50ml Gift Set – Women's",
     seo_d="Shop the Oscar de la Renta Alibi gift set for women: 50ml Eau de Toilette and 100ml shower gel. A romantic, feminine floral. Free UK delivery over £40.",
     of=["Floral", "Musky"], fr=["Floral"], pname="Alibi Eau de Toilette Gift Set",
     volume="50ml / 1.7 fl oz Eau de Toilette + 100ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 7 Bella Blanca EDP 100ml
frag(bc="0085715564009", vendor=ODLR, title="Oscar de la Renta Bella Blanca Eau de Parfum 100ml", gender="Women", size="100", price="36.99", qty=1,
     pyr=[("Top", "Freesia, Pear, Cassis, Mandarin"), ("Heart", "Violet Leaves, Jasmine Sambac, White Rose"), ("Base", "Ambroxan, Sandalwood, Cashmere Wood")],
     family="Floral · Woody", best_for="Daytime, weddings and spring or summer occasions",
     hook="A luminous white-flower garden – juicy pear and cassis, jasmine sambac and white rose, on a soft sandalwood and cashmere-wood base.",
     opening="Oscar de la Renta Bella Blanca Eau de Parfum 100ml is a women's white floral, created by perfumer Harry Frémont and launched in 2018. "
             "It opens with a fresh, fruity sparkle of pear, cassis and mandarin, lifted by airy freesia. "
             "The heart is a pure white bouquet of jasmine sambac and white rose, given a green, dewy edge by violet leaves. "
             "It dries down to ambroxan, sandalwood and cashmere wood – a clean, creamy woody finish that keeps the flowers soft and radiant.",
     love=[("Bright and bridal", "a fresh white floral that feels made for weddings, garden parties and sunny days."),
           ("Clean, soft finish", "creamy woods let the flowers linger gently on the skin."),
           ("A beautiful bottle", "a white flacon covered in raised floral detailing that looks lovely on a dressing table."),
           ("An elegant gift", "a refined choice for anyone who loves classic, feminine florals.")],
     faqs=[("What does Bella Blanca smell like?", "Fresh and luminous: juicy pear and cassis first, then a heart of jasmine and white rose, settling into soft sandalwood and cashmere wood."),
           ("Is Bella Blanca a good spring and summer scent?", "Yes. Its fresh fruit and white flowers feel especially right in warmer months and for daytime events."),
           ("How does it differ from Bella Rosa?", "Bella Blanca is a fresh white floral, while Bella Rosa is a pink floral with pink pepper and a warmer patchouli-amber base.")],
     note="EAN 0085715564009 = Superdrug mp-00566844 (Bella Blanca EDP 100ml) + Perfumes Club (EDP 100ml). "
          "Notes = Notino OSR0266 + Perfumes Club (freesia, pear, cassis, mandarin/tangerine / violet leaves, jasmine sambac, white rose / ambroxan, sandalwood, cashmere wood); "
          "Superdrug's pyramid is internally inconsistent, FragranceX/Choice Pharmacy give partly different lists; Parfumo entry looks like a different perfume – not used. "
          "Harry Frémont + 2018 = Notino + Perfumes Club + FragranceX. Floral = Notino + Perfumes Club + FragranceX; woody = Choice Pharmacy. "
          "White bottle with floral detailing = Superdrug + Perfumes Club. Spring/summer = Perfumes Club. Women = supplier + sources.",
     seo_t="Oscar de la Renta Bella Blanca Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Bella Blanca 100ml Eau de Parfum for women. A fresh white floral with pear, jasmine and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody", "Fruity"], fr=["Floral", "Jasmine", "Rose", "Sandalwood"], pname="Bella Blanca Eau de Parfum")

# ---------------------------------------------------------------- 8 Bella Bouquet EDP 100ml
frag(bc="0085715566300", vendor=ODLR, title="Oscar de la Renta Bella Bouquet Eau de Parfum 100ml", gender="Women", size="100", price="37.49", qty=4,
     pyr=[("Top", "Bamboo Leaves, Clementine, Peach"), ("Heart", "Magnolia, Jasmine Sambac, Iris, Rose"), ("Base", "Musk, Sandalwood, Tonka Bean, Cedar")],
     family="Floral · Fruity", best_for="Daytime, brunches and spring celebrations – all year round",
     hook="A joyful, freshly picked bouquet – green bamboo and juicy clementine, magnolia and jasmine, and a soft sandalwood-tonka finish.",
     opening="Oscar de la Renta Bella Bouquet Eau de Parfum 100ml is a fruity floral for women from the Bella collection, launched in 2022 and inspired by a vibrant, lush garden. "
             "It opens fresh and green with bamboo leaves, brightened by clementine and the soft juiciness of peach. "
             "The heart is the bouquet itself: magnolia, jasmine sambac, iris and rose, gathered into a romantic, feminine blend. "
             "It settles on musk, sandalwood, tonka bean and cedar for a smooth, gently warm dry-down.",
     love=[("Garden-fresh mood", "green, juicy and floral – it feels like a bunch of just-cut flowers."),
           ("Joyful and optimistic", "a cheerful scent made to lift everyday moments."),
           ("Soft, warm finish", "tonka and sandalwood keep the bouquet smooth rather than sharp."),
           ("A thoughtful present", "an easy-to-love floral for birthdays and Mother's Day.")],
     faqs=[("What does Bella Bouquet smell like?", "Fresh and green to start with bamboo and clementine, then a romantic floral heart of magnolia, jasmine, iris and rose, drying down to soft musk and woods."),
           ("Is Bella Bouquet sweet?", "It is lightly fruity rather than sugary – the peach and tonka add softness, but the overall feel is fresh and floral."),
           ("How is it different from Bella Blanca?", "Bella Blanca is a white floral with pear and cassis; Bella Bouquet is greener and more colourful, built around magnolia, jasmine and a fresh bamboo opening.")],
     note="EAN 0085715566300 = Superdrug mp-00314644 (Bella Bouquet EDP 100ml). Notes = Superdrug pyramid confirmed by NST (Sep 2022 launch post, untiered list: bamboo leaves, clementine, peach, magnolia, jasmine, iris, rose, cedar, sandalwood, tonka, musk); "
          "Superdrug's green tea and NST's pear left out (single source). Lyko tiers agree on bamboo/clementine top, magnolia/jasmine sambac heart, cedar/sandalwood/musk base. "
          "2022 = Superdrug + NST. Garden inspiration = NST + Lyko. Floral fruity = Superdrug; floral = NST. Perfumer (Claude Dir) only on Superdrug – left out. Lyko marks it discontinued. Women = supplier + sources.",
     seo_t="Oscar de la Renta Bella Bouquet Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Bella Bouquet 100ml Eau de Parfum for women. A fruity floral with clementine, magnolia and jasmine. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Jasmine", "Rose"], pname="Bella Bouquet Eau de Parfum")

# ---------------------------------------------------------------- 9 Bella Rosa EDP 100ml
frag(bc="0085715564207", vendor=ODLR, title="Oscar de la Renta Bella Rosa Eau de Parfum 100ml", gender="Women", size="100", price="38.49", qty=1,
     pyr=[("Top", "Pink Pepper, Freesia, Mandarin"), ("Heart", "Pink Rose, Jasmine, Orris"), ("Base", "Patchouli, Amber, Sandalwood")],
     family="Floral · Chypre · Amber", best_for="Dates, evenings and special occasions – all year round",
     hook="A vibrant burst of pink florals – sparkling pink pepper and mandarin, a rose-jasmine heart and a warm patchouli-amber base.",
     opening="Oscar de la Renta Bella Rosa Eau de Parfum 100ml is a women's floral from the Bella collection, created by perfumer Harry Frémont. "
             "It opens with a lively spark of pink pepper, mandarin and freesia. "
             "The heart is where the name comes alive: pink rose, jasmine and powdery orris create a romantic, rosy bouquet. "
             "It settles on patchouli, amber and sandalwood, giving the flowers a warm, slightly chypre-like depth that lingers beautifully.",
     love=[("Rose with a twist", "pink pepper adds sparkle and patchouli adds depth, so the rose never feels old-fashioned."),
           ("Romantic and confident", "lovely for date nights and celebrations."),
           ("Warm finish", "amber and sandalwood give a cosy, lasting trail."),
           ("A pretty gift", "an elegant choice for anyone who loves rose fragrances.")],
     faqs=[("What does Bella Rosa smell like?", "A bright, peppery-citrus opening, a romantic heart of pink rose, jasmine and orris, and a warm base of patchouli, amber and sandalwood."),
           ("Is Bella Rosa a rose soliflore?", "No. Rose leads the heart, but jasmine, orris and a patchouli-amber base make it a fuller floral with chypre warmth."),
           ("Can it be worn during the day?", "Yes, with a light hand. Its warm base also makes it a natural choice for evenings and special occasions.")],
     note="EAN 0085715564207 = Superdrug mp-00314978 (Bella Rosa EDP 100ml). Notes = MightyApe + Choice Pharmacy (identical: pink pepper, freesia, mandarin / pink rose, jasmine, orris / patchouli, sandalwood, amber); "
          "Superdrug same except heart lists 'pink pepper' instead of pink rose (looks like a typo). Harry Frémont = Superdrug + MightyApe. "
          "Floral chypre = Superdrug; floral with amber base = MightyApe; 'pink florals' = Choice Pharmacy. Launch year (Superdrug 2019) single source – left out. Women = supplier + sources.",
     seo_t="Oscar de la Renta Bella Rosa Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Bella Rosa 100ml Eau de Parfum for women. A vibrant pink floral with pink pepper, rose and amber. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Rose", "Spicy", "Sandalwood"], pname="Bella Rosa Eau de Parfum")

# ---------------------------------------------------------------- 10 Bella Tropicale EDP 100ml
frag(bc="0085715569103", vendor=ODLR, title="Oscar de la Renta Bella Tropicale Eau de Parfum 100ml", gender="Women", size="100", price="39.99", qty=1,
     pyr=[("Top", "Pineapple, Citrine Accord"), ("Heart", "Ylang-Ylang, Orange Blossom, Coconut Water"), ("Base", "Sandalwood, Musk")],
     family="Floral · Fruity · Solar", best_for="Summer days, holidays and sunny weekends",
     hook="A sun-drenched escape in a bottle – juicy pineapple, creamy ylang-ylang and coconut water over soft sandalwood and musk.",
     opening="Oscar de la Renta Bella Tropicale Eau de Parfum 100ml is a solar floral for women, launched in 2023 and inspired by the bold colours and textures of the tropics. "
             "It opens with a bright, juicy splash of pineapple and a radiant citrine accord. "
             "The heart blooms with ylang-ylang and orange blossom, softened by fresh coconut water for a breezy, holiday feel. "
             "It dries down on creamy sandalwood and musk, leaving a warm, sun-kissed glow on the skin – just what the 'Tropicale' name promises.",
     love=[("Instant holiday", "a tropical, sunny scent that brings the beach to everyday wear."),
           ("Fruity but floral", "pineapple and coconut are balanced by lush white-flower ylang and orange blossom."),
           ("Soft, warm skin finish", "sandalwood and musk keep it smooth once the fruit fades."),
           ("Summer gift", "a cheerful present for anyone who loves bright, sunny fragrances.")],
     faqs=[("What does Bella Tropicale smell like?", "Juicy pineapple up top, then creamy ylang-ylang, orange blossom and coconut water, settling into soft sandalwood and musk – bright, sunny and tropical."),
           ("Is it only for summer?", "It shines most in warm weather and on holiday, but it is also a lovely way to bring some sunshine to grey days."),
           ("Is Bella Tropicale a coconut perfume?", "Coconut water is part of the heart, but it is light and fresh rather than a heavy, sweet coconut – the scent is led by pineapple and tropical florals.")],
     note="Identity/EDP 100ml = oscardelarenta.com ('Bella Tropicalle EDP 3.4 oz' – brand site spelling) + Notino + NST + parfum-centrum. EAN 0085715569103 not opened on a page (none of the pages read showed an EAN). "
          "Notes: pineapple + citrine accord top = brand site + NST (tiers from brand); ylang-ylang heart = brand + Notino + NST; orange blossom, coconut water heart = Notino + NST; sandalwood + musk base = Notino + NST ('ocean mist musk'). "
          "Tonka (NST only) and sea notes (Notino) left out. Solar floral = brand; floral = NST + Notino. 2023 = NST + Parfumo title. Women = supplier + sources.",
     seo_t="Oscar de la Renta Bella Tropicale Eau de Parfum 100ml – Women's",
     seo_d="Shop Oscar de la Renta Bella Tropicale 100ml Eau de Parfum for women. A sunny floral with pineapple, ylang-ylang and coconut. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity"], pname="Bella Tropicale Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e13")
