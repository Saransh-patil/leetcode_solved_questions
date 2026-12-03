class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        count = 0
        target = str(digit)
        for num in nums:
            count += str(num).count(target)
        return count
