# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        curr = root
        beg = 1
        while(stack or curr):
            while(curr):
                stack.append(curr)
                curr = curr.left

            # print(stack)
            node = stack.pop()

            if(node.right):
                curr = node.right
    
            if(beg == k):
                return node.val
            beg += 1
        


        # while(curr or stack):
        #     while(curr):
        #         stack.append(curr)
        #         curr = curr.left
            
        #     node = stack.pop()
        #     k -= 1
        #     if(k == 0):
        #         return node.val
            
        #     curr = node.right
        


