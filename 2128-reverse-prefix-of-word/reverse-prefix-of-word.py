class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch not in word:
            return word
        n=word.index(ch)
        stk=[]
        for i in range(n,-1,-1):
            stk.append(word[i])
        
        return ''.join(stk)+word[n+1::]