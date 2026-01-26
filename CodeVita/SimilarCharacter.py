# CodeVita
'''
Coding Question :
Tahir and Mamta are working on a project in TCS. Tahir being a problem solver came up with an interesting problem for his friend Mamta. The problem consists of a string of length N and contains only small case alphabets. It will be followed by Q queries, in which each query will contain an integer P (1 <= P <= N) denoting a position within the string. Mamta's task is to find the alphabet present at that location and determine the number of occurrences of the same alphabet preceding the given location P. Mamta is busy with her office work. Therefore, she asked you to help her.

Input Format:

· First-line contains an integer N, denoting the length of the string.
· Second-line contains string S itself consists of small case alphabets only ('a' - 'z').
· Third line contains an integer Q denoting the number of queries that will be asked.

Next, Q lines contain an integer P (1 <= P <= N) for which you need to find the number
occurrence of character present at the Pth location preceding P.

Output Format:
For each query, print an integer denoting the answer on single line.

Constraints:
. 1 <= N <= 500000
. S consisting of small case alphabets
. 1 <= Q <= 10000
. 1 <= P <= N

Input :
N=9
S = abacsddaa
Q=2
P1=9
P2=3

Output :
Output for P1: 3
Output for P2:1
'''
def numberOfOccurrences(S,P):
    index = P - 1
    letter = S[index]
    occurrences = 0
    for i in range(index):
        if S[i] == letter:
            occurrences += 1
    return occurrences

S = "abacsddaa"
P = 3
print(numberOfOccurrences(S,P))