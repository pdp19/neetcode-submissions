class RandomizedCollection:

    def __init__(self):
        self.data = {}
        self.lst = []

    def insert(self, val: int) -> bool:
        idx = len(self.lst)
        self.lst.append(val)
        if val in self.data:
            self.data[val].add(idx)
            return False
        else:
            self.data[val] = {idx}
            return True

    def remove(self, val: int) -> bool:
        if val not in self.data:
            return False
        idx = self.data[val].pop()
        last = self.lst[-1]
        self.lst[idx], self.lst[-1] = self.lst[-1], self.lst[idx]
        if idx != len(self.lst) - 1:
            self.data[last].remove(len(self.lst) - 1)
            self.data[last].add(idx)
        self.lst.pop()
        if not self.data[val]:
            del self.data[val]
        return True


    def getRandom(self) -> int:
        val = random.choice(self.lst)
        return val
