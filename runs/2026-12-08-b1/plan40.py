import json
# (brand, clean-variant name, barcode)
R = [
("DKNY","DKNY Be Delicious Bay Breeze Body Mist 250ml","0085715950703"),
("DKNY","DKNY Be Delicious Ice Pop Berry Bliss Fragrance Mist 250ml","0085715962102"),
("DKNY","DKNY Be Delicious Ice Pop Citrus Splash Fragrance Mist 250ml","0085715962119"),
("DKNY","DKNY Be Delicious Ice Pop Very Cherry Fragrance Mist 250ml","0085715962096"),
("DKNY","DKNY Be Delicious Lime Mojito Body Mist 250ml","0085715950697"),
("DKNY","DKNY Be Delicious Mai Tai Body Mist 250ml","0085715950680"),
("DKNY","DKNY Be Delicious Orchard St Body Mist 250ml","0085715950574"),
("DKNY","DKNY Golden Delicious Body Fragrance Mist 250ml","0085715950529"),
("DKNY","DNKY Energizing Fragrance Mist 250ml","0085715950581"),
("Elizabeth Arden","Elizabeth Arden Eight Hour Cream Daily Hydrating Body Lotion 380 ml","0085805259198"),
("Elizabeth Arden","Elizabeth Arden Eight Hour Cream Intensive Moisturising Body Treatment 200ml","0085805055097"),
("Elizabeth Arden","Elizabeth Arden Green Tea Citron Freesia Body Cream 500ml","0085805254490"),
("Elizabeth Arden","Elizabeth Arden Green Tea Coconut Breeze Honey Drops Body Cream 500ml","0085805260125"),
("Elizabeth Arden","Elizabeth Arden Green Tea Honey Drops Body Cream 500ml","0085805071387"),
("Elizabeth Arden","Elizabeth Arden Green Tea Lychee Lime Honey Drops Body Cream 500ml","0085805248758"),
("Elizabeth Arden","Elizabeth Arden Green Tea Strawberry Basil Honey Drops Body Cream 500ml","0085805282707"),
("Elizabeth Arden","Elizabeth Arden Red Door Body Lotion 200ml","0085805251642"),
("Elizabeth Arden","Elizabeth Arden Red Door Deodorant Cream 43g","0085805559502"),
("Elizabeth Arden","Elizabeth Arden Sunflowers Body Mist 235ml","0085805548780"),
("Elizabeth Arden","Elizabeth Arden White Tea Pure Indulgence Body Cream 400ml","0085805557355"),
("Elizabeth Arden","Elizabeth Arden White Tea Wild Rose Body Cream 384g","0085805228484"),
("Elizabeth Taylor","Elizabeth Taylor Sparkling White Diamonds Body Mist 235ml","0719346635059"),
("FCUK","FCUK Body Mist 250ml","0085715672964"),
("FCUK","FCUK Connect Her Body Mist 250ml","0085715674043"),
("Guess","Guess Seductive Noir Women Body Mist 125ml","0085715323491"),
("HRX","HRX Charge Deodorant 250ml","8901027701067"),
("HRX","HRX Edge Deodorant 250ml","8901027701050"),
("HRX","HRX Escape Deodorant 250ml","8901027701043"),
("HRX","HRX Extreme Deodorant 250ml","8901027701036"),
("HRX","HRX Impact Deodorant 150ml Body","8901027701029"),
("Hugo Boss","Hugo Boss Boss Bottled Deodorant Stick 75ml","0737052354996"),
("Hugo Boss","Hugo Boss Boss the Scent Deodorant 150ml","0737052992785"),
("Hugo Boss","Hugo Boss Hugo Deodorant Spray 150ml","0737052320397"),
("Hugo Boss","Hugo Boss Hugo Deodorant Stick 75ml","0737052320441"),
("Jean Paul Gaultier","Jean Paul Gaultier Le Male Deodorant Stick 75ml","8435415060400"),
("Jean Paul Gaultier","Jean Paul Gaultier Scandal Body Lotion 200ml","8435415007542"),
("Jean Paul Gaultier","Jean Paul Gaultier Scandal Pour Homme Deodorant Spray 150ml","8435415052375"),
("Jean Paul Gaultier","Jean Paul Gaultier Scandal Pour Homme Deodorant Stick 75g","8435415052382"),
("Jimmy Choo","Jimmy Choo Body Lotion 150ml","3386460025546"),
("Kenzo","Kenzo World Body Mist 100ml","3274872390096"),
]
assert len(R)==40 and len({r[2] for r in R})==40
st={r[2]:r for r in json.load(open('stock.json'))['values'][1:] if len(r)>3}
for d in ["3614228834919","0085715672971","3423222119690"]+[r[2] for r in R]:
    print(d, st.get(d))
F = """1Tc5jkcKUnFpqu3WKzUqYGEAAeOppJYUZ 1PkAK-7OLzgr6EY8hp69T9831PbAa6ZEF 1Bc6yThKsW45zkToAS-ETAzoPJpGiPPwS 1VDpPZ5b1UqcYgWUqvZ_cXaD_mbEXWK9G 1c5DqXoFVRFDOtw-vYuaeMpMWUDjpuTHZ 1z7uMH3y-WQ1FmYJiV1ZBHzAxGj2vAmj5 1GM6bsWRNSMrp4DQW7G7DhWWevFGOqKd2 1c2g0M_UYjVh0HQ1p4AxoROqdD8JUhBec 1RsJGiclPxT7AYtS0e2vPzUDjRcOd-G7O 1II9z4uSHw8YwU76tr1fb1Pn1RRP7dYEm
15lp5h7WjlWRwGyznrM4mFN1Fua-WqhbT 16YEC_YoQIYgDSqyZlb98cc7ait4L94nC 1QwLvFG0YDxQ20UWssC3DHt0rEwyI6-tF 1E-fUR5woqYC7fJYXu2IjglqJINSj66AP 1orIt_9QRHDDo--jcaPG8p2OQ35T0i8fY 1mgVLfiuoTKtJV66OwZBytf-kWldZAaPu 1XpGgE1_GlEN1xwrC75-SqNxCtvvHrMm7 13-9bC3Okc6j4Th8OccI6XOKlq12slloS 16Ra1s0YV6kOZjd39IdVCmQVB78k356Gd 1lQTCxToZN0DMbLYZGytm9imPIzqhJfBy
1fQUxhKJnbh5JrNTuGeK_9QMjCHJkIZAL 1kDXtSdR1IqGdCD8ljysOZFV3D1L_Vpeq 1lBfgtgKYuhWM27HQl0Qug1QQ3MLtpWPF 1oDcQyUYMCymRQz51WqmNjCVdETrE_TgQ 1pPCSUSrYeGW2kEcFqrfue7oaK1ETLkIC 1BOh_nN8d-hP0A7E1PsH7OQBQTNhU1OyB 1QZhxwF17Nw8bT-tljTs-J28bxbl42hgq 1Plzt2MF9un6GbnE4YFiMRiBP6N4lhrH6 1_zemhFhDlOGRoeSNWov5Y3rLju7BkWr7 1uWWbWOMlG69RITSqb2L3wu1X0WpZpCjK
1S5E7aK8IuVA99qDgIVWJBJMKs5m6GrU5 14CDS-sWI8ZOsQdwHT5thghTDlBIpbupI 1gBrx8Xq0576W4zVZZw5ipmIdbL4Dk8AV 1nm81KSn4WvD263IvwXGGukyp9LR5hjBe 1n--ZRGl5u_hq7mPxbkJWTLiCjaHPp5QN 1U0jDDWjp-owF_JlfyGDXT8qvtQ0MH0h- 1e7G5npojKrz7nTMYwrE-n0w91VMROe5b 1757CKL8el9qk4REWAigdTtbdHvG2Tt6u 1zSiPlF8VbmcyWdrME5JLUSuRnUOPrgWs 1mYFADfOtmRIkE0uJo1gTwW9mg6_6CO1h""".split()
assert len(F)==40
T=["00:10","06:10","12:10","18:10"]
rows=[["08/12/2026",str(i//10+1),T[i//10],"Bath and Body",b,n,"'"+bc,f"{bc} - {n}","https://drive.google.com/drive/folders/"+F[i],"planned"] for i,(b,n,bc) in enumerate(R)]
json.dump(rows,open('planrows.json','w'),ensure_ascii=False)
