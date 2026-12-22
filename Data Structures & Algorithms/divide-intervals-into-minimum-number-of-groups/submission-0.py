class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        events = []
        for start, end in intervals:
            events.append((start, 1))
            events.append((end + 1, -1))

        events.sort()

        min_groups = 0
        groups = 0
        for _, change in events:
            groups += change
            min_groups = max(min_groups, groups)
        return min_groups