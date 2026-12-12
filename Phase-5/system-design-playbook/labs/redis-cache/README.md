# Lab: cache-aside and cache stampede
`docker compose up --build` and read the output. Expect the naive version to hit the DB ~50 times and the lock version once.
Experiments: add `redis-cli` eviction (`config set maxmemory 2mb`, `config set maxmemory-policy allkeys-lru`), fill it and watch evictions with `info stats`.
