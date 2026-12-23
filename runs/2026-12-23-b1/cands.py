import json,sys
T=sys.argv[1]
ld=lambda f: json.load(open(f"{T}/{f}"))["values"]
fr=ld("toolu_017gpws5955FW49iejnLHc2d.txt")[1:]+ld("toolu_01Sdpe2NBcmRdfE2CEehBCYG.txt")
sk=ld("toolu_01XYqJnsUPPnuz5vpWaGPH5C.txt")[1:]+ld("toolu_015tXxoQzjFcochjZe95shth.txt")
ha=ld("toolu_01H3K4fxLC8rrebUi3ySqihm.txt")[1:]+ld("toolu_013KXTqWYxJQTdDVzf1eZVcC.txt")
plan=ld("toolu_01PULcnLTBswuSUAR1H8RV7Z.txt")
prod=ld("toolu_01XimReRZdYLNfAYfScBoHrA.txt")
pb={r[0] for r in plan if r}; pstat={r[0]:r[3] if len(r)>3 else '' for r in plan if r}
kb={r[0] for r in prod if r}
out={}
for name,rows in [("Fragrance",fr),("Skincare",sk),("Haircare",ha)]:
    L=[]
    for i,r in enumerate(rows):
        r=r+[""]*(11-len(r))
        bc=r[7]; why=""
        if bc in pb: why="planned:"+pstat[bc][:40]
        elif bc in kb: why="inProducts"
        elif not bc: why="nobc"
        elif r[10] in ("0",""): why="qty0"
        L.append(dict(cat=name,brand=r[1],name=r[2],form=r[3],size=r[4],unit=r[5],gender=r[6],bc=bc,price=r[8],qty=r[10],why=why))
    out[name]=L
json.dump(out,open("allcv.json","w"),ensure_ascii=False,indent=0)
for k,L in out.items():
    print(k, len(L), "eligible", sum(1 for x in L if not x["why"]))
    for x in L[:45]:
        print(" ", x["why"] or "OK", "|", x["name"], x["bc"], x["gender"], x["price"], x["qty"])
