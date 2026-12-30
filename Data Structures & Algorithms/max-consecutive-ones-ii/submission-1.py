class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        longest_sequence = 0
        left = 0
        num_zeroes = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                num_zeroes += 1
                
            while num_zeroes == 2:
                if nums[left] == 0:
                    num_zeroes -= 1
                left += 1   

            longest_sequence = max(longest_sequence, right - left + 1)

        return longest_sequence