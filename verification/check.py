"""Exact four-edge patterns on every nonempty 3-graph on five vertices."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
edges=[sum(1<<v for v in e) for e in combinations(range(5),3)]
terms=[]
for choice in combinations_with_replacement(range(10),4):
    a,b,c,d=(edges[i] for i in choice)
    if a^b^c^d:
        continue
    # Multinomial multiplicity from distinct permutations of these four indices.
    counts=sorted(Counter(choice).values())
    ways={(4,):1,(2,2):6,(1,1,1,1):24}[tuple(counts)]
    terms.append((sum(1<<i for i in set(choice)),ways*3**bin(a&b&c&d).count('1'),counts))
for h in range(1,1<<10):
    m=bin(h).count('1')
    raw=sum(val for needed,val,_ in terms if h&needed==needed)
    overlap=sum(6*(3**bin(edges[i]&edges[j]).count('1')-1)
                for i,j in combinations(range(10),2) if h>>i&1 and h>>j&1)
    four=sum(val for needed,val,counts in terms if counts==[1,1,1,1] and h&needed==needed)
    assert raw-3*m*m==24*m+overlap+four
print("1023 nonempty 3-graphs on five vertices: exact excess fourth moment recovered.")
