class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        total = 0
        temp = {5:0, 10:0, 20: 0}
        for num in bills:
            if num == 5:
                total += 5
                temp[5] += 1
            elif num == 10:
                if total < 5:
                    return False
                else:
                    if temp[5] < 1:
                        return False
                    total += 5
                    temp[10] += 1
                    temp[5] -= 1
            elif num == 20:
                if total < 15:
                    return False
                else:
                    tens = temp[10]
                    fives = temp[5]
                    if tens >= 1 and fives >= 1:
                        temp[5] -= 1
                        temp[10] -= 1
                    elif fives >= 3:
                        temp[5] -= 3
                    elif tens < 1 or fives < 3:
                        return False
                    total += 5
                    temp[20] += 1
                    
        return True