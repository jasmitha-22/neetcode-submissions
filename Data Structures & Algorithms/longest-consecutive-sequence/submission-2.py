from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mapOfSequenceLengths = defaultdict(int)
        longestSequence = 0

        for num in nums:
            if not mapOfSequenceLengths[num]:
                mapOfSequenceLengths[num] = mapOfSequenceLengths[num-1] + mapOfSequenceLengths[num+1]+1
                mapOfSequenceLengths[num - mapOfSequenceLengths[num-1]] = mapOfSequenceLengths[num]
                mapOfSequenceLengths[num+mapOfSequenceLengths[num+1]] = mapOfSequenceLengths[num]
                longestSequence = max(longestSequence, mapOfSequenceLengths[num])

            
        return longestSequence
