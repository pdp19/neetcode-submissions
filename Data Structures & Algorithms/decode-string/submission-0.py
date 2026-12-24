class Solution:
    def decodeString(self, s: str) -> str:
        n = len(s)
        num = []
        char = []
        res = ""
        for i in range(n):
            ch = s[i]
            if "0" <= ch <= "9":
                if i > 0 and "0" <= s[i-1] <= "9":
                    val = num.pop()
                    num.append(val*10 + int(ch))
                else:
                    num.append(int(ch))
            elif ch == "[":
                char.append(ch)
            elif ch == "]":
                temp = []
                while char and char[-1] != "[":
                    temp.append(char.pop())
                char.pop()
                mul = num.pop()
                char.append(("".join(reversed(temp))*mul))
            else:
                char.append(ch)
        while char:
            res = char.pop() + res
        return res