class Node:
    def __init__(self, key, value):
        self.key = key 
        self.value = value 
        self.next = None 
        self.prev = None 

class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail 
        self.tail.prev = self.head 
        self.map = {}
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            self._remove(node)
            self._insert(node)
            return node.value
        else:
            return -1

    def _remove(self, node):
        prevNode = node.prev 
        nextNode = node.next 

        prevNode.next = nextNode 
        nextNode.prev = prevNode 
        node.next = None 
        node.prev = None

    def _insert(self, node):
        nextNode = self.head.next 
        self.head.next = node 
        node.prev = self.head 

        node.next = nextNode 
        nextNode.prev = node

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.value = value 
            self._remove(node)
            self._insert(node)
        else:
            newNode = Node(key, value)
            self._insert(newNode)
            self.map[key] = newNode 

            if len(self.map) > self.capacity:
                tailNode = self.tail.prev 
                self._remove(tailNode)
                del self.map[tailNode.key]



# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)