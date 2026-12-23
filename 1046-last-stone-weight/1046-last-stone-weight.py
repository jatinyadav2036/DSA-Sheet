
import heapq

class Solution(object):
    def lastStoneWeight(self, stones):
        # Convert to max heap using negative values
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            # Get the two heaviest stones
            x = -heapq.heappop(stones)
            y = -heapq.heappop(stones)

            # If weights are different, push the difference
            if x != y:
                heapq.heappush(stones, -(x - y))

        # Return remaining stone or 0
        return -stones[0] if stones else 0
