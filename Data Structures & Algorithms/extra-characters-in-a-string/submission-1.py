class Trie:
    def __init__(self):
        self.children = {}
        self.isEoW = False
    
    def insert(self, word):
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Trie()
            node = node.children[ch]
        node.isEoW = True

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        # Greedy
        # temp = set(dictionary)
        # n = len(s)
        # l, r = 0, 1
        # while r < n:
        #     sub = s[l:r]
        #     if sub in temp:
        #         l = r
        #         r = r + 1
        #     else:
        #         r += 1
        # return n-l

        # DP
        # n = len(s)
        # temp = set(dictionary)
        # dp = [0]* (n+1)
        # for i in range(1, n+1):
        #     dp[i] = dp[i-1] + 1
        #     for j in range(i):
        #         if s[j:i] in temp:
        #             dp[i] = min(dp[i], dp[j])
        # return dp[n]

        #Trie
        n = len(s)
        root = Trie()
        for word in dictionary:
            root.insert(word)
        dp = [0] * (n+1)
        for l in range(n-1,-1,-1):
            node = root
            dp[l] = dp[l+1] + 1
            for r in range(l, n):
                ch = s[r]
                if ch in node.children:
                    node = node.children[ch]
                else:
                    break
                if node.isEoW:
                    dp[l] = min(dp[l], dp[r+1])
        return dp[0]



