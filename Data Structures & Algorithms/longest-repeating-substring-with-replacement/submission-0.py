class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        max_len = 0
        freq = defaultdict(int)
        left = 0

        for right in range(n):
            freq[s[right]] += 1
            if (right - left + 1) - max(freq.values()) > k:
                freq[s[left]] = freq[s[left]] - 1 if freq[s[left]] > 0 else 0
                left += 1

            max_len = max(max_len, right - left + 1)
        return max_len