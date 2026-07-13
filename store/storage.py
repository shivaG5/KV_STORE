from store.lru_cache import LRUCache
from store.ttl_manager import TTLManager
from store.wal import WAL
import time
class Storage:
    def __init__(self,capacity=100):
        self.cache=LRUCache(capacity)
        self.ttl=TTLManager()
        self.wal=WAL()
        self._replay()
        
    def set(self,key,value,ttl=None):
        self.cache.put(key,value)
        if ttl:
            self.ttl.set_ttl(key,ttl)
            
        self.wal.log("SET",key,value,ttl)
        
    def get(self,key):
        if self.ttl.is_expired(key):
            self.delete(key)
            return None
        return self.cache.get(key)
    
    def delete(self,key):
        result=self.cache.delete(key)
        self.ttl.remove(key)
        self.wal.log("DEL",key)
        return result
    
    def exists(self,key):
        #print(f"DEBUG exists: key={key}, expired={self.ttl.is_expired(key)}, in_cache={self.cache.exists(key)}")
        if self.ttl.is_expired(key):
            self.delete(key)
            return False
        return self.cache.exists(key)
    
    def _replay(self):
        entries=self.wal.replay()
        for parts in entries:
            op=parts[0]
            key=parts[1]
            if op=="SET":
                value=parts[2]
                ttl=float(parts[3])if parts[3]!="None" else None
                self.cache.put(key,value)
                if ttl:
                    self.ttl.set_ttl(key,ttl)
            elif op=="DEL":
                self.cache.delete(key)
        self.wal.clear()
        
   

        
        