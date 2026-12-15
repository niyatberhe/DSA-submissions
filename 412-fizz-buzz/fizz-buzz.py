class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        res=[]
        for i in range(n):
            s=''
            if not (i+1)%3==0 and not (i+1)%5==0:
                s=str(i+1)
            else:
                if (i+1)%3==0:
                    s+='Fizz'
                if (i+1)%5==0:
                    s+='Buzz'
            res.append(s)

        return res