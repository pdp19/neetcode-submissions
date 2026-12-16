class LRUCache:

    def __init__(self, capacity: int):
        self.data = OrderedDict()
        self.capacity = capacity
        
    def get(self, key: int) -> int:
        if key in self.data:
            val = self.data.get(key)
            self.data.move_to_end(key, False)
        else:
            val = -1
        return val
        
    def put(self, key: int, value: int) -> None:
        self.data[key] = value
        self.data.move_to_end(key, False)
        if self.data and len(self.data) > self.capacity:
            self.data.popitem()
            

