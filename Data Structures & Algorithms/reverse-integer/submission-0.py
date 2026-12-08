class Solution:
    def reverse(self, x: int) -> int:
        x = str(x)
        negative = False
        if x[0]=='-':
            negative = True
            x = x[1:]
        res = 0
        MIN, MAX = -2**31, 2**31-1
        for digit in str(x)[::-1]:
            digit = int(digit)
            if res > MAX // 10 or (res == MAX // 10 and digit > MAX % 10):
                return 0
            if res < MIN // 10 or (res==MIN // 10 and digit<MIN%10):
                return 0
            res = res*10 + digit
        return (-1 if negative else 1)*res