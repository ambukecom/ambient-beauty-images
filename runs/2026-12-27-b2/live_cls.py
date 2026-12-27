import re
def stem(u): return u.split('/')[-1].split('?')[0].rsplit('.',1)[0].lower()
def cls(u,handle):
  s=stem(u)
  s=re.sub(r'_[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$','',s)
  box=s.endswith('-with-box')
  if box: s=s[:-9]
  s=re.sub(r'(-fix\d{8}[a-z0-9]*|-v\d+)$','',s)
  if s==handle: return 'box' if box else 'main'
  return 'extra'
