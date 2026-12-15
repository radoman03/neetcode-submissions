class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        map = {}
        l = 0
        result = 0
        mf = 0

        for r in range(len(s)):
            map[s[r]] = 1 + map.get(s[r], 0)
            mf = max(mf, map[s[r]])
            while (r -l+1) - mf > k:
                 map[s[l]] -= 1
                 l += 1
            result = max(result, r - l +1)
        return result