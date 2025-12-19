class GraphColoring:
    def __init__(self, n, k, graph):
        self.V = n
        self.numOfColors = k
        self.graph = graph
        self.color = [0] * n

    def isPossible(self, v, c):
        for i in range(self.V):
            if self.graph[v][i] == 1 and self.color[i] == c:
                return False
        return True

    def solve(self, v):
        if v == self.V:
            return True

        for c in range(1, self.numOfColors + 1):
            if self.isPossible(v, c):
                self.color[v] = c
                if self.solve(v + 1):
                    return True
                self.color[v] = 0

        return False

    def graphColoring(self):
        if self.solve(0):
            print(f"Coloring Possible with {self.numOfColors} Colors")
            print("Color Assignment:", self.color)
        else:
            print(f"Coloring Not Possible with {self.numOfColors} Colors")


file = open("input.txt", "r")
data = list(map(int, file.read().split()))
file.close()

N = data[0]
M = data[1]
K = data[2]

edges = data[3:]

graph = [[0 for _ in range(N)] for _ in range(N)]

index = 0
for _ in range(M):
    u = edges[index]
    v = edges[index + 1]
    graph[u][v] = 1
    graph[v][u] = 1
    index += 2

gc = GraphColoring(N, K, graph)
gc.graphColoring()
