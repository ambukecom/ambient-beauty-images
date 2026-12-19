import json
rows = [
("Fragrance","Lattafa","Lattafa Perfumes Ana Abiyedh Rouge Eau de Parfum 60ml","6291107454412","1rAVTdfb4stCeyk9F9x37bM2iNdfwPpvC"),
("Fragrance","Lattafa","Lattafa Perfumes Raghba Wood Intense Eau de Parfum 100ml","6291106064070","1V6BFkURT9Y471BVwDINrt2_P51MXYFcJ"),
("Fragrance","Lattafa","Lattafa Perfumes Thouq Eau de Parfum 80ml","6290360590127","1Xpu2m3i2qqDj20hG_EgKwcIIu3m2B23O"),
("Fragrance","Lattafa","Lattafa Perfumes Velvet Oud Eau de Parfum 100ml","6291106069525","15IIOT9uOwAjHegBpBRrQ3fSzxOZpShmQ"),
("Fragrance","Zimaya","Zimaya Anhaar Dune Eau de Parfum 100ml","6290171074892","1QkTMXDKRgmm8ISq5Ygnd7lIvNbtMJWAo"),
("Fragrance","Zimaya","Zimaya Zukhruf Cherry Eau de Parfum 100ml","6290171074700","1IxS9gY-CiP7BE5iGbgGfddMbwOvcFiyu"),
("Bath and Body","Lattafa","Lattafa Haya Perfumed Body Mist 250ml","6290362348795","1SjV1e7MncBhaXHc973b988UhXqu4KWVr"),
("Bath and Body","Lattafa","Lattafa Layaan Perfumed Body Mist 250ml","6290362348825","1iizLRs8sl7A68eOSsIrPby-DEcLxb3fA"),
("Bath and Body","Lattafa","Lattafa Mayar Natural Intense Perfumed Body Mist 250ml","6290362348771","1I2k0mafd1yQLW5kunG8HgrUHnZwzxbK7"),
("Bath and Body","Lattafa","Lattafa Teriaq Perfumed Body Mist 250ml","6290362348863","12_J5d_s4rrOsyr2w8pvCMT6rUME0_Ghy"),
]
out=[["19/12/2026","1","00:10",c,b,n,bc,f"{bc} - {n}","https://drive.google.com/drive/folders/"+fid,"planned"] for c,b,n,bc,fid in rows]
json.dump(out,open("planrows.json","w"),ensure_ascii=False)
print(json.dumps(out,ensure_ascii=False))
