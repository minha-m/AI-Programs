import heapq
def astar(a,s,g,h):
    open_list = []
    g_cost={}
    f_cost={}
    g_cost={z:999 for z in a }
    f_cost={z:0 for z in a }
    g_cost[s]=0
    parent = {s:None}
    heapq.heappush(open_list,(0,s))
    while open_list:
        _,current = heapq.heappop(open_list)
        if current == g:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            print(f_cost)
            return path[::-1]
        for i in a[current]:
            if (g_cost[current]+i[1])<g_cost[i[0]]:
                g_cost[i[0]]=g_cost[current]+i[1]
                f_cost[i[0]] = g_cost[i[0]]+h[i[0]]
                parent[i[0]]=current
                heapq.heappush(open_list,(f_cost,i[0]))

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 6)],
    'C': [('E', 2)],
    'D': [('F', 4)],
    'E': [('F', 1)],
    'F': []
}

heuristic = {
    'A': 6,
    'B': 4,
    'C': 4,
    'D': 2,
    'E': 1,
    'F': 0
}

start = 'A'
goal = 'F'

path = astar(graph, start, goal, heuristic)
print("Shortest Path:", path)