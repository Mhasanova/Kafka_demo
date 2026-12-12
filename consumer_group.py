import sys
from kafka import KafkaConsumer

name = sys.argv[1]
c = KafkaConsumer(
    "orders",
    bootstrap_servers="localhost:9092",
    group_id="g2",
    auto_offset_reset="latest")

print(f"Consumer {name} gozleyir...")
for m in c:
    print(f"[{name}] P{m.partition} off={m.offset}",
          m.key.decode(),
          m.value.decode())
