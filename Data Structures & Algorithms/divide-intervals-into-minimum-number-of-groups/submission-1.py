class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        diff = [0] * 1000002

        for start, end in intervals:
            diff[start] += 1
            diff[end + 1] -= 1

        min_groups = 0
        groups = 0
        for i in range(1000002):
            groups += diff[i]
            min_groups = max(min_groups, groups)
        return min_groups