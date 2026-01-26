# CodeVita season 2024
'''
Encryption
Problem Description:
John is working in high security organization, where he needs to deal with lot of confidential documents. He must encrypt the important
number in documents. Please help John to write a program where the system should identify the integer number and encrypt number based
on John's actions.
John's actions are as follows:
Actions
Right arrow
Left arrow
Up arrow
Down arrow
Swap

These actions are governed by the rules mentioned below.
Rules:
. Initial position is at the first character of the string comprised of numbers.
. When incrementing the value of a number at a current location, if the number is 9 then it remains 9 else it increases
. When decrementing the value of a number at a current location, if the number is 0 then it remains O else it decreases
. Once all the actions from the action string are consumed, if any part of the input string remained unprocessed then
of the input string as they are.


Denoted by
R - Move to next character
L - Move to previous character
T - Increment the integer by one
D - Decrement the integer by one
Sn - Swap the current position with number in the nth position

Constraints
0 <n <= I where I is length of the input string.

Input:
First line contains a string comprising of numbers. This is referred to as input string in the rest of the document.
Second line contains the actions denoted by values mentioned in the table above. This is referred to as action string in the rest of the document.
Output:
Single string comprising of numbers.
Time Limit (secs):
1
Examples:
Input:
123456
RLTDRRTRS2S1
Output:
244156
Explanation:
Initial string: 123456
Action: RLTDRRTRS2S1
R: 1[2]3456
L: [1]23456
T: [2]23456
D: [1]23456
R: 1[2]3456
R: 12[3]456
T:12[4]456
R: 124[4]56
S2:144[2]56
SI: 244[1]56
Since all the actions from the action string are consumed and only first four characters of the input string are processed leave as theey are and
make them the part of input

'''

def encrypt(num,actions):
    res = [int(n) for n in str(num)]
    i = 0
    n = len(actions)
    for j in range(n):
        if actions[j] == 'R':
            i += 1
        elif actions[j] == 'L':
            i -= 1
        elif actions[j] == 'T':
            if res[i] != 9:
                res[i] = int(res[i]) + 1
        elif actions[j] == 'D':
            if res[0] != 0:
                res[i] = int(res[i]) - 1
        elif actions[j] == 'S':
            pos = int(actions[j+1]) - 1
            res[i], res[pos] = res[pos],res[i]
    return res

num = "123456"
actions = "RLTDRRTRS2S1"
print(encrypt(num,actions))