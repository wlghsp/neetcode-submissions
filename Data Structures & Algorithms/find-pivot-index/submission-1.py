class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n = len(nums) 
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = nums[i] + prefix[i]
        for i in range(n):
            left_sum = prefix[i]
            right_sum = prefix[n] - left_sum - nums[i]
            if left_sum == right_sum:
                return i
        return -1
