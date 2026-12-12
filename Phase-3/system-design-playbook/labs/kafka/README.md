# Lab: partitions, consumer groups, replay (Kafka, KRaft single node)
`docker compose up -d`, wait ~10 s. Shorthand: `K="docker compose exec kafka /opt/kafka/bin"` and `B="--bootstrap-server localhost:9092"`
1. Topic: `$K/kafka-topics.sh $B --create --topic orders --partitions 3` then `--describe --topic orders`
2. Keyed produce (key:value): `$K/kafka-console-producer.sh $B --topic orders --property parse.key=true --property key.separator=:` then type `u1:a`, `u2:b`, `u1:c`. Same key always goes to the same partition, so per-key order holds.
3. Consume in a group: `$K/kafka-console-consumer.sh $B --topic orders --group g1 --from-beginning --property print.partition=true --property print.key=true`
4. Open a second terminal with the same group. Run `$K/kafka-consumer-groups.sh $B --describe --group g1` and see partitions split between members. Stop one consumer and watch the rebalance.
5. Replay: `$K/kafka-consumer-groups.sh $B --group g1 --topic orders --reset-offsets --to-earliest --execute` (stop consumers first), then consume again. This is why logs beat queues for reprocessing.
6. Think: with 3 partitions, what happens if you start 5 consumers in one group? (Two sit idle. Partition count caps parallelism.)
