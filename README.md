# Water Reservoir Monitoring (MQTT + JSON)

Simulates three reservoir sensors publishing Water Mark Level (WML, TAF) to MQTT topics.
A single subscriber listens to `+/WML`, aggregates readings, and writes a daily JSON report.

## Run
1) `docker compose up -d`
2) `pip install -r requirements.txt`
3) Terminal A: `python src/subscriber.py --outfile reports/daily_water_report.json`
4) Terminal B: `python src/publish_all.py`
5) Press Ctrl+C in Terminal A to generate the report.
