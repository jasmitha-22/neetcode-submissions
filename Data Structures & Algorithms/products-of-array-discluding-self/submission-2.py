class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        product = 1
        nonZeroProduct = 1
        zeroCount = 0
        for num in nums:
            product *= num
            if(num == 0):
                zeroCount+=1
                continue
            nonZeroProduct*=num
        if (zeroCount > 1):
            return [0 for _ in range(len(nums))]
            
        for num in nums:
            if(num == 0):
                result.append(nonZeroProduct)
            else:
                result.append(int(product/num))
        return result