
class Solution(object):
    def prefixesDivBy5(self, nums):
        """
        :type nums: List[int]
        :rtype: List[bool]
        """
        result = []
        remainder = 0

        for num in nums:
            remainder = (remainder * 2 + num) % 5
            result.append(remainder == 0)

        return result
