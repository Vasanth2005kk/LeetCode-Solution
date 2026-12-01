# Definition for a Node.
from websocket import Optional

class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        cur = root
        nxt = None
        if root:
            nxt = root.left
        
        while cur and nxt:
            cur.left.next = cur.right
            if cur.next:
                cur.right.next = cur.next.left
            
            cur = cur.next
            if not cur:
                cur = nxt
                nxt = cur.left
        
        return root

values = [1, 2, 3, 4, 5, 6, 7]
nodes = [Node(val) for val in values]
for i in range(len(nodes) // 2):
    nodes[i].left = nodes[2 * i + 1]
    nodes[i].right = nodes[2 * i + 2]

root = nodes[0]
obj = Solution().connect(root)

for node in nodes:
    print(node.val, node.next.val if node.next else None)