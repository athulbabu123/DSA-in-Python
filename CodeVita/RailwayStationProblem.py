# CodeVita
'''
Question 9 - Railway Station Problem (Asked in TCS Codevita 2020, July)

Given schedule of trains and their stoppage time at a Railway Station, find minimum number of platforms needed.
Note - If Train A's departure time is x and Train B's arrival time is x, then we can't accommodate Train B on the same platform as Train A.

Constraints

1< N <= 10^5
0 <= a <= 86400
0<b <= 86400
Number of platforms > 0

Input:
First line contains N denoting number of trains.
Next N line contain 2 integers, a and b, denoting the arrival time and stoppage time of train.

Output
Single integer denoting the minimum numbers of platforms needed to accommodate every train.


Example 1

Input:

3
10 2
5 10
13 5

Output: 2

Explanation
The earliest arriving train at time t = 5 will arrive at platform# 1. Since it will stay there till t = 15, train arriving at
time t = 10 will arrive at platform# 2. Since it will depart at time t = 12, train arriving at time t = 13 will arrive at
platform# 2.


Example 2

Input
2
2 4
6 2

Output
2

Explanation
.Platform #1 can accommodate train T.
.Platform #2 can accommodate train 2.
·Note that the departure of train 1 is same as arrival of train 2, t.e. 6, and thus we need a separate platform to
accommodate train 2.

'''
def railwayStationProblem(n,arrival,stoppage):
    departure = [0] * n
    for i in range(n):
        departure[i] = arrival[i] + stoppage[i]
    arrival.sort()
    departure.sort()
    i = 1
    j = 0
    minPlatforms = 1
    currPlatforms = 1
    while i < n and j < n:
        if arrival[i] <= departure[j]:
            currPlatforms += 1
            i += 1
        else:
            currPlatforms -= 1
            j += 1
    minPlatforms = max(minPlatforms,currPlatforms)
    return minPlatforms

n = 2
arrival = [2,6]
stoppage = [4,2]
print(railwayStationProblem(n,arrival,stoppage))