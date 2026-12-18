class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # lr, lc = len(grid), len(grid[0])
        # t = grid[0][0]
        # queue = deque([(0,0)])
        # blocked = deque([])
        # target = (lr-1,lc-1)
        # directions = [(1,0), (-1,0), (0,1),(0,-1)]
        # visited = {(0,0)}
        # while queue:
        #     r, c = queue.popleft()
        #     if r == lr-1 and c == lc-1:
        #         return t
        #     for dr, dc in directions:
        #         nr,nc = r+dr, c+dc
        #         if nr < 0 or nc < 0 or nr >= lr or nc >= lc or (nr,nc) in visited:
        #             continue
        #         visited.add((r,c))
        #         if grid[nr][nc] <= t:
        #             queue.append((nr,nc)) 
        #         else:
        #             blocked.append((nr,nc))
        #     while not queue and blocked:
        #         t += 1
        #         for _ in range(len(blocked)):
        #             r,c = blocked.popleft()
        #             if grid[r][c] <= t:
        #                 queue.append((r,c))
        #             else:
        #                 blocked.append((r,c))
        # Using Heap
        lr, lc = len(grid), len(grid[0])
        t = grid[0][0]
        heap = [(t, 0, 0)]
        directions = [(1,0), (-1,0), (0,1),(0,-1)]
        visited = {(0,0)}
        while heap:
            ele, r, c = heapq.heappop(heap)
            t = max(t,ele)
            if r == lr-1 and c == lc-1:
                return t
            for dr, dc in directions:
                nr,nc = r+dr, c+dc
                if nr < 0 or nc < 0 or nr >= lr or nc >= lc or (nr,nc) in visited:
                    continue
                visited.add((r,c))
                heapq.heappush(heap, (grid[nr][nc],nr,nc)) 
        return t
