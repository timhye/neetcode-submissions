class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        cut = 0
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        
        bucket = defaultdict(list)
        for i, v in freq.items():
            bucket[v].append(i)

        for i in range(len(nums),-1,-1):
            if cut == k:
                break
            while len(bucket[i]) > 0:
                if cut == k:
                    break
                res.append(bucket[i].pop())
                cut += 1
        
        return res