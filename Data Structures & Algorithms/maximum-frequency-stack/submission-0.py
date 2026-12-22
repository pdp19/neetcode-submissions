class FreqStack:

    def __init__(self):
        self.stack = []
        self.freq = defaultdict()
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        self.freq[val] = self.freq.get(val, 1) + 1
        
    def pop(self) -> int:
        max_freq = max(self.freq.values())
        vals = {key for key, count in self.freq.items() if count == max_freq}
        res = 0
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i] in vals:
                res = self.stack.pop(i)
                break
        self.freq[res] = self.freq.get(res, 0) - 1
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()