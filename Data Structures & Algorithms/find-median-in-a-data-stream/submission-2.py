import heapq
class MedianFinder:

    def __init__(self):
        self.maxheap = []
        self.minheap = []
        heapq.heapify(self.maxheap)
        heapq.heapify(self.minheap)

    def addNum(self, num: int) -> None:
        heapq.heappush(self.maxheap, -num)
        largest = -heapq.heappop(self.maxheap)
        heapq.heappush(self.minheap, largest)
        if len(self.minheap)>len(self.maxheap):
            smallest = -heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap, smallest)

    def findMedian(self) -> float:
        if (len(self.maxheap)+len(self.minheap))%2:
            return -self.maxheap[0]
        return (-self.maxheap[0]+self.minheap[0])/2
        