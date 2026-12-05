# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        max_sum = float("-inf")

        def dfs(node: TreeNode | None) -> int:
            nonlocal max_sum
            if not node:
                return 0

            # Ignore negative path sums by clamping at 0
            left_gain = max(dfs(node.left), 0)
            right_gain = max(dfs(node.right), 0)

            # Path passing through `node` as the highest point (can use both children)
            current_path_sum = node.val + left_gain + right_gain
            max_sum = max(max_sum, current_path_sum)

            # Best single-branch gain that can be extended upward to `node`'s parent
            return node.val + max(left_gain, right_gain)

        dfs(root)
        return max_sum