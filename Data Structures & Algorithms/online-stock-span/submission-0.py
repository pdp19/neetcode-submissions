class StockSpanner:

    def __init__(self):
        self.stack = []
        self.last = 1

    def next(self, price: int) -> int:
        self.last = 1
        while self.stack and price >= self.stack[-1][0]:
            self.last += self.stack.pop()[1]
        self.stack.append((price, self.last))
        return self.last
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)