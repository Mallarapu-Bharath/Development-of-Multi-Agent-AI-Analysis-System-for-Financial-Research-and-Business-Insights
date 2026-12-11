graph = {
    1 : [2, 3],
    2 : [4, 5],
    3 : [6, 1],
    4 : [2],
    5 : [6],
    6 : [3],
    7 : [3]
}

visit = set()

def dfs(node):
    if node is not visit:
        print(node, end = ' ')
        visit.add(node)
        
        for i in node:
            dfs(i)
dfs('1')