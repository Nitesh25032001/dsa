class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)


def dfs_iterative(graph, start):
    visited = [False] * graph.n
    stack = [start]
    path = []

    while stack:
        node = stack.pop()

        if not visited[node]:
            visited[node] = True
            path.append(node)

            for nei in reversed(graph.adj[node]):
                if not visited[nei]:
                    stack.append(nei)

    return path
g = Graph(5)

g.add_edge(0,1)
g.add_edge(0,2)
g.add_edge(1,3)
g.add_edge(2,4)

print("DFS path:", dfs_iterative(g, 0))