class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # temp = defaultdict(list)
        temp = {}
        for s in strs:
            s_sort = "".join(sorted(s))
            if s_sort not in temp:
                temp[s_sort] = []
            temp[s_sort].append(s)
        return [val for val in temp.values()]
            
        