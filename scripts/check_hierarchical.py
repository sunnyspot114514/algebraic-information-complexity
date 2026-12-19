from fractions import Fraction
print("h,k,delta,leaves,nullity,det_lower,rand_lower")
for h in range(2,5):
 k=2**h-1
 delta=2**(h-1)
 L=delta
 assert all(sum((a&b).bit_count()%2 for b in range(1,k+1))==delta for a in range(1,k+1))
 print(h,k,delta,L,h*L-k,Fraction(h*delta,k),Fraction((h+1)*delta,2*k),sep=",")
