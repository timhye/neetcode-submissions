class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxl, left = 0, 0
        store = defaultdict(int)

        for right in range(len(s)):
            store[s[right]] += 1
            
            while store[s[right]] > 1:
                store[s[left]] -= 1
                left += 1
            

            maxl = max(maxl, right - left + 1)

        
        return maxl