class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counter=defaultdict(int)
        for num in nums:
            counter[num]+=1

        for i in range(counter[0]):
            nums[i]=0
        for i in range(counter[0],counter[0]+counter[1]):
            nums[i]=1
        for i in range(counter[0]+counter[1], counter[0]+counter[1]+counter[2]):
            nums[i]=2