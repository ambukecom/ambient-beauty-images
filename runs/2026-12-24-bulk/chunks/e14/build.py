import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e14"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

V = "Oscar de la Renta"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 1 Esprit d'Oscar EDP 100ml
frag(bc="0085715003515", vendor=V, title="Oscar de la Renta Esprit d'Oscar Eau de Parfum 100ml", gender="Women", size="100", price="29.99", qty=5,
     pyr=[("Top", "Lemon, Bergamot, Citron"), ("Heart", "Jasmine, Orange Blossom, Tuberose"), ("Base", "Heliotrope, Tonka Bean, Musk, Vetiver")],
     family="Floral · Oriental · Citrus", best_for="Daytime elegance, the office and spring or summer evenings",
     hook="A luminous, modern floriental – sparkling lemon and citron over orange blossom and tuberose, with a soft tonka and musk glow.",
     opening="Oscar de la Renta Esprit d'Oscar Eau de Parfum 100ml is a women's fragrance launched in 2011 as a fresh, contemporary reinterpretation of the house's 1977 signature, Oscar. "
             "It opens bright and zesty with lemon, bergamot and citron. "
             "The citrus soon gives way to a radiant white-floral heart of jasmine, orange blossom and tuberose. "
             "As it dries down, powdery heliotrope, creamy tonka bean, musk and a thread of vetiver add a smooth, softly oriental warmth that keeps the florals close to the skin. "
             "As an eau de parfum, it wears with more depth than a light splash and lingers well through the day.",
     love=[("The spirit of a classic", "it captures the floral elegance of the original Oscar in a lighter, brighter, more modern form."),
           ("Fresh yet feminine", "the citrus opening keeps the white flowers airy, so it never feels heavy or old-fashioned."),
           ("Generous 100ml", "a full-size bottle for anyone who wants an everyday signature scent."),
           ("Polished gift", "an easy, elegant choice for someone who loves refined white florals.")],
     faqs=[("How is Esprit d'Oscar different from the original Oscar?", "Esprit d'Oscar was created as a modern take on Oscar: it is fresher and more citrus-led at the start, with a cleaner white-floral heart and a soft tonka-musk base rather than the richer, spicier character of the 1977 original."),
           ("Is Esprit d'Oscar suitable for daytime?", "Yes. Its sparkling citrus opening and gentle floral heart make it comfortable for the office and daytime, while the warm base gives it enough presence for an evening out."),
           ("Does it smell strongly of tuberose?", "Tuberose is part of the heart, but it is balanced by jasmine and orange blossom and lifted by citrus, so it reads as a soft, rounded white floral rather than a heady tuberose scent.")],
     note="100ml EDP women = Look Incredible + TJ Hughes + Nahdi (all 100ml EDP). EAN 0085715003515 not found online (stockfile also lists 0085715573452); identity from supplier name + sizes. "
          "Notes = Look Incredible + TJ Hughes + Nahdi + ScentVerdict (lemon, bergamot, citron / jasmine, orange blossom, tuberose / heliotrope, tonka, musk, vetiver – heliotrope = LI + TJH + SV; iris, violet and ambergris only on TJH + SV, left out; origin words 'Sicilian/Egyptian/Amalfi' left out). "
          "Floral oriental = TJ Hughes + Nahdi + NST ('floriental'). 2011 launch + modern version of 1977 Oscar = NST + ScentVerdict. Women = supplier + sources.",
     seo_t="Oscar de la Renta Esprit d'Oscar Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Esprit d'Oscar 100ml Eau de Parfum for women. A fresh floriental with citrus, tuberose and tonka bean. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Citrus"], fr=["Floral", "Citrus", "Jasmine"], pname="Esprit d'Oscar Eau de Parfum")

# ---------------------------------------------------------------- 2 Extraordinary EDP 90ml
frag(bc="0085715561039", vendor=V, title="Oscar de la Renta Extraordinary Eau de Parfum 90ml", gender="Women", size="90", price="26.99", qty=5,
     pyr=[("Top", "Neroli, Cherry Blossom"), ("Heart", "Peony, Rose, Magnolia"), ("Base", "Vanilla Orchid, Amber, Blond Woods")],
     family="Floral · Woody · Amber", best_for="Special occasions, dinners and celebrations – spring and summer especially",
     hook="A radiant, romantic floral – sparkling neroli and cherry blossom opening onto peony and rose, softened by vanilla orchid and amber.",
     opening="Oscar de la Renta Extraordinary Eau de Parfum 90ml is a glamorous floral fragrance for women. "
             "It opens with luminous neroli and dewy cherry blossom for a fresh, glowing first impression. "
             "The heart is a lush bouquet of peony, rose and magnolia, full and feminine without being heavy. "
             "It dries down to a warm, smooth base of vanilla orchid, amber and blond woods, giving the flowers a soft, sensual finish – the kind of polished, celebratory glamour the name promises. "
             "As an eau de parfum, it has a lasting, elegant presence on the skin.",
     love=[("Made for occasions", "a glamorous floral that feels right for weddings, parties and evenings out."),
           ("Soft warmth beneath", "vanilla orchid, amber and blond woods round off the bouquet so it never feels sharp."),
           ("Couture-inspired", "a fragrance from a fashion house known for its romantic, feminine eveningwear."),
           ("Elegant gift", "a 90ml bottle that makes a generous present for someone who loves rose and peony.")],
     faqs=[("What does Oscar de la Renta Extraordinary smell like?", "Fresh and floral at first, with neroli and cherry blossom, then a full peony-rose-magnolia heart that settles into a creamy, warm vanilla-amber and soft woody finish."),
           ("Is Extraordinary the same as Extraordinary Pétale?", "No. Pétale is a separate flanker. This is the original Extraordinary Eau de Parfum."),
           ("Is it a heavy fragrance?", "Not really. It is an eau de parfum with good presence, but the bright neroli opening and airy florals keep it elegant rather than dense, so it can be worn in the day as well as at night.")],
     note="EDP 90ml women = Rackhams (90ml) + Macy's (3 oz) + MightyApe title. EAN 0085715561039 not found online; identity from supplier name + size. "
          "Notes = Macy's + Rackhams (neroli, cherry blossom / peony, rose, magnolia / vanilla orchid, amber, woods; Rackhams also lists citrus top); NST lists citrus, neroli, peony, rose, amber. "
          "Floral = Macy's + Rackhams; woody/amber from base notes. Launch year and perfumers left out (NST only). Women = supplier + sources.",
     seo_t="Oscar de la Renta Extraordinary Eau de Parfum 90ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Extraordinary 90ml Eau de Parfum for women. A radiant floral with neroli, peony, rose and vanilla orchid. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Vanilla"], pname="Extraordinary Eau de Parfum")

# ---------------------------------------------------------------- 3 Oscar EDT 100ml
OSCAR_PYR = [("Top", "Orange Blossom, Basil, Coriander, Peach, Gardenia"), ("Heart", "Ylang-Ylang, Jasmine, Tuberose, Rose, Orchid"),
             ("Base", "Opoponax, Patchouli, Sandalwood, Amber")]
frag(bc="0085715571007", vendor=V, title="Oscar de la Renta Oscar Eau de Toilette 100ml", gender="Women", size="100", price="33.99", qty=5,
     pyr=OSCAR_PYR, family="Floral · Oriental · Spicy", best_for="Elegant daywear, the office and dinners – all year round",
     hook="The house's original signature – orange blossom and basil, a heart of ylang-ylang and tuberose, and a warm opoponax and sandalwood base.",
     opening="Oscar de la Renta Oscar Eau de Toilette 100ml is the designer's very first fragrance for women, launched in 1977 and still a much-loved classic. "
             "It opens with orange blossom, aromatic basil and coriander, softened by peach and gardenia. "
             "The heart is a rich white-floral bouquet led by ylang-ylang, with jasmine, tuberose, rose and orchid. "
             "It settles on a warm, resinous base of opoponax, patchouli, sandalwood and amber that gives the flowers a gently spicy, oriental depth. "
             "As an eau de toilette, it is light enough to wear every day while keeping its classic character.",
     love=[("A true original", "the fragrance that started Oscar de la Renta's perfume story in 1977."),
           ("Spice and flowers", "aromatic herbs and resins give the floral bouquet a warm, grown-up sophistication."),
           ("Everyday elegance", "an eau de toilette that is easy to wear from morning meetings to dinner."),
           ("Gift with heritage", "a timeless present for anyone who loves classic, feminine perfumes.")],
     faqs=[("What does Oscar Eau de Toilette smell like?", "A classic floral oriental: a herbal, slightly spicy opening of orange blossom, basil and coriander, a lush ylang-ylang and white-flower heart, and a warm resinous base of opoponax, patchouli and sandalwood."),
           ("Is this the original Oscar fragrance?", "Yes. Oscar was Oscar de la Renta's first women's fragrance, introduced in 1977. Fragrances of this age are often adjusted over the years, so today's version may differ slightly from vintage bottles."),
           ("Is it suitable for younger wearers?", "It has a classic, sophisticated style, but anyone who enjoys rich white florals with a warm, spicy edge will appreciate it, whatever their age.")],
     note="EAN 0085715571007 = Superdrug (Oscar EDT 100ml) + TJ Hughes 100ml listing. Notes = majority of brand site (oscardelarenta.com 3.4oz EDT) + Parfumo + Superdrug (orange blossom, basil, coriander, peach, gardenia / ylang-ylang, jasmine, tuberose, rose, orchid / opoponax, patchouli, sandalwood, amber); Inter Parfums site gives a shorter, partly different pyramid. "
          "Floral oriental = Superdrug ('oriental floral') + Inter Parfums ('amber floral'); spicy = Parfumo + Superdrug. 1977 + first fragrance = Superdrug + brand site. Superdrug notes reformulation. Women = supplier + sources.",
     seo_t="Oscar de la Renta Oscar Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Oscar 100ml Eau de Toilette for women. The 1977 floral oriental with ylang-ylang, tuberose and amber. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Spicy"], fr=["Floral", "Jasmine", "Sandalwood"], pname="Oscar Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Oscar EDT 200ml
frag(bc="0085715571502", vendor=V, title="Oscar de la Renta Oscar Eau de Toilette 200ml", gender="Women", size="200", price="43.99", qty=5,
     pyr=[("Top", "Bergamot, Coriander, Basil, Peach"), ("Heart", "Tuberose, Ylang-Ylang, Jasmine"), ("Base", "Sandalwood, Amber")],
     family="Floral · Oriental", best_for="Everyday signature wear at work and at home – all year round",
     hook="The classic Oscar in a generous 200ml bottle – basil and peach, a creamy ylang-ylang and tuberose heart, and a soft sandalwood and amber finish.",
     opening="Oscar de la Renta Oscar Eau de Toilette 200ml is the large-format bottle of the designer's first women's fragrance, the 1977 classic, ideal for those who wear it every day. "
             "Its opening is fresh and gently aromatic, pairing bergamot, coriander and basil with a soft touch of peach. "
             "The heart blooms into a creamy white-floral accord of tuberose, ylang-ylang and jasmine – the bouquet the fragrance has long been known for. "
             "Sandalwood and amber then warm the drydown, leaving a smooth, slightly resinous trail. "
             "As an eau de toilette, it can be applied generously, and the 200ml size means you can do so for months.",
     love=[("Best-value size", "a 200ml bottle for devoted Oscar wearers who never want to run out."),
           ("Timeless character", "white flowers warmed by woods and amber, a style that has stayed popular for decades."),
           ("Light enough to spritz freely", "the eau de toilette strength suits daily, all-over use."),
           ("A dressing-table classic", "the large bottle looks generous and makes a statement gift.")],
     faqs=[("Is the 200ml the same fragrance as the 100ml Oscar?", "Yes. It is the same Oscar Eau de Toilette, simply in a larger bottle that works out better value for regular wearers."),
           ("How should I store such a large bottle?", "Keep it upright, closed and away from direct sunlight and heat, such as a sunny windowsill or a steamy bathroom, to help the fragrance stay fresh for longer."),
           ("What kind of scent is Oscar?", "A warm floral: herbal-fresh at the start, then a lush white-flower heart with ylang-ylang and tuberose, finishing on soft sandalwood and amber.")],
     note="EAN 0085715571502 = Superdrug (Oscar EDT 200ml spray) + Scentia FR (Oscar EDT 200ml). 200ml EDT also = OnBuy + allbeauty (6.7 oz). Notes = tiers where Scentia (EAN match) and brand site/Parfumo/Superdrug 100ml agree: bergamot (Scentia + Superdrug), coriander, basil, peach / tuberose, ylang-ylang, jasmine / sandalwood, amber; "
          "Scentia's oakmoss, frankincense, myrrh and iris left out (not on brand site). Pyramid deliberately trimmed vs 100ml listing. Floral = Superdrug 200ml ('classic floral') + Scentia ('floral chypre'); oriental = Superdrug 100ml + Inter Parfums ('amber floral'). Women = supplier + sources.",
     seo_t="Oscar de la Renta Oscar Eau de Toilette 200ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Oscar 200ml Eau de Toilette for women. A classic warm floral with basil, ylang-ylang, tuberose and amber. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Jasmine", "Sandalwood"], pname="Oscar Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Oscar Gift Set
frag(bc="0085715592750", vendor=V, title="Oscar de la Renta Oscar Eau de Toilette 100ml Gift Set", gender="Women", size="100", price="37.49", qty=5,
     pyr=[("Top", "Orange Blossom, Basil, Coriander, Peach, Gardenia"), ("Heart", "Ylang-Ylang, Jasmine, Tuberose, Rose, Orchid"), ("Base", "Opoponax, Patchouli, Sandalwood")],
     family="Floral · Oriental · Spicy", best_for="Birthday, Christmas and Mother's Day gifting – and everyday wear all year round",
     hook="The classic Oscar, gift-boxed three ways – a full-size eau de toilette, a 15ml travel spray and a matching body lotion with ylang-ylang and tuberose.",
     opening="The Oscar de la Renta Oscar Eau de Toilette 100ml Gift Set for women brings together a 100ml Oscar Eau de Toilette spray, a 15ml travel-size spray and a 100ml body lotion in a gift box. "
             "Oscar, the designer's first fragrance from 1977, opens with orange blossom, basil and coriander softened by peach and gardenia. "
             "Its heart unfolds into ylang-ylang, jasmine, tuberose, rose and orchid, before a warm base of opoponax, patchouli and sandalwood. "
             "Smoothing on the body lotion first and then spraying the eau de toilette lets you layer the scent for a softer, longer-lasting veil, while the 15ml spray keeps it close at hand when you are out.",
     extra_blocks=[("What's Inside", ul(["Oscar de la Renta Oscar Eau de Toilette spray, 100ml",
                                         "Oscar de la Renta Oscar Eau de Toilette travel spray, 15ml",
                                         "Oscar de la Renta Oscar body lotion, 100ml"]))],
     love=[("Three ways to wear it", "home bottle, handbag spray and body lotion, all in the same signature scent."),
           ("Layer for longevity", "applying the lotion first helps the fragrance feel seamless and last on the skin."),
           ("Travel-ready", "the 15ml spray slips easily into a bag or travel kit."),
           ("Gift-boxed", "ready to give, with no wrapping dilemmas.")],
     faqs=[("What is in the Oscar gift set?", "A 100ml Oscar Eau de Toilette spray, a 15ml Oscar Eau de Toilette travel spray and a 100ml Oscar body lotion."),
           ("Is the body lotion scented with Oscar?", "Yes. It carries the same Oscar fragrance, so it can be worn alone for a soft hint of scent or layered under the eau de toilette."),
           ("Can I take the 15ml spray on a flight?", "At 15ml it is well under the usual 100ml limit for liquids in hand luggage, though it is always worth checking your airline's and airport's current rules.")],
     note="Contents 100ml EDT + 15ml EDT + 100ml body lotion = Flannels (Oscar EDT set 100ml, code 417586) + makeup.uk (product 810384); matches supplier name. EAN 0085715592750 not found online. "
          "FragranceNet set with 1 oz spray is a different set. Notes = brand site + Parfumo + Superdrug + makeup.uk set page (same Oscar pyramid; amber left out of base here for brevity). 1977 = Superdrug + brand site ('first perfume'). Women = supplier + sources.",
     seo_t="Oscar de la Renta Oscar Eau de Toilette 100ml Gift Set – Women's",
     seo_d="Shop the Oscar de la Renta Oscar gift set for women: 100ml Eau de Toilette, 15ml travel spray and 100ml body lotion. A classic floral, ready to give.",
     of=["Floral", "Oriental", "Spicy"], fr=["Floral", "Jasmine"], pname="Oscar Eau de Toilette Gift Set",
     volume="100ml / 3.4 fl oz Eau de Toilette + 15ml Eau de Toilette + 100ml Body Lotion", **EDT)

# ---------------------------------------------------------------- 6 Pour Lui EDT 90ml
frag(bc="0085715593009", vendor=V, title="Oscar de la Renta Pour Lui Eau de Toilette 90ml", gender="Men", size="90", price="27.49", qty=1,
     pyr=[("Top", "Lavender, Basil, Sage, Bergamot"), ("Heart", "Cinnamon, Carnation, Geranium, Cedar, Vetiver"), ("Base", "Leather, Sandalwood, Oakmoss, Musk")],
     family="Woody · Spicy · Aromatic", best_for="Evenings, smart occasions and the office – autumn and winter especially",
     hook="A refined, old-school gentleman's scent – aromatic lavender and sage, warm cinnamon and cedar, and a dry leather and oakmoss base.",
     opening="Oscar de la Renta Pour Lui Eau de Toilette 90ml is a classic men's fragrance from 1980, with a confident spicy, woody character. "
             "It opens herbal and aromatic, with lavender, basil, sage and a touch of bergamot. "
             "The heart turns warmer and spicier as cinnamon and carnation meet geranium, cedar and vetiver. "
             "It dries down on leather, sandalwood, oakmoss and musk, giving a smooth, slightly smoky and distinguished finish. "
             "As an eau de toilette, it has a noticeable but well-mannered presence.",
     love=[("Classic masculinity", "an aromatic, spicy-woody style in the tradition of great 1980s men's fragrances."),
           ("Leather and moss finish", "the dry, refined base gives it a polished, tailored feel."),
           ("Versatile", "smart enough for the office, warm enough for evenings out."),
           ("Gift for him", "a sophisticated choice for a man who prefers timeless scents over trends.")],
     faqs=[("What does Oscar de la Renta Pour Lui smell like?", "Aromatic and spicy: lavender, basil and sage up top, a warm cinnamon, carnation and cedar heart, and a dry, smooth finish of leather, sandalwood and oakmoss."),
           ("Is Pour Lui a modern or classic fragrance?", "It is a classic. It was launched in 1980 and has the herbal, spicy, mossy structure typical of men's fragrances of that era."),
           ("When is the best time to wear it?", "Its warm spice and leather base suit cooler months, evenings and smart occasions, though it is refined enough for the office.")],
     note="EAN 0085715593009 = Scentia FR (Pour Lui EDT 90ml pour homme). 90ml EDT men = Notino UK + makeup.uk + McGrocer + Rackhams. "
          "Notes = majority of Notino + Parfumo + makeup.uk + FragranceX (lavender, basil, sage, bergamot / cinnamon, carnation, geranium, cedar, vetiver / leather, sandalwood, oakmoss, musk). "
          "DOUBT: Scentia (the EAN-matched page) lists a different, shorter pyramid (bergamot, lavender, black pepper / violet, cinnamon, leather / sandalwood, musks, amber, vetiver) – possibly a newer formula; overlapping notes only partly. "
          "Woody aromatic = Scentia + FragranceX; spicy-woody = Parfumo; leather = makeup.uk + Parfumo. 1980 = Parfumo + makeup.uk (FragranceX also). Men = supplier + sources. Qty 1 per supplier list.",
     seo_t="Oscar de la Renta Pour Lui Eau de Toilette 90ml – Men's Woody Spicy",
     seo_d="Shop Oscar de la Renta Pour Lui 90ml Eau de Toilette for men. A classic spicy woody scent with lavender, cinnamon, leather, oakmoss and sandalwood.",
     of=["Woody", "Spicy", "Aromatic"], fr=["Woody", "Spicy", "Lavender"], pname="Pour Lui Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 So de la Renta EDT 100ml
frag(bc="0085715003621", vendor=V, title="Oscar de la Renta So de la Renta Eau de Toilette 100ml", gender="Women", size="100", price="27.49", qty=5,
     pyr=[("Top", "Freesia, Gardenia, Clementine, Kiwi, Mango, Watermelon, Cardamom"), ("Heart", "Lotus, Tuberose, Narcissus, Peony, Jasmine"), ("Base", "Musk, Plum, Vanilla")],
     family="Floral · Fruity · Fresh", best_for="Sunny days, holidays and casual daytime wear – spring and summer especially",
     hook="A juicy, sunny fruity floral – mango, kiwi and watermelon over lotus and tuberose, with a soft plum and vanilla finish.",
     opening="Oscar de la Renta So de la Renta Eau de Toilette 100ml is a cheerful women's fragrance first launched in 1997. "
             "It opens with a bright, fruity splash of clementine, kiwi, mango and watermelon, freshened by freesia and gardenia and given a little sparkle by cardamom. "
             "The heart is a light, watery bouquet of lotus, tuberose, narcissus, peony and jasmine. "
             "It settles into a soft base of musk, plum and vanilla, which adds a gently sweet, comforting finish. "
             "As an eau de toilette, it is light, fresh and easy to reapply.",
     love=[("Bottled sunshine", "tropical fruits and fresh flowers give it a happy, carefree mood."),
           ("Light and breezy", "an easy eau de toilette for warm days and holidays."),
           ("Sweet, soft finish", "plum and vanilla round off the fruit so it never turns sharp."),
           ("Fun gift", "a playful, upbeat present for someone who loves fruity florals.")],
     faqs=[("What does So de la Renta smell like?", "Fresh and fruity at first, with mango, kiwi, watermelon and clementine, then a light floral heart of lotus and tuberose, finishing softly sweet with plum, vanilla and musk."),
           ("Is So de la Renta a summer fragrance?", "It shines in spring and summer thanks to its juicy fruit and watery florals, but its soft vanilla-musk base also makes it pleasant for daytime wear all year."),
           ("How does it differ from the original Oscar?", "Oscar is a rich, spicy floral oriental, while So de la Renta is much lighter, fruitier and more playful – a youthful, fresh style from the late 1990s.")],
     note="100ml EDT women = Perfumania (3.3 oz) + FragranceX (3.4 oz EDT). EAN 0085715003621 not found online (stockfile also lists 0085715587169). "
          "Notes = Parfumo + Perfumania (identical: freesia, gardenia, clementine, kiwi, mango, watermelon, cardamom / lotus, tuberose, narcissus, peony, jasmine / musk, plum, vanilla); FragranceX broadly agrees. "
          "Fruity floral = Perfumania + FragranceX; floral-fresh = Parfumo. 1997 = Parfumo + FragranceX; perfumer left out (Parfumo only). Women = supplier + sources.",
     seo_t="Oscar de la Renta So de la Renta Eau de Toilette 100ml – Fruity Floral",
     seo_d="Shop Oscar de la Renta So de la Renta 100ml Eau de Toilette for women. A juicy, sunny fruity floral with mango, kiwi, lotus, tuberose and vanilla.",
     of=["Floral", "Fruity", "Fresh"], fr=["Fruity", "Floral", "Vanilla"], pname="So de la Renta Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 8 Volupte EDT 100ml
frag(bc="0085715583161", vendor=V, title="Oscar de la Renta Volupte Eau de Toilette 100ml", gender="Women", size="100", price="26.49", qty=5,
     pyr=[("Top", "Mandarin, Freesia, Mimosa, Osmanthus, Melon"), ("Heart", "Heliotrope, Jasmine, Carnation, Lily of the Valley, Ylang-Ylang"), ("Base", "Amber, Frankincense, Patchouli, Sandalwood")],
     family="Floral · Fruity · Oriental", best_for="Daytime, lunches and warm evenings – spring and summer especially",
     hook="A sunny, sensual floral – mandarin, melon and mimosa over heliotrope and jasmine, resting on amber, incense and sandalwood.",
     opening="Oscar de la Renta Volupte Eau de Toilette 100ml is a women's fragrance with a fresh, fruity-floral opening and a warm, softly oriental heart. "
             "It begins with a sparkling blend of mandarin, freesia, mimosa, osmanthus and juicy melon. "
             "The heart is rich and creamy, with heliotrope, jasmine, carnation, lily of the valley and ylang-ylang. "
             "It dries down on amber, frankincense, patchouli and sandalwood, a warm, woody base that delivers the sensual, voluptuous feel the name suggests. "
             "As an eau de toilette, it is light enough for daytime while leaving a gentle, warm trail.",
     love=[("Fresh then warm", "a sparkling fruity start that melts into a creamy, sensual floral and amber base."),
           ("Softly powdery", "heliotrope and mimosa give the bouquet a tender, almond-soft feel."),
           ("Daytime friendly", "the eau de toilette strength keeps it easy to wear in warmer weather."),
           ("A thoughtful gift", "a lovely choice for someone who enjoys warm, feminine florals.")],
     faqs=[("What does Volupte smell like?", "Bright and fruity at first, with mandarin, melon and mimosa, then a creamy floral heart of heliotrope, jasmine and ylang-ylang, finishing warm with amber, frankincense and sandalwood."),
           ("Is Volupte a sweet fragrance?", "It is softly sweet from the fruit and heliotrope, but the incense, patchouli and sandalwood in the base keep it balanced and sophisticated rather than sugary."),
           ("Is it best for day or evening?", "It works for both: the fresh opening suits daytime, while the warm amber and incense drydown carries nicely into warm summer evenings.")],
     note="100ml EDT women = Notino UK + Chemist Warehouse AU + Perfumania (3.3 oz). EAN 0085715583161 not found online. "
          "Notes = Notino + FragranceX + Chemist Warehouse (mandarin/tangerine, freesia, mimosa, osmanthus, melon / heliotrope, jasmine, carnation, lily of the valley, ylang-ylang / amber, frankincense (incense), patchouli, sandalwood); Perfumania lists extra notes. "
          "Fruity-floral oriental = Notino; floral = Perfumania + Notino. Launch year left out (1992 = FragranceX only). Accent on 'Volupté' not used (supplier + most retailers write Volupte). Women = supplier + sources.",
     seo_t="Oscar de la Renta Volupte Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Oscar de la Renta Volupte 100ml Eau de Toilette for women. A sensual fruity floral with mandarin, melon, heliotrope, jasmine and warm amber.",
     of=["Floral", "Fruity", "Oriental"], fr=["Floral", "Fruity", "Jasmine"], pname="Volupte Eau de Toilette", **EDT)

if __name__ == "__main__":
    for p in P:
        print(len(p["seo"][0]), len(p["seo"][1]), p["title"])
    write_outputs(OUT)
