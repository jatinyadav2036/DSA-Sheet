
class Solution(object):
    def allCellsDistOrder(self, rows, cols, rCenter, cCenter):
        cells = []

        for r in range(rows):
            for c in range(cols):
                dist = abs(r - rCenter) + abs(c - cCenter)
                cells.append((dist, [r, c]))

        cells.sort(key=lambda x: x[0])

        return [cell[1] for cell in cells]
