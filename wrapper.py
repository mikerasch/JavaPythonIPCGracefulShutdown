import subprocess
import threading
import sys
import signal
import os
import time

shutdown_event = threading.Event()

def signal_handler(signal, frame):
    time.sleep(1)
    print('[Wrapper] My sanity has been restored, graceful exit')

def read_stdout(process):
    for line in iter(process.stdout.readline, b''):
        print(f"[child stdout] {line.decode().strip()}")
        if shutdown_event.is_set():
            break
    print("[wrapper] Child process stdout closed")

def read_stdin():
    for line in sys.stdin:
        if line.strip().lower() == "exit":
            print("[wrapper stdin] Exit command received")
            shutdown_event.set()
            break

def main():
    signal.signal(signal.SIGINT, signal_handler)
    process = subprocess.Popen(
        ['python', '-u', 'printer.py'],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        bufsize=1
    )
    threading.Thread(target=read_stdout, args=(process,), daemon=True).start()
    threading.Thread(target=read_stdin, daemon=True).start()
    shutdown_event.wait()
    if process.poll() is None:
        print("[wrapper] Terminating child process")
        os.kill(signal.CTRL_C_EVENT, 0)
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            print("[wrapper] Child process did not exit in time. Killing")
            process.kill()

    print("[wrapper] Exiting wrapper")

if __name__ == "__main__":
    main()
