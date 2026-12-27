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

        # Bi directions BFS - Copied
        dead = {int(d) for d in deadends}
        target = int(target)
        if 0 in dead or target in dead:
            return -1
        if target == 0:
            return 0
        front = {0}
        back = {target}
        visited = {0, target}
        count = 0
        def children(num):
            for place in (1, 10, 100, 1000):
                digit = (num // place) % 10
                yield num + place if digit < 9 else num - 9 * place
                yield num - place if digit > 0 else num + 9 * place
        while front and back:
            if len(front) > len(back):
                front, back = back, front
            temp = set()
            for num in front:
                for child in children(num):
                    if child in dead:
                        continue
                    if child in back:
                        return count + 1
                    if child not in visited:
                        visited.add(child)
                        temp.add(child)
            front = temp
            count += 1
        return -1