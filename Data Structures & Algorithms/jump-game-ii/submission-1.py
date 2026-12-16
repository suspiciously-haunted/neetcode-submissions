class Solution:
    def jump(self, nums: List[int]) -> int:
        l, r = 0, 0
        n = len(nums)
        steps = 0
        while r<n-1:
            steps+=1
            max_seen = r
            for i in range(l, r+1):
                max_seen = max(max_seen, i+nums[i])
            if max_seen == r:
                return -1
            l, r = r+1, max_seen
        return steps
