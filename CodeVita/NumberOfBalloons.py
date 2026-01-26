# CodeVita
'''
Question:
You are organizing a birthday party, and you need to buy balloons for all the guests. Each guest wants a specific number of balloons, and you have a special deal: if a guest requests more than 5 balloons, the number of balloons they will get will be multiplied by 2 (to account for the special bonus). If they request 5 or fewer balloons, you will just give them the number they requested. Your task is to calculate the total number of balloons you need to buy for the party, after considering the special deal.

Input:
The first line contains an integer N, the number of guests at the party.
The second line contains N space-separated integers, where each integer represents the number of balloons a particular guest wants.

Output:
Print the total number of balloons you need to buy after applying the special deal.

Input:
4
3627

Output:
26
'''

def totalBalloons(guests):
    total = 0
    for balloons in guests:
        if balloons > 5:
            total += balloons * 2
        else:
            total += balloons
    return total

guests = [3,6,2,7]
print(totalBalloons(guests))