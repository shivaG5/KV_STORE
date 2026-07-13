import os
class WAL:
    def __init__(self,filepath="wal.log"):
        self.filepath=filepath
    
    def log(self,operation,key,value=None,ttl=None):
        with open(self.filepath,"a") as f:
            f.write(f"{operation}|{key}|{value}|{ttl}\n")
            
    def replay(self):
        entries=[]
        if not os.path.exists(self.filepath):
            return entries
        with open(self.filepath,"r")as f:
            for line in f:
                parts=line.strip().split("|")
                entries.append(parts)
        return entries
    
    def clear(self):
        open(self.filepath,"w").close()