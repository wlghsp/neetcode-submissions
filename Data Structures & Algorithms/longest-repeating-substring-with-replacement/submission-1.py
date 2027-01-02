class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        max_len = 0
        freq = defaultdict(int)
        left = 0

        for right in range(n):
            freq[s[right]] += 1
            while (right - left + 1) - max(freq.values()) > k:
                freq[s[left]] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)
        return max_len