class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # res = ["JFK"]
        # tickets.sort()
        # adjList = defaultdict(list)
        # for src, dst in tickets:
        #     adjList[src].append(dst)
        # visited = set()
        # def dfs(curr):
        #     for node in adjList[curr]:
        #         if (curr, node) not in visited:
        #             visited.add((curr, node))
        #             res.append(node)
        #             dfs(node)
                    
        # dfs("JFK")
        # return res


        res = []
        tickets.sort(reverse=True)
        adjList = defaultdict(list)
        for src, dst in tickets:
            adjList[src].append(dst)
        def dfs(curr):
            while adjList[curr]:
                node = adjList[curr].pop()
                dfs(node)
            res.append(curr)       
        dfs("JFK")
        return res[::-1]












        # queue = deque(["JFK"])
        # while queue:
        #     curr = queue.popleft()
        #     for node in adjList[curr]:
        #         if node not in visited:
        #             visited.add(node)
        #             queue.append(node)
        #             res.append(node)
        # return res