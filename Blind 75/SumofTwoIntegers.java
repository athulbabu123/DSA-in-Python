// LeetCode 371
// https://leetcode.com/problems/sum-of-two-integers/description/
// Bit Manipulation
// Solution Link(video) https://www.youtube.com/watch?v=gVUrDV4tZfY&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=75

class SumofTwoIntegers{
    public int getSum(int a,int b){
        while (b != 0){
            int temp = (a&b) << 1;
            a = a^b;
            b = temp;
        }
        return a;
    }
}