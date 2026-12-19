class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        n = len(s)
        def backtrack(i, path, temp):
            if i == n:
                if not temp:
                    res.append(path[:])
                return 
            temp += s[i]
            if temp == temp[::-1]:
                path.append(temp)
                backtrack(i+1, path, "")
                path.pop()
            backtrack(i+1, path, temp)
        backtrack(0, [], "")
        return res