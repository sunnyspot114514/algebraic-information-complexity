"""Finite sanity checks for the archived ideal encoding formulas."""
from itertools import combinations_with_replacement, permutations, product

def verify_matching():
    total=0
    for n in (2,3,4):
        N=n
        patterns=[p[::-1] for p in combinations_with_replacement(range(N+1),n)]
        ps=list(permutations(range(n)))
        count=0
        for g in patterns:
            costs=[sum(e) for e in patterns]
            opt=min(costs[a]+costs[b]
                    for a,e in enumerate(patterns) for b,f in enumerate(patterns)
                    if all(e[i]+f[j]>=g[i+j] for i in range(n) for j in range(n-i)))
            dual=max(sum(g[i+j] if i+j<n else 0 for i,j in enumerate(p)) for p in ps)
            assert opt==dual
            count+=1
        total+=count
        print(f"matching N=n={n}: {count} profiles")
    assert total==96

def verify_eval():
    for N,n in [(2,2),(2,3),(3,2),(3,3),(4,3),(3,4)]:
        d=min(N,n)
        mod=2**d
        K=[a for a in product(range(2**N),repeat=n)
           if sum(x*2**i for i,x in enumerate(a))%mod==0]
        e=[next(j for j in range(N+1) if 2**(i+j)%mod==0) for i in range(n)]
        assert len(K)==2**(N*n-d)
        assert e==[max(d-i,0) for i in range(n)]
        assert sum(e)==d*(d+1)//2
        print(f"eval N={N},n={n}: kernel={len(K)}, profile={e}")

if __name__=="__main__":
    verify_matching()
    verify_eval()
    print("PASS: 96 profiles and six finite rings")
