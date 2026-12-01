class Solution(object):
    def flatten(self, root):
        nodes = []
        def visit(node):
            if node is None:
                return
            nodes.append(node)
            visit(node.left)
            visit(node.right)
        visit(root)
        for i in range(len(nodes) - 1):
            nodes[i].left = None
            nodes[i].right = nodes[i + 1]
        if len(nodes) > 0:
            nodes[-1].left = None
