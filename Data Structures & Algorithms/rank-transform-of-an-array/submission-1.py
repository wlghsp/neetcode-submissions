from bisect import bisect_left

class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        unique_sorted = sorted(set(arr))

        return [bisect_left(unique_sorted, x) + 1 for x in arr]


