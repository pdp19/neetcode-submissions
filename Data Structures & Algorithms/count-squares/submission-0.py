class CountSquares:

    def __init__(self):
        self.node = defaultdict(dict)

    def add(self, point: List[int]) -> None:
        x,y = point
        self.node[x][y] = self.node[x].get(y, 0) + 1
        
    def count(self, point: List[int]) -> int:
        x, y = point
        x_vals = self.node[x]
        count = 0
        if not x_vals:
            return 0
        for key, val in x_vals.items():
            d = key - y
            if d == 0:
                continue
            left = self.node[x-d]
            right = self.node[x+d]
            if left:
                last = left.get(y, 0)
                if last:
                    count += val * last * left.get(key, 0)
            if right:
                last = right.get(y, 0)
                if last:
                    count += val * last * right.get(key, 0)
        return count

        