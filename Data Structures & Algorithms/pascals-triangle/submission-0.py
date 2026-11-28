class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ans = []

        for r in range(1, numRows + 1):
            nums = [1] * r
            if r >= 2:
                for i in range(1, r - 1):
                    nums[i] = ans[-1][i -1] + ans[-1][i]
            ans.append(nums)
        return ans