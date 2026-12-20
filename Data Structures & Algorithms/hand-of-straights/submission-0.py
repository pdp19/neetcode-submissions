class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n%groupSize != 0:
            return False
        hand.sort()
        temp = Counter(hand)
        for num in hand:
            if temp[num] == 0:
                continue
            else:
                for val in range(num, num+groupSize):
                    if temp[val] == 0:
                        return False
                    temp[val] -= 1
        return True
        