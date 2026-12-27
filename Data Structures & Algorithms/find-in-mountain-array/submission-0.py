class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()
        
        peak = float('-inf')
        peak_idx = -1
        l, r = 1, n-2
        while l <= r:
            m = (l+r)//2
            mid = mountainArr.get(m)
            left = mountainArr.get(m-1)
            right = mountainArr.get(m+1)
            if left < mid > right:
                peak = mid
                peak_idx = m
                break
            elif mid < right:
                l = m + 1
            else:
                r = m - 1
        l, r = 0, peak_idx
        while l <= r:
           while l <= r:
            m = (l+r)//2
            mid = mountainArr.get(m)
            if mid == target:
                return m
            elif mid < target:
                l = m+1
            else:
                r = m-1
        l, r = peak_idx+1, n-1
        while l <= r:
            m = (l+r)//2
            mid = mountainArr.get(m)
            if mid == target:
                return m
            elif mid < target:
                r = m-1
            else:
                l = m+1
        return -1