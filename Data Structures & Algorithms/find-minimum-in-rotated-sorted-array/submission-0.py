class Solution:
    def findMin(self, nums: List[int]) -> int:
        def search(lo, hi):
            if lo == hi:
                return nums[lo]
            mid = (lo+hi)//2
            if nums[mid]>nums[hi]:
                return search(mid+1, hi)
            else:
                return search(lo, mid)
        return search(0, len(nums)-1)