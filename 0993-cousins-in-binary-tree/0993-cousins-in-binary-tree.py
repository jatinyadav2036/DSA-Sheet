class Solution(object):
    def isCousins(self, root, x, y):
        queue = [(root, None)]

        while queue:
            size = len(queue)
            x_parent = None
            y_parent = None

            for _ in range(size):
                node, parent = queue.pop(0)

                if node.val == x:
                    x_parent = parent

                if node.val == y:
                    y_parent = parent

                if node.left:
                    queue.append((node.left, node))

                if node.right:
                    queue.append((node.right, node))

            # Both nodes are at the same depth
            if x_parent is not None and y_parent is not None:
                return x_parent != y_parent

            # Only one found at this depth
            if x_parent is not None or y_parent is not None:
                return False

        return False