class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        scratch = []
        used = [False] * len(nums)
        def dfs():
            if len(scratch) == len(nums):
                res.append(list(scratch))
                return
            
            for i in range(len(used)):
                if not used[i]:
                    scratch.append(nums[i])
                    used[i] = True
                    dfs()
                    scratch.pop()
                    used[i] = False

            
            return
                



    
        dfs()
        
        return res

        

