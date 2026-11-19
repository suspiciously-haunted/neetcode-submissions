import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if not nums: return []
        maxvals = [(-nums[i], i) for i in range(k)]
        heapq.heapify(maxvals)
        res =[-maxvals[0][0]]
        for i in range(k, len(nums)):
            heapq.heappush(maxvals, (-nums[i], i))
            while maxvals[0][1]<=i-k:
                heapq.heappop(maxvals)
            res.append(-maxvals[0][0])
        return res