class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        lr, lc = len(board), len(board[0])
        visited = set()
        def backtrack(i, j, idx):
            if idx == len(word):
                return True
            if i < 0 or i >= lr or j < 0 or j >= lc or (i,j) in visited:
                return 
            if word[idx] != board[i][j]:
                return False
            else:
                idx += 1
            visited.add((i,j))
            found = (
                backtrack(i+1, j, idx) or
                backtrack(i, j+1, idx) or
                backtrack(i, j-1, idx) or
                backtrack(i-1, j, idx)
            )
            visited.remove((i,j))
            return found
        for i in range(lr):
            for j in range(lc):
                if word[0] == board[i][j]:
                    if backtrack(i,j,0):
                        return True
        return False