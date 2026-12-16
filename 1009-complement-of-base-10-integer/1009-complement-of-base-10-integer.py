
class Solution(object):
    def bitwiseComplement(self, n):
        if n == 0:
            return 1

        # Find the number of bits in n
        bits = n.bit_length()

        # Create a mask of all 1s
        mask = (1 << bits) - 1

        # Flip all bits within the mask
        return n ^ mask
