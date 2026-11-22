class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        front = [1]*n
        back = [1]*n
        for i in range(1, n):
            front[i]=front[i-1]*nums[i-1]
        for i in range(n-2, -1, -1):
            back[i]=back[i+1]*nums[i+1]
        return [i*j for i, j in zip(front, back)]