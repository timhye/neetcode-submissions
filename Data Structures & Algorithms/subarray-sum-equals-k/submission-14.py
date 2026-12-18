class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total = 0
        cnt = 0
        prefix = defaultdict(int)

        prefix[0] = 1

        for num in nums:
            total += num
            
            if (total - k) in prefix:
                cnt += prefix[total - k]
            
            prefix[total] += 1
        print(prefix)

        return cnt
        