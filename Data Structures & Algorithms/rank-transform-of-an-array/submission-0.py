class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        unique_sorted = sorted(set(arr))

        coord_map = {val: idx for idx, val in enumerate(unique_sorted)}

        return [coord_map[x] + 1 for x in arr]
