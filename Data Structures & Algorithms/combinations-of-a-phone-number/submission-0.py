class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        mapping = {
            "2" : "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno",
            "7": "pqrs", "8": "tuv", "9": "wxyz"
        }
        n = len(digits)
        res = []
        def backtrack(i, temp):
            if i == n:
                res.append(temp)
                return
            chars = mapping[digits[i]]
            for ch in chars:
                backtrack(i+1, temp+ch)
        backtrack(0, "")
        return res