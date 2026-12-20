class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        n = len(candidates)
        res = []
        candidates.sort()
        def backtrack(i, path, total):
            if total == target:
                res.append(path[:])
                return
            if total > target:
                return
            for j in range(i, n):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                path.append(candidates[j])
                backtrack(j+1, path, total+candidates[j])
                path.pop()
        backtrack(0,[], 0)
        return res
        # return [list(x) for x in set(map(tuple, res))]