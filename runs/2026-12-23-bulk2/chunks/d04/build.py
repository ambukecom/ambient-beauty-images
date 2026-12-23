import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d04"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 1 Brut Original Aftershave 100ml (splash)
t = "Brut Original Aftershave Lotion 100ml"
add(cat_name="Fragrances", bc="3014230021237", title=t, vendor="Brut", type=TYPE["Men"], gender="Men", cat=TAXON["aftershave"],
    price="14.99", cmp=None, qty=1, tags=["Brut", "Men", "Aftershave"],
    seo=("Brut Original Aftershave Lotion 100ml – Men's Aromatic Fougère",
         "Shop Brut Original Aftershave Lotion 100ml for men. The classic aromatic fougère with lavender, anise, geranium and oakmoss. Free UK delivery over £40."),
    form="Aftershave Lotion (Splash)", size="100", unit="ml", gpc=GPC["fragrance"], status="done",
    mf={"product-form": ["Liquid"]},
    note="EAN 3014230021237 = Galaxus CH (Brut Original Aftershave Lotion 100ml, woody-spicy). Splash 100ml glass bottle = The Razor Company + eBay UK ('BRUT 100ml Original Aftershave'); Superdrug lists Brut After Shave 100ml. "
         "Notes = The Razor Company (aftershave splash) + Notino UK (Brut Original EDT) – full agreement; Bespoke Unit pyramid partly differs (ignored). Fougère = Notino + Bespoke Unit. "
         "Contains alcohol denat. and menthol = The Razor Company INCI (not stated in listing beyond 'cooling'). Launch year (1964, Bespoke Unit only) left out. Men = supplier + all sources." + AW,
    desc=std_body(
        "The unmistakable Brut signature in a classic splash – aromatic lavender and anise over geranium, sandalwood and mossy oakmoss.",
        "Brut Original Aftershave Lotion is a 100ml splash-on aftershave for men carrying the original Brut scent, a long-standing men's classic. "
        "It opens bright and aromatic, with lavender, anise, basil and bergamot lifted by lemon and a touch of orange blossom. "
        "A warm floral heart of jasmine, geranium and ylang-ylang follows, giving the scent its familiar smooth, clean character. "
        "It settles into a powdery, mossy base of sandalwood, vetiver, patchouli, oakmoss, tonka bean, vanilla and musk – the 'original' Brut finish so many people recognise straight away.",
        [notes(("Top", "Lavender, Anise, Basil, Bergamot, Lemon, Orange Blossom"), ("Heart", "Jasmine, Geranium, Ylang-Ylang"),
               ("Base", "Sandalwood, Vetiver, Patchouli, Oakmoss, Tonka Bean, Vanilla, Musk")),
         how("After shaving, pour a small amount into your palms.", "Pat gently over the face and neck.", "Avoid the eye area and broken skin.")],
        [("Brand", "Brut"), ("Product Name", "Original Aftershave Lotion"), ("Concentration", "Aftershave lotion (splash)"),
         ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fougère"),
         ("Best For", "The daily shave and everyday wear; all year round")],
        [("A true classic", "the original Brut scent – aromatic, warm and instantly recognisable."),
         ("Fresh finish to a shave", "a cooling splash that leaves the face feeling refreshed."),
         ("Great value", "a generous 100ml bottle at an easy everyday price."),
         ("Nostalgic gift", "an easy present for anyone who has worn Brut for years.")],
        [("What does Brut Original Aftershave smell like?", "Aromatic and slightly sweet: lavender and anise up front, a soft floral middle of geranium and jasmine, then a warm, mossy, powdery base of sandalwood, oakmoss and tonka."),
         ("Is this a splash or a spray?", "It is a splash-on aftershave lotion – you pour a little into your hands and pat it onto the skin after shaving."),
         ("Will it sting after shaving?", "It is an alcohol-based aftershave, so you may feel a brief tingle on freshly shaved skin. Avoid applying it to cuts or irritated areas.")]))

# ---------------------------------------------------------------- 2 Bujairami Honcho EDP 100ml (needs-review: notes single source)
frag(bc="9362014005565", vendor="Bujairami", title="Bujairami Honcho Eau de Parfum 100ml", gender="Men", size="100", price="39.49", qty=1,
     pyr=[], family="Spicy · Aromatic · Woody", best_for="The office, evenings and casual wear – autumn and winter especially",
     hook="A confident, spicy-aromatic men's scent that moves from a fresh opening to a warm, woody and musky dry-down.",
     opening="Bujairami Honcho Eau de Parfum 100ml is a men's fragrance from Bujairami, built for a bold, self-assured presence. "
             "It opens fresh and aromatic, then turns warmer as spices come through in the heart. "
             "The dry-down is smooth and woody, with an ambery, musky warmth that keeps it grown-up and easy to wear. "
             "The name 'Honcho' – the one in charge – suits its direct, energetic character: nothing fussy, just a clean spicy-woody signature. "
             "As an eau de parfum, it is made to last well through the day.",
     love=[("Direct and confident", "a no-nonsense spicy-woody scent that feels self-assured without being heavy."),
           ("Day to night", "versatile enough for the office, a casual day out or an evening."),
           ("Generous 100ml", "a big bottle for anyone who likes to wear a signature every day."),
           ("Easy gift", "a modern men's fragrance at an accessible price.")],
     faqs=[("What does Bujairami Honcho smell like?", "Fresh and aromatic at first, then warm and spicy, settling into a smooth woody, ambery and musky base."),
           ("Is Honcho suitable for the office?", "Yes. Its clean spicy-woody style is polished enough for work, and it also has enough warmth for evenings."),
           ("Is it a men's fragrance?", "Yes, Honcho is made for men, though anyone who enjoys spicy, woody scents can wear it.")],
     note="NEEDS REVIEW: notes pyramid not confirmed by 2 sources – Arabic Parfums lists red pepper / lavender / sandalwood (and 'reminiscent of Boss The Scent Elixir'); Cosmetify gives only accords (woody, fresh, spicy, musk; fresh aromatic opening, spiced heart, woods/amber/musk dry-down). "
          "Listing kept general: spicy-aromatic-woody = Arabic Parfums + Cosmetify. 100ml EDP for men = Arabic Parfums + Cosmetify. EAN 9362014005565 not found online. Men = supplier + both sources. Longevity in general terms only.",
     seo_t="Bujairami Honcho Eau de Parfum 100ml – Men's Spicy Woody",
     seo_d="Shop Bujairami Honcho Eau de Parfum 100ml for men. A confident spicy, aromatic and woody fragrance with a warm amber and musk dry-down for day or night.",
     of=["Spicy", "Aromatic", "Woody"], fr=["Spicy", "Woody"], pname="Honcho Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 3 Bujairami Madness EDP 100ml (needs-review: notes single source, gender)
frag(bc="9362014000461", vendor="Bujairami", title="Bujairami Madness Eau de Parfum 100ml", gender="Unisex", size="100", price="39.49", qty=1,
     pyr=[], family="Woody · Oriental", best_for="Evenings, nights out and special occasions – autumn and winter",
     hook="A dark, bold and untamed eau de parfum with a smoky, resinous warmth made for nights out.",
     opening="Bujairami Madness Eau de Parfum 100ml is a unisex fragrance from Bujairami with an intense, attention-grabbing character. "
             "It opens with a lively burst before deepening into warm spice and aromatic accords. "
             "As it develops it becomes darker and more resinous, drying down on woods, amber and musk. "
             "The name 'Madness' fits its unrestrained style – this is a scent for those who want to be noticed rather than one that sits quietly in the background. "
             "As an eau de parfum, it has the depth and presence for a long evening.",
     love=[("Bold and different", "a dark, intense style for anyone bored of safe, fresh scents."),
           ("Made for the evening", "its smoky, resinous warmth comes alive at night and in cooler weather."),
           ("Unisex appeal", "rich and deep without being traditionally masculine or feminine."),
           ("Statement gift", "a striking choice for someone who loves strong, characterful perfumes.")],
     faqs=[("What does Bujairami Madness smell like?", "Dark and bold: a lively opening that turns spicy and aromatic, then settles into a smoky, resinous base of woods, amber and musk."),
           ("Is Madness the same as Madness Extreme?", "No. Bujairami also makes Madness Extreme, a separate fragrance. This listing is for the original Madness Eau de Parfum."),
           ("When is the best time to wear it?", "It suits evenings, nights out and special occasions, especially in autumn and winter when richer scents feel at their best.")],
     note="NEEDS REVIEW: notes not confirmed by 2 sources – FilledWithBarakah lists agarwood (oud), incense, rose, raspberry, birch, saffron, benzoin, amberwood, geranium; Cosmetify gives only accords (fresh, spicy, aromatic, woods, amber, musk); FragranceNet gives 'dark, bold, untamed' + reviewer impressions only (rose, raspberry, leather, oud). Listing kept general. "
          "GENDER: supplier says Unisex (kept), but Cosmetify and FragranceNet market it for men – please check the box. 100ml EDP = Cosmetify + FragranceNet + FilledWithBarakah. Separate 'Madness Extreme' exists (FragranceNet). EAN 9362014000461 not found online. Family Woody/Oriental chosen from the general descriptions – check.",
     seo_t="Bujairami Madness Eau de Parfum 100ml – Unisex Woody Oriental",
     seo_d="Shop Bujairami Madness Eau de Parfum 100ml, a unisex fragrance. A dark, bold and smoky evening scent with warm spice, rich woods, amber and musk.",
     of=["Woody", "Oriental"], fr=["Woody", "Spicy"], pname="Madness Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 4 Bvlgari Man In Black EDP 100ml + 15ml gift set
frag(bc="0783320411915", vendor="Bvlgari", title="Bvlgari Man In Black Eau de Parfum 100ml Gift Set with 15ml Eau de Parfum", gender="Men", size="100", price="80.99", qty=5,
     pyr=[("Top", "Rum, Tobacco, Spices"), ("Heart", "Tuberose, Leather, Iris"), ("Base", "Guaiac Wood, Benzoin, Tonka Bean")],
     family="Spicy · Leather · Woody · Oriental", best_for="Evenings, dates and special occasions – autumn and winter especially",
     hook="A smouldering, sensual evening scent – warm rum and spice over a leathery iris heart and a rich tonka-benzoin base.",
     opening="The Bvlgari Man In Black Eau de Parfum Gift Set pairs a 100ml Eau de Parfum for men with a 15ml travel-size spray of the same scent. "
             "Part of the Bvlgari Man collection created by Master Perfumer Alberto Morillas, Man In Black opens with warm rum, tobacco and spices. "
             "The heart is unexpectedly floral for a men's scent, with tuberose and iris wrapped in soft leather. "
             "It dries down on guaiac wood, benzoin and tonka bean – and that is where the 'In Black' shows: a dark, ambery, almost smoky warmth that makes it a natural evening fragrance.",
     love=[("Two sizes in one box", "a full 100ml bottle for home and a 15ml spray for your bag, gym kit or travels."),
           ("Seductive and different", "rum, leather and tuberose give it a character unlike typical fresh men's scents."),
           ("Evening ready", "its warm, ambery depth is made for dinners, dates and colder nights."),
           ("A luxury gift", "beautifully boxed and ready to give for birthdays or Christmas.")],
     faqs=[("What is in the Bvlgari Man In Black gift set?", "A 100ml Bvlgari Man In Black Eau de Parfum spray and a 15ml Bvlgari Man In Black Eau de Parfum travel spray."),
           ("Is Man In Black a summer or winter fragrance?", "It is at its best in autumn and winter and in the evening, when its warm rum, spice and leather notes can really develop."),
           ("How is it different from Bvlgari Man Wood Essence?", "Man Wood Essence is a fresh, natural woody scent, while Man In Black is warmer, spicier and more sensual, with rum, leather and tuberose.")],
     note="EAN 0783320411915 = Superdrug (Bvlgari Man In Black Gift Set 100ml EDP + 15ml EDP); 100ml + 15ml EDP = Superdrug x2 listings (+ Lookfantastic 'Man in Black Xmas Set' title). Stockfile also lists 0783320422317, 0783320423437, 0783320426919, 0783320427718 (other years' sets – not found in store). "
          "Notes = Harrods (top rum, tobacco, spices / heart tuberose, leather, iris / base guaiac wood, benzoin, tonka) + Parfumo (same, spices not in top) + Superdrug set text (rum, spices, tobacco, leather, iris, tonka, benzoin). "
          "Alberto Morillas = Bulgari.com (Bvlgari Man collection). Spicy/woody/leather/oriental = Parfumo + Harrods ('neo-oriental'). Year 2014 only on Parfumo – left out. Men = supplier + sources.",
     seo_t="Bvlgari Man In Black EDP 100ml + 15ml Gift Set – Men's Spicy Leather",
     seo_d="Shop the Bvlgari Man In Black gift set: 100ml and 15ml Eau de Parfum. A warm, spicy leather scent with rum, iris and tonka. Free UK delivery over £40.",
     of=["Spicy", "Leather", "Woody", "Oriental"], fr=["Spicy", "Woody"], pname="Man In Black Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz Eau de Parfum + 15ml / 0.5 fl oz Eau de Parfum",
     extra_blocks=[("What's Inside", ul(["Bvlgari Man In Black Eau de Parfum spray, 100ml", "Bvlgari Man In Black Eau de Parfum travel spray, 15ml"]))])

# ---------------------------------------------------------------- 5 Carolina Herrera 212 Men EDT 100ml
frag(bc="8411061043868", vendor="Carolina Herrera", title="Carolina Herrera 212 Men Eau de Toilette 100ml", gender="Men", size="100", price="64.49", qty=5,
     pyr=[("Top", "Green Notes, Bergamot, Grapefruit, Lavender, Petitgrain"), ("Heart", "Ginger, Gardenia, Violet, Sage"),
          ("Base", "Sandalwood, Guaiac Wood, Incense, Musk, Vetiver, Labdanum")],
     family="Woody · Floral · Musk", best_for="Everyday wear, the office and city weekends – all year round",
     hook="A clean, cosmopolitan classic – crisp green citrus, a spicy ginger and gardenia heart, and a smooth sandalwood and musk finish.",
     opening="Carolina Herrera 212 Men Eau de Toilette 100ml is the original 212 fragrance for men, launched in 1999 and inspired by the energy of New York City. "
             "Created by Alberto Morillas, Rosendo Mateu and Ann Gottlieb, it opens fresh and green with bergamot, grapefruit, lavender and petitgrain. "
             "The heart brings a cool, spicy contrast of ginger and sage with soft gardenia and violet. "
             "It dries down on sandalwood, guaiac wood, incense and musk, with vetiver and labdanum adding a gentle, polished warmth that keeps it easy to wear from morning to night.",
     love=[("The original 212", "the scent that started the 212 family – urban, fresh and timeless."),
           ("Effortlessly versatile", "clean enough for the office, smooth enough for evenings out."),
           ("Generous 100ml", "a large bottle for anyone who wears 212 Men as an everyday signature."),
           ("Safe-bet gift", "a crowd-pleasing classic for anyone who likes fresh, woody scents.")],
     faqs=[("What does 212 Men smell like?", "Fresh and green to start, with citrus and lavender, then a cool, spicy heart of ginger and gardenia, finishing on soft woods, incense and musk."),
           ("How is 212 Men different from 212 VIP Men or 212 Sexy Men?", "212 Men is the original 1999 fragrance – fresher and greener. 212 VIP Men and 212 Sexy Men are later, sweeter and warmer versions."),
           ("Can I wear it every day?", "Yes. Its clean, balanced character makes it an easy everyday fragrance for work and weekends, all year round.")],
     note="EAN 8411061043868 = Perfumes Club UK 212 Men EDT page (EAN listed among the 50/100/200ml codes; size per EAN not stated); stockfile also lists 8411061853160. 100ml = Boots + Lookfantastic + Well.co.uk. "
          "Notes = majority of Escentual, Well.co.uk, Perfumes Club, Boots: top green notes, bergamot, grapefruit, lavender, petitgrain (spices only 2 of 4 – left out); heart ginger, gardenia, violet, sage (Boots/Escentual add pepper – left out); base sandalwood, guaiac, incense, musk, vetiver, labdanum. "
          "1999 + Morillas/Mateu/Gottlieb = Perfumes Club + Well (Escentual: Gottlieb + Mateu). Woody floral musk = Well + Escentual + Perfumes Club. NYC inspiration = Perfumes Club + Well ('urban'). Men = supplier + sources.",
     seo_t="Carolina Herrera 212 Men Eau de Toilette 100ml – Men's Woody Floral",
     seo_d="Shop Carolina Herrera 212 Men Eau de Toilette 100ml. A fresh, timeless woody floral for men with bergamot, ginger, gardenia, sandalwood and musk.",
     of=["Woody", "Floral", "Musky"], fr=["Woody", "Floral"], pname="212 Men Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Cerruti 1881 Pour Homme Aftershave Lotion 100ml (splash)
t = "Cerruti 1881 Pour Homme Aftershave Lotion 100ml"
add(cat_name="Fragrances", bc="5050456522798", title=t, vendor="Cerruti", type=TYPE["Men"], gender="Men", cat=TAXON["aftershave"],
    price="30.99", cmp=None, qty=3, tags=["Cerruti", "Men", "Aftershave"],
    seo=("Cerruti 1881 Pour Homme Aftershave Lotion 100ml – Aromatic Woody",
         "Shop Cerruti 1881 Pour Homme Aftershave Lotion 100ml for men. A fresh, elegant aromatic woody scent with lavender, juniper, rose, oakmoss and sandalwood."),
    form="Aftershave Lotion (Splash)", size="100", unit="ml", gpc=GPC["fragrance"], status="done",
    mf={"product-form": ["Liquid"]},
    note="EAN 5050456522798 = Tendance Parfums (1881 Homme aftershave 100ml – number in product image file name, not labelled as EAN). 100ml aftershave lotion = Tendance + Galaxus CH (GTIN 688575003680, older code) + eBay UK ('Pour Homme After Shave Lotion 100ml'); splash = supplier + Latest Deals ('1881 Homme 100ml Aftershave Splash'). "
         "Notes = majority of Cerruti.com, Tendance Parfums, Osmoz: top bergamot, lavender, juniper, cypress; heart ylang-ylang, rose, blackcurrant, vetiver; base sandalwood, cedar, patchouli, oakmoss, musk (tier placement differs slightly between sources – majority used). "
         "Aromatic fougère / woody aromatic = Tendance + Osmoz. Soothes and revitalises skin = Galaxus. Year (1990, Osmoz only) left out. Men = supplier + sources." + AW,
    desc=std_body(
        "The refined, fresh signature of 1881 Pour Homme in an aftershave lotion – lavender and juniper over rose, blackcurrant and sandalwood.",
        "Cerruti 1881 Pour Homme Aftershave Lotion is a 100ml splash-style aftershave for men carrying the scent of Cerruti's classic 1881 Pour Homme, named after the year the house was founded. "
        "It opens crisp and aromatic with bergamot, lavender, juniper and cypress, giving an immediate Mediterranean freshness. "
        "The heart softens with ylang-ylang, rose and blackcurrant, grounded by a green touch of vetiver. "
        "It settles into a mossy, woody base of sandalwood, cedar, patchouli, oakmoss and musk, leaving freshly shaved skin feeling soothed with an understated, elegant trail.",
        [notes(("Top", "Bergamot, Lavender, Juniper, Cypress"), ("Heart", "Ylang-Ylang, Rose, Blackcurrant, Vetiver"),
               ("Base", "Sandalwood, Cedar, Patchouli, Oakmoss, Musk")),
         how("After shaving, pour a little into your palms.", "Pat gently onto the face and neck.", "Wear alone or before Cerruti 1881 Pour Homme Eau de Toilette.")],
        [("Brand", "Cerruti"), ("Product Name", "1881 Pour Homme Aftershave Lotion"), ("Concentration", "Aftershave lotion (splash)"),
         ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Woody · Fougère"),
         ("Best For", "The daily shave, the office and everyday wear; spring and summer especially")],
        [("Understated elegance", "a refined, fresh scent that never feels loud or overpowering."),
         ("Soothes after shaving", "refreshes and revitalises the skin as the last step of your shave."),
         ("Layers with the EDT", "lighter than the Eau de Toilette, so you can build the 1881 scent through the day."),
         ("Gentleman's gift", "a classic choice for anyone who already loves 1881 Pour Homme.")],
        [("What does 1881 Pour Homme Aftershave smell like?", "Fresh and aromatic at first with lavender, bergamot and juniper, then softly floral with rose and blackcurrant, finishing on calm, mossy woods and musk."),
         ("Is this the Eau de Toilette?", "No. This is the aftershave lotion – a lighter splash used after shaving. It shares the scent of 1881 Pour Homme Eau de Toilette and works well alongside it."),
         ("Is the 1881 Pour Homme scent suitable for work?", "Yes. Its clean, elegant and understated character makes it an excellent everyday and office choice.")]))

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
