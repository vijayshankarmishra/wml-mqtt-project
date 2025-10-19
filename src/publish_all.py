#!/usr/bin/env python3
import subprocess, sys, os

def run(cmd): 
    print(">", " ".join(cmd)); subprocess.check_call(cmd)

def main():
    broker = sys.argv[1] if len(sys.argv) > 1 else "localhost"
    port = sys.argv[2] if len(sys.argv) > 2 else "1883"
    base = os.path.dirname(__file__); data = os.path.join(os.path.dirname(base), "data")
    run([sys.executable, os.path.join(base, "publisher.py"), "--broker", broker, "--port", port, "--csv", os.path.join(data,"Oroville_WML.csv"), "--topic","OROVILLE/WML"])
    run([sys.executable, os.path.join(base, "publisher.py"), "--broker", broker, "--port", port, "--csv", os.path.join(data,"Shasta_WML.csv"), "--topic","SHASTA/WML"])
    run([sys.executable, os.path.join(base, "publisher.py"), "--broker", broker, "--port", port, "--csv", os.path.join(data,"Sonoma_WML.csv"), "--topic","SONOMA/WML"])

if __name__ == "__main__": main()
