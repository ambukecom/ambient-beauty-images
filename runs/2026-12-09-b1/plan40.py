import json
# (brand, clean-variant name, barcode)
R = [
("Lacoste","Lacoste Eau de Lacoste L.12.12 Pour Elle Sparkling Body Lotion 150ml","8005610472515"),
("Lacoste","Lacoste L'Homme Deodorant Spray 150ml","8005610521572"),
("Lancôme","Lancome Bocage Deodorant Roll On 50ml","3605530931663"),
("Louis Cardin","Louis Cardin Aly Perfumed Deodorant Body Spray 200ml","6283567789104"),
("Louis Cardin","Louis Cardin Bleu Marine Homme Perfumed Deodorant Body Spray 200ml","6299800204686"),
("Louis Cardin","Louis Cardin Compassion 2 Perfumed Deodorant Body Spray 200ml","6299800204693"),
("Louis Cardin","Louis Cardin Compassion Deodorant Spray 200ml","6299800200787"),
("Louis Cardin","Louis Cardin Credible Noir Perfumed Deodorant Body Spray 200ml","6283567789500"),
("Louis Cardin","Louis Cardin Empower Deodorant Spray 200ml","9922200199937"),
("Louis Cardin","Louis Cardin Farrier Deodorant Spray 200ml","6299800200848"),
("Louis Cardin","Louis Cardin Ferocious Deodorant Spray 200ml","6299800200978"),
("Louis Cardin","Louis Cardin Fickle Deodorant Spray 200ml","6299800202880"),
("Louis Cardin","Louis Cardin Gold Perfumed Deodorant Spray 200ml","6283567789302"),
("Louis Cardin","Louis Cardin Holiday Perfumed Deodorant Body Spray 200ml","6299800203337"),
("Louis Cardin","Louis Cardin La Viola Paradise Perfumed Deodorant Body Spray 200ml","6299800204631"),
("Louis Cardin","Louis Cardin Musk Al Sabaya Perfumed Deodorant Body Spray 200ml","6299800204655"),
("Louis Cardin","Louis Cardin Pink Cloud Perfumed Deodorant Body Spray 200ml","6299800200190"),
("Louis Cardin","Louis Cardin Sacred Deodorant 200ml","6283567789401"),
("Louis Cardin","Louis Cardin Silver Deodorant Spray 200ml","6283567789203"),
("Medicube","Medicube Kojic Acid Turmeric Body Peel Shot 280ml","8800289461408"),
("Medicube","Medicube Red Acne Body Wash 2.0 400ml","8800289469077"),
("Medicube","Medicube Red Clear Cica Body Mist 200ml","8809517413936"),
("Missoni","Missoni Parfum Pour Homme Deodorant Stick 75ml","8011003838523"),
("Molton Brown","Molton Brown Black Peppercorn Body Lotion 300ml","5030805003024"),
("Molton Brown","Molton Brown Blissful Templetree Body Lotion 300ml","0008080149992"),
("Molton Brown","Molton Brown Blue Maquis Hand Lotion 300ml","5030805003840"),
("Molton Brown","Molton Brown Blue Maquis Hand Wash 300ml","5030805003826"),
("Molton Brown","Molton Brown Bluebell & Wild Strawberry Bath & Shower Gel 300ml","5030805018486"),
("Molton Brown","Molton Brown Coastal Cypress & Sea Fennel Bath and Shower Gel 300ml","5030805003062"),
("Molton Brown","Molton Brown Coastal Cypress & Sea Fennel Body Lotion 300ml","5030805003086"),
("Molton Brown","Molton Brown Delicious Rhubarb & Rose Body Lotion 300ml","5030805002904"),
("Molton Brown","Molton Brown Delicious Rhubarb & Rose Fine Liquid Hand Wash 300ml","5030805003680"),
("Molton Brown","Molton Brown Delicious Rhubarb & Rose Hand Lotion 300ml","5030805003666"),
("Molton Brown","Molton Brown Fiery Pink Pepper Bath & Shower Gel 300ml","5030805002669"),
("Molton Brown","Molton Brown Fiery Pink Pepper Hand Lotion 300ml","5030805003642"),
("Molton Brown","Molton Brown Fiery Pink Pepper Hand Wash 300ml","0008080151780"),
("Molton Brown","Molton Brown Frankincense & Allspice Hand Wash 300ml","0008080100047"),
("Molton Brown","Molton Brown Gingerlily Body Lotion 300ml","5030805002621"),
("Molton Brown","Molton Brown Heavenly Gingerlily Hand Lotion 300ml","5030805003604"),
("Molton Brown","Molton Brown Heavenly Gingerlily Hand Wash 300ml","5030805003581"),
]
assert len(R)==40 and len({r[2] for r in R})==40
if __name__=="__main__":
    for b,n,bc in R: print(f"{bc} - {n}")
F = """13yBnluxKSwTfjWKr9YhU5nt4-gIBr0Dm 1FzEJ-uGyzdnkFsRS14g2BMuITrsn5Xgk 1KresZodejAcaUCuFZ_QcKvVXPJRmZ3Md 113PGRKxw3sp13zezALiXePXF-LM3Jh4M 1OQfflosNwappOHcryc2AVC6l2bUtlLR4 1lqHPkXVVtXiG1HFoeszw-I1CIj2tx17F 1eWOFL6ylNE17WFzMo9todm0H_yqvrwnI 1oUv1ScVQ0ce77zB0DktEJJHKEkvXtogO 1fKETLTiHVHsu-0lCIMhbrr6k5T0mindp 1HtlgyKpp-5IQtzkCLyNov-u5p0J5qcHb
1fayddfv12TWgHQoxTAoej3-D5bBmxF1j 1aKJiHeXUMf1zr9Tw7MGu64pVW3VD6UUd 1wo2IJ4_86eMHjCNwK1kvxTDx3OlrbT2d 1kqlsaw4QcZcZ-V_mV_8wzOg6WUZrtkfE 1mDEw96TnAE0lh2whoTW2PuTz04Oy-vTQ 1ArBLoxrF5DdzlzmiFbc42tgVlWC36qga 13_oXgOPpCv_j8Sl67gdEuwcO05kC-HC2 1hEvKCOz_eeinxKygPCu5gMDb0RJKMilF 1Jmb7qpjMbr4va6NPWjUoHZ01n31WKKpy 1NAH3PhBTd1iHAcGCpxYXNARzrx4SOMFH
1rlSstoL1dicAxnjX6_VBFnUhLoBF8Wyu 1sS3u4HrWvda957BxEoLGF-pr4_4O7RGR 12NG_NQV9zJ-6InUwSnUgM7CJx3xMJ_tJ 1CSD5PFL2hJZw1HGqvgNbqGEqy3eOYXAM 140pnnMmVuV9xrsunkv7Wzo5c3kEHhk0e 1PvwzcNbb2-bQCF1TG14-uLbFZjvnqxhy 1qo1JzGLOLPbk1a1UC35I9athq2Ta5T_- 1D5UuXNXG_O1Y_uB4aZwuHcdlWaJPlcav 1hQZbzS1SHosCCWa8VNOA77nt7mNrV059 1FFML3jom0ylvWfUu3mn2gT3V8ecC399u
1aF-CnCBJpKQAi70OHID_Mz8HFUeRVSBw 12j5swBCO2rHHaA0mWTBp8812Me-6_Wzu 1JX22shdeiLqHTADOlYVRMlEbUa8Igu8Y 1FH4neDUpw5xxzlCPmf9X3RNAnZSoelUc 1INUYBbInZW_np8eWux6bnRJ9zjPU6uws 1MVNky74BWg01hgDTf-jgpMM1Zi14ToAu 1viIW-8M_LJ8eqbFyyhfuTz1VcTx1sDBG 1NpZzip_k39OCrH_Zs9zU9ghhl5ZjRaE1 1zDevUI1iK4dbPRq_1EV8msAQYGsORDCS 1nELi0rrFd7QucDiSDD-Xc6VfUv2HLuHa""".split()
assert len(F)==40
T=["00:10","06:10","12:10","18:10"]
rows=[["09/12/2026",str(i//10+1),T[i//10],"Bath and Body",b,n,"'"+bc,f"{bc} - {n}","https://drive.google.com/drive/folders/"+F[i],"planned"] for i,(b,n,bc) in enumerate(R)]
json.dump(rows,open('planrows.json','w'),ensure_ascii=False)
