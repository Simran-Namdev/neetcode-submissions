class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-i for i in stones]
        heapq.heapify(heap)

        while len(heap) >= 2:
            a = -heapq.heappop(heap)
            b = -heapq.heappop(heap)
            if abs(a-b) > 0:
                heapq.heappush(heap, -abs(a-b))
        
        return -heap[0] if heap else 0

