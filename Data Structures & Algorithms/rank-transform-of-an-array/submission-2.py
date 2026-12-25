class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        if not arr:
            return []
        pairs = [(val, idx) for idx, val in enumerate(arr)]
        pairs.sort()
        result = [0] * len(arr)
        rank = 1
        prev = pairs[0][0]
        for i in range(len(arr)):
            if prev != pairs[i][0]:
                rank += 1
                result[pairs[i][1]] = rank
                prev = pairs[i][0]
            else:
                result[pairs[i][1]] = rank
        return result