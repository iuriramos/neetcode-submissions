class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.count = n
    
    def find(self, node):
        parent = self.parent
        if node != parent[node]:
            parent[node] = self.find(parent[node])
        return parent[node]

    def union(self, u, v):
        root_u, root_v = self.find(u), self.find(v)
        if root_u == root_v:
            return 
        # invariant: parent[u] != parent[v]
        size_u, size_v = self.size[root_u], self.size[root_v]
        if size_u < size_v:
            u, v = v, u
            root_u, root_v = root_v, root_u
        # invariant: u >= v
        self.size[root_u] += self.size[root_v]
        self.parent[root_v] = root_u 
        self.count -= 1
    
    def connected(self, u, v):
        root_u, root_v = self.find(u), self.find(v)
        return root_u == root_v
    
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0]) if grid else 0
        if m < 0 or n < 0:
            return 0
        
        def index(r, c):
            return r * n + c

        water_area = 0
        for r, row in enumerate(grid):
            for c, land in enumerate(row):
                if land == '0':
                    water_area += 1

        dsu = DSU(m * n)
        for r, row in enumerate(grid):
            for c, land in enumerate(row):
                if land == '1':
                    for rr, cc in ((r, c+1), (r+1, c), (r, c-1), (r-1, c)):
                        if 0 <= rr < m and 0 <= cc < n and grid[rr][cc] == '1':
                            dsu.union(index(r, c), index(rr, cc))
        
        return dsu.count - water_area

        