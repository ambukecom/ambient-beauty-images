import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
JG = "Jenny Glow"
SG = " Jenny Glow is a fragrance house from Sterling Perfumes (UAE)."

# 1 JPG Classique Shower Gel (Bath & Body)
t = "Jean Paul Gaultier Classique Shower Gel 200ml"
add(cat_name="Bath & Body", bc="8435415011402", title=t, vendor="Jean Paul Gaultier", type="Bath & Body", gender="Women",
    cat=TAXON["body-wash"], price="29.49", cmp="38.99", qty=5, form="Shower Gel", size="200", unit="ml", gpc=GPC["body-wash"],
    tags=["Jean Paul Gaultier", "Women", "Bath & Body", "Shower Gel", "Classique", "Perfumed", "Vanilla", "Floral"],
    seo=(t, f"{t}: the iconic Classique scent in a perfumed shower gel." + FREE),
    mf={"age-group": ["Adults"], "product-form": ["Gel"], "fragrance": ["Floral", "Vanilla"]},
    desc=body("Wrap yourself in Classique from the very first moment of your day.",
      f"{t} carries the famous floral, oriental Classique fragrance into your shower. The gel texture lathers into a soft foam that cleanses gently and leaves skin delicately scented with Classique's warm vanilla signature.",
      [("Scent", "<p>The floral, oriental Classique fragrance with a warm vanilla signature.</p>"),
       ("Suits", ul(["Women who love Jean Paul Gaultier Classique", "Layering under Classique fragrance or body lotion"])),
       ("How to use", ul(["Apply to damp skin in the shower and work into a lather", "Or pour a little under running water for a scented bath", "Rinse well; avoid contact with the eyes"])),
       ("Good to know", ul(["Gel texture that foams with water", "Part of the Jean Paul Gaultier Classique range"]))],
      [("Brand", "Jean Paul Gaultier"), ("Range", "Classique"), ("Type", "Perfumed shower gel"), ("Scent profile", "Floral · Oriental · Vanilla"), ("Size", "200ml")],
      ["The iconic Classique scent for the shower", "Lathers into a soft, cleansing foam", "Can be used in the bath too", "A lovely way to layer your Classique fragrance"],
      [("What does it smell like?", "It carries the floral, oriental Classique fragrance with a warm vanilla note."),
       ("Is it for women?", "Yes, it is part of the women's Classique range."),
       ("Can I use it in the bath?", "Yes, pour a little under running water for a scented bath.")]),
    note="Supplier form 'Bath & Shower Cream' is wrong: brand page (jeanpaulgaultier.com Classique Shower Gel 200ml) and Escentual describe a gel that foams. EAN 8435415011402 matched on Galaxus and Perfumes Club (200ml). Scent: vanilla + floral/oriental Classique (Escentual, Galaxus, Perfumes Club); no official note pyramid for the gel, so none shown. Bath use from Escentual. Listed under Bath & Body (supplier tab: Fragrance). Women." + AW)

# 2 Allure
t = "Jenny Glow Allure Eau de Parfum 100ml"
F("6294015181470", JG, t, "Women", "100", "33.49", "44.99", 5,
  [("Top", "Bergamot, Lavender"), ("Heart", "Jasmine, Cinnamon, Cashmeran"), ("Base", "Vanilla, Tobacco")],
  "Spicy · Woody · Tobacco", "Warm, spicy and quietly addictive.",
  f"{t} opens with bright bergamot and lavender, then warms through a heart of jasmine, cinnamon and soft cashmeran before settling on a smooth base of vanilla and tobacco.",
  ["A fresh bergamot and lavender opening", "A spiced heart of jasmine, cinnamon and cashmeran", "A cosy vanilla and tobacco finish", "Generous 100ml bottle"],
  "EAN 6294015181470 matched on Superdrug and Dolce.pl (EDP 100ml); Rackhams, Cosmetify, ScentVerdict agree. Pyramid agreed by Rackhams + ScentVerdict (Dolce/Superdrug list the same notes, untiered). No agreed family – described as spicy woody tobacco. Supplier gender Women kept; Superdrug, Dolce and ScentVerdict market it as unisex. Dolce calls it 'Bellis Collection Allure'." + AW,
  "bergamot and lavender over jasmine, cinnamon, vanilla and tobacco.", ["Spicy", "Woody"], ["Spicy", "Vanilla", "Jasmine", "Lavender"],
  name="Jenny Glow Allure", **PC)

# 3 Black Cedar
t = "Jenny Glow Black Cedar Eau de Parfum 80ml"
F("6294015115192", JG, t, "Unisex", "80", "21.99", "28.99", 5,
  [("Top", "Cumin"), ("Heart", "Juniper"), ("Base", "Black Cedarwood")],
  "Woody · Aromatic · Spicy", "Dark, dry and beautifully woody.",
  f"{t} is a smoky, woody scent for anyone. A warm spark of cumin opens into crisp, aromatic juniper, and it dries down to deep black cedarwood that lingers on the skin.",
  ["A warm, spicy cumin opening", "A crisp juniper heart", "A deep black cedarwood base", "Made to be worn by everyone"],
  "EAN 6294015115192 matched on Superdrug (EDP 80ml); Rackhams, McGrocer, ScentVerdict agree on EDP 80ml and the full pyramid. Woody aromatic family per Rackhams + ScentVerdict. Unisex (Superdrug, Rackhams)." + SG + AW,
  "cumin and juniper over black cedarwood.", ["Woody", "Aromatic", "Spicy"], ["Woody", "Spicy"],
  name="Jenny Glow Black Cedar", **PC)

# 4 Blanc Crystal Ball (needs-review: notes)
t = "Jenny Glow Blanc Crystal Ball Eau de Parfum 100ml"
F("6294015193572", JG, t, "Women", "100", "17.99", "24.99", 5, [],
  "Crystal Ball collection", "A pretty everyday scent from the Crystal Ball collection.",
  f"{t} is part of Jenny Glow's Crystal Ball collection, presented in a generous 100ml Eau de Parfum spray – an easy, affordable fragrance for everyday wear.",
  ["Part of the Jenny Glow Crystal Ball collection", "Eau de Parfum strength", "Generous 100ml bottle", "Great value"],
  "NEEDS REVIEW: scent notes not confirmed – only Morele gives notes (top bitter orange, lavender; heart jasmine; aromatic citrus floral), no second source, so no pyramid shown. EAN 6294015193572 matched on Morele and Bilan (100ml); The Beauty Store and Otto.de agree on name/EDP/100ml. Women (Morele, Bilan, Otto). Please add notes from the box if available." + AW,
  "Jenny Glow Crystal Ball collection, 100ml spray.", [], [], name="Jenny Glow Blanc Crystal Ball", status="needs-review", **PC)

# 5 Coeur
t = "Jenny Glow Coeur Eau de Parfum 80ml"
F("6294015182644", JG, t, "Unisex", "80", "29.49", "38.99", 5,
  [("Top", "Lavender, Apple"), ("Heart", "Rose, Rosewood"), ("Base", "Agarwood, Sandalwood, Cedarwood, Vanilla")],
  "Floral · Woody", "Soft florals with a rich, woody heart.",
  f"{t} opens with lavender and crisp apple, blooms into rose and rosewood, and settles on a warm base of agarwood (oud), sandalwood, cedarwood and vanilla – a floral woody scent for anyone.",
  ["A fresh lavender and apple opening", "A rose and rosewood heart", "A rich oud, sandalwood and vanilla base", "Made to be worn by everyone"],
  "EAN 6294015182644 matched on Jomashop (2.7oz) and eBay (80ml); Rackhams, FilledWithBarakah, McGrocer agree on EDP 80ml. Pyramid agreed by Rackhams + FilledWithBarakah (McGrocer confirms sandalwood, vanilla). Floral-woody per Rackhams. Unisex (Rackhams, Jomashop)." + SG + AW,
  "lavender and apple over rose, oud, sandalwood and vanilla.", ["Floral", "Woody"], ["Rose", "Lavender", "Woody", "Sandalwood", "Vanilla"],
  name="Jenny Glow Coeur", **PC)

# 6 Cologne
t = "Jenny Glow Cologne Eau de Parfum 80ml"
F("6294015115970", JG, t, "Unisex", "80", "21.99", "28.99", 2,
  [("Top", "Bergamot, Grapefruit, Tangerine"), ("Heart", "Lavender, Basil, Nutmeg"), ("Base", "Patchouli, Musk, Vanilla")],
  "Citrus · Aromatic · Spicy", "Fresh citrus with an aromatic, gently spiced heart.",
  f"{t} is a bright, fresh scent for anyone. Bergamot, grapefruit and tangerine open with sparkle, lavender, basil and nutmeg add an aromatic, gently spicy heart, and patchouli, musk and vanilla give it a soft, warm finish.",
  ["A sparkling bergamot, grapefruit and tangerine opening", "An aromatic lavender, basil and nutmeg heart", "A soft patchouli, musk and vanilla base", "Easy to wear, day or night"],
  "'Cologne' is the fragrance name; it is an Eau de Parfum. EAN 6294015115970 matched on Bjutip (80ml); McGrocer, FilledWithBarakah, MyDrxm agree on EDP 80ml and the full pyramid. Citrus/spicy per Bjutip + MyDrxm. Unisex (Bjutip, MyDrxm; Cosmetify files under men's)." + SG + AW,
  "bergamot and grapefruit over lavender, basil, patchouli and vanilla.", ["Citrus", "Aromatic", "Spicy"], ["Citrus", "Lavender", "Spicy", "Vanilla"],
  name="Jenny Glow Cologne", **PC)

# 7 Couture Crystal Ball (needs-review: notes)
t = "Jenny Glow Couture Crystal Ball Eau de Parfum 100ml"
F("6294015193596", JG, t, "Women", "100", "17.99", "23.99", 5, [],
  "Citrus · Woody · Spicy", "Citrusy, woody and softly spiced.",
  f"{t} is part of Jenny Glow's Crystal Ball collection: a citrus, woody and spicy Eau de Parfum in a generous 100ml spray.",
  ["Citrus, woody and spicy character", "Part of the Jenny Glow Crystal Ball collection", "Eau de Parfum strength", "Generous 100ml bottle"],
  "NEEDS REVIEW: no source gives a scent pyramid – only accords citrus/woody/spicy (Morele + Cosmetify), so no pyramid shown. EAN 6294015193596 matched on Morele (100ml); Cosmetify, The Beauty Store agree on EDP 100ml. Supplier gender Women kept (Cosmetify women's; Morele unisex). Please add notes from the box if available." + AW,
  "a citrus, woody and spicy scent.", ["Citrus", "Woody", "Spicy"], ["Citrus", "Woody", "Spicy"],
  name="Jenny Glow Couture Crystal Ball", status="needs-review", **PC)

# 8 Eclat Crystal Ball (needs-review: EAN + notes)
t = "Jenny Glow Eclat Crystal Ball Eau de Parfum 100ml"
F("6294015193602", JG, t, "Women", "100", "17.99", "23.99", 5, [],
  "Crystal Ball collection", "A pretty everyday scent from the Crystal Ball collection.",
  f"{t} is part of Jenny Glow's Crystal Ball collection, presented in a generous 100ml Eau de Parfum spray – an easy, affordable fragrance for everyday wear.",
  ["Part of the Jenny Glow Crystal Ball collection", "Eau de Parfum strength", "Generous 100ml bottle", "Great value"],
  "NEEDS REVIEW: EAN 6294015193602 not shown on any readable page (a Qogita search title matched it). Name/EDP/100ml agreed by Cosmetify + The Beauty Store. Notes only on Cosmetify (red currant, bergamot / peony, violet leaf, jasmine / almond praline, vanilla, cedarwood, musk) – single source, so no pyramid shown. Women (Cosmetify). Please check the box." + AW,
  "Jenny Glow Crystal Ball collection, 100ml spray.", [], [], name="Jenny Glow Eclat Crystal Ball", status="needs-review", **PC)

# 9 Etoile 100ml (needs-review: conflicting notes)
t = "Jenny Glow Etoile Eau de Parfum 100ml"
F("6294015181500", JG, t, "Women", "100", "33.49", "43.99", 5, [],
  "Bergamot · Patchouli", "A radiant Jenny Glow signature.",
  f"{t} is a generous 100ml Eau de Parfum from Jenny Glow, with a bright bergamot opening and a warm, patchouli-rich character.",
  ["A bright bergamot opening", "Warm patchouli character", "Eau de Parfum strength", "Generous 100ml bottle"],
  "NEEDS REVIEW: two different pyramids circulate under 'Etoile'. Superdrug (EAN page), Rackhams, FilledWithBarakah, McGrocer: bergamot, pineapple / blackcurrant / vetiver, patchouli, cedarwood. Nufaar, Ferwer (as 'Bellis Collection Etoille' 100ml, 2025): bergamot, passion fruit / cinnamon, leather, rose / caramel, tonka, sandalwood. This EAN is also listed as 'Bellis Collection Etoille' (Yorkshire.com, MPN JNYGLW-81500). Only bergamot + patchouli are common, so no pyramid shown. EAN matched on Superdrug + DocMorris (100ml). Supplier gender Women kept; Superdrug/DocMorris market it unisex. Please check the box notes." + AW,
  "bright bergamot with a warm patchouli character.", [], [], name="Jenny Glow Etoile", status="needs-review", **PC)

# 10 Etoile 80ml (needs-review: conflicting notes; Pyramid A shown)
t = "Jenny Glow Etoile Eau de Parfum 80ml"
F("6294015182651", JG, t, "Unisex", "80", "29.49", "40.99", 5,
  [("Top", "Bergamot, Pineapple"), ("Heart", "Blackcurrant"), ("Base", "Vetiver, Patchouli")],
  "Fruity · Woody", "Juicy fruit over a smooth, woody base.",
  f"{t} opens with bright bergamot and juicy pineapple, moves into a heart of blackcurrant, and settles on an earthy base of vetiver and patchouli – a fruity woody scent for anyone.",
  ["A juicy bergamot and pineapple opening", "A blackcurrant heart", "An earthy vetiver and patchouli base", "Made to be worn by everyone"],
  "NEEDS REVIEW: pyramid shown is the one on Superdrug's EAN page + Rackhams 80ml + FilledWithBarakah 80ml (cedarwood left out – tier disagrees); ScentVerdict and BestBuy.ca give a different gourmand pyramid for 80ml. EAN 6294015182651 matched on Superdrug, Jomashop, Qudo.ro (80ml). Unisex (Superdrug, Jomashop). Please check the box notes." + SG + AW,
  "bergamot and pineapple over blackcurrant, vetiver and patchouli.", ["Fruity", "Woody"], ["Fruity", "Citrus", "Woody"],
  name="Jenny Glow Etoile", status="needs-review", **PC)

write_outputs()
