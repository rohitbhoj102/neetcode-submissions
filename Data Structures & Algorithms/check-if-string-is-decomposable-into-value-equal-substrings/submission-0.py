class Solution:
    def isDecomposable(self, s: str) -> bool:
        i = 0
        n = len(s)
        pairs = 0 # the result, true if pairs == 1

        while i < n:
            # find the end of this run of identical digits
            j = i
            while j < n and s[j] == s[i]:
                j += 1
                
            rem = (j - i) % 3
            if rem == 1:
                return False
            if rem == 2:
                pairs += 1
            
            i = j

        return pairs == 1