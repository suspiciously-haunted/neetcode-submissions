from collections import deque, Counter
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if not tasks: return 0
        heap = [-v for v in Counter(tasks).values()]
        heapq.heapify(heap)
        cooldown = deque()
        time = 0
        while heap or cooldown:
            if cooldown and cooldown[0][0]<=time:
                c, f = cooldown.popleft()
                heapq.heappush(heap, -f)
            if not heap:
                time = cooldown[0][0]
                continue
            else:
                f = -heapq.heappop(heap)
                if f>1:
                    cooldown.append((time+n+1, f-1))
            time+=1
        return time
