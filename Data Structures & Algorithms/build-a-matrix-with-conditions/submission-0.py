class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        res = [[0]*k for _ in range(k)]
        rowAdj = defaultdict(list)
        colAdj = defaultdict(list)
        row_in = [0] * (k+1)
        col_in = [0] * (k+1)
        for i,j in rowConditions:
            rowAdj[i].append(j)
            row_in[j] += 1
        for i,j in colConditions:
            colAdj[i].append(j)
            col_in[j] += 1
        row_queue = deque([i for i in range(1, k+1) if row_in[i]==0])
        col_queue = deque([i for i in range(1, k+1) if col_in[i]==0])
        row_order = []
        while row_queue:
            curr = row_queue.popleft()
            row_order.append(curr)
            for node in rowAdj[curr]:
                row_in[node] -= 1
                if row_in[node] == 0:
                    row_queue.append(node)
        col_order = []
        while col_queue:
            curr = col_queue.popleft()
            col_order.append(curr)
            for node in colAdj[curr]:
                col_in[node] -= 1
                if col_in[node] == 0:
                    col_queue.append(node)
        if len(row_order) != k or len(col_order) != k:
            return []
        row_pos = {num:i for i, num in enumerate(row_order)}
        col_pos = {num:i for i, num in enumerate(col_order)}
        for i in range(1, k+1):
            res[row_pos[i]][col_pos[i]] = i
        # row_zero = all(row==0 for row in row_in)
        # col_zero = all(col==0 for col in col_in)
        return res