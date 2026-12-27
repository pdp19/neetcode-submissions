class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        n = len(arr)
        max_len = 1
        len_1 = 1
        len_2 = 1
        for i in range(n-1):
            if arr[i] == arr[i+1]:
                len_1 = len_2 = 1
            elif i % 2 == 0:
                if arr[i] > arr[i+1]:
                    len_1 += 1
                    len_2 = 1
                else:
                    len_1 = 1
                    len_2 += 1
            else:
                if arr[i] > arr[i+1]:
                    len_2 += 1
                    len_1 = 1
                else:
                    len_2 = 1
                    len_1 += 1
            max_len = max(max_len, len_1, len_2)
        return max_len