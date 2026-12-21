"""
TC:  
SC:
"""

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.count = 0

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> None:
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return
        
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.count -= 1

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        uf = UnionFind(m * n)

        for i in range(m):
            for j in range(n):
                if grid[i][j] != '1': continue
                uf.count += 1

                for dx, dy in [(-1, 0), (0, -1)]:
                    nx, ny = i + dx, j + dy
                    if not (0 <= nx < m and 0 <= ny < n): continue
                    if grid[nx][ny] != '1': continue

                    uf.union(i * n + j, nx * n + ny)
        return uf.count
                 