class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # Merge Sort - Copied
        # def mergeSort(arr):
        #     if len(arr) <= 1:
        #         return arr
        #     mid = len(arr) // 2
        #     left = mergeSort(arr[:mid])
        #     right = mergeSort(arr[mid:])
        #     return merge(left, right)
        # def merge(left, right):
        #     i = j = 0
        #     res = []
        #     while i < len(left) and j < len(right):
        #         if left[i] <= right[j]:
        #             res.append(left[i])
        #             i += 1
        #         else:
        #             res.append(right[j])
        #             j += 1
        #     res.extend(left[i:])
        #     res.extend(right[j:])
        #     return res
        # return mergeSort(nums)
        # Heap Sort

        n = len(nums)
        def heapify(size, i):
            while True:
                largest = i
                left = 2*i + 1
                right = 2*i + 2
                if left < size and nums[left]>nums[largest]:
                    largest = left
                if right < size and nums[right] > nums[largest]:
                    largest = right
                if largest == i:
                    break
                nums[i], nums[largest] = nums[largest], nums[i]
                i = largest
        for i in range(n//2-1, -1, -1):
            heapify(n, i)
        for i in range(n-1,0,-1):
            nums[0], nums[i] = nums[i], nums[0]
            heapify(i, 0)
        return nums

