from functools import lru_cache
from fractions import Fraction
from itertools import combinations

def solve(D):
 m=len(D); full=(1<<m)-1
 spans=[1]*(1<<m)
 for s in range(1,full+1):
  b=s&-s; v=D[b.bit_length()-1]; p=spans[s^b]; spans[s]=p|sum(1<<(i^v) for i in range(p.bit_length()) if p>>i&1)
 costs=[s.bit_count() for s in range(full+1)]
 @lru_cache(None)
 def opt(w):return min(costs[s] for s in range(full+1) if spans[s]&w==w)
 @lru_cache(None)
 def game(s,w,greedy):
  ans=Fraction(costs[s],opt(w)) if w!=1 else Fraction(0)
  for v in range(1,spans[full].bit_length()):
   if not spans[full]>>v&1 or w>>v&1:continue
   nw=w|sum(1<<(i^v) for i in range(w.bit_length()) if w>>i&1)
   if spans[s]>>v&1: choices=[s]
   else:
    choices=[t for t in range(full+1) if t&s==s and spans[t]>>v&1]
    if greedy:
     k=min(costs[t] for t in choices);choices=[t for t in choices if costs[t]==k]
   ans=max(ans,min(game(t,nw,greedy) for t in choices))
  return ans
 return game(0,1,False),game(0,1,True)
if __name__=='__main__':
 for r in (3,4):
  base=tuple(1<<i for i in range(r)); vals=[i for i in range(1,1<<r) if i not in base]; hist={}; witness={}
  for pair in combinations(vals,2):
   d=base+pair; a=solve(d);hist[a]=hist.get(a,0)+1;witness[a]=d
  print(r,[(str(a),str(b),n,witness[a,b]) for (a,b),n in sorted(hist.items())],flush=True)
