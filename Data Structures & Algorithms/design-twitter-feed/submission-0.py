class Twitter:

    def __init__(self):
        self.user = defaultdict(set)
        self.post = defaultdict(list)
        self.time = 0
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.post[userId].append((self.time, tweetId))
        self.time += 1
        
    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for u in self.user[userId]:
            for t, tId in self.post[u]:
                heapq.heappush_max(heap, (t, tId))
        for t, tId in self.post[userId]:
            heapq.heappush_max(heap, (t, tId))
        res = []
        while heap and len(res) < 10:
            t, tId = heapq.heappop_max(heap)
            res.append(tId)
        return res
        
    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.user[followerId]:
            self.user[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.user[followerId]:
            self.user[followerId].remove(followeeId)
        
