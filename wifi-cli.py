#!/usr/bin/env python3
import subprocess, time, os, sys

def monitor_mode(iface="wlan0"):
    subprocess.run(["airmon-ng", "check", "kill"])
    subprocess.run(["airmon-ng", "start", iface])
    return f"{iface}mon"

def scan(duration=30):
    mon = monitor_mode()
    print(f"🔍 Scanning {duration}s...")
    proc = subprocess.Popen(["airodump-ng", mon, "-w", "scan"])
    time.sleep(duration)
    proc.terminate()
    time.sleep(2)

def crack(cap_file, wordlist="~/Cybersecurity/rockyou.txt"):
    print(f"🔓 Cracking {cap_file}...")
    subprocess.run(["aircrack-ng", "-w", wordlist, cap_file])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "scan":
        scan()
    elif len(sys.argv) > 1 and sys.argv[2] == "crack":
        crack(sys.argv[2])
    else:
        print("Usage: python3 wifi-cli.py scan")
        print("       python3 wifi-cli.py crack target.cap")
