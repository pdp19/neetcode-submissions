class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # temp = Counter(tasks)
        # heap = [-num for num in temp.values()]
        # heapq.heapify(heap)
        # queue = deque()
        # time = 0 
        # while heap or queue:
        #     time += 1
        #     if queue and queue[0][1]==time:
        #         freq, t = queue.popleft()
        #         heapq.heappush(heap, freq)
        #     if heap:
        #         freq = heapq.heappop(heap) + 1
        #         if freq != 0:
        #             queue.append((freq, time+n+1))
        # return time

        freq = Counter(tasks)
        max_freq = max(freq.values())
        max_count = sum(f == max_freq for f in freq.values())
        return max(len(tasks), (max_freq-1)*(n+1)+max_count)
