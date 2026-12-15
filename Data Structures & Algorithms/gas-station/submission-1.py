class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # n = len(gas)
        # required = 0
        # remaining = 0
        # for i in range(n):
        #     temp_cost = cost[i:] + cost[:i]
        #     temp_gas = gas[i:] + gas[:i]
        #     required = 0
        #     remaining = 0
        #     for j in range(n):
        #         required += temp_cost[j]
        #         remaining += temp_gas[j] 
        #         if required > remaining:
        #             break
        #     if j == n-1 and remaining >= required:
        #         return i
        # return -1
        n = len(gas)
        total_gas = 0
        total_cost = 0
        remaining = 0
        start = 0
        for i in range(n):
            total_gas += gas[i]
            total_cost += cost[i]
            remaining += gas[i] - cost[i]
            if remaining < 0:
                start = i + 1
                remaining = 0
        return start if total_gas >= total_cost else -1

