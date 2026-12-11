class Solution:
    def makeGood(self, s: str) -> str:
        if len(s)<=1:
            return s
        stk=[]
        stk.append(s[0])
        for i in range(1,len(s)):
            if stk:
                if stk[-1].lower()==s[i].lower() and stk[-1]!=s[i]:
                    stk.pop()
                else:
                    stk.append(s[i])
            else:
                stk.append(s[i])
        
        return ''.join(stk)