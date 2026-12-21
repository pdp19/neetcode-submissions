class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        n = len(matchsticks)
        if total % 4 != 0:
            return False
        temp = total // 4
        matchsticks.sort(reverse=True)
        count = 0
        visited = set()
        def backtrack(i, total):
            nonlocal count
            if count == 4:
                return True
            if total == temp:
                count += 1
                backtrack(0,0)
                if count != 4:
                    count -= 1
                return
            for j in range(i,n):
                if j not in visited and total+matchsticks[j] <= temp:
                    visited.add(j)
                    backtrack(j+1, total+matchsticks[j])
                    if count ==4:
                        return
                    visited.remove(j)
        backtrack(0,0)
        return count == 4