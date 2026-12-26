class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        
        bucket = defaultdict(list)
        for i, v in freq.items():
            bucket[v].append(i)

        for i in range(len(nums),-1,-1):
            for num in bucket[i]:
                res.append(num)

                if len(res) == k:
                    return res
        
        return res