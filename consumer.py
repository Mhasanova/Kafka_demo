from kafka import KafkaConsumer

c = KafkaConsumer(
    "orders",
    bootstrap_servers="localhost:9092",
    group_id="g1",
    auto_offset_reset="earliest")

for m in c:
    print(f"P{m.partition} off={m.offset}",
          m.key.decode(),
          m.value.decode())
