class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos,neg,res=[],[],[]
        for num in nums:
            if num>0:
                pos.append(num)
            else:
                neg.append(num)
        i,j=0,0
        while i<len(pos) and j<len(neg):
            res.append(pos[i])
            res.append(neg[j])
            i+=1
            j+=1
        return res