class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        def canreach(goal):
            if goal==0: return True
            for i in range(goal-1, -1, -1):
                if i+nums[i]>=goal:
                    return canreach(i)
            return False
        return canreach(n-1)