class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        lr, lc = len(heights), len(heights[0])
        a_visited = set()
        p_visited = set()
        res = []
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        # for i in range(lc):
        #     p_visited.add((0,i))
        #     a_visited.add((lr-1,i))
        # for i in range(lr):
        #     p_visited.add((i,0))
        #     a_visited.add((i,lc-1))
        def dfs(r,c, visited):
            if (r,c) in visited:
                return 
            visited.add((r,c))
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if nr < 0 or nc < 0 or nr >= lr or nc >= lc:
                    continue
                if heights[nr][nc] >= heights[r][c] and (nr,nc) not in visited:
                    dfs(nr, nc, visited)
        for i in range(lr):
            dfs(i,0,p_visited)
            dfs(i,lc-1,a_visited)
        for i in range(lc):
            dfs(0,i,p_visited)
            dfs(lr-1,i,a_visited)
        return [list(cell) for cell in a_visited & p_visited]
        # lr, lc = len(heights), len(heights[0])
        # res = []
        # visited = set()
        # p_reach = False
        # a_reach = False
        # directions = [(1,0), (-1,0), (0,1), (0,-1)]
        # def dfs(i,j):
        #     nonlocal p_reach, a_reach
        #     if (i,j) in visited:
        #         return
        #     visited.add((i,j))
        #     if i == 0 or j == 0:
        #         p_reach = True
        #     if i == lr-1 or j == lc-1:
        #         a_reach = True
        #     for dr, dc in directions:
        #         nr, nc = i+dr, j+dc
        #         if nr < 0 or nc < 0 or nr >= lr or nc >= lc:
        #             continue
        #         if heights[nr][nc] <= heights[i][j] and (nr, nc) not in visited: 
        #             dfs(nr, nc)
        # for i in range(lr):
        #     for j in range(lc):
        #         visited.clear()
        #         p_reach = False
        #         a_reach = False
        #         dfs(i,j)
        #         if p_reach and a_reach:
        #             res.append([i,j])
        # return res