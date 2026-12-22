class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        #creo il mio arrai
        res = [1] * (len(nums))
        
        #calcolo sx
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        #calcolo a dx
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        
        return res
