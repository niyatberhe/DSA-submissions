class Solution:
    def numSubseq(self, nums: list[int], target: int) -> int:
        nums.sort()
        count=0
        r=len(nums)-1
        for l,num in enumerate(nums):
            while (num+nums[r])>target and l<=r:
                r-=1
            if l<=r:
                count+=(2**(r-l))
                count%=(10**9 + 7)
        return count