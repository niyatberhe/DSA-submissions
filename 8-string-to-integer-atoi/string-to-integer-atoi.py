class Solution:
    def myAtoi(self, s: str) -> int:
        MIN=-(2**31)
        MAX=2**31-1

        s=s.lstrip()
        if not s:
            return 0
        res=0
        i=0
        while i<len(s):
            if i==0 and (s[i]=='+' or s[i]=='-'):
                i+=1
            else:
                if s[i].isnumeric():
                    res=(res*10)+int(s[i])
                    i+=1
                else:
                    break

        if s[0]=='-':
            res=0-res
        
        if res<MIN:
            res=MIN
        if res>MAX:
            res=MAX
        
        return res