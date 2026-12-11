graph = {
    'A' : ['B', 'C'],
    'B' : ['D', 'E'],
    'C' : ['F', 'A'],        
    'D' : ['B'],
    'E' : ['F'],    
    'F' : ['C']
}

VISIT = set()
def dfs(node):
    if node not in VISIT:
        print(node, end= ' ')
        VISIT.add(node)
        
        for i in graph[node]:
            dfs(i)
dfs('A')
    