import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
LC = "Louis Cardin"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))

ROLL_HOW = how("Apply to clean, dry underarms.", "Let it dry fully before dressing.",
               "Do not apply to broken or irritated skin. Avoid contact with the eyes.")
SPRAY_HOW = how("Shake well before use.", "Hold about 15cm from clean, dry underarms or body and spray evenly.",
                "Reapply whenever you want extra freshness. Do not spray on broken or irritated skin; avoid the eyes. Flammable.")
MIST_HOW = how("Spray onto clean, dry skin from about 15–20cm, focusing on the neck, wrists and décolletage.",
               "Top up during the day whenever you want a refresh.",
               "Avoid the eyes, face and irritated skin. Flammable until dry.")

def roll(bc, title, gender, pname, ftags, seo, hook, opening, nblocks, family, love, faqs, status, note):
    item("Bath & Body", bc, title, LC, gender, "13.99", 1, "Deodorant Roll On", "50", "ml", "deodorant", GPC["personal-care"], {},
         [LC, gender, "Bath & Body", "Deodorant", "Roll-On", pname] + ftags, seo, hook, opening, nblocks + [ROLL_HOW],
         [("Brand", LC), ("Product Name", pname + " Deodorant Roll-On"), ("Product Type", "Roll-on deodorant"), ("Volume", "50ml / 1.7 fl oz"),
          ("Gender", gender), ("Fragrance Family", family), ("Best For", "Everyday freshness, the gym bag and travel, all year round")],
         love, faqs, status, note)

def spray(bc, title, gender, pname, ftags, seo, hook, opening, nblocks, family, best, love, faqs, status, note):
    item("Bath & Body", bc, title, LC, gender, "13.99", 1, "Deodorant Spray", "200", "ml", "deodorant", GPC["personal-care"], {},
         [LC, gender, "Bath & Body", "Deodorant", "Deodorant Spray", pname] + ftags, seo, hook, opening, nblocks + [SPRAY_HOW],
         [("Brand", LC), ("Product Name", pname + " Deodorant Spray"), ("Product Type", "Deodorant body spray"), ("Volume", "200ml / 6.8 fl oz"),
          ("Gender", gender), ("Fragrance Family", family), ("Best For", best)], love, faqs, status, note)

# ---------------------------------------------------------------- 1 Louis Cardin Sweet Scent EDP 100ml (sources disagree)
t = "Louis Cardin Sweet Scent Eau de Parfum 100ml"
FS("6299800201449", LC, t, "Women", "100", "29.49", 1,
   [("Top", "Raspberry"), ("Heart", "Orange, Cashmere Wood"), ("Base", "Amber, Vanilla")],
   "Fruity · Sweet · Amber", "Evenings, dates and cosy days, autumn and winter especially",
   "A sweet, fruity scent for women – juicy raspberry, a bright touch of orange and a warm amber-vanilla glow.",
   f"{t} is a women's fragrance with a sweet, fruity character that lives up to its name. "
   "It opens on juicy raspberry, then a hint of orange brightens a soft, woody heart of cashmere wood. "
   "As it dries down, warm amber and creamy vanilla take over, leaving a cosy, sweet trail that stays close and comforting. "
   "It comes in a black and gold glass bottle with a black cap.",
   [("Sweet without being sugary", "juicy raspberry is balanced by soft woods and warm amber."),
    ("Cosy dry-down", "amber and vanilla make it a comforting choice for cooler days and evenings."),
    ("Eye-catching bottle", "a black and gold glass bottle that looks lovely on a dressing table."),
    ("Easy gift", "a crowd-pleasing sweet scent at a friendly price.")],
   [("What does Sweet Scent smell like?", "Like ripe raspberries with a hint of orange, softened by smooth woods and finished with warm amber and vanilla."),
    ("Is it a good evening fragrance?", "Yes. Its sweet, warm base suits dinners, dates and nights out, especially in autumn and winter."),
    ("How long does it last?", "As an Eau de Parfum it has a richer concentration than an eau de toilette, so it lasts well through the day; wear time always varies with skin type.")],
   "NEEDS REVIEW: sources disagree. TJ Hughes (same copy on Oasis + Rackhams): rose, raspberry, saffron / orange, patchouli, praline, cashmere wood / vanilla, oud, amber; black-gold glass bottle, black lid; 'aromatic fruity' for women. "
   "ScentVerdict: raspberry / cashmeran, orange, tangerine / amber, musk. Anabis (EAN 6299800201449): flat list incl. raspberry, vanilla, chocolate, cotton candy, strawberry, cherry, cedar, musk. "
   "Pyramid shows only notes 2+ sources agree on (raspberry; orange, cashmere wood; amber, vanilla) – check the box. Supplier gender Women kept (Cosmetify files under men, text says women)." + AW,
   "Louis Cardin Sweet Scent 100ml EDP | Women's Raspberry",
   "Shop Louis Cardin Sweet Scent 100ml Eau de Parfum for women. A sweet, fruity fragrance with raspberry, orange, amber, vanilla. Free UK delivery over £40.",
   ["Fruity", "Gourmand", "Oriental"], ["Fruity", "Vanilla"], "Sweet Scent", status="needs-review")

# ---------------------------------------------------------------- 2 Maison Alhambra Vogue Rouge EDP 100ml
t = "Maison Alhambra Vogue Rouge Eau de Parfum 100ml"
FS("6290360598697", "Maison Alhambra", t, "Women", "100", "24.49", 1,
   [("Top", "Lemon, Apple"), ("Heart", "Orange Blossom, Jasmine, Violet"), ("Base", "Musk, Amber, Vanilla")],
   "Floral · Fruity · Oriental", "Date nights, evenings out and special occasions, all year round",
   "A bright, feminine floral – crisp apple and lemon, a lush white-flower heart and a soft vanilla-amber finish.",
   f"{t} is a women's floral fragrance from the Lattafa sister house Maison Alhambra, with a fresh-to-warm character. "
   "It opens with sparkling lemon and crisp apple, then blossoms into a heart of orange blossom, jasmine and violet. "
   "The dry-down is smooth and sensual, as musk, amber and vanilla wrap the florals in a soft, warm glow that feels polished and grown-up.",
   [("Fresh start, warm finish", "zesty citrus and apple give way to a cosy musk, amber and vanilla base."),
    ("Romantic floral heart", "orange blossom and jasmine make it feel elegant and feminine."),
    ("Day-to-night versatility", "light enough for the daytime, warm enough for an evening out."),
    ("Great value", "a 100ml Eau de Parfum that makes a generous gift.")],
   [("What does Vogue Rouge smell like?", "A crisp burst of lemon and apple, then a bouquet of orange blossom, jasmine and violet, settling into soft musk, amber and vanilla."),
    ("Is it suitable for everyday wear?", "Yes. The fresh opening keeps it easy for the daytime, while the warm base makes it lovely for evenings too."),
    ("Is Vogue Rouge a good gift?", "Yes – a 100ml floral Eau de Parfum with broad appeal, ideal for anyone who loves feminine, slightly sweet scents.")],
   "Pyramid agreed by Triple Traders (UPC 6290360598697) + Emirates Oud UK + Intense Oud + ScentVerdict (lemon, apple / orange blossom, jasmine, violet / musk, amber, vanilla). Galaxus EAN match. "
   "TJ Hughes and FragranceX give other pyramids – not used. Inspired-by claims conflict (Emirates Oud: CH Good Girl Légère; ScentVerdict: ~YSL Mon Paris) – none stated. Supplier gender Women kept (Intense Oud: unisex/female)." + AW,
   "Maison Alhambra Vogue Rouge 100ml EDP | Women's Floral",
   "Shop Maison Alhambra Vogue Rouge 100ml Eau de Parfum for women. Floral notes of apple, orange blossom, jasmine and vanilla. Free UK delivery over £40.",
   ["Floral", "Fruity", "Oriental"], ["Floral", "Jasmine", "Vanilla", "Fruity"], "Vogue Rouge")

# ---------------------------------------------------------------- 3 Surrati Mini Collection 2 EDP Gift Set 5 x 10ml
t = "Surrati Mini Collection 2 Eau de Parfum Gift Set 5 x 10ml"
inside = ul(["<strong>Gray Oud 10ml:</strong> smoky oud and saffron with patchouli, amber and leather.",
             "<strong>Pur Musk 10ml:</strong> a soft fruity-floral musk with strawberry, rose and violet over vanilla sugar.",
             "<strong>Cuban Latte 10ml:</strong> a warm, coffee-led gourmand.",
             "<strong>Miss World 10ml:</strong> peach and bergamot over jasmine, finishing on soft musk.",
             "<strong>Purple Candy 10ml:</strong> lemon and strawberry with guaiac wood, vanilla, amber and caramel."])
FS("6281085043678", "Surrati", t, "Unisex", "10", "27.99", 1, [],
   "Woody · Gourmand · Floral", "Discovering new scents, travel and gifting, all year round",
   "Five Surrati scents in one box – smoky oud, soft musk, coffee, fruity florals and caramel candy.",
   f"{t} is a unisex discovery set of five 10ml Eau de Parfum sprays from the Saudi perfume house Surrati. "
   "It moves from the smoky, leathery depth of Gray Oud and the warm coffee of Cuban Latte to the soft fruity musk of Pur Musk, the peachy florals of Miss World and the sweet, caramel-amber Purple Candy. "
   "It is an easy way to try a range of styles, find a new favourite and switch scents to suit your mood or the occasion.",
   [("Five scents to explore", "from oud and coffee to musk, florals and candy-sweet amber."),
    ("Travel-ready sizes", "10ml sprays slip easily into a bag or carry-on."),
    ("Something for everyone", "a mix of woody, gourmand and floral scents to share or swap."),
    ("A ready-made gift", "a boxed set that suits fragrance lovers and the curious alike.")],
   [("Which fragrances are in the set?", "Gray Oud, Pur Musk, Cuban Latte, Miss World and Purple Candy – five 10ml Eau de Parfum sprays."),
    ("Can men and women use it?", "Yes. It is a unisex set: Gray Oud and Cuban Latte lean warm and woody, while Pur Musk, Miss World and Purple Candy are softer and sweeter."),
    ("Is it different from the Surrati 1929 Collection 1 set?", "Yes. Collection 1 holds Gold Musk, Rosso Ombre, Miss World Charisma, Fabrica 1929 and Italian Tobacco; this set has five different scents.")],
   "NEEDS REVIEW: name/concentration. Contents (Gray Oud, Pur Musk, Cuban Latte, Miss World, Purple Candy; 5 x 10ml EDP) agreed by Scentsational ('Surrati Mini Collection 2 -5X10ml EDP-S Gift Set', EAN 6281085043678 in page keywords) + My Hair and Beauty ('Mini Collection Gift Set 2', EDP). "
   "JustMyLook sells '1929 Collection 2 Extrait Discovery Set' with the same 5 scents (extrait, unisex) – check the box for EDP vs extrait. Per-scent notes: surrati.ae + Fragrantica agree for Pur Musk, Miss World, Purple Candy; Gray Oud = Fragrantica + JustMyLook overlap; Cuban Latte only 'coffee' agreed – so no pyramid, short per-scent lines only. "
   "Fragrantica lists Pur Musk + Miss World for women; surrati.ae unisex; supplier Unisex kept." + AW,
   "Surrati Mini Collection 2 EDP Gift Set 5 x 10ml | Unisex",
   "Shop Surrati Mini Collection 2, a unisex 5 x 10ml Eau de Parfum gift set featuring Gray Oud, Pur Musk, Cuban Latte, Miss World and Purple Candy.",
   ["Woody", "Gourmand", "Floral", "Musky"], ["Woody", "Floral", "Vanilla", "Fruity"], "Mini Collection 2",
   volume="5 x 10ml / 5 x 0.3 fl oz", extra_blocks=[("What's Inside", inside)], status="needs-review")
P[-1]["form"] = "Eau de Parfum Gift Set"

# ---------------------------------------------------------------- 4 Louis Cardin Fickle Deodorant Roll-On 50ml (needs-review)
roll("6299800201364", "Louis Cardin Fickle Deodorant Roll-On 50ml", "Women", "Fickle", ["Floral", "Citrus"],
     ("Louis Cardin Fickle Deodorant Roll-On 50ml | Women's Floral",
      "Shop Louis Cardin Fickle Deodorant Roll-On 50ml for women, a fresh citrus-floral roll-on with bergamot, jasmine and lily of the valley. Free UK delivery."),
     "A fresh, feminine roll-on – bright bergamot over a soft floral heart of jasmine and lily of the valley.",
     "Louis Cardin Fickle Deodorant Roll-On 50ml is a women's deodorant carrying the fresh citrus-floral character of the Fickle fragrance. "
     "It opens with a bright lift of bergamot, then softens into a clean floral heart of jasmine and lily of the valley. "
     "The easy-glide roll-on leaves a light, residue-free feel and is small enough to keep in your handbag or gym bag.",
     [notes(("Top", "Bergamot"), ("Heart", "Jasmine, Lily of the Valley"))],
     "Citrus · Floral",
     [("Fresh and feminine", "bergamot and white flowers keep you smelling clean and pretty."),
      ("Light, non-sticky feel", "glides on evenly and leaves no residue."),
      ("Handbag size", "a compact 50ml roll-on for work, the gym and travel."),
      ("Pairs with the fragrance", "layer it with Fickle Eau de Parfum for a matching scent.")],
     [("What does Fickle roll-on smell like?", "Fresh and floral: a bright bergamot opening followed by soft jasmine and lily of the valley."),
      ("Is it an antiperspirant?", "It is sold as a deodorant for lasting odour protection; it is not described as an antiperspirant."),
      ("Can I wear it with Fickle Eau de Parfum?", "Yes – it carries the Fickle scent, so it layers naturally with the perfume.")],
     "needs-review",
     "NEEDS REVIEW: only top + heart confirmed. Superdrug roll-on (EAN 6299800201364, 'Fickle Pour Femme', women): bergamot, pear, pink pepper / jasmine, lily of the valley, peony, freesia / no base. "
     "Rackhams + Oasis Fickle EDP (women, 'citrus spicy'): orange, mandarin, bergamot, grapefruit, green / rose, jasmine, lily of the valley, orange flower, peach / musk, amber, patchouli, cedar, sandalwood, leather. "
     "Shown: agreed notes only (bergamot; jasmine, lily of the valley); base not confirmed for the roll-on. Parfumo + ScentVerdict give other sets – not used. Cosmetify: lasting odour protection, non-sticky. Not called antiperspirant. "
     "Shopify has Fickle EDP + Deodorant Spray (ACTIVE) – this is the roll-on. Supplier gender Women kept.")

# ---------------------------------------------------------------- 5 Louis Cardin Fressia Body Mist 250ml (needs-review, general)
item("Bath & Body", "6299800204006", "Louis Cardin Fressia Body Mist 250ml", LC, "Women", "15.99", 1, "Body Mist", "250", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Fresh"], "fragrance": ["Floral", "Fresh"]},
     [LC, "Women", "Bath & Body", "Body Mist", "Fressia", "Floral", "Fresh"],
     ("Louis Cardin Fressia Body Mist 250ml | Women's Floral Mist",
      "Shop Louis Cardin Fressia Body Mist 250ml for women, a light, fresh floral body mist for an uplifting everyday spritz. Free UK delivery over £40."),
     "A light, fresh floral mist – an uplifting everyday spritz with a clean, pretty character.",
     "Louis Cardin Fressia Body Mist 250ml is a women's body mist with a fresh, floral character, made for a quick, uplifting spritz whenever you need it. "
     "Lighter than a perfume, it leaves a soft, airy veil of florals on the skin that feels clean and easy to wear. "
     "The generous 250ml bottle means you can mist it freely after a shower, before heading out or as a top-up through the day.",
     [MIST_HOW],
     [("Brand", LC), ("Product Name", "Fressia Body Mist"), ("Product Type", "Body fragrance mist"), ("Volume", "250ml / 8.5 fl oz"),
      ("Gender", "Women"), ("Fragrance Family", "Floral · Fresh"), ("Best For", "Everyday wear, spring and summer especially")],
     [("Light and uplifting", "a fresh floral spritz that lifts your mood."),
      ("Big 250ml bottle", "plenty to spray generously from head to toe."),
      ("Easy to reapply", "soft enough to top up whenever you like."),
      ("Affordable treat", "a pretty everyday mist that also makes a simple gift.")],
     [("What does Fressia Body Mist smell like?", "Fresh and floral – light, clean and pretty rather than heavy or sweet."),
      ("Is it like a perfume?", "It is lighter than a perfume, giving a soft veil of scent that you can reapply freely through the day."),
      ("When is the best time to use it?", "After a bath or shower, before going out, or as a quick refresh during the day – it is especially nice in spring and summer.")],
     "needs-review",
     "NEEDS REVIEW: no scent notes online. Qogita (GTIN 6299800204006, 'Fressia Body Mist 250ml Spray') confirms identity/size; Cosmetify ('Fressia Fragrance Body Mist 250ml', women's): 'floral and fresh', light, uplifting, everyday. "
     "No second source for notes (no Superdrug/TJ Hughes/Fragrantica page), so description kept general. Brand spelling 'Fressia' used by all retailers. Supplier gender Women kept.")

# ---------------------------------------------------------------- 6 Louis Cardin Illusion Deodorant Roll-On 50ml
roll("6299800201395", "Louis Cardin Illusion Deodorant Roll-On 50ml", "Men", "Illusion", ["Floral", "Woody", "Musky"],
     ("Louis Cardin Illusion Deodorant Roll-On 50ml | Men's Woody",
      "Shop Louis Cardin Illusion Deodorant Roll-On 50ml for men, a floral woody musk roll-on with orange, green notes, rose, cedar and musk. Free UK delivery."),
     "A clean, modern men's roll-on – fresh orange and green notes over a smooth floral heart and a cedar-musk finish.",
     "Louis Cardin Illusion Deodorant Roll-On 50ml is a men's deodorant carrying the floral-woody-musk scent of the Illusion fragrance. "
     "It opens fresh with orange and crisp green notes, then moves to a smooth heart of rose and lily of the valley. "
     "It settles into dry cedar and white musk, leaving a clean, understated scent that keeps you feeling fresh through the day.",
     [notes(("Top", "Orange, Green Notes"), ("Heart", "Rose, Lily of the Valley"), ("Base", "White Musk, Cedar"))],
     "Floral · Woody · Musky",
     [("Clean and modern", "fresh citrus and cedar make it easy to wear every day."),
      ("Keeps you fresh", "helps keep odours at bay from morning to evening."),
      ("Compact roll-on", "a 50ml size for the gym bag, desk drawer or travel."),
      ("Matches the fragrance", "wear it with Illusion Eau de Parfum for a layered scent.")],
     [("What does Illusion roll-on smell like?", "Fresh and clean: orange and green notes first, a smooth touch of rose and lily of the valley, then cedar and white musk."),
      ("Is it strong enough to wear on its own?", "It gives a light, clean scent – enough for everyday freshness, and it layers well with Illusion Eau de Parfum for more presence."),
      ("Is it an antiperspirant?", "It is sold as a deodorant to keep you fresh; it is not described as an antiperspirant.")],
     "done",
     "Notes agreed by TJ Hughes roll-on 50ml (for men; orange, green / rose, lily of the valley / white musk, cedar; 'floral woody musk'; apply to clean dry underarms, let dry) + ScentVerdict Illusion EDP (men; same). "
     "Superdrug (EAN 6299800201395) files the roll-on under women's – supplier gender Men kept (TJ Hughes + EDP sources say men). Rackhams/Oasis 2018 'citrus oceanic' Illusion EDP set differs – not used. Cosmetify: keeps odours at bay. Not called antiperspirant. "
     "Shopify has Illusion EDP (ACTIVE) – this is the roll-on.")

# ---------------------------------------------------------------- 7 Louis Cardin Illusion Deodorant Spray 200ml
spray("9922200199913", "Louis Cardin Illusion Deodorant Spray 200ml", "Men", "Illusion", ["Citrus", "Aquatic", "Floral"],
      ("Louis Cardin Illusion Deodorant Spray 200ml | Men's Citrus",
       "Shop Louis Cardin Illusion Deodorant Spray 200ml for men, a citrus aquatic body spray with bergamot, apple, pink pepper, rose and cedarwood."),
      "A bright, airy body spray – sparkling citrus and orchard fruits over a fresh floral heart and a clean cedar-musk base.",
      "Louis Cardin Illusion Deodorant Spray 200ml is a men's deodorant body spray with a fresh citrus-aquatic character. "
      "It bursts open with lemon, orange and bergamot alongside juicy peach, apple and plum, sharpened by pink pepper and green notes. "
      "A clean floral heart of rose, jasmine, lily of the valley, magnolia and freesia keeps it smooth, before cedarwood, white musk and ambergris give a fresh, lasting finish.",
      [notes(("Top", "Lemon, Orange, Bergamot, Peach, Apple, Plum, Pink Pepper, Green Notes"),
             ("Heart", "Rose, Jasmine, Lily of the Valley, Magnolia, Freesia"), ("Base", "Cedarwood, White Musk, Ambergris"))],
      "Citrus · Aquatic · Floral", "Daily use, day or night – spring, autumn and winter",
      [("Fresh from head to toe", "a generous body spray for underarms and body."),
       ("Bright and lively", "sparkling citrus and fruits wake up your morning routine."),
       ("Long-lasting freshness", "helps keep you feeling fresh through busy days."),
       ("Big 200ml can", "plenty of sprays for everyday use.")],
      [("What does Illusion deodorant spray smell like?", "Zesty and airy: citrus and crisp fruits with a hint of pink pepper, a light floral heart, then clean cedarwood and musk."),
       ("Can I use it all over the body?", "Yes – spray it onto clean, dry underarms and body from about 15cm for an all-over fresh scent."),
       ("Is it the same scent as the Illusion roll-on?", "Both are Louis Cardin Illusion, but retailers describe the spray as a citrus aquatic and the roll-on as a floral woody musk, so they wear a little differently.")],
      "done",
      "Notes agreed by Superdrug (EAN 9922200199913) + TJ Hughes ('Illusion Homme') + Oasis (SKU contains EAN; same notes). Family: TJ Hughes/Oasis 'citrus oceanic', Superdrug 'floral aqua'. Usage (15cm, clean dry underarms) = TJ Hughes + Oasis. "
      "Superdrug says 'for women'; TJ Hughes, Oasis + ScentVerdict say men – supplier gender Men kept. Shopify has Illusion EDP (ACTIVE) – this is the deodorant spray.")

# ---------------------------------------------------------------- 8 Louis Cardin Impression's Deodorant Spray 200ml (needs-review)
spray("9922200199951", "Louis Cardin Impression's Deodorant Spray 200ml", "Women", "Impression's", ["Floral", "Fruity"],
      ("Louis Cardin Impression's Deodorant Spray 200ml | Women's",
       "Shop Louis Cardin Impression's Deodorant Spray 200ml for women, a floral fruity body spray that dries quickly and keeps you fresh. Free UK delivery."),
      "A confident floral-fruity body spray – soft, sweet florals with a fresh, fruity lift.",
      "Louis Cardin Impression's Deodorant Spray 200ml is a women's deodorant body spray with a floral-fruity character, sharing its name with the Impression's fragrance. "
      "It sprays on with a fresh, fruity brightness and settles into soft, feminine florals, leaving a confident scent on the skin. "
      "The lightweight formula dries quickly without a sticky feel, making it easy to use every morning or on the go.",
      [],
      "Floral · Fruity", "Day and night – spring, autumn and winter",
      [("Confident and feminine", "a floral-fruity scent that feels bold but easy to wear."),
       ("Quick-drying", "a light spray with no sticky residue."),
       ("Fresh all day", "helps protect against odour from morning to evening."),
       ("Big 200ml can", "plenty for everyday use at home or at the gym.")],
      [("What does Impression's deodorant spray smell like?", "Floral and fruity – soft, feminine florals with a fresh, fruity lift."),
       ("Will it leave marks on clothes?", "It is described as quick-drying with no sticky residue. Let it dry before dressing for the best result."),
       ("Can I wear it with Impression's Eau de Parfum?", "Yes – it shares the Impression's name and floral-fruity style, so it pairs naturally with the perfume.")],
      "needs-review",
      "NEEDS REVIEW: no two sources agree on notes. Superdrug (EAN 9922200199951, 'Impression's', for women): floral fruity, 'sweet florals / woody spicy / fresh tangerine'. Glow Empire (EAN): bergamot, cardamom / lavender, geranium / amber, vetiver, musk. "
      "Oasis + Rackhams EDP: mandarin, strawberry / jasmine, rose / patchouli, musk; ScentVerdict + Parfumo EDP differ again. Kept general: 'floral fruity' (Superdrug, Oasis, Rackhams, Cosmetify). Quick-drying, no sticky residue = Glow Empire + Cosmetify. "
      "Supplier wrote 'Impression?s' – brand spelling Impression's. Supplier gender Women kept. Shopify has Impression's EDP (ACTIVE) – this is the deodorant spray.")

# ---------------------------------------------------------------- 9 Louis Cardin Lumination Deodorant Roll-On 50ml
roll("6299800201401", "Louis Cardin Lumination Deodorant Roll-On 50ml", "Men", "Lumination", ["Aromatic", "Fougere", "Fresh"],
     ("Louis Cardin Lumination Deodorant Roll-On 50ml | Men's Fresh",
      "Shop Louis Cardin Lumination Deodorant Roll-On 50ml for men, an aromatic fougère roll-on with bergamot, sea notes, patchouli, oakmoss and amber."),
     "A classic aromatic fougère roll-on – crisp bergamot and sea notes over earthy patchouli and an oakmoss-amber base.",
     "Louis Cardin Lumination Deodorant Roll-On 50ml is a men's deodorant with the aromatic fougère character of the Lumination fragrance. "
     "It opens with crisp bergamot, then a heart of fresh sea notes and earthy patchouli adds depth. "
     "Oakmoss, musk and amber give a classic, masculine finish that keeps you feeling fresh and put-together all day.",
     [notes(("Top", "Bergamot"), ("Heart", "Sea Notes, Patchouli"), ("Base", "Oakmoss, Musk, Amber"))],
     "Aromatic · Fougère · Fresh",
     [("Classic masculine scent", "a timeless fougère with a fresh marine twist."),
      ("All-day freshness", "helps keep odours at bay without a sticky feel."),
      ("Gym-bag friendly", "a compact 50ml roll-on that travels easily."),
      ("Matches the fragrance", "layer it with Lumination Eau de Parfum.")],
     [("What does Lumination roll-on smell like?", "Fresh and classic: crisp bergamot, a breezy sea-note and patchouli heart, then warm oakmoss, musk and amber."),
      ("What is a fougère scent?", "A traditional men's fragrance style built on fresh, herbal-mossy notes – here with bergamot and oakmoss and a marine touch."),
      ("Is it an antiperspirant?", "It is sold as a deodorant for long-lasting freshness; it is not described as an antiperspirant.")],
     "done",
     "Notes agreed by TJ Hughes roll-on 50ml (aromatic fougère for men; bergamot / patchouli, sea notes / oakmoss, musk, amber; apply to clean dry underarms, let dry) + ScentVerdict Lumination EDP (same). "
     "Superdrug: EAN 6299800201401 'Lumination for Men 50ml Deodorant Roll-On'. Cosmetify: long-lasting, no sticky residue. TJ Hughes Lumination EDP lists another set – not used. Not called antiperspirant. "
     "Shopify has Lumination EDP (ACTIVE) – this is the roll-on. Supplier gender Men kept.")

# ---------------------------------------------------------------- 10 Louis Cardin Pink Cloud Deodorant Roll-On 50ml (needs-review)
roll("6299800201319", "Louis Cardin Pink Cloud Deodorant Roll-On 50ml", "Women", "Pink Cloud", ["Fruity", "Gourmand"],
     ("Louis Cardin Pink Cloud Deodorant Roll-On 50ml | Women's",
      "Shop Louis Cardin Pink Cloud Deodorant Roll-On 50ml for women, a sweet fruity roll-on with strawberry, jasmine, caramel and patchouli. Free UK delivery."),
     "A sweet, fruity roll-on – juicy strawberry, soft jasmine and a touch of caramel over warm patchouli.",
     "Louis Cardin Pink Cloud Deodorant Roll-On 50ml is a women's deodorant carrying the sweet, fruity character of the Pink Cloud fragrance. "
     "It opens with juicy strawberry, then a soft heart of jasmine and caramel gives it a playful, gourmand touch. "
     "A warm patchouli base rounds it off, while the light, non-sticky roll-on keeps you feeling fresh through the day.",
     [notes(("Top", "Strawberry"), ("Heart", "Jasmine, Caramel"), ("Base", "Patchouli"))],
     "Fruity · Sweet · Gourmand",
     [("Sweet and playful", "strawberry and caramel give it a fun, feel-good scent."),
      ("Light and non-sticky", "fresh protection that does not feel heavy."),
      ("Handbag size", "a compact 50ml roll-on for work, the gym and travel."),
      ("Pairs with the fragrance", "layer it with Pink Cloud Eau de Parfum.")],
     [("What does Pink Cloud roll-on smell like?", "Sweet and fruity: juicy strawberry with soft jasmine and a hint of caramel, warmed by patchouli."),
      ("Is it too sweet for everyday use?", "It is sweet but light, so it works well every day – especially if you enjoy fruity, gourmand scents."),
      ("Is it an antiperspirant?", "It is sold as a deodorant for long-lasting freshness; it is not described as an antiperspirant.")],
     "needs-review",
     "NEEDS REVIEW: no roll-on page lists notes – notes from Pink Cloud EDP sources. ScentVerdict EDP (women, gourmand): strawberry / caramel, heliotrope, jasmine / patchouli; Anabis EDP (untiered): strawberry, jasmine, caramel, raspberry, patchouli, musk, ylang-ylang; "
     "Superdrug + McGrocer EDP: jasmine, patchouli, strawberry, 'sweet fruity'. Shown: notes 2+ sources agree on (tiers from ScentVerdict). Rackhams lists another set – not used. Roll-on identity: Qogita GTIN 6299800201319 + Cosmetify 50ml (odour protection, non-sticky). "
     "Not called antiperspirant. Shopify has Pink Cloud EDP + Deodorant Body Spray (ACTIVE) – this is the roll-on. Supplier gender Women kept.")

write_outputs()
