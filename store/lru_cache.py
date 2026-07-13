class Node:
    def __init__(self,key,value):
        self.key=key
        self.value=value
        self.prev=None
        self.next=None

class LRUCache:
    def __init__(self,capacity):
        self.capacity=capacity
        self.map={}
        self.head=Node(None,None)
        self.tail=Node(None,None)
        self.head.next=self.tail
        self.tail.prev=self.head
        
    def _remove(self,node):
        node.prev.next=node.next
        node.next.prev=node.prev
        
    def _insert_front(self,node):
        node.next=self.head.next
        node.prev=self.head
        self.head.next.prev=node
        self.head.next=node
        
    def get(self,key):
        if key not in self.map:
            return None
        node=self.map[key]
        self._remove(node)
        self._insert_front(node)
        return node.value
    
    def put(self,key,value):
        if key in self.map:
            self._remove(self.map[key])
        node=Node(key,value)
        self.map[key]=node
        self._insert_front(node)
        if len(self.map)>self.capacity:
            lru=self.tail.prev
            self._remove(lru)
            del self.map[lru.key]
    
    def delete(self,key):
        if key not in self.map:
            return False
        self._remove(self.map[key])
        del self.map[key]
        return True
    
    def exists(self,key):
        return key in self.map