from itertools import product
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        dig_arr={
            2:['a','b','c'],
            3:['d','e','f'],
            4:['g','h','i'],
            5:['j','k','l'],
            6:['m','n','o'],
            7:['p','q','r','s'],
            8:['t','u','v'],
            9:['w','x','y','z']
        }
        if len(digits)==1:
            return dig_arr[int(digits)]
        keys=[]
        for digit in digits:
            keys.append(dig_arr[int(digit)])
        comb=list(product(*keys))
        res=[]
        for tup in comb:
            res.append(''.join(tup))

        return res
