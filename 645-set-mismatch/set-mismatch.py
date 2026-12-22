class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        res=[]
        num_count=Counter(nums)
        for key in num_count:
            if num_count[key]==2:
                res.append(key)
        
        for i in range(1,len(nums)+1):
            if i not in nums:
                res.append(i)
        return res