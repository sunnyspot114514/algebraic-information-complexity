# Binary dual-cover primal-dual check; standard library only.
from itertools import combinations, product

def run():
    count=0
    worst=0
    for extras in combinations(range(1,8),2):
        if any(x in (1,2,4) for x in extras): continue
        D=(1,2,4)+extras
        m=len(D)
        span=[{0} for _ in range(1<<m)]
        for s in range(1,1<<m):
            b=s&-s
            old=span[s^b]
            span[s]=old|{x^D[b.bit_length()-1] for x in old}
        for demands in product(range(1,8),repeat=3):
            for w in ((1,)*m,(1,2,3,4,5)):
                slack=list(w); S=0; dual=0
                for v in demands:
                    while v not in span[S]:
                        U=((1<<m)-1)^S
                        E=U
                        for j in range(m):
                            b=1<<j
                            if E&b and v not in span[((1<<m)-1)^(E^b)]:
                                E^=b
                        js=[j for j in range(m) if E>>j&1]
                        assert 1<=len(js)<=3
                        d=min(slack[j] for j in js)
                        dual+=d
                        for j in js: slack[j]-=d
                        S|=1<<next(j for j in js if slack[j]==0)
                    assert v in span[S]
                opt=min(sum(w[j] for j in range(m) if s>>j&1)
                        for s in range(1<<m) if all(v in span[s] for v in demands))
                cost=sum(w[j] for j in range(m) if S>>j&1)
                assert dual<=opt and cost<=3*dual
                worst=max(worst,cost/opt);count+=1
    print(f"PASS {count} sequences/weight instances; maximum observed ratio {worst:g}")
if __name__=="__main__": run()
