from collections import defaultdict, deque

class Solution:
    def verticalTraversal(self, root):
        nodes = defaultdict(list)
        q = deque([(root, 0, 0)])
        while q:
            node, row, col = q.popleft()

            nodes[col].append((row, node.val))

            if node.left:
                q.append((node.left, row + 1, col - 1))

            if node.right:
                q.append((node.right, row + 1, col + 1))

        result = []

        for col in sorted(nodes):
            column = sorted(nodes[col])
            result.append([val for row, val in column])

        return result