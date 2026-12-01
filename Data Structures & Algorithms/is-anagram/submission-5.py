class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return Counter(s) == Counter(t)
        # return sorted(s) == sorted(t)
        if len(s) != len(t):
            return False
        freq = [0]*26
        for a,b in zip(s,t):
            freq[ord(a) - ord('a')] += 1
            freq[ord(b) - ord('a')] -= 1
        return all(v == 0 for v in freq)
