class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[float('inf')] * n for _ in range(m)]

        def dfs(x, y):
            if x == m - 1 and y == n - 1:
                return grid[x][y]
            if not (0 <= x < m and 0 <= y < n):
                return float('inf')

            if dp[x][y] != float('inf'):
                return dp[x][y]

            dp[x][y] = 0

            if x + 1 < m or y + 1 < n:
                dp[x][y] = min(dfs(x + 1, y), dfs(x, y + 1)) + grid[x][y]

            return dp[x][y]
        return dfs(0, 0)