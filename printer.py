import time
import signal
import sys

def signal_handler(signum, frame):
    print("[printer] WOOOOOOOOOOOOOO GOT A GRACEFUL EXIT!!!!")
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)
signal.signal(signal.SIGTERM, signal_handler)
signal.signal(signal.SIGBREAK, signal_handler)

count = 1
while True:
    print(f"[printer] Message {count}: I am losing my sanity")
    count += 1
    time.sleep(1)