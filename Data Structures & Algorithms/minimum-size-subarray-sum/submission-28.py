class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        total = 0
        l = 0
        minlength = 100001
        rec = []
        for r in range(len(nums)):
            total += nums[r]
            if total < target:
                continue
            
            while total >= target:
                minlength = min(minlength,r - l + 1)
                total -= nums[l]
                l += 1

        
        return 0 if minlength == 100001 else minlength




