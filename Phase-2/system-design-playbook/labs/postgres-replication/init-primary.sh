#!/bin/bash
psql -U postgres -c "CREATE ROLE replicator WITH REPLICATION LOGIN PASSWORD 'rep';"
echo "host replication replicator all scram-sha-256" >> "$PGDATA/pg_hba.conf"
