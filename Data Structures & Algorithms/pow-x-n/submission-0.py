class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n==1:
            return x
        if n==0: return 1
        negative = False if n>=0 else True
        if negative:
            n = -n
        res = self.myPow(x*x, n//2)
        if n%2:
            return 1/(x*res) if negative else x*res
        return 1/res if negative else res