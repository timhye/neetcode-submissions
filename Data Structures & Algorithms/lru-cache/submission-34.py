class Node:
    def __init__(self, value, key):
        self.val = value
        self.prev = None
        self.next = None
        self.key = key


class LRUCache:

    def __init__(self, capacity: int):
        self.catalog = {}
        self.capacity = capacity
        self.length = 0
        
        #sentinel nodes setup and orientation
        #we can specify here that when we do removal we shall do it from the right like a queue
        #newly inserted nodes come from left 
        self.LEFT = Node(0,0)
        self.RIGHT = Node(0,0)
        self.LEFT.next = self.RIGHT
        self.RIGHT.prev = self.LEFT

    def get(self, key: int) -> int:
        if key in self.catalog:
            #usage update func
            self.update_usage(key)
            return self.catalog[key].val
        
        return -1

        
    def put(self, key: int, value: int) -> None:
        if key in self.catalog:
            self.catalog[key].val = value
            #add usage update func here
            self.update_usage(key)
            return 
        if self.length >= self.capacity:
            self.evict_node()
            node = Node(value, key)
            self.catalog[key] = node
            self.add_node(node)
            #remove lru node , proceeded by creation of new inserted node, adding to 
            #dict the new node ref and also evicted the old node ref for lru, 
        else:
            node = Node(value,key)
            self.catalog[key] = node
            self.add_node(node)
            self.length += 1
        


    def update_usage(self,key: int) -> None:
        #assumes that the key is valid and alrd in dict
        node = self.catalog[key]
        self.remove_node_shift(node)
        self.add_node(node)

    def remove_node_shift(self,node: Node) -> None:
        # For purposes of removing to update usage
        node.prev.next = node.next
        node.next.prev = node.prev 
        node.next = None
        node.prev = None
    
    def evict_node(self) -> None:
        # used in the eviction procedure when length exceeds usage (LRU), removes rightmost
        tmp = self.RIGHT.prev
        self.catalog.pop(tmp.key)
        tmp.prev.next = self.RIGHT
        self.RIGHT.prev= tmp.prev
        tmp.prev = None
        tmp.next = None
        
    
    def add_node(self,node: Node) -> None:
        # Appending a node to leftmost side of the linkedlist, signifying the (MRU) node
        self.LEFT.next.prev = node
        node.next = self.LEFT.next
        self.LEFT.next = node
        node.prev = self.LEFT
        
        
    
        

        
