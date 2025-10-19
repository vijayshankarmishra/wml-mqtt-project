#!/usr/bin/env python3
import argparse, json, signal, sys, os
from collections import defaultdict
import paho.mqtt.client as mqtt

reservoir_data = defaultdict(list)

def on_connect(client, userdata, flags, rc):
    print(f"[SUB] Connected rc={rc}. Subscribing to '+/WML'...")
    client.subscribe("+/WML")

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        reservoir = msg.topic.split("/")[0].upper()
        reservoir_data[reservoir].append(data)
        if len(reservoir_data[reservoir]) % 5 == 0:
            print(f"[SUB] {reservoir}: {len(reservoir_data[reservoir])} readings")
    except Exception as e:
        print(f"[SUB] Error on {msg.topic}: {e}")

def write_report(outfile: str):
    os.makedirs(os.path.dirname(outfile), exist_ok=True)
    report = {}
    for res, readings in reservoir_data.items():
        tafs = [int(r["taf"]) for r in readings]
        if not tafs: continue
        report[res] = {
            "Average_TAF": sum(tafs)/len(tafs),
            "Max_TAF": max(tafs),
            "Min_TAF": min(tafs),
            "Total_Readings": len(tafs)
        }
    with open(outfile, "w") as f:
        json.dump(report, f, indent=2)
    print(f"[SUB] Wrote report -> {outfile}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--broker", default="localhost")
    ap.add_argument("--port", type=int, default=1883)
    ap.add_argument("--outfile", default="reports/daily_water_report.json")
    args = ap.parse_args()

    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(args.broker, args.port, 60)

    def handle(sig, frame):
        write_report(args.outfile); sys.exit(0)
    signal.signal(signal.SIGINT, handle)

    print("[SUB] Listening... Ctrl+C to write report and exit.")
    client.loop_forever()

if __name__ == "__main__":
    main()
