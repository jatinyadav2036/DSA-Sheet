
class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        count = {}

        # Count frequency of each element in arr1
        for num in arr1:
            count[num] = count.get(num, 0) + 1

        result = []

        # Add elements in the order given by arr2
        for num in arr2:
            result.extend([num] * count[num])
            count[num] = 0

        # Add remaining elements in ascending order
        for num in sorted(count):
            result.extend([num] * count[num])

        return result
