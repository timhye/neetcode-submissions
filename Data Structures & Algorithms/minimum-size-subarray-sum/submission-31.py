class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        total = 0
        l = 0
        minlength = len(nums) + 1
        for r in range(len(nums)):
            total += nums[r]
            
            while total >= target:
                minlength = min(minlength,r - l + 1)
                total -= nums[l]
                l += 1

        
        return 0 if minlength == len(nums) + 1 else minlength




