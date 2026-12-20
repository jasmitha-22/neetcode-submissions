from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countsOfNums = defaultdict(int)
        for num in nums:
            countsOfNums[num] = 1 + countsOfNums.get(num, 0)
        #make the frequency map
        frequencyMap = [[] for _ in range(len(nums)+1)]
        for num, count in countsOfNums.items():
            frequencyMap[count].append(num)
        
        result = []
        for i in range(len(nums), 0, -1):
            for num in frequencyMap[i]:
                result.append(num)
                if len(result) == k:
                    return result

    