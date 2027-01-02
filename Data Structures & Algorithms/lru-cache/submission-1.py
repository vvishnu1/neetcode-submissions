class Node():
    def __init__(self, key = 0, val = 0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
    
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hash = {}
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.prev = self.left
    
    def remove(self, node):
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev

    def insert(self, node):
        prev, next = self.right.prev, self.right
        prev.next = node
        next.prev = node
        node.prev = prev
        node.next = next
        
        

    def get(self, key: int) -> int:
        if key not in self.hash:
            return -1
        
        node = self.hash[key]
        self.remove(node)
        self.insert(node)

        return node.val
            
        

    def put(self, key: int, value: int) -> None:
        if key in self.hash:
            self.remove(self.hash[key])
        
        node = Node(key, value)
        self.hash[key] = node
        self.insert(node)

        if len(self.hash) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.hash[lru.key]
        
        
