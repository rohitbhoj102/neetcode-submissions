class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        smallest = nums[0]
        for num in nums:
            smallest = min(num, smallest)

        smallest_str = str(smallest)
        sum_of_num = 0
        for ch in smallest_str:
            sum_of_num += int(ch)

        if sum_of_num % 2 == 0:
            return 1
        return 0

