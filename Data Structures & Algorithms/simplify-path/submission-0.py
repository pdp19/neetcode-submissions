class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        for i, ch in enumerate(path + '/'):
            if ch == '/':
                if stack and stack[-1] == "/":
                    continue
                res = []
                while stack and stack[-1] != "/":
                    res.append(stack.pop())
                res.reverse()
                if res == ["."]:
                    continue
                elif res == [".","."]:
                    if stack:
                        stack.pop()
                    while stack and stack[-1] != "/":
                        stack.pop()
                else:
                    stack.extend(res)
                if not stack or stack[-1] != "/":
                    stack.append(ch)
            elif ch == '.':
                stack.append(ch)
            else:
                stack.append(ch)
        return "".join(stack).rstrip('/') or "/"