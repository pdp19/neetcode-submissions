class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        c_sum = 0
        m_sum = float('-inf')
        for num in nums:
            c_sum += num
            m_sum = max(c_sum, m_sum)
            if c_sum < 0:
                c_sum = 0
        return m_sum