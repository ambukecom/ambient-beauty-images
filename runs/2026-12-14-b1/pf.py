import json
pf_order="""0085715169907 0085715167026 8028713520051 0669316406076 0738678003329 0669316388327 0098132563463 0194248097622 8028713220234 8028713220210 5050456010493 6290360616346 7501015946879 0738678250013 8809640734519 8809640730283 0022548445624 0194248097585 0194248097608 6290360616230 0669316076033 0738678242025 8809640734427 0810101508905 0810101504990 0098132573561 0098132573608 8809875906477 0840881132014 0840881132021 8809954941498 8809525249565 0738678001004 0738678002698 0098132573431 0098132585212 3614273475600 3614273475808""".split()
rowof={b:329+i for i,b in enumerate(pf_order)}
assert rowof['3614273475808']==366
F=dict(l.split() for l in open('folders13.txt').read().splitlines())
items={b:(pid,h) for b,pid,h in json.load(open('photo_items.json'))}
T=dict(l.split('|',1) for l in open('titles.txt').read().splitlines())
media={  # after attach
'0738678003329':['76111931539796'],'0669316406076':['76111931572564','76111931605332'],'8028713520051':['76111931638100'],'0085715167026':['76111931670868'],
'0085715169907':['76111931703636','76111931736404'],'0669316388327':['76111931769172'],'0098132563463':['76111931801940','76111931834708'],
'0194248097622':['76111931867476','76111931900244'],'8028713220234':['76111931933012'],'8028713220210':['76111932195156'],'6290360616346':['76111932227924','76111932260692'],
'7501015946879':['76111932293460'],'0738678250013':['76111932391764'],'0194248097608':['76111932424532'],'5050456010493':['76111932457300','76111932490068'],
'0022548445624':['76111932522836'],'6290360616230':['76111932621140','76111932653908'],'8809640734427':['76111933276500'],'8809875906477':['76111933669716'],
'0669316076033':['76111933800788'],'0738678242025':['76111933833556'],'0098132573561':['76111933866324','76111933899092'],'0098132573608':['76111934423380','76111934456148'],
'0810101508905':['76111934554452'],'0810101504990':['76111934587220'],'0840881132014':['76111934619988'],'0840881132021':['76111934652756'],'0738678001004':['76111934685524'],
'0738678002698':['76111934718292'],'0098132573431':['76111934751060','76111934783828'],'0098132585212':['76111935013204','76111935045972'],'3614273475600':['76111935078740','76111935111508']}
ONE=("Only one photo attached","Only the main photo is attached (checked: correct product, clean cut-out); no box photo in folder","Add the missing photo (main.jpg = product, box.jpg = with box) or replace the rejected one.")
WR="Replace with photos of this exact product – check name, edition, size and set contents match the title."
CROP="Take a closer photo with the whole product in frame (not cropped, product filling most of the picture)."
CUT="Re-shoot on a plain coloured (not white) background with good contrast, so the bottle cuts out cleanly."
CONF="Add a clear photo where the product name / edition is readable on the bottle or box."
special={
'0194248097608':("Wrong product in photo","Main photo shows the pale Champagne-style tube, not the gold Rose Gold tube seen in the box photo – different shade (box photo uploaded)",WR,"box uploaded; main rejected"),
'0840881132014':("Product too small or cropped","Main photo: bottle cropped – bottom of the bottle and label cut off (box photo uploaded)",CROP,"box uploaded; main rejected"),
'0840881132021':("Cut-out broken (bottle lost, washed out or ragged)","Main photo: cut-out broken – clear glass bottle washed out, edges lost (box photo uploaded)",CUT,"box uploaded; main rejected"),
'8809640734519':("Cut-out broken (bottle lost, washed out or ragged)","Main photo: cut-out broken – white cap/pump washed out and ragged at the top; no box photo in folder",CUT,"main rejected – nothing uploaded"),
'8809640730283':("Cut-out broken (bottle lost, washed out or ragged)","Main photo: cut-out broken – dropper washed out and a ghost copy of the bottle shows on the left; no box photo in folder",CUT,"main rejected – nothing uploaded"),
'8809525249565':("Cut-out broken (bottle lost, washed out or ragged)","Main photo: cut-out broken – lid edge ragged/torn at the top; no box photo in folder",CUT,"main rejected – nothing uploaded"),
'0194248097585':("Can't confirm it's this product","Main and box photos are the same shots as the Champagne shade – Pink Pearl not shown, can't confirm it's this product",CONF,"main + box rejected – nothing uploaded"),
}
pc=json.load(open('../../workflow/photo_checks.json'))
ok=[];upd={};verified=[];dp_m={};notes={}
for b in items:
    pid=items[b][0]; m=media.get(b,[]); r=rowof[b]
    link=f'=HYPERLINK("https://admin.shopify.com/store/f1d55c-f7/products/{pid}","Open in Shopify")'
    fl=f'=HYPERLINK("https://drive.google.com/drive/folders/{F[b]}","Open folder")'
    if len(m)==2 and b not in special:
        ok.append(r)
        pc[b]={"media":m,"verdict":"ok","issue":"","reason":"Photos checked: correct product, clean cut-out","date":"14/12/2026","title":T[b]}
        verified.append(["14/12/2026","'"+b,T[b],"Photo missing","No photos have been added yet",2,"Draft",fl,link])
        dp_m[b]="attached"; notes[b]="Photos attached 14/12 (main + box)."
    elif b in special:
        iss,reason,todo,res=special[b]
        if m: pc[b]={"media":m,"verdict":"one","issue":iss,"reason":reason,"date":"14/12/2026","title":T[b]}
        upd[r]=[iss,reason,todo,None,None,None,None,"Draft",len(m),"Checked 14/12 run 1: "+res]
        dp_m[b]=("attached (box only) – " if m else "rejected – ")+reason[:1].lower()+reason[1:]
        notes[b]=("Box photo attached 14/12; main rejected: " if m else "Photos rejected 14/12: ")+reason+"."
    else:
        pc[b]={"media":m,"verdict":"one","issue":ONE[0],"reason":ONE[1],"date":"14/12/2026","title":T[b]}
        upd[r]=[ONE[0],ONE[1],ONE[2],None,None,None,None,"Draft",1,"Checked 14/12 run 1: main uploaded; no box photo in folder"]
        dp_m[b]="attached (main only)"; notes[b]="Main photo attached 14/12; no box photo in folder."
json.dump(pc,open('../../workflow/photo_checks.json','w'),ensure_ascii=False,indent=1)
# today's new rows into ok slots
P=json.load(open('P.json')); ids=json.load(open('ids.json')); plan={p['bc']:p['folder'] for p in json.load(open('plan40.json'))}
new=[]
for p,(pid,_,_) in zip(P,ids):
    new.append([False,"Photo missing","No photos have been added yet","Add main.jpg (product on its own) and box.jpg (product with its box) to the folder.","'"+p['bc'],p['title'],
      f'=HYPERLINK("{plan[p["bc"]]}","Open folder")',f'=HYPERLINK("https://admin.shopify.com/store/f1d55c-f7/products/{pid}","Open in Shopify")',"Draft",0,""])
ok.sort()
slot_writes={}
for r,row in zip(ok,new): slot_writes[r]=row
blank=[r for r in ok[len(new):]]
json.dump(dict(upd={str(k):v for k,v in upd.items()},slots={str(k):v for k,v in slot_writes.items()},blank=blank,verified=verified,dp_m=dp_m,notes=notes),open('pf_writes.json','w'),ensure_ascii=False)
print("ok rows",ok); print("blank",blank); print(len(upd))
