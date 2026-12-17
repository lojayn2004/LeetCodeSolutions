class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        i = 0
        j = 0
        n = len(s)
        mx = 0

        while j < n:
            if s[j] not in seen:
                seen.add(s[j])
                mx = max(mx, j - i + 1)
                j += 1
            else:
                seen.remove(s[i])
                i += 1

        return mx