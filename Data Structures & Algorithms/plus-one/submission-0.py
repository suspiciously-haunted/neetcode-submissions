class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = False
        for i in range(len(digits)-1, -1, -1):
            if digits[i]!=9:
                digits[i]+=1
                return digits
            digits[i] = 0
            carry=True
        if carry==True:
            return [1]+digits
        return digits