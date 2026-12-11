class Solution:
    def clearDigits(self, s: str) -> str:
        stk=[]
        for char in s:
            if char.isnumeric():
                if stk:
                    stk.pop()
                else:
                    continue
            else:
                stk.append(char)

        return ''.join(stk)
