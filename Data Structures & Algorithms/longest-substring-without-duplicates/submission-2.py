class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        n = len(s)
        alphas = set()
        max_length = 0
        left, right = 0, 0
        length = 0
        while left < n and right < n:
            if s[right] not in alphas:
                alphas.add(s[right])
                right += 1
                length += 1
            else:
                alphas.discard(s[left])
                left += 1
                length -= 1
            max_length = max(max_length, length)
            
        return max_length