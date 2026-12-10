class Solution(object):
    def preorderTraversal(self, root):
        result = []
        def visit(node):
            if node is None:
                return
            result.append(node.val)
            visit(node.left)
            visit(node.right)
        visit(root)
        return result
