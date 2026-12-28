class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self.build(nums, 1, 0, self.n - 1)
    def build(self, nums, node, start, end):
        if start == end:
            self.tree[node] = nums[start]
            return
        mid = (start + end) // 2
        self.build(nums, node * 2, start, mid)
        self.build(nums, node * 2 + 1, mid + 1, end)
        self.tree[node] = self.tree[node * 2] + self.tree[node * 2 + 1]
    def update(self, node, start, end, index, val):
        if start == end:
            self.tree[node] += val
            return

        mid = (start + end) // 2
        if index <= mid:
            self.update(node * 2, start, mid, index, val)
        else:
            self.update(node * 2 + 1, mid + 1, end, index, val)
        self.tree[node] = self.tree[node * 2] + self.tree[node * 2 + 1]
    def query(self, node, start, end, left, right):
        if right < start or end < left:
            return 0
        if left <= start and end <= right:
            return self.tree[node]
        mid = (start + end) // 2
        left_sum = self.query(node * 2, start, mid, left, right)
        right_sum = self.query(node * 2 + 1, mid + 1, end, left, right)
        return left_sum + right_sum        

class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        unique_sorted = sorted(set(nums))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted)}
        res = [0] * (len(nums))
        st = SegmentTree([0] * len(unique_sorted))
        for i in range(len(nums) - 1, -1, -1):
            rank = coord_map[nums[i]]
            res[i] = st.query(1, 0, st.n - 1, 0, rank - 1)
            st.update(1, 0, st.n - 1, rank, 1)
        return res
