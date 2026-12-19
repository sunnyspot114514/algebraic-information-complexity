from fractions import Fraction
for m in range(2,5):
 for k in range(2,5):
  blocks=[((1<<k)-1)<<(i*k) for i in range(m)]
  def rank(s):
   return s.bit_count()-max(0,sum(s&b==b for b in blocks)-1)
  best=min(Fraction(sum(rank(s|b) for b in blocks),m*k)
           for s in range(1<<(m*k)) if any(s&b==b for b in blocks))
  expected=1+Fraction((m-1)*(k-1),m*k)
  assert best==expected
  print(m,k,best)
