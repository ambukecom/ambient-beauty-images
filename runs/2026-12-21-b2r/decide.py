# Photo review decisions for the 2026-12-21 b2 manual re-run (contact_1..12.jpg)
import json
M,B='main','box'
# fixes: barcode -> (attach kinds, detach media ids, note K)
FIX={
'0085715169914':([M,B],['74836934361428'],'main + box uploaded'),
'8411061934524':([B],[],'box uploaded (main unchanged)'),
'3534886898019':([],[],'main is still Chanel Allure Homme Sport, not Cavalier Alor – not uploaded; box unchanged'),
'0022548432655':([B],[],'box uploaded'),
'0085715809964':([B],[],'box uploaded'),
'0085805558420':([B],[],'box uploaded'),
'0849017014606':([M,B],['76238493876564'],'main + box uploaded'),
'3274872485006':([B],[],'box uploaded'),
'3274872485037':([B],[],'box uploaded'),
'6295648972367':([B],[],'box uploaded'),
'0679602148962':([M,B],['75961309299028'],'main (bottle + gel) + set photo uploaded'),
'5060523019397':([M,B],['75440285319508'],'main + set photo uploaded'),
'0022548151631':([B],[],'second photo (bottle) uploaded'),
'3614272761445':([M,B],['75864414355796'],'main (bottle) + box uploaded'),
'3614274170429':([M],[],'main uploaded'),
'3614273843195':([M,B],['75450103693652'],'main + set photo uploaded'),
'3386460146968':([M,B],['76230499795284'],'main + box uploaded'),
'0085805069308':([M,B],['76230508708180'],'main + box uploaded'),
'0085805757748':([M],[],'main uploaded; no box photo in folder'),
'0849017013890':([M],[],'main uploaded; no box photo in folder'),
'0849017015481':([M],[],'main uploaded; box washed out (box text unreadable) – not uploaded'),
'5056179307759':([M],[],'main uploaded'),
'3380810482355':([M,B],[],'main + box uploaded'),
'3274872479753':([M,B],['76246103294292'],'main + box uploaded'),
'6297000669250':([M],[],'main uploaded'),
'5056179305250':([M],[],'main uploaded'),
}
SAME='same photos as before (no new file in folder)'
for b,k in {'6291107168234':'no main.jpg','6291107166568':'no main.jpg','8718719850060':'no main.jpg','6291107162737':'no main.jpg',
 '3534886897319':'no main.jpg','3534886897333':'no main.jpg','3534886898064':'no box.jpg','3534886898026':'no main.jpg',
 '3534886896589':'no box.jpg','3534886896572':'no main.jpg','3534886898217':'no main.jpg','3534886896565':'no main.jpg',
 '3534886897432':'no box.jpg','3534886898033':'no main.jpg','3534886896558':'no main.jpg'}.items():
    FIX[b]=([],[],f'{SAME}; {k} in folder – nothing uploaded')
# new photos: barcode -> (attach kinds, rejection note or '')
PH={
'0716170184050':([M],''),'3380810368888':([],'main: tube looks bright red – cannot confirm it is shade 04 Milky Tea Rose'),
'8411061923221':([M,B],''),'6291106069525':([M],''),'6290362348771':([M],''),'6290360832173':([M,B],''),'6290360832388':([M,B],''),
'0850051296019':([M,B],''),'6297000324838':([B],'main: bottle cropped (base and sides cut off)'),'0738678002742':([M],''),
'3666057161551':([M],''),'0642498015663':([M],''),'8058045426707':([M,B],''),'8414135877673':([M,B],''),'0022548445563':([M],''),
'8411061084052':([M,B],''),'6291107454412':([M],'box: cut-out broken – white box lost, ragged edges'),'6290362348825':([M],''),
'6290362348795':([M],''),'3495080352106':([],'main: ghost outlines above the bottle and base cut off; box: ragged cut-out'),
'6290171074700':([M,B],''),'6290171071068':([M,B],''),'0810912031968':([],'main: washed out – bottle top and label lost'),
'8719134155068':([M,B],''),'3666057161568':([M,B],''),'0018084018590':([M],''),'6290360832197':([M,B],''),
'0642498000829':([M],'box: tube washed out with ragged edges'),'0738678002797':([M],''),'0642498019395':([M],''),
'0850051296361':([M,B],''),'8411061934227':([M,B],''),'8059049001518':([M,B],''),'8058045426998':([M,B],''),'8058045426790':([M,B],''),
'8058045431008':([M,B],''),'3495080322109':([],'main: ghost outlines above the bottle and base cut off; box: cut-out broken (fragments only)'),
'3495080362105':([],'main: ghost outlines above the bottle and base cut off'),'3495080382103':([B],'main: ghost outlines above the bottle and base cut off'),
'3495080222102':([B],'main: ghost outlines above the bottle and base cut off'),'6290362348863':([M],''),'6290171074892':([M,B],''),
'6290360590127':([M,B],''),'6291106064070':([M,B],''),'6290362348801':([M],''),'6290362348832':([M],''),
'6291106066890':([],'main and box: cut-out broken – white box lost, only fragments left'),'6291107970370':([M,B],''),
'8057971187829':([M,B],''),'3380810482522':([M,B],''),
}
json.dump({'fix':FIX,'photos':PH},open('runs/2026-12-21-b2r/decisions.json','w'),indent=1)
print(len(FIX),len(PH))
