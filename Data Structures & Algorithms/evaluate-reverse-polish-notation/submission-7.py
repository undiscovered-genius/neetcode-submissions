class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        else:
            tp = []
            for i in tokens:
                if i == "+":
                    sm = tp[-2] + tp[-1]
                    tp.pop()
                    tp[-1] = sm
                elif i == "-":
                    sm = tp[-2] - tp[-1]
                    tp.pop()
                    tp[-1] = sm
                elif i == "*":
                    sm = tp[-2] * tp[-1]
                    tp.pop()
                    tp[-1] = sm
                elif i == "/":
                    sm = tp[-2] / tp[-1]
                    tp.pop()
                    tp[-1] = int(sm)
                else:
                    tp.append(int(i))
                # print(tp)
            return tp[-1]