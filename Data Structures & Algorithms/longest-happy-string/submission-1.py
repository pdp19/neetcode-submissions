class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        # res = ""
        # best = ""
        # def backtrack(i,j,k):
        #     nonlocal res, best
        #     if "aaa" in res or "bbb" in res or "ccc" in res:
        #         return 
        #     if len(res) > len(best):
        #         best = res
        #     if i == a and j == b and k == c:
        #         return
        #     if res.count('a') < a or res.count('b') < b or res.count('c') < c:
        #         for x in range(i, a):
        #             res += "a"
        #             backtrack(x+1, j, k)
        #             res = res[:-1]
        #         for y in range(j, b):
        #             res += "b"
        #             backtrack(i, y+1, k)
        #             res = res[:-1]
        #         for z in range(k, c):
        #             res += "c"
        #             backtrack(i, j, z+1)
        #             res = res[:-1]
        # backtrack(0,0,0)
        # return best

        #Optimal 
        heap = []
        for count, ch in ((a, "a"), (b, "b"), (c, "c")):
            if count > 0:
                heapq.heappush(heap, (-count, ch))
        print(heap)
        res = []
        while heap:
            c1, ch1 = heapq.heappop(heap)
            if len(res) >= 2 and res[-1] == ch1 and res[-2] == ch1:
                if not heap:
                    break
                c2,ch2 = heapq.heappop(heap)
                res.append(ch2)
                c2 += 1
                if c2 < 0:
                    heapq.heappush(heap, (c2, ch2))
                heapq.heappush(heap, (c1, ch1))
            else:
                res.append(ch1)
                c1 += 1
                if c1 < 0:
                    heapq.heappush(heap, (c1, ch1))
        
        return "".join(res)
