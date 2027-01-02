class KthLargest:
    # has duplicates, NOT sorted, duplicates count separetly 
    def __init__(self, k: int, nums: List[int]):
        self.target = k
        self.min_heap = []
        for e in range(len(nums)):
            if len(self.min_heap) < self.target:
                heapq.heappush(self.min_heap, nums[e])
            elif nums[e] > self.min_heap[0]:
                heapq.heapreplace(self.min_heap, nums[e])
        

    def add(self, val: int) -> int:
        if len(self.min_heap) < self.target:
            heapq.heappush(self.min_heap, val)
        elif val > self.min_heap[0]:
            heapq.heapreplace(self.min_heap, val)
        
        return self.min_heap[0]
