class MedianFinder:

    def __init__(self):
        self.small = [] #max heap - smaller half values
        self.large = [] #min heap - larger half values

    def addNum(self, num: int) -> None:
        #automatically put value into lower, max heap
        heapq.heappush_max(self.small, num)
        #if lower heap max value larger than upper heap min val - move it over
        if (self.small and self.large) and self.small[0] > self.large[0]:
            temp = heapq.heappop_max(self.small)
            heapq.heappush(self.large, temp)
        #balance heap sizes
        if len(self.small) > len(self.large) + 1:
            temp = heapq.heappop_max(self.small)
            heapq.heappush(self.large, temp)
        elif len(self.large) > len(self.small) + 1:
            temp = heapq.heappop(self.large)
            heapq.heappush_max(self.small, temp)

    def findMedian(self) -> float:
        if len(self.small) == len(self.large):
            return (self.small[0] + self.large[0]) / 2
        elif len(self.small) > len(self.large):
            return self.small[0]
        else:
            return self.large[0]
        