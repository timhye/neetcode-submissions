class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total = 0
        pref = defaultdict(int)
        pref[0] = 1
        res = 0
        for num in nums:
            total += num
            if pref.get(total - k) != 0:
                res += pref[total - k]
            
            pref[total] += 1
        
        return res


        
