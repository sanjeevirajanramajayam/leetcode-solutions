class Node:
    def __init__(self, key, val):
        self.val = val 
        self.key = key
        self.next = None 
        self.prev = None 

class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node(-1, -1) 
        self.tail = Node(-1, -1)        
        self.map = {}
        self.head.next = self.tail 
        self.tail.prev = self.head
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1 
        node = self.map[key]
        self._remove(node)
        self._insert(node)
        return node.val
    
    def _remove(self, node):
        prev_node = node.prev 
        next_node = node.next
        next_node.prev = prev_node 
        prev_node.next = next_node
        node.prev = None 
        node.next = None 
    
    def _insert(self, node):
        # self._remove(node)
        head_next = self.head.next 

        node.next = head_next 
        head_next.prev = node

        self.head.next = node 
        node.prev = self.head

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.val = value
            self._remove(node)
            self._insert(node)
            return
        new_node = Node(key, value)
        self.map[key] = new_node
        self._insert(new_node)

        if len(self.map) > self.capacity:
            node = self.tail.prev
            self._remove(node)
            del self.map[node.key]



# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)