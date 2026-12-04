
class Solution(object):
    def diStringMatch(self, s):
        low = 0
        high = len(s)
        perm = []

        for ch in s:
            if ch == 'I':
                perm.append(low)
                low += 1
            else:
                perm.append(high)
                high -= 1

        perm.append(low)

        return perm
