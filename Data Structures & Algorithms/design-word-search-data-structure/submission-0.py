class WordDictionary:

    def __init__(self):
        self.child = {}
        self.isEoW = False
        
    def addWord(self, word: str) -> None:
        node = self
        for ch in word:
            if ch not in node.child:
                node.child[ch] = WordDictionary()
            node = node.child[ch]
        node.isEoW = True
        
    def search(self, word: str) -> bool:
        node = self
        def dfs(node, i):
            if i == len(word):
                return node.isEoW
            if word[i] == ".":
                for child in node.child.values():
                    if dfs(child, i+1):
                        return True
                return False
            elif word[i] not in node.child:
                return False
            return dfs(node.child[word[i]], i+1)
        return dfs(node, 0)
        
