class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        word_set = set(wordDict)
        n = len(s)
        res = []
        def backtrack(i, word, wordList):
            if i == n:
                res.append(" ".join(wordList))
                return       
            for j in range(i, n):
                word.append(s[j])
                temp_word = "".join(word)
                if temp_word in word_set:
                    wordList.append(temp_word)
                    backtrack(j+1, [], wordList)
                    wordList.pop()
            
        backtrack(0, [], [])
        return res