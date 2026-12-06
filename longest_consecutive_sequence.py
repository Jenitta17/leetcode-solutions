class Solution(object):
    def longestConsecutive(self, nums):
        num_set = set(nums)
        best = 0
        for num in num_set:
            if num - 1 not in num_set:
                current = num
                length = 1
                while current + 1 in num_set:
                    current = current + 1
                    length = length + 1
                if length > best:
                    best = length
        return best
