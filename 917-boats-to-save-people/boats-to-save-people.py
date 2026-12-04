class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        boats=0
        l,r=0,len(people)-1
        while l<=r:
            comp=limit-people[r]
            boats+=1
            r-=1
            if l<=r and comp>=people[l]:
                l+=1
        
        return boats