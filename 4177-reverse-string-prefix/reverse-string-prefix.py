class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        res=""
        for i in range(k-1,-1,-1):
            res+=s[i]
        res+=s[k::]
        return res