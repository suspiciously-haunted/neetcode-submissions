class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        curr = n
        while True:
            if curr==1:
                return True
            elif curr in seen:
                return False
            seen.add(curr)
            curr = sum(int(x)**2 for x in str(curr))
            
        
            