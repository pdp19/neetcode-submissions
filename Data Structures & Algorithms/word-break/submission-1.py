class Trie:
    def __init__(self):
        self.children = {}
        self.isEoW = False
        self.word = None
    def insert(self, word):
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Trie()
            node = node.children[ch]
        node.isEoW = True
        node.word = word

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # root = Trie()
        # for word in wordDict:
        #     root.insert(word)
        # visited = set()
        # n = len(s)
        # def dfs(i):
        #     if n == i:
        #         return True
        #     if i in visited:
        #         return False
        #     node = root
        #     for j in range(i, n):
        #         if s[j] not in node.children:
        #             break
        #         node = node.children[s[j]]
        #         if node.isEoW and dfs(j+1):
        #             return True
        #     visited.add(i)
        #     return False
        # return dfs(0)

        # DP
        n = len(s)
        words = set(wordDict)
        dp = [False] * (n+1)
        dp[0] = True
        for i in range(n):
            if dp[i]:
                for j in range(i+1, n+1):
                    if s[i:j] in words:
                        dp[j] = True
        return dp[n]





        
        # temp = set(wordDict)
        # l,r = 0, 0
        # node = root
        # for i, ch in enumerate(s):
        #     if ch not in node.children:
        #         return False
        #     node = node.children[ch]
        #     if node.isEoW and node.word == s[l:i+1]:
        #         l = i+1
        #         node = root
        # return True
            
        