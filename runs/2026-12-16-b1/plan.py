import json
exec(open('cand.py').read()); exec(open('order.py').read())
F={"3386460151979":"1DmacFt8L9gnYw6Wu4o2VpQ9En3MrUZqV","3386460086325":"1xvoiFIik7X1e9Q1-aeqCs0T6D7SSZv1p","3386460146968":"1LgoufBHNzJWYrql6BKEyKrYuG1GZ5TCL","5425039222042":"1S-_fLJNbHEEdYyv7j9Q-DgRzkTfuI8U5","3380810378801":"13Q37gNz-tB2N9mshKPuJDRUGmhiGyPSL","3380810378863":"1FD164o1s_XgmHIa26vxX0mTJNE1CFL7X","0716170235462":"1R0J9MC8MlmUZrbibVa-OLS7Xn7F4nqAG","0716170228952":"1QlML5ilh8oUHzLHwENCUATwUhJ_yjtnQ","3274872450646":"1s9bpqKM8DiHVQEKW1qNnutMRifX1hTHd","3274872481640":"1Xu6i1Xm35b58eyQn3Bv872WOUXYvln7w",
"5425017735755":"1EDVeEnTU7mf3Ok0EypPEjG8JdKAGnQbF","0085715962324":"1grKvAolmyuk6rvUW3QMQOka7YAdkwXza","0085715950444":"1ElHMITpuLBOXkYQ6WdAtX8LOFhs5Vqpu","0022548173701":"1SCINArx6guqCDHwqtRhxOXPyv9LXqQ8S","0020714215552":"1vG-Rd1a6f5XmBUP9PDVuytUrAd6UU92M","8809598452305":"1Z9TiCznymtbLZ92M_RGkpsuR7bM-Hdqk","0716170228938":"1ifbZayldw5Tl7wiHk3h3eoQ793loNeR5","0716170219738":"1xojhRYEnl7jGKSfpEkCYBb6uqfTsUHbi","3423222081416":"1rfC_P9eTtNDPVjV6lS9-gzyYO1rGygNY","5060412679459":"1kpcEv_dt0Yvv6h7vLTGKflYj6RTZchzn",
"0022548432655":"10M_zYcbUdHRulvCaRJRIl65Ro_DcFfqL","0085715952172":"19uQOF9OhkW4ToN-N9dH3hDojS19u0fcu","0849017016242":"1LKDKLi7k3LIrTx7UFft0DcxDm54ClEdO","0849017016334":"1GUFT3m1kJjqpuhZuCSPrsaYJ02HsU778","8809598452442":"1cuX6N9o_0aI50kvZ9Rj05Jy8YIlmyP9D","8809598453630":"17GuRgB_1An4e3thGV8DvLc6icp1oqYMU","0716170192888":"1nrLecX-pj6lct_PnHDp9YhUDGqMvszNl","0716170276380":"1DbznzpHFxcsYGaWSPQw8PiS-2OYIpWaJ","5056179307742":"1TeKGIc6W8aMl1VU5eTYqolftRxtVrEpZ","4035773063743":"13TWr9C_oIqoH477QhlZtuE26uUP3vyBt",
"8054754405057":"1FzaONSnrGRIFsDfuZ-utvrKEC9WYmHxw","7640233341025":"1kmhNV-3hJyO2NdAs9laGEZPf_VNmP4LP","0085805260637":"1I-f4s_zkVexp5zEc3jQXOTmLf2B7kDsV","0085805378622":"1it0sATSyRvCgDpXKnfTmEas_1xS7RlUh","8809598456983":"1KCajIFZuE89RF6kEh90yfOPLX4ELNqB8","0085805197865":"1b4p9ADBl5BCdcqdcq-d-4wCgc5bOepQv","0716170145686":"1FWONFZr6HnY6QvjrOy7cRBbm9cK5f-s2","0716170090924":"1daVEKqB7bohlDj_TKGvUCMpOtwzOQtxm","5056179303515":"1uOBUrxsmzJdJ1XHZ0M67wnHCh4QWtKQq","5056179305373":"1UZrcZ4_SK3r6ry5BGh2SLOx48FHTmiE6"}
d={c[7]:c for c in C}; T={1:"00:10",2:"06:10",3:"12:10",4:"18:10"}
rows=[];plan=[];r=1064
for b,v in order.items():
  for bc in v:
    c=d[bc]; nm=' '.join(c[2].split()); fn=bc+' - '+nm; link="https://drive.google.com/drive/folders/"+F[bc]
    rows.append(["16/12/2026",str(b),T[b],c[0],c[1],nm,bc,fn,link,"planned"])
    plan.append(dict(batch=b,cat=c[0],brand=c[1],name=nm,form=c[3],size=c[4],unit=c[5],gender=c[6],bc=bc,price=c[8],qty=c[9],folder_name=fn,folder=link,plan_row=r)); r+=1
json.dump(plan,open('plan40.json','w'),indent=0,ensure_ascii=False)
json.dump(rows,open('planrows.json','w'),ensure_ascii=False)
