class Solution:
    def tribonacci(self, n: int) -> int:
        base={
            0:0,
            1:1,
            2:1
        }
        for i in range(3,n+1):
            base[i]=base[i-3]+base[i-2]+base[i-1]
        return base[n]