class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ch in tokens:
            if ch not in {"+", "-", "*", "/"}:
                stack.append(ch)
            elif ch == "+":
                b = stack.pop()
                a = stack.pop()
                c = int(a) + int(b)
                stack.append(str(c))
            elif ch == "-":
                b = stack.pop()
                a = stack.pop()
                c = int(a) - int(b)
                stack.append(str(c))
            elif ch == "*":
                b = stack.pop()
                a = stack.pop()
                c = int(a) * int(b)
                stack.append(str(c))
            elif ch == "/":
                b = stack.pop()
                a = stack.pop()
                c = int(int(a) / int(b))
                stack.append(str(c))
        return int(stack[-1])