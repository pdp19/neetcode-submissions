class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        # alice, bob = 0, 0
        # l, r = 0, len(piles)-1
        # while l <= r:
        #     if piles[l] > piles[r]:
        #         alice += piles[l]
        #         l += 1
        #     else:
        #         alice += piles[r]
        #         r -= 1
        #     if piles[l] > piles[r]:
        #         bob += piles[l]
        #         l += 1
        #     else:
        #         bob += piles[r]
        #         r -= 1
        # print(alice, bob)
        # return alice > bob
        return True
