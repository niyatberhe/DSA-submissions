class Solution:
    def addDigits(self, num: int) -> int:
        while num//10!=0:
            tmp=0
            for char in str(num):
                tmp+=int(char)
            num=tmp

        return num