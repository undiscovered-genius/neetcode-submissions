class Solution:
    def isValid(self, s: str) -> bool:
        close = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        stack = []
        for i in s:
            if i in close:
                if not stack:
                    return False
                if close[i] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        print(stack)
        if stack:
            return False
        else:
            return True
        