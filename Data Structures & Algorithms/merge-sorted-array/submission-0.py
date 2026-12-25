class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        k = len(nums1) - 1
        i = n - 1
        j = m - 1
        while i >= 0:
            if j >= 0 and nums1[j] > nums2[i]:
                nums1[k] = nums1[j]
                j -= 1
            else:
                nums1[k] = nums2[i]
                i -= 1
            k -= 1


        # k = len(nums1)
        # l = m
        # i = 0 # for n, nums2
        # j = 0 # for m, nums1
        # while i < n:
        #     if nums2[i] >= nums1[j] and nums1[j] != 0:
        #         j += 1
        #     else:
        #         nums1[j], nums1[l] = nums1[l], nums1[j]
        #         nums1[j] = nums2[i]
        #         l += 1
        #         i += 1
        # s = m
        # j = j + 1
        # while j < k and s < k:
        #     if nums1[s] >= nums1[j]:
        #         j += 1
        #     else:
        #         nums1[j], nums1[s] = nums1[s], nums1[j]
        #         s += 1