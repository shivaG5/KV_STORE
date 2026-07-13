# KV Store — In-Memory Key-Value Database

A Redis-inspired in-memory key-value store built in Python with LRU eviction, TTL expiry, and Write-Ahead Logging for crash recovery.

## Features
- GET, SET, DEL, EXISTS commands
- LRU eviction via doubly linked list + hashmap (O(1) get/put)
- TTL — keys auto-expire after set duration
- WAL — append-only log replayed on startup for crash recovery

## Tech
Python, OOP, LLD — no external dependencies

## Project Structure

kv_store/
├── store/
│   ├── lru_cache.py     # Doubly linked list + hashmap
│   ├── ttl_manager.py   # Expiry tracking
│   ├── wal.py           # Write-ahead log
│   └── storage.py       # Core interface
└── main.py              # CLI

## Run
```bash
python -m venv venv
venv\Scripts\activate
python main.py
```

## Commands
SET key value [ttl_seconds]
GET key
DEL key
EXISTS key
EXIT

## Design
- `EvictionPolicy` is swappable — LRU today, LFU tomorrow, same interface
- WAL clears after replay to prevent stale entry buildup
- TTL uses lazy expiry — checked on read, not background thread