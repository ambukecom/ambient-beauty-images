import json
C={c["bc"]:c for c in json.load(open("cand.json"))}
X=[("Bath and Body","Paco Rabanne","Paco Rabanne Olympea Deodorant Spray 150ml","3349668528745"),
("Bath and Body","Police","Police Contemporary Deodorant Pour Homme 200ml","0679602383165"),
("Bath and Body","Police","Police Extreme Deodorant Spray 200ml","0679602203166"),
("Bath and Body","Police","Police Frozen Deodorant Spray 200ml","0679602233620"),
("Bath and Body","Police","Police Goodvibes Perfumed Body Lotion 100ml","0679602186704"),
("Bath and Body","Police","Police Miss Bouquet Deodorant Spray 200ml","0679602503129"),
("Bath and Body","Police","Police Original Deodorant Spray 200ml","0679602253161")]
F=["6290171070375","6290171073925","6290171075059","6290171010463","6295124047763","6295124036798","6295124027727","6295124027710",
"6290171073482","6290171071037","6290171074908","6290171074465","6290171073499","6290171074458","6290171073642","6290171070269",
"6290171074830","6290171075295","6290171077213","6290171077510","6290171077299"]
B=["5030805003482","0008080042439","5030805003000","5030805024036","3386460032735","3423222081409","3423470890037","0812256026549","0810101503030","0812256026563","3349666007990","3349668554768"]
def it(bc):
    c=C[bc]; return (c["cat"],c["brand"],c["name"],bc)
order = [it(b) for b in F[:8]]+[it(b) for b in B[:2]] + [it(b) for b in F[8:16]]+[it(b) for b in B[2:4]] + \
        [it(b) for b in F[16:21]]+[it(b) for b in B[4:9]] + [it(b) for b in B[9:12]]+X
assert len(order)==40 and len({o[3] for o in order})==40
json.dump(order,open("plan40.json","w"),ensure_ascii=False)
for i,o in enumerate(order): print(i//10+1, f"{o[3]} - {o[2]}".replace("S?mores","S'mores"))
