class Solution(object):
    def sumNumbers(self, root):
        def walk(node, current):
            if node is None:
                return 0
            current = current * 10 + node.val
            if node.left is None and node.right is None:
                return current
            left_sum = walk(node.left, current)
            right_sum = walk(node.right, current)
            return left_sum + right_sum
        return walk(root, 0)
