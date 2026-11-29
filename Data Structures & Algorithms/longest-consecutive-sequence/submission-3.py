class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:          # num is the START of a streak
                length = 1
                while num + length in num_set:  # keep walking forward
                    length += 1
                longest = max(longest, length)

        return longest
