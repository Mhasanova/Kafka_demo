from kafka import KafkaProducer

p = KafkaProducer(
    bootstrap_servers="localhost:9092",
    acks="all")

for i in range(1, 7):
    key = f"user-{i % 3}"
    p.send("orders",
           key=key.encode(),
           value=f"order-{i}".encode())
p.flush()
print("6 mesaj gonderildi")
