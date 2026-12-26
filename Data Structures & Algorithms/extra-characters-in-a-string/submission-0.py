class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        # Greedy
        # temp = set(dictionary)
        # n = len(s)
        # l, r = 0, 1
        # while r < n:
        #     sub = s[l:r]
        #     if sub in temp:
        #         l = r
        #         r = r + 1
        #     else:
        #         r += 1
        # return n-l

        # DP
        n = len(s)
        temp = set(dictionary)
        dp = [0]* (n+1)
        for i in range(1, n+1):
            dp[i] = dp[i-1] + 1
            for j in range(i):
                if s[j:i] in temp:
                    dp[i] = min(dp[i], dp[j])
                
        print(dp)
        return dp[n]

