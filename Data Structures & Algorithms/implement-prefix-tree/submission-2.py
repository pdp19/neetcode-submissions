class PrefixTree:

    def __init__(self):
        self.child = {}
        self.isEoW = False
        # self.root = self

    def insert(self, word: str) -> None:
        # node = self.root
        node = self
        for ch in word:
            if ch not in node.child:
                node.child[ch] = PrefixTree()
            node = node.child[ch]
        node.isEoW = True

    def search(self, word: str) -> bool:
        # node = self.root
        node = self
        for ch in word:
            if ch not in node.child:
                return False
            node = node.child[ch]
        return node.isEoW
        
    def startsWith(self, prefix: str) -> bool:
        # node = self.root
        node = self
        for ch in prefix:
            if ch not in node.child:
                return False
            node = node.child[ch]
        return True
        
        