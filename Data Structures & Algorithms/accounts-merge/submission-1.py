class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        temp = defaultdict(list)
        res = []
        for items in accounts:
            name, emails = items[0], items[1:]
            for i in range(len(emails)):
                temp[(name, emails[i])].extend(emails[:i]+emails[i+1:])
        print(temp)
        visited = set()
        for key, val in temp.items():
            new = []
            name = key[0]
            mail = key[1]
            if mail in visited:
                continue
            visited.add(mail)
            new.append(name)
            new.append(mail)
            # for m in emails:       
            #     if m not in new:
            #         new.append(m)
                # extras = temp[(name, m)]
                # for ex in extras:
                #     if ex not in new:
                #         new.append(ex)
            stack = [mail]
            while stack:
                curr = stack.pop()
                for m in temp[(name,curr)]:
                    if m not in visited:
                        visited.add(m)
                        new.append(m)
                        stack.append(m)
            res.append([name] + sorted(new[1:]))
        print("Res: ", res)
        return res


