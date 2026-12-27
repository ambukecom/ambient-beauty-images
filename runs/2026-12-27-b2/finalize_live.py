"""python3 finalize_live.py N query_result.json -> live_fin_N_*.txt (fileUpdate detach + productReorderMedia)"""
import json,sys
N=sys.argv[1]; Q=json.load(open(sys.argv[2]))['data']['nodes']
plan={x['pid']:x for x in json.load(open(f'live_plan_{N}.json'))}
P=json.load(open('live_prod.json'))
files=[];reorders=[];notready=[];done={}
for n in Q:
  pid=n['id'].split('/')[-1]; x=plan[pid]
  oldids={m['id'] for m in P[pid]['media']['nodes']}
  new=[m for m in n['media']['nodes'] if m['id'] not in oldids]
  if len(new)!=len(x['add']): print('COUNT MISMATCH',x['bc'],len(new),len(x['add'])); continue
  if any(m['status']!='READY' for m in new): notready.append((x['bc'],[m['status'] for m in new])); continue
  kinds={a['kind']:m['id'] for a,m in zip(x['add'],new)}
  still=[m['id'] for m in n['media']['nodes'] if m['id'] in x['remove']]
  for mid in still: files.append('{id:"%s",referencesToRemove:["%s"]}'%(mid.replace('MediaImage','MediaImage'),n['id']))
  # final order: main, box, then the rest in current order
  rest=[m['id'] for m in n['media']['nodes'] if m['id'] not in x['remove'] and m['id'] not in kinds.values()]
  cur_main=[m for m in rest if m in {mm['id'] for mm in P[pid]['media']['nodes']}]
  from live_cls import cls
  def k(mid):
    for mm in P[pid]['media']['nodes']:
      if mm['id']==mid: return cls(mm['image']['url'],P[pid]['handle'])
  main=kinds.get('main') or next((m for m in rest if k(m)=='main'),None)
  box=kinds.get('box') or next((m for m in rest if k(m)=='box'),None)
  order=[m for m in (main,box) if m]+[m for m in rest if m not in (main,box)]
  moves=','.join('{id:"%s",newPosition:"%d"}'%(m,i) for i,m in enumerate(order))
  reorders.append('r%s:productReorderMedia(id:"%s",moves:[%s]){job{id} mediaUserErrors{field message}}'%(pid,n['id'],moves))
  done[x['bc']]=list(kinds)
print('notready',notready); print('done',len(done),'detach',len(files))
out=[]
if files: out.append('mutation{f:fileUpdate(files:[%s]){files{id} userErrors{field message code}}}'%','.join(files))
cur=[]
for r in reorders:
  if sum(map(len,cur))+len(r)>14500: out.append('mutation{'+' '.join(cur)+'}'); cur=[]
  cur.append(r)
if cur: out.append('mutation{'+' '.join(cur)+'}')
for i,m in enumerate(out): open(f'live_fin_{N}_{i}.txt','w').write(m)
print([len(m) for m in out])
json.dump(done,open(f'live_done_{N}.json','w'))
