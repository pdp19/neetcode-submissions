class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        temp = list(zip(profits, capital))
        temp.sort(key=lambda x:x[1])
        total = w
        i = 0
        while i < k and temp:
            if temp[0][1] > total:
                break
            else:
                max_pro = 0
                m = None
                for j in range(len(temp)):
                    if temp[j][1] <= total:
                        if temp[j][0] > max_pro:
                            max_pro = temp[j][0]
                            m = j
                    else:
                        break
                if m is None:
                    break
                total += max_pro
                temp.pop(m)
                i += 1
        return total