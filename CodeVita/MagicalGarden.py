# CodeVita
'''
Question:
In a magical garden, there are rows of flower beds, and each flower bed has a number of flowers. Each day, a fairy tends to the garden by doubling the number of flowers in each flower bed. After a few days, the fairy wants to know how many flowers there are in total. You are given the number of flowers in each flower bed at the start, and you are also given the number of days the fairy works. Your task is to calculate the total number of flowers in the garden after the given number of days, assuming the flowers in each bed double every day.

Input:
The first line of input contains an integer N, the number of flower beds.
The second line contains N space-separated integers representing the initial number of flowers in each flower bed.
The third line contains an integer D, the number of days the fairy works.

Output:
Print the total number of flowers in the garden after D days.

Input:
3
2 5 7
3

Output:
112
'''
def numberOfFlowers(flowers,days):
    for i in range(days):
        flowers  *= 2
    return sum(flowers)

# A better approach
def numberOfFlowers(flowers,days):
    total = sum(flowers)
    total *= (2 ** days)
    return total

N = 3
flowers = [2,5,7]
days = 3
print(numberOfFlowers(flowers,days))