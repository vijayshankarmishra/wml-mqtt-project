#!/usr/bin/env python3
import argparse, csv, json, time
import paho.mqtt.publish as publish

def publish_csv(csv_file: str, topic: str, broker: str, port: int):
    with open(csv_file, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            payload = {"date": row["Date"], "taf": int(row["TAF"])}
            publish.single(topic, json.dumps(payload), hostname=broker, port=port)
            print(f"[PUB] {topic}: {payload}")
            time.sleep(0.01)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--broker", default="localhost")
    ap.add_argument("--port", type=int, default=1883)
    ap.add_argument("--csv", required=True)
    ap.add_argument("--topic", required=True)
    args = ap.parse_args()
    publish_csv(args.csv, args.topic, args.broker, args.port)

if __name__ == "__main__":
    main()
