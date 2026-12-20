import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #lets start with the bucket solutions
        countOfElements = {}

        for num in nums:
            countOfElements[num] = 1 + countOfElements.get(num,0)

        heap = []
        #heap
        for num in countOfElements.keys():
            heapq.heappush(heap, (countOfElements[num], num))
            if len(heap) > k:
                heapq.heappop(heap)

        result = []
        for i in range(k):
            result.append(heapq.heappop(heap)[1])

        return result

        

