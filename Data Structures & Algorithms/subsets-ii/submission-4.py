class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        seen = set()
        scratch = []
        nums.sort()
        def dfs(i):
            if i == len(nums):
                if set(scratch) not in seen:
                    seen.add(tuple(scratch))
                    return
                
                return
                
            scratch.append(nums[i])
            dfs(i + 1)
            scratch.pop()
            dfs(i + 1)
        
        dfs(0)
        res = []
        for answers in seen:
            res.append(list(answers))

        return res
        
