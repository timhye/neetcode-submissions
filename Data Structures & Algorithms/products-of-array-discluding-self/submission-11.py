class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        lval, rval = nums[0], nums[-1]

        for left in range(1,len(nums)):
            res[left] = res[left - 1] * nums[left - 1]
           
        
        for right in range(len(nums) - 2, -1,-1):
            res[right] *= rval
            rval *= nums[right]
            

        return res
        


