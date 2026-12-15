class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map = {}
        l = 0
        r = 0
        result = 0

        while r < len(s):
            if s[r] in map:
                l = max(map[s[r]] + 1, l)
            map[s[r]] = r
            result = max(result, r-l +1)

            r +=1
        return result