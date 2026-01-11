# LeetCode 739
# https://leetcode.com/problems/daily-temperatures/description/
def dailyTemperatures(temperatures):
    n = len(temperatures)
    ans = [0] * n
    stk = []
    for i, t in enumerate(temperatures):
        while stk and stk[-1][0] < t:
            stk_t, stk_i = stk.pop()
            ans[stk_i] = i - stk_i
        stk.append((t,i))
    return ans
