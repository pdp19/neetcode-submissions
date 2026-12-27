class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if "0000" in deadends:
            return -1
        queue = deque([("0000", 0)])
        visited = set(deadends)
        def children(digits):
            res = []
            for i in range(4):
                digit = str((int(digits[i]) + 1) % 10)
                res.append(digits[:i] + digit + digits[i+1:])
                digit = str((int(digits[i]) - 1) % 10)
                res.append(digits[:i] + digit + digits[i+1:])
            return res
        while queue:
            for _ in range(len(queue)):
                digits, count = queue.popleft()
                if digits == target:
                    return count
                for child in children(digits):
                    if child not in visited:
                        visited.add(child)
                        queue.append((child, count+1))
        return -1