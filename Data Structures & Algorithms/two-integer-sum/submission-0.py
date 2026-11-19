class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = set()
        for i, n in enumerate(nums):
            if n not in seen:
                seen.add(target-n)
            else:
                return [nums.index(target-n), i]