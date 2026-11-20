class Solution:
    def reverseBits(self, n: int) -> int:
        total = 0
        for i in range(32):
            bit = n % 2
            total += bit * (2 ** (31 - i))
            n //= 2
        return total