
class Solution(object):
    def distributeCandies(self, candies, num_people):
        ans = [0] * num_people

        give = 1
        i = 0

        while candies > 0:
            person = i % num_people

            current = min(candies, give)

            ans[person] += current
            candies -= current

            give += 1
            i += 1

        return ans

        