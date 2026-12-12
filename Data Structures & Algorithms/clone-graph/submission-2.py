"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        clone_Map = {}

        clone_Map[node] = Node(node.val)

        queue = deque()

        queue.append(node)

        while queue:
            curr = queue.popleft()

            for nei in curr.neighbors:
                if nei not in clone_Map:
                    clone_Map[nei] = Node(nei.val) # Create the neighbor node
                    queue.append(nei)

                clone_Map[curr].neighbors.append(clone_Map[nei])

        return clone_Map[node]
        