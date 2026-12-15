class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        count1=Counter(nums1)
        count2=Counter(nums2)
        res=[]
        for num in count1:
            if num in count2:
                for _ in range(min(count1[num],count2[num])):
                    res.append(num)

        return res