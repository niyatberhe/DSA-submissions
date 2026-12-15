class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ransomCount=Counter(ransomNote)
        magCount=Counter(magazine)

        for char in ransomCount:
            if magCount[char]<ransomCount[char]:
                return False
        return True