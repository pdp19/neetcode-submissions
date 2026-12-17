class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # res = []
        # def backtrack(temp, open_count, close_count):
        #     if len(temp) == 2*n:
        #         res.append(temp)   
        #         return
        #     if open_count < n:
        #         backtrack(temp+"(", open_count+1, close_count)
        #     if close_count < open_count:
        #         backtrack(temp+")", open_count, close_count+1)
        # backtrack("", 0, 0)
        # return res

        res = []
        temp = []
        def backtrack(open_count, close_count):
            if len(temp) == 2 * n:
                res.append("".join(temp))
                return
            if open_count < n:
                temp.append("(")
                backtrack(open_count + 1, close_count)
                temp.pop()
            if close_count < open_count:
                temp.append(")")
                backtrack(open_count, close_count + 1)
                temp.pop()
        backtrack(0, 0)
        return res