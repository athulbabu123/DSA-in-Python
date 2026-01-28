# CodeVita
'''
N monkeys are invited to a party where they start dancing. They dance in a circular formation, very similar to a Garba or a Drum Circle. The dance requires the monkeys to constantly change positions after every 1 second. The change of position is not random & you, in the audience, observe a pattern. Monkeys are very disciplined & follow a specific pattern while dancing. Consider N = 6, and an array of monkeys = {3,6,5,4,1,23} This array (1-indexed) is the dancing pattern. The value at monkeys[i], indicates the new position of the monkey who is standing at the ith position. Given N & the array of monkeys[ ], find the time after which all monkeys are in the initial positions for the 1st time.

Constraints:
· 1 <= t <= 10 (Test cases)
· 1 <= N <= 10000 (Number of monkeys)

Input format
· First line contains single integer t, denoting the number of test cases.
. Each test case is as follows :
1. Integer N denoting the number of monkeys.
2. Next line contains N integer denoting the dancing pattern array, monkeys[ ].

Output Format
. t lines, Each line must contain a single integer T, where T is the minimum
number of seconds after which all the monkeys are in their initial position.

Constraints:
. 1 <= N <= 500000
. S consisting of small case alphabets
. 1 <= Q <= 10000. 1 <= P <= N

Input :
1
6
365412

Output :
6
'''
def monkeyGroovingProblem(monkeys):
    positions = {}
    original_monkeys = monkeys[::]
    n = len(monkeys)
    for i in range(n):
        positions[i] = monkeys[i]-1
    
    rounds = [0] * n
    seconds = 0
    while True:
        for j in range(n):
            rounds[positions[j]] = monkeys[j]
        seconds += 1
        if rounds == original_monkeys:
            break
        else:
            monkeys = rounds[::]
            rounds = [0] * n
    return seconds

monkeys = [3,6,5,4,1,2]
print(monkeyGroovingProblem(monkeys))
