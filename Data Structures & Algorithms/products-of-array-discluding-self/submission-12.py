class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        point = 1
        res = [0] * len(nums)

        for left in range(len(nums)):
            res[left] = point
            point *= nums[left]

        point = 1

        for right in range(len(nums) - 1, -1, -1):
            res[right] *= point
            point *= nums[right]
        
        return res


