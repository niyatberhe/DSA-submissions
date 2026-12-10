class Solution:
    def isValid(self, s: str) -> bool:
        brackets={
            ')':'(',
            '}':'{',
            ']':'['}
        stk=[]
        for char in s:
            if char in '({[':
                stk.append(char)
            elif char in ')}]':
                if not stk or stk[-1]!=brackets[char]:
                    return False
                else:
                    stk.pop()

        return not stk