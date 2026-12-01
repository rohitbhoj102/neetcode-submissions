class Solution:
    def removeVowels(self, s: str) -> str:
        result = []
        for ch in s:
            if ch not in "aeiou":
                result.append(ch)
        return "".join(result)
