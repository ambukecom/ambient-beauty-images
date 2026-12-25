# per barcode: (main_ok, box_ok, reason for rejected part(s))
V = {}
def ok(*bcs):
    for b in bcs: V[b] = (True, True, "")
def rej(b, main, box, why): V[b] = (main, box, why)
# sheet 1
ok("0849017015405","3386460143288","3760260450669","3760260454223","3760260454261","3423222121976")
rej("7640171195193", False, True, "main cut-out broken – perfume bottle lost, only the cap and the lotion tube remain")
rej("8011003100033", True, False, "box photo shows the bottle only – no box in the picture")
# sheet 2
ok("3137370351320","3137370343134","3137370357339","3137370361336","3137370359494","3137370352167","6291105874427","6291105874458")
# sheet 3
ok("6291105874434","6291105875011","6291105875097","6291105873833","6291105874465")
rej("3534886893113", False, True, "main photo cropped – bottle base cut off at the bottom")
rej("3534886893106", False, True, "main photo cropped – bottle base cut off at the bottom")
rej("6291105874076", True, False, "box cut-out broken – box lost, only a white strip remains")
# sheet 4
ok("6291105873840","3534886810363","3534886810356","6291105873802","6291105874342","6291105874229","6291105874335","6291105873864")
# sheet 5
ok("0085715592392","0085715564009","0085715592750","3349668536504","3349668588749","8436581947199","8411114057323")
rej("3349668515714", False, True, "main bottle looks grey/washed out, not the blue aftershave lotion shown in the box photo – can't confirm it is the aftershave")
# sheet 6
ok("0679602241106","0679602159104","3587925403347","3587925403491","3494800520047","3494800019022","3605972888365")
rej("3587925403514", False, True, "main photo shows only the cap – bottle lost in the cut-out")
# sheet 7
ok("0679602636964","5000386024596","5000386120359","3607345730738","6290360379852","6295124027826")
rej("5000386147745", False, True, "main photo shows only the silver cap – bottle lost in the cut-out")
rej("6295124047138", True, False, "box cut-out broken – right side of the box torn away, text cut off")
# sheet 8
ok("0025929180732","3760294350843","8011003996179","3423222086596","3423222086688")
rej("6295124044489", False, True, "main photo label text is mirrored/garbled – looks like a flipped or edited image")
rej("3423222086626", False, True, "main photo cropped – right side of the bottle and label cut off")
rej("3423222086527", False, True, "main photo cropped – bottom of the bottle and label cut off")
# sheet 9
ok("3423222048358","0018084025376","3282770153200","3282770138801","4011700902330","8809937361190","5056183609061")
# sheet 10
ok("5056183609078","5056183611569","5056183611064","8800289461231")
rej("5056183608422", False, False, "main photo shows 'Clean & Strong Pre-Cleanse Hair Mask' – can't confirm it is the Hydrate & Nourish Hair Mask")
rej("8809732914522", False, True, "main photo shows a single sachet – the product is a pack of 5 (box photo with 5 sachets used)")
# sheet 11
ok("8809268158445","8809732912641","8809732914393","8809732915154","8809732914416","8809732910890","8809732915390","8809732915383")
# sheet 12
ok("3386460139182","3137370209133","3534886893120","3534886810332","3360370600192","3360373054749","8411114057316")
# sheet 13
ok("3587925403484","5000386008466","5000386001047","0729238155800","0729238190436","0729238190429")
# sheet 14
ok("8435474429729","8435474429798","8435474425769","8435474425813","8435474425806","8435474425844","8435474429873","3760294350546")
# sheet 15
ok("3760294350539","3760294350553","3760294350621","3760294350584","3760294350591","3423222048532","3282779003131","8809732910661")
# sheet 16
ok("8809732912368","8809732912658","8809732911576","8809732911163","8809732911132","8809732910791","8809732910135","8809732910760")
# sheet 17
ok("8809732914423","8809732915413","8809732915406","8809732910289","3534886893137","6291105874052","6291105874069","3534886810349")
# sheet 18
ok("8719134194296","0729238149533","0810912035676","8435474429811","3760294350607","0667545855665")
rej("8809732910739", False, False, "both photos washed out – the white sachet is lost against the background (cut-out broken)")
rej("3587925403330", False, True, "main cut-out broken – glass bottle lost, only the cap and the label remain")
# sheet 19
ok("5056183611392","5056183609016","5056183608415","5056183608446","0729238210448","0729238172890","0729238182851")
rej("5056183609030", False, False, "photo shows only a plain pink lid – the product and its name are not visible")
# fixes2 sheet
ok("5056183609894","0783320411915","8809732914812","8007376006270","0729238222588")
rej("8436581947441", False, True, "main cut-out broken – middle bottle washed out, logo and 'Cocktail Edition' text ghosted")
