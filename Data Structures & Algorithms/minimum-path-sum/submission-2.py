class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[float('inf')] * (n + 1) for _ in range(m + 1)]
        dp[m - 1][n] = 0

        for x in range(m - 1, -1, -1):
            for y in range(n - 1, -1, -1):
                dp[x][y] = min(dp[x + 1][y], dp[x][y + 1]) + grid[x][y]

        return dp[0][0]