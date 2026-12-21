class Solution:
    def trap(self, height: List[int]) -> int:
        amt = 0
        left = [0] * len(height)
        right = [0] * len(height)
        lval = height[0]
        rval = height[-1]
        for i in range(len(height)):
            if height[i] > lval:
                lval = height[i]
            
            left[i] = lval

        for i in range(len(height) - 1,-1,-1):
            if height[i] > rval:
                rval = height[i]
            
            right[i] = rval

        for i in range(len(height)):
            amt += (min(left[i], right[i]) - height[i])


        return amt 