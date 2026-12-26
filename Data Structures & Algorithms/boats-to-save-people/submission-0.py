class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int: 
        people.sort(reverse=True)
        count = 0
        n = len(people)
        l,r=0,n-1
        while l <= r:
            if l < r and people[l] + people[r] <= limit:
                r -= 1
            l += 1
            count += 1
        return count

