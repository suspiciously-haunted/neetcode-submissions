class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = [1]
        x = len(nums)
        for n in nums:
            prefix.append(prefix[-1]*n)
        for i in range(x-1, -1, -1):
            suffix.append(suffix[-1]*nums[i])
        result = []
        for i in range(x):
            result.append(prefix[i]*suffix[x-i-1])
        return result