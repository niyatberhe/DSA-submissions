class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        words=sentence.split(' ')
        for i in range(len(words)):
            if words[i][0] in ['A','E','I','O','U','a','e','i','o','u']:
                words[i]+='ma'
            else:
                new_word=words[i][1::]+words[i][0]+'ma'
                words[i]=new_word
            words[i]+='a'*((i+1))

        return ' '.join(words)