import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i, j in points:
            dist = math.hypot(i, j) 
            heapq.heappush(heap, (dist, [i, j]))
        res = []
        for _ in range(k):
            d, r = heapq.heappop(heap)
            res.append(r)
        return res


        

        