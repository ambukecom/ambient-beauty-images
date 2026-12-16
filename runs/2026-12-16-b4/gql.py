import json, hashlib, sys
ENUMS={"status"}
def lit(v,k=None):
    if isinstance(v,dict): return "{"+",".join(f"{a}:{lit(b,a)}" for a,b in v.items())+"}"
    if isinstance(v,list): return "["+",".join(lit(x) for x in v)+"]"
    if v is None: return "null"
    if isinstance(v,bool): return "true" if v else "false"
    if isinstance(v,(int,float)): return str(v)
    if k in ENUMS: return v
    return json.dumps(v,ensure_ascii=False)
V=json.load(open('vars.json'))
groups=[[1,2,3,4],[5,6,7],[8,9,10]]
for g,idx in enumerate(groups,1):
    parts=[f'p{i}: productSet(synchronous:true, input:{lit(V[f"i{i}"])}){{ product{{ id variants(first:1){{nodes{{id inventoryItem{{id}}}}}} }} userErrors{{ field message }} }}' for i in idx]
    m="mutation{"+" ".join(parts)+"}"
    open(f'ps{g}.txt','w').write(m)
    print(g,len(m),hashlib.sha256(m.encode()).hexdigest(), f'{__import__("os").getcwd()}/ps{g}.txt')
