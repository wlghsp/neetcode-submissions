class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_len = 0
        zeroes = 0
        left = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                zeroes += 1
            
            while zeroes == 2:
                if nums[left] == 0:
                    zeroes -= 1

                left += 1
            max_len = max(max_len, right - left + 1)
        return max_len