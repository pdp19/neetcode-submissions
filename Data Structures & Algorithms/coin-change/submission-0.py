class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        if amount == 0 or not coins:
            return 0
        queue = deque([0])
        count = 0
        visited = set()
        while queue:
            count += 1
            for _ in range(len(queue)):
                curr = queue.popleft()
                for coin in coins:
                    total = curr + coin
                    if total == amount:
                        return count
                    if total not in visited and total < amount:
                        visited.add(total)
                        queue.append(total)
        return -1 
        