# LeetCode 150
# https://leetcode.com/problems/evaluate-reverse-polish-notation/description/
from math import ceil, floor
def evalRPN(tokens):
    stk = []
    ans = 0
    for t in tokens:
        if t in '+-*/':
            b,a = stk.pop(), stk.pop()
            if t == '+':
                stk.append(a + b)
            elif t == '-':
                stk.append(a-b)
            elif t == '*':
                stk.append(a*b)
            elif t == '/':
                divison = a / b
                if divison < 0:
                    stk.append(ceil(divison))
                else:
                    stk.append(floor(divison))
        else:
            stk.append(int(t))
    return stk[0]
tokens = ["4","13","5","/","+"]
print(evalRPN(tokens))