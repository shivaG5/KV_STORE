from store.storage import Storage

db=Storage(capacity=5)
def run():
    print("KV Store started. Commands: SET key value [ttl], GET key, DEL key, EXISTS key, EXIT")
    while True:
        raw=input("> ").strip().split()
        if not raw:
            continue
        cmd=raw[0].upper()
        if cmd=="SET":
            if len(raw)<3:
                print("usage:SET key value [ttl_seconds]")
                continue
            key,value=raw[1],raw[2]
            ttl=float(raw[3])if len(raw) == 4 else None
            db.set(key,value,ttl)
            print("OK")
        elif cmd=="GET":
            val=db.get(raw[1])
            print(val if val is not None else "(nil)")
        elif cmd=="DEL":
            print("Deleted"if db.delete(raw[1])else "Key not found")
        elif cmd=="EXISTS":
            print("true" if db.exists(raw[1])else "false")
        elif cmd=="EXIT":
            print("Bye")
            break
        else:
            print("UNKNOWN COMMAND")
            
if __name__=="__main__":
    run()
            