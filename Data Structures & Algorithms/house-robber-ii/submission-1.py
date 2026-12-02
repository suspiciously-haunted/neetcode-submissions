class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        def find(s, e):
            dp = [-1]*(e-s+1)
            def get(i):
                if i>=e or i<s:
                    return 0
                if dp[i]>=0:
                    return dp[i]
                dp[i] = max(nums[i]+get(i+2), get(i+1))
                return dp[i]
            return get(s)
        return max(find(0, n-1), find(1, n))