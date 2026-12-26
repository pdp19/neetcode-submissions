class Solution:
    def reorganizeString(self, s: str) -> str:
        # n = len(s)
        # res = [""] * n
        # temp = Counter(s).most_common()
        # i = 0
        # for k,v in temp:
        #     if v > (n+1)//2:
        #         return ""
        #     while v:
        #         if i >= n:
        #             i = 1
        #         res[i] = k
        #         i += 2
        #         v -= 1
        # return "".join(res)

        #HEAP
        n = len(s)
        temp = Counter(s)
        heap = [(-v,k) for k,v in temp.items()]
        heapq.heapify(heap)
        res = []
        prev = None
        while heap:
            count, ch = heapq.heappop(heap)
            res.append(ch)
            count += 1
            if prev:
                heapq.heappush(heap, prev)
            prev = (count, ch) if count < 0 else None
        return "".join(res) if len(res) == len(s) else ""