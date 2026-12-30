class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        rec = set()
        maxlen = 0
        for num in nums:
            rec.add(num)
        
        for num in rec:
            if (num - 1) not in rec:
                length = 1
                val = num + 1
                while True:
                    if val not in rec:
                        break
                    length += 1
                    val += 1
               
                maxlen= max(maxlen, length)
            
        
        return maxlen


