class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        index = 1
        result = [1] * len(nums)

        leftSideProduct = 1
        for i in range(len(nums)):
            result[i] = leftSideProduct
            leftSideProduct *= nums[i]

        rightSideProduct = 1
        for i in range(len(nums)-1, -1, -1):
            result[i] *= rightSideProduct
            rightSideProduct *= nums[i]
        
        return result

        
