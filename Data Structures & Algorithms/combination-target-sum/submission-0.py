class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result = []
        def backtrack(i, used, goal):
            if goal==0:
                result.append(used[:])
                return
            if goal<0 or i>=len(nums):
                return
            used.append(nums[i])
            backtrack(i, used, goal-nums[i])
            used.pop()
            backtrack(i+1, used, goal)
            return
        backtrack(0, [], target)
        return result