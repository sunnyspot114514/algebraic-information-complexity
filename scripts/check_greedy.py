"""Exact finite-field check of the Greedy lower-bound construction.
No external dependencies. Enumerates all representations via the known kernel.
"""
from itertools import product
from math import isqrt
from fractions import Fraction

def prime(n):
    n = max(2, n)
    while any(n % p == 0 for p in range(2, isqrt(n)+1)):
        n += 1
    return n

def rank(cols, q):
    basis = {}
    for col in cols:
        v = list(col)
        for i in range(len(v)):
            if not v[i]:
                continue
            if i in basis:
                a = v[i]
                v = [(x-a*y)%q for x,y in zip(v,basis[i])]
            else:
                a = pow(v[i], -1, q)
                basis[i] = [(a*x)%q for x in v]
                break
    return len(basis)

def experiment(nu, s, field=None, rows=None, block_size=None):
    assert 1 <= nu < s
    q = field or prime(s)
    ell = block_size if block_size is not None else s-nu
    ambient = s+nu*(ell-1)
    M = s+nu*ell
    # O is the standard basis of the hub subspace.
    hub = [tuple(int(i==j) for i in range(ambient)) for j in range(s)]
    v = rows or [tuple(pow(j,k,q) for j in range(s)) for k in range(nu)]
    D = hub[:]
    for k in range(nu):
        auxiliaries = [
            tuple(int(i==s+k*(ell-1)+j) for i in range(ambient))
            for j in range(ell-1)]
        D += auxiliaries
        D.append(tuple(( (v[k][i] if i<s else 0) -
                        sum(a[i] for a in auxiliaries))%q
                       for i in range(ambient)))
    assert len(D)==M and rank(D,q)==ambient and M-ambient==nu
    # Every representation of a hub vector has coefficients constant on
    # each auxiliary block; varying these nu constants enumerates the
    # entire kernel coset. Encode supports as integer masks.
    coeffs=[]
    for lam in product(range(q),repeat=nu):
        shift=tuple(sum(lam[k]*v[k][j] for k in range(nu))%q
                    for j in range(s))
        extra=sum(((1<<ell)-1) << (s+k*ell)
                  for k,c in enumerate(lam) if c)
        coeffs.append((shift,extra))
    bought=0
    for k,target in enumerate(v+[tuple(int(i==j) for i in range(s))
                                  for j in range(s)]):
        best=None
        minima=set()
        for shift,extra in coeffs:
            supp=extra | sum(1<<j for j in range(s)
                              if (target[j]-shift[j])%q)
            add=supp & ~bought
            cost=add.bit_count()
            if best is None or cost<best:
                best=cost
                minima={add}
            elif cost==best:
                minima.add(add)
        if k<nu:
            assert minima=={((1<<ell)-1) << (s+k*ell)}, (nu,s,k,best)
        else:
            assert best<=1
        bought |= min(minima)
        current=[D[i] for i in range(M) if bought>>i&1]
        assert rank(current+[target+(0,)*(ambient-s)],q)==rank(current,q)
    assert bought.bit_count()==nu*ell+s-nu
    assert rank(hub,q)==s  # every e_j is demanded, and O attains s
    return q, M, bought.bit_count(), s

def main():
    print("nu,s,q,columns,greedy,opt,ratio")
    for nu, sizes in [(1,(8,16,32,64)),(2,(8,16,32,64)),(3,(8,12,16))]:
        for s in sizes:
            q,M,g,opt=experiment(nu,s)
            print(f"{nu},{s},{q},{M},{g},{opt},{float(Fraction(g,opt)):.6f}")
    print("binary simplex")
    print("nu,s,q,columns,greedy,opt,ratio")
    for nu in (2,3,4):
        for t in (2,4,8):
            columns=[p for p in product(range(2),repeat=nu) if any(p)]*t
            s=len(columns)
            rows=[tuple(p[k] for p in columns) for k in range(nu)]
            ell=t*2**(nu-1)-1
            q,M,g,opt=experiment(nu,s,field=2,rows=rows,block_size=ell)
            print(f"{nu},{s},{q},{M},{g},{opt},{float(Fraction(g,opt)):.6f}")
    print("PASS: all 20 dictionaries; exact minimum acquisition at every request")

if __name__=="__main__":
    main()
