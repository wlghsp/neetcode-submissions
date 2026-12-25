class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        if not arr:
            return []
        
        pairs = [(val, idx) for idx, val in enumerate(arr)]
        pairs.sort()
        
        result = [0] * len(arr)
        rank = 1
        prev = pairs[0][0]

        for val, idx in pairs:
            if prev != val:
                rank += 1
                prev = val
            result[idx] = rank

        return result