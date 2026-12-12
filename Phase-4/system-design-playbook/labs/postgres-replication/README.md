# Lab: primary/replica replication (Postgres 16, streaming)
`docker compose up -d` (primary on 5432, read-only replica on 5433, password `pw`)
1. Write on primary: `docker compose exec primary psql -U postgres -c "create table t(id int); insert into t values (1);"`
2. Read on replica: `docker compose exec replica psql -U postgres -c "select * from t;"`
3. Try writing on the replica. Expect "cannot execute ... in a read-only transaction".
4. Check lag: `docker compose exec primary psql -U postgres -c "select client_addr,state,replay_lag from pg_stat_replication;"`
5. Pause the replica (`docker compose pause replica`), write 1000 rows on primary, unpause, watch it catch up. This is replication lag and why read-your-writes needs care.
6. Failover drill: stop primary, then run `docker compose exec replica pg_ctl promote -D /var/lib/postgresql/data` as user postgres (`gosu postgres`). What must clients and the old primary do now? (See site, Module 04.)
