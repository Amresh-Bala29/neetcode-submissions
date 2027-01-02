class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        #Initialize max heap
        #Time complexity: O(n + nlog(n))
        #Space complexity: O(1)
        heapq.heapify_max(stones)
        max_heap = stones
        
        #While max_heap has a length > 1
        while len(max_heap) > 1:
            #Pop the top 2 max_values
            y,x = heapq.heappop_max(max_heap), heapq.heappop_max(max_heap)
            #If values (x,y) are equivalent --> continue
            if x == y:
                continue
            #If x < y push difference (y - x) back into max_heap
            elif x < y:
                heapq.heappush_max(max_heap, (y-x))
        #If max_heap empty --> return 0
        if not max_heap: return 0
        #Else --> return max_heap[0]
        else: return max_heap[0]
