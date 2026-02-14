import itertools
def crypto(a,b,c):
    x=tuple(set.union(set(a),set(b),set(c)))
    y=list(itertools.permutations(range(10),len(x)))
    for i in y:
        d=dict(tuple(zip(x,i)))
        e=0
        f=0
        g=0
        l=len(a)
        for j in a:
            e=e+pow(10,l)*d[j]
            l=l-1
        l=len(b)
        for j in b:
            f=f+pow(10,l)*d[j]
            l=l-1
        l=len(c)
        for j in c:
            g=g+pow(10,l)*d[j]
            l=l-1
        if (e+f == g and d[a[0]]!=0 and d[b[0]]!=0 and d[c[0]]!=0):
            return(d)

print(crypto("send","more","money"))