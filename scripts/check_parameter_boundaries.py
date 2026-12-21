from itertools import combinations,product
count=checks=0
for a,b in combinations((3,5,6,7),2):
 D=(1,2,4,a,b)
 H=[((a>>j)&1)+2*((b>>j)&1) for j in range(3)]+[1,2]
 sp=[{0}]
 for s in range(1,32):
  bit=s&-s; old=sp[s^bit]; sp.append(old|{x^D[bit.bit_length()-1] for x in old})
 for x,y in product(range(1,8),repeat=2):
  for w in ((1,)*5,(1,2,3,4,5)):
   def cost(s): return sum(w[j] for j in range(5) if s>>j&1)
   opt=min(cost(s) for s in range(32) if {x,y}<=sp[s])
   best=100
   for z in range(16):
    s=0
    for j,h in enumerate(H):
     sig=((x>>j)&1)+2*((y>>j)&1) if j<3 else 0
     v=(z&3 if h&1 else 0)^(z>>2 if h&2 else 0)
     if sig!=v:s|=1<<j
    best=min(best,cost(s))
   assert best==opt
   def search(s,k):
    if k<0:return False
    v=next((v for v in (x,y) if v not in sp[s]),None)
    if v is None:return True
    E=31^s
    for j in range(5):
     if E>>j&1 and v not in sp[31^(E^(1<<j))]:E^=1<<j
    return any(search(s|1<<j,k-w[j]) for j in range(5) if E>>j&1)
   for k in range(opt+1):
    assert search(0,k)==(k==opt)
    checks+=1
   count+=1
print(count,checks)
