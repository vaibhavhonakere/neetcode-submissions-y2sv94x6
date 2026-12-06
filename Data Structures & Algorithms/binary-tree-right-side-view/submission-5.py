# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if(not(root)):
            return []
        queue = deque([root])
        ret = []
        while(queue):
            last_index = len(queue) - 1
            for index in range(len(queue)):
                node = queue.popleft()
                if(index == last_index):
                    ret.append(node.val)
                if(node.left):
                    queue.append(node.left)
                if(node.right):
                    queue.append(node.right)
        
        return ret
