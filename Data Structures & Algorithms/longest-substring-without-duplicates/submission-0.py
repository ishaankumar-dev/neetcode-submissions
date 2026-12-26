class Solution(object):
    def lengthOfLongestSubstring(self, s):
        seen = set()
        left = 0
        right = 0
        best = 0
        for i in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            best = max(right-left+1,best)
            right+=1
        return best
                
        