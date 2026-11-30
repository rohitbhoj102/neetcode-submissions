class Solution:
    def dietPlanPerformance(self, calories: List[int], k: int, lower: int, upper: int) -> int:
        score = 0
        total = 0
        for i, c in enumerate(calories):
            total += c
            if i >= k:
                total -= calories[i - k]
            if i >= k - 1:
                if total < lower:
                    score -= 1
                elif total > upper:
                    score += 1
        return score
