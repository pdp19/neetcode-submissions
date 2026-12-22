class LFUCache:

    def __init__(self, capacity: int):
        self.data = OrderedDict()
        self.used = defaultdict()
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key in self.data:
            val = self.data[key]
            self.data.move_to_end(key, last=False)
            self.used[key] = self.used.get(key, 1) + 1
            return val
        return -1
        
    def put(self, key: int, value: int) -> None:
        self.used[key] = self.used.get(key, 0) + 1
        if key not in self.data and len(self.data) >= self.capacity:
            min_ = float('inf')
            least = key
            for k in reversed(self.data):
                if k != key and self.used[k] < min_:
                    least = k
                    min_ = self.used[k]
            del self.data[least]
            del self.used[least]
            
        self.data[key] = value
        self.data.move_to_end(key, last=False)
        

        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)