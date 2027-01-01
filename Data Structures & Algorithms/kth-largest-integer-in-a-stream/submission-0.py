class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = nums
        heapq.heapify(self.heap)
        self.k = k
        self.normalize()

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        self.normalize()
        return self.heap[0]
        
    def normalize(self):
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)