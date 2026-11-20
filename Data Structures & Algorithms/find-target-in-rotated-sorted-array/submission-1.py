class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def search(lo, hi):
            if lo==hi:
                return lo if target==nums[lo] else -1
            mid = (lo+hi)//2
            if nums[mid]==target:
                return mid
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    return search(lo, mid-1)
                else:
                    return search(mid+1, hi)
            else:
                if nums[mid] < target <= nums[hi]:
                    return search(mid+1, hi)
                else:
                    return search(lo, mid-1)
                
        return search(0, len(nums)-1)