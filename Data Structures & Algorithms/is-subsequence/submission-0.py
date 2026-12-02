class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        res = []
        j = 0
        for i in range(len(s)):
            while j < len(t) and s[i] != t[j]:
                j += 1
            if j == len(t):
                break
            res.append(s[i])
            j += 1
        return "".join(res) == s
            