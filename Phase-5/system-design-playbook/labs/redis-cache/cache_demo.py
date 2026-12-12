"""Cache-aside, then a cache stampede, then two fixes. Prints DB calls per scenario."""
import redis, threading, time, random
r = redis.Redis(host="redis", decode_responses=True)
db_calls = 0; lock = threading.Lock()

def slow_db(key):
    global db_calls
    with lock: db_calls += 1
    time.sleep(0.3)              # pretend this is an expensive query
    return f"value-of-{key}"

def naive(key, ttl=30):
    v = r.get(key)
    if v is None:
        v = slow_db(key); r.set(key, v, ex=ttl)
    return v

def with_lock(key, ttl=30):     # single flight: one caller rebuilds, others wait
    while True:
        v = r.get(key)
        if v is not None: return v
        if r.set(f"lock:{key}", "1", nx=True, ex=5):
            try:
                v = slow_db(key); r.set(key, v, ex=ttl); return v
            finally: r.delete(f"lock:{key}")
        time.sleep(0.05)

def jittered_ttl(key): return naive(key, ttl=30 + random.randint(0, 10))

def storm(fn, key, n=50):
    global db_calls
    r.flushall(); db_calls = 0
    ts = [threading.Thread(target=fn, args=(key,)) for _ in range(n)]
    [t.start() for t in ts]; [t.join() for t in ts]
    return db_calls

for name, fn in [("naive", naive), ("lock (single flight)", with_lock)]:
    print(f"{name:22} 50 concurrent misses -> DB calls: {storm(fn, 'hot')}")
r.flushall()
for i in range(100): r.set(f"k{i}", "v", ex=30 + random.randint(0, 10))
print("Jitter spreads 100 expiries over", len({r.ttl(f'k{i}') for i in range(100)}), "distinct TTLs (avoids a synchronized expiry wave)")
