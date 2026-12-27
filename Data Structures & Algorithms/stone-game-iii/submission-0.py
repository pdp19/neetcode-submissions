class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        alice = 0
        bob = 0
        n = len(stoneValue)
        dp = [0] * (n+1)
        for i in range(n-1,-1,-1):
            total = 0
            dp[i] = float('-inf')
            for j in range(i, min(i+3,n)):
                total += stoneValue[j]
                dp[i] = max(dp[i], total-dp[j+1])
        if dp[0] > 0:
            return "Alice"
        elif dp[0] < 0:
            return "Bob"
        else:
            return "Tie"






        # while l <= r:
        #     window = stoneValue[l:l+3] if l+3 < r else stoneValue[l:] 
        #     # temp = 0
        #     for num in window:
        #         if alice + num > 0:
        #             alice += num
        #             l += 1
        #     window = stoneValue[l:l+3] if l+3 < r else stoneValue[l:] 
        #     # temp = 0
        #     for num in window:
        #         if bob + num > 0:
        #             bob += num
        #             l += 1
        # if alice > bob:
        #     return "Alice" 
        # elif alice < bob:
        #     return "Bob"
        # else: 
        #     return "Tie"