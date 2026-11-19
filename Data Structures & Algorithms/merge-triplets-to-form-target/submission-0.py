class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        a_bit = False
        b_bit = False
        c_bit = False
        for a, b, c in triplets:
            if a<=target[0] and b<=target[1] and c<=target[2]:
                if a==target[0]:
                    a_bit = True
                if b==target[1]:
                    b_bit = True
                if c==target[2]:
                    c_bit = True
        return a_bit and b_bit and c_bit