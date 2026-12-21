class Solution:
    def trap(self, height: List[int]) -> int:
        amt = 0
        l,r = 0, len(height) - 1
        lval, rval = height[0], height[-1]

        while l < r:
            if lval <= rval:
                amt += min(lval, rval) - height[l]
                l += 1
                lval = max(lval, height[l])

            else:
                amt += min(lval, rval) - height[r]
                r -= 1
                rval = max(rval, height[r])



        return amt 