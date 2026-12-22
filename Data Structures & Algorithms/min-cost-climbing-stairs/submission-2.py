class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * (n + 1)

        def dfs(x):
            if x == 0 or x == 1:
                return 0
            
            if dp[x] != -1:
                return dp[x]

            dp[x] = 0

            dp[x] = min(dfs(x - 1) + cost[x - 1], dfs(x - 2) + cost[x - 2])

            return dp[x]

        return dfs(n)
