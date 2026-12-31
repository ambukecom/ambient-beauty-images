import json,re
C=json.load(open('copy.json'))
def R(pid,old,new,regex=False):
    if pid not in C: return
    d=C[pid]['descriptionHtml']
    n=len(re.findall(old,d)) if regex else d.count(old)
    assert n==1,(pid,old,n)
    C[pid]['descriptionHtml']=re.sub(old,new,d) if regex else d.replace(old,new)
def S(pid,desc=None,title=None):
    if pid not in C: return
    if desc: C[pid]['seo']['description']=desc
    if title: C[pid]['seo']['title']=title
# sizes
R('15521338786132','<strong>Generous 50ml:</strong> a long-lasting bottle','<strong>Generous sizes:</strong> a long-lasting bottle')
R('16108143018324','the generous 110ml bottle is','the generous bottle is')
R('16052027621716','<strong>Generous bottle:</strong> 105ml of a classic','<strong>Generous bottle:</strong> a full-size bottle of a classic')
R('15373021708628','Burberry Goddess Eau de Parfum 50ml Refillable is','Burberry Goddess Eau de Parfum Refillable is')
R('15373021708628','Yes. This 50ml bottle is refillable.','Yes. Both the 50ml and 100ml bottles are refillable.')
R('16162964865364','so the 250ml bottle goes a long way','so each bottle goes a long way')
R('16162964996436','makes the 250ml bottle last','makes each bottle last')
S('16162964865364',title='Olaplex No.4 Fine Bond Maintenance Shampoo – Fine Hair')
S('16162836087124',desc=C['16162836087124']['seo']['description'].replace(' in or.','.'))
# shades
R('16136487240020','lip liner in a soft beige –','lip liner in soft, natural shades –')
R('16136487240020','Lip Pencil 1.15g in Beige is','Lip Pencil 1.15g, in Beige and Nude, is')
S('16136487240020',desc='Shop Bobbi Brown Lip Pencil 1.15g in Beige and Nude. A long-lasting, velvety lip liner that defines lips and stops lipstick feathering. Free UK delivery.')
R('16136487272788','Swipe-and-go bronze eyeshadow','Swipe-and-go eyeshadow')
R('16136487272788','Shadow Stick 1.6g in Bronze is','Shadow Stick 1.6g, in Bronze and Bellini, is')
S('16136487272788',desc='Shop Bobbi Brown Long-Wear Cream Shadow Stick 1.6g in Bronze and Bellini. A waterproof, crease-resistant cream eyeshadow stick that blends with a fingertip.')
R('16139793367380',r'(<li><strong>Almond:</strong>[^<]*</li>)',r'\1\n<li><strong>38 Neutral Sand:</strong> a sand shade with a neutral undertone.</li>',True)
R('16139793367380','We stock three: Warm Porcelain, Golden Natural and Almond.','We stock four: Warm Porcelain, Golden Natural, Almond and 38 Neutral Sand.')
R('16139793367380','<h3>Which shades are available?</h3><p>Warm Porcelain, Golden Natural, Almond and 38 Neutral Sand. Tap one to see its photos and price.</p>','')
R('16140822905172',r'(<li><strong>114N Cappuccino:</strong>[^<]*</li>)',r'\1\n<li><strong>107C:</strong> a shade with a cool undertone.</li>\n<li><strong>116.5W:</strong> a shade with a warm undertone.</li>',True)
R('16140822905172','We stock four: 102.5C Porcelain, 105N Nude, 108.5W Cashew and 114N Cappuccino.','We stock six: 102.5C Porcelain, 105N Nude, 107C, 108.5W Cashew, 114N Cappuccino and 116.5W.')
R('16140822905172','<h3>Which shades are available?</h3><p>102.5C Porcelain, 105N Nude, 108.5W Cashew, 114N Cappuccino, 107C and 116.5W. Tap one to see its photos and price.</p>','')
# options
L='16179413975380'
R(L,'inspired by nine places around the world.','inspired by places around the world.')
R(L,'<strong>Weight:</strong> 190g / 6.7 oz','<strong>Weight:</strong> 190g / 6.7 oz; 600g / 21.2 oz for the scents marked 600g')
R(L,'There are nine. Tap a scent','There are twelve scents in the 190g candle, and Figuier Amalfi, Neroli Casablanca and Santal Goa also come as a larger 600g candle. Tap a scent')
R(L,r'<h3>Which options are available\?</h3><p>[^<]*</p>','',True)
S(L,desc='Shop Lalique Voyage de Parfumeur Scented Candles in 190g and 600g, with scents from Figuier Amalfi and Santal Goa to Yuzu Shikoku. Free UK delivery over £40.')
A='16199708508500'
R(A,'Arabian perfume for your home, in ten scents.','Arabian perfume for your home, in a choice of scents.')
R(A,'<strong>Volume:</strong> 300ml / 10.1 fl oz','<strong>Volume:</strong> 300ml / 10.1 fl oz; Mohra 450ml / 15.2 fl oz')
R(A,'<strong>Generous 300ml can:</strong>','<strong>Generous can:</strong>')
R(A,'There are ten. Tap a scent','There are eleven: ten in the 300ml can and Mohra in a 450ml can. Tap a scent')
R(A,r'<h3>Which options are available\?</h3><p>[^<]*</p>','',True)
S(A,desc='Shop Lattafa Air Freshener in eleven Arabian-style scents, including Asad, Maahir, Al Qiam Gold, Affection and Mohra 450ml. Free UK delivery over £40.')
for pid,c in C.items():
    st,sd=c['seo']['title'],c['seo']['description']
    print(pid,len(st),len(sd),c['title'] if len(st)>60 or not 120<=len(sd)<=160 else '')
json.dump(C,open('copy_final.json','w'),ensure_ascii=False,indent=1)
