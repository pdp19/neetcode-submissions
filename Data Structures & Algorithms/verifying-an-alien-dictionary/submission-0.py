class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        temp = {}
        for i in range(len(order)):
            temp[order[i]] = i+1
        for i in range(1, len(words)):
            word1, word2 = words[i-1], words[i]
            length = min(len(word1), len(word2))
            for j in range(length):
                if temp[word1[j]] > temp[word2[j]]:
                    return False
                if temp[word1[j]] < temp[word2[j]]:
                    break
            else:
                if len(word1) > len(word2):
                    return False
        return True
