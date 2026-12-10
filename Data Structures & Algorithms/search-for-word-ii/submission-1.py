class Trie:
    def __init__(self):
        self.child = {}
        self.word = None
        self.isEoW = False
    def insert(self, word):
        node = self
        for ch in word:
            if ch not in node.child:
                node.child[ch] = Trie()
            node = node.child[ch]
        node.isEoW = True
        node.word = word
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        lr, lc = len(board), len(board[0])
        node = Trie()
        res = []
        for word in words:
            node.insert(word)
        def dfs(node, i, j):
            if i < 0 or i >= lr or j < 0 or j >= lc or board[i][j] == "#":
                return False
            if board[i][j] not in node.child:
                return False
            else:
                node = node.child[board[i][j]]
                if node.isEoW:
                    res.append(node.word)
                    node.isEoW = False
            temp = board[i][j]
            board[i][j] = "#"
            dfs(node, i-1, j)
            dfs(node, i+1, j)
            dfs(node, i, j-1)
            dfs(node, i, j+1)
            board[i][j] = temp
        for i in range(lr):
            for j in range(lc):
                if board[i][j] in node.child:
                    dfs(node, i, j)
        return res        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # lr, lc = len(board), len(board[0])
        # n = len(words)
        # res = []
        # def dfs(word, i, j, idx):
        #     if idx == len(word):
        #         return True
        #     if i < 0 or i >= lr or j < 0 or j >= lc or board[i][j] == "#":
        #         return False
        #     if board[i][j] != word[idx]:
        #         return False
        #     else:
        #         idx += 1
        #     temp = board[i][j]
        #     board[i][j] = "#"
        #     found = (
        #         dfs(word, i+1, j, idx) or
        #         dfs(word, i-1, j, idx) or
        #         dfs(word, i, j+1, idx) or
        #         dfs(word, i, j-1, idx)
        #     )
        #     board[i][j] = temp
        #     return found
        # for i in range(lr):
        #     for j in range(lc):
        #         for word in words:
        #             if word[0] == board[i][j]:
        #                 if dfs(word, i, j, 0):
        #                     res.append(word)
        # return res
        