from itertools import combinations, product
count=yes=0
for k in (2,3):
    edges=[(i,j,a,b) for i,j in combinations(range(k),2) for a,b in product(range(2),repeat=2)]
    for mask in range(1<<len(edges)):
        E={e for j,e in enumerate(edges) if mask>>j&1}
        clique=any(all((i,j,x[i],x[j]) in E for i,j in combinations(range(k),2)) for x in product(range(2),repeat=k))
        eq=[(i,None,a<<i) for i in range(k) for a in range(2)]
        eq += [(i,j,(a<<i)^(b<<j)) for i,j,a,b in E]
        best=max(sum((z[i]^(0 if j is None else z[j]))==b for i,j,b in eq) for z in product(range(1<<k),repeat=k))
        assert (best==k+k*(k-1)//2)==clique
        count+=1
        yes+=clique
print(count,yes)
