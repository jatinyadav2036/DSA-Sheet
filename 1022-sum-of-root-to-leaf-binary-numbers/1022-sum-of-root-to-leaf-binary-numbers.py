class Solution(object):
    def sumRootToLeaf(self, root):
        def dfs(node, curr):
            if not node:
                return 0

            # Build the binary number
            curr = curr * 2 + node.val

            # If leaf node, return its binary value
            if not node.left and not node.right:
                return curr

            # Sum values from left and right subtrees
            return dfs(node.left, curr) + dfs(node.right, curr)

        return dfs(root, 0)