class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = [-s for s in stones]
        heapq.heapify(maxheap)
        while len(maxheap)>1:
            y = -heapq.heappop(maxheap)
            x = -heapq.heappop(maxheap)
            if x==y:
                continue
            heapq.heappush(maxheap, -(y-x))
        return -heapq.heappop(maxheap) if maxheap else 0