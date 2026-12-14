import json
exec(open('cand.py').read())
F={"0840881132038":"1hbgHmVzXnT3Gcjk2esknIBfRPGRYxjCs","0022548006719":"1Yq-BOUyn1EUs0koN-GkgUTYA8FtxsMHA","8809738316139":"1k2T-iV_vanImSUqHiNsEZ5Oa5J3qC0Jm","8809968130130":"1UOQ20qk5aiwMuOqc00dczGze8Im0WP9p","0738678002773":"16-OVV1ZoKGFS1JaFsGWFoDkiRm3mKAz7","0669316076026":"1b-04rU7-IcbT6Bjl4g-ctabp3AvZZM9j","0098132578191":"1Cyu8CbKfAAwaUU8e2xUhKVocLbLXIJ4c","0098132573936":"1aYLofK4-hARcX4SK_9D_qp-9IscTEaU4","3614273656306":"1i3JKckbNvZYU0R3YvrFQPkDQ3pSTd3gt","3614273475709":"1zRjKA3pzfOQjDMSxt2vKc1Mn_Y2uae8Z",
"0812256024279":"1xhkqA6l5Na4UPDwgaHNDToEjeYYnnH7f","0850051296101":"1gweLyzweYbpdeoQLDBcqtJ6MXi1JYxLv","8809738314678":"1q_4tN0ZlEJ3XJq4G98obxZ8Y0pmrPIE-","8809968130123":"1Gs6l2OOhY5Qc544rCTqmGdmGeVHxI4jJ","0738678004562":"11FTdU9JM0MXqHQkUfbJfMv9WmoU2LeqK","0738678002735":"1PQY38e_HkfQTx8_9ociygXalE2UozLbY","0716170176819":"1lumypYGo5uAOhiw9tqYgzfml3r4yfsWz","0716170227290":"1mPnbA0CsAS525nDFg5A7Uhi30lvKce3p","3614273475730":"1lzEiKE0suUWDWMXiOPVN_tjlNswp1YGh","3614273669702":"1gCgv7yYNv0H_EuPwv7n75FvbGa1Jcit4",
"0850051296125":"1OzBu9gQY3s3jIFvECiXb9tylB4Pdjuxw","3614273650311":"1kZIO26sQloCgEeG3nivZQtF5LZDU2A60","8809968130246":"1Wt49nVzOJe5FXEK_r_ALaAEtaB4ZAqgT","8809657114960":"1Fg4TdUxa0yXomMDauS90UaOGid87Jz0Z","0738678003190":"157T77Xj47DsxEHlaAYXYnap5H2JmVPvp","0669316406168":"1WYm7uxaMpAy6n5O1N-o-1QaKkkwj3hNf","0716170134963":"1SMP6hKw1XcIx49iMKHZJ7FHulqExMQmd","0716170176215":"1vzuvoAgQxcw2B0H8_G1gknnWKtry1P-8","3614273475723":"14V5-uACKov44cwM1Bsjtm2QuEdW_Y3ec","3614273475761":"1GPuMUYkltnTFbo7ZxpbN76CdfL_6OmiD",
"6291107168203":"1FstNSc7jc3eFxQMKIm_LkSJeNPfSJbcM","6291107166537":"1nOGr25S96MrovmFjzBHyV31CsnhIe4Wa","6291107162713":"1Hzy5Z37s4Mplfh3o1AJfi3YIPw-fOhe1","8809606851663":"1kmeCaXCNWOtAShRoSfEma9QopMP0FSOT","8809738316146":"1ZDy8GxGtaoQh5z23fsYwqxz5u_wGHoA3","0669316408063":"1k-lGeT2uCaX2QeJk57estaC9TA71x92H","0716170086521":"1-1ZJHl8u8uNEe04p67L06MLxB_MJoMU7","0716170191072":"12MKSAmaTB1qJxXElK0Do7SnlcvIFXG4i","3614274156959":"1w53ReODdc0YoaH3sgrKj2i9y5OVeqwml","3605540783023":"1nPYP1tvqoEOhCVUPjUcjWyGSXm1hYHG_"}
d={c[7]:c for c in C}; T={1:"00:10",2:"06:10",3:"12:10",4:"18:10"}
rows=[];plan=[];r=984
for b,v in order.items():
  for bc in v:
    c=d[bc]; nm=' '.join(c[2].split()); fn=bc+' - '+nm; link="https://drive.google.com/drive/folders/"+F[bc]
    rows.append(["14/12/2026",str(b),T[b],c[0],c[1],nm,bc,fn,link,"planned"])
    plan.append(dict(batch=b,cat=c[0],brand=c[1],name=nm,form=c[3],size=c[4],unit=c[5],gender=c[6],bc=bc,price=c[8],qty=c[9],folder_name=fn,folder=link,plan_row=r)); r+=1
json.dump(plan,open('plan40.json','w'),indent=0,ensure_ascii=False)
json.dump(rows,open('planrows.json','w'),ensure_ascii=False)
print(json.dumps(rows,ensure_ascii=False))
