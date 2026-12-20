from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setOfNums = set(nums)
        longestSequence = 0

        for num in setOfNums:
            if(num-1) not in setOfNums:
                currentSequenceLength = 1
                while(num+currentSequenceLength) in setOfNums:
                    currentSequenceLength+=1
                longestSequence = max(currentSequenceLength,longestSequence)

        return longestSequence
