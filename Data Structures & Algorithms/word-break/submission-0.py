class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word: str) -> None:
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.is_end = True

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        N = len(s)
        # 사전의 모든 단어를 Trie에 저장
        trie = Trie()

        for word in wordDict:
            trie.insert(word)

        dp = [False] * (N + 1)
        dp[0] = True
        
        for i in range(N):
            if not dp[i]:
                continue
            current = trie.root

            for j in range(i, N):
                char = s[j]

                if char not in current.children:
                    break
                current = current.children[char]

                if current.is_end:
                    dp[j + 1] = True
            
        return dp[N]