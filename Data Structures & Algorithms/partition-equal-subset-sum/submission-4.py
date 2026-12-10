class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total%2:
            return False
        half = total//2
        def search(i, currsum):
            if currsum == half:
                return True
            if i >= len(nums) or currsum > half:
                return False
            return (search(i+1, currsum+nums[i]) or search(i+1, currsum))
        return search(0, 0)