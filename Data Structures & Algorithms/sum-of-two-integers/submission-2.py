class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        a &= mask
        b &= mask
        while b:
            new_a = (a ^ b) & mask
            new_b = ((a & b) << 1) & mask
            a = new_a
            b = new_b
        return a - (1 << 32) if a >> 31 else a