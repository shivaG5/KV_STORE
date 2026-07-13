import time

class TTLManager:
    def __init__(self):
        self.expiry={}
        
    def set_ttl(self,key,seconds):
        self.expiry[key]=time.time()+seconds
        
    def is_expired(self,key):
        if key not in self.expiry:
            return False
        # print(f"DEBUG TTL: key={key}, expiry={self.expiry[key]}, now={time.time()}, diff={self.expiry[key] - time.time()}")
        return time.time()>self.expiry[key]
    
    def remove(self,key):
        self.expiry.pop(key,None)