class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[float('inf')] * (n + 1) for _ in range(m + 1)]
        dp[0][1] = 0

        for x in range(1, m + 1):
            for y in range(1, n + 1):
                dp[x][y] = min(dp[x - 1][y], dp[x][y - 1]) + grid[x - 1][y - 1]

        return dp[m][n]