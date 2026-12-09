class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        n = len(s)
        temp = {s[0]:1}
        max_freq = 1
        max_size = 1
        for r in range(1, n):
            size = r - l + 1
            if s[r] in temp:
                temp[s[r]] += 1
            else:
                temp[s[r]] = 1
            max_freq = max(max_freq, temp[s[r]])
            if size - max_freq <= k:
                max_size = max(max_size, size)
            else:
                temp[s[l]] -= 1
                l += 1
                size -= 1
        return max_size
        