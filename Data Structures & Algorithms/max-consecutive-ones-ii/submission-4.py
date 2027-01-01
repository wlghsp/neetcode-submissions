class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0, 0] for _ in range(n)]

        # 1. 초기 상태 설정
        dp[0][0] = nums[0]
        dp[0][1] = 1
        
        # 2. 점화식에 따라 상태 전이
        for i in range(1, n):
            if nums[i] == 1:
                dp[i][0] = dp[i - 1][0] + 1
                dp[i][1] = dp[i - 1][1] + 1
            else: # 0 인 경우
                dp[i][0] = 0
                dp[i][1] = dp[i - 1][0] + 1
        
        # 3. 최대 길이 반환
        return max(dp[i][1] for i in range(n))