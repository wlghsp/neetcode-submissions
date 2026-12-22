class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        max_end = max(end for _, end in intervals)
        diff = [0] * (max_end + 2)

        for start, end in intervals:
            diff[start] += 1
            diff[end + 1] -= 1

        min_groups = 0
        groups = 0
        for i in range(max_end + 2):
            groups += diff[i]
            min_groups = max(min_groups, groups)
        return min_groups