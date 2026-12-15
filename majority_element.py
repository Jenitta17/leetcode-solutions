class Solution(object):
    def majorityElement(self, nums):
        counts = {}
        n = len(nums)
        for x in nums:
            if x in counts:
                counts[x] = counts[x] + 1
            else:
                counts[x] = 1
            if counts[x] > n // 2:
                return x
