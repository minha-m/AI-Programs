def get(g,n):
    for i in range(65,65+n):
        i = chr(i)
        g[i]=input("Enter the neighbours of "+i+" separated by space ").split(' ')

def dfs(v,pathd):
  
    #print(v)
    pathd.append(v)
    visited.add(v)
    for i in g[v]:
        if i not in visited:
            dfs(i,pathd)
    return pathd

def bfs(v):
    q=[]
    pathb=[]
    q.append(v)
    while q:
        c = q.pop(0)
        if c not in visited:
            #print(c)
            visited.add(c)
            pathb.append(c)
        for i in g[c]:
            q.append(i)
    return pathb

g={}
#get(g,3)
g = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}
visited = set()
print("DFS")
pathd=[]
print(dfs('A',pathd))
print(len(pathd))
visited = set()
print("BFS")
print(bfs('A'))