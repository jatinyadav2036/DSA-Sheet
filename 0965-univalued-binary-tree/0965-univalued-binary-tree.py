
class Solution(object):
    def isUnivalTree(self, root):
        value = root.val

        def dfs(node):
            if not node:
                return True

            if node.val != value:
                return False

            return dfs(node.left) and dfs(node.right)

        return dfs(root)
