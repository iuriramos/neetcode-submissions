class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.count = n

    def find(self, node: int):
        parent = self.parent
        if node != parent[node]:
            parent[node] = self.find(parent[node])
        return parent[node]

    def union(self, u: int, v: int):
        ru, rv = self.find(u), self.find(v)
        if ru == rv:
            return 
        if self.size[ru] < self.size[rv]:
            ru, rv = rv, ru
            u, v = v, u # Optional: 
        self.parent[rv] = ru
        self.size[ru] += self.size[rv]
        self.count -= 1

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = DSU(n)
        for a, b in edges:
            dsu.union(a, b)
        return dsu.count
        