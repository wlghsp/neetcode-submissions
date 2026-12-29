class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self._build(nums, 1, 0, self.n - 1)
    def _build(self, nums, node, start, end):
        if start == end:
            self.tree[node] = (nums[start], nums[start])
            return
        mid = (start + end) // 2
        self._build(nums, node * 2, start, mid)
        self._build(nums, node * 2 + 1, mid + 1, end)
        min_val = min(self.tree[node * 2][0], self.tree[node * 2 + 1][0])
        max_val = max(self.tree[node * 2][1], self.tree[node * 2 + 1][1])
        self.tree[node] = (min_val, max_val)

    def query(self, left, right):
        return self._query(1, 0, self.n - 1, left, right)
    def _query(self, node, start, end, left, right):
        if right < start or end < left:
            return (float('inf'), float('-inf'))
        if left <= start and end <= right:
            return self.tree[node]
        mid = (start + end) // 2
        l = self._query(node * 2, start, mid, left, right)
        r = self._query(node * 2 + 1, mid + 1, end, left, right)
        return (min(l[0], r[0]), max(l[1], r[1]))

class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        st = SegmentTree(nums)
        max_length = 0
        left = 0
        for right in range(len(nums)):
            min_val, max_val = st.query(left, right)
            while max_val - min_val > limit:
                left += 1
                min_val, max_val = st.query(left, right)
            max_length = max(max_length, right - left + 1)
        return max_length