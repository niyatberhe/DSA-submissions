class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        res=[]
        i=0
        while i<len(nums):
            count=0
            for j,num in enumerate(nums):
                if nums[i]>num and i!=j:
                    count+=1
            res.append(count)
            i+=1
        return res