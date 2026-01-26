# CodeVita 2024-2025
'''
Given a maximum of four digit to the base 17 (10 -A, 11 - B, 12 - C, 13 - D ... 16- G} as input,
output its decimal value.

Case 1
. Input -1A
. Expected Output - 27

Case 2
. Input -23GF
· Expected Output - 10980
'''

def convertToBase17(num):
    base_values = {'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'A':10,'B':11,'C':12,'D':13,'E':14,'F':15,'G':16}
    power = len(num) - 1
    res = 0
    for i in range(len(num)):
        res += int(base_values[num[i]]) * (17 ** power)
        power -= 1
    return res

num = "1A"
print(convertToBase17(num))
