from kafka import KafkaProducer

p = KafkaProducer(bootstrap_servers="localhost:9092")

keys = ["ali", "orxan", "kamran"] * 3
for i, key in enumerate(keys, start=1):
    p.send("orders",
           key=key.encode(),
           value=f"msg-{i}".encode())
p.flush()
print("9 mesaj gonderildi")
