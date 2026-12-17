class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        res=''
        i_to_char={}
        for i in range(len(indices)):
            i_to_char[indices[i]]=s[i]
        i_to_char=dict(sorted(i_to_char.items()))
        for i in i_to_char:
            res+=i_to_char[i]

        return res