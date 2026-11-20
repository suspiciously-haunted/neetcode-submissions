class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set(nums)
        currmax = 0
        for v in vals:
            if v-1 not in vals:
                k = 1
                while v+k in vals:
                    k+=1
                currmax = max(k, currmax)
        return currmax