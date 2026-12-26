class FenwickTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)
    def update(self, i: int, delta: int):
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i
    def query(self, i: int) -> int:
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total
    
class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        unique_sorted = sorted(set(nums))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted,  start=1)}

        ft = FenwickTree(len(unique_sorted))
        res = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            cnt = ft.query(coord_map[nums[i]] - 1)
            res[i] = cnt
            ft.update(coord_map[nums[i]], 1)
        return res
