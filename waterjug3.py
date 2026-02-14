def water_jug(a,b,c,t):
    q = [((0,0,0),[(0,0,0)])]
    v = set()
    while q:
        (x,y,z),p = q.pop(0)
        if x == t or y == t or z ==t :
            print(p)
            break
        st= [(a,y,z),(x,b,z),(x,y,c),(0,y,z),(x,0,z),(x,y,0),(max(0,x-(b-y)),min(b,x+y),z),(max(0,x-(c-z)),y,min(c,x+z)),(min(a,x+y),max(0,y-(a-x)),z),(x,max(0,y-(c-z)),min(c,y+z)),(min(a,x+z),y,max(0,z-(a-x))),(x,min(b,y+z),max(0,z-(b-y)))]
        for s in st:
            if s not in v:
                v.add(s)
                q.append((s,p+[s]))
water_jug(5,3,8,4)