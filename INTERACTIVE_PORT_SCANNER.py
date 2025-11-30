#!/usr/bin/env python3
"""
Interactive Port & Service Scanner v1.0
Author: Paradox (shariq818)
"""
import socket
import concurrent.futures
import csv
import json
import time
from datetime import datetime

def banner_grab(host, port, timeout):
    try:
        s = socket.socket()
        s.settimeout(timeout)
        s.connect((host, port))
        try:
            s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
        except:
            pass
        try:
            data = s.recv(1024)
            return data.decode(errors="ignore").strip().replace("\r", "\\r").replace("\n", "\\n")
        except:
            return ""
        finally:
            s.close()
    except:
        return None

def scan_port(host, port, timeout):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            if result == 0:
                banner = banner_grab(host, port, timeout)
                return {"port": port, "open": True, "banner": banner or ""}
            else:
                return {"port": port, "open": False, "banner": ""}
    except Exception as e:
        return {"port": port, "open": False, "banner": "", "error": str(e)}

def human_range(s):
    if "-" in s:
        a,b = s.split("-",1)
        return range(int(a), int(b)+1)
    else:
        return [int(s)]

def main():
    print("\nInteractive Port & Service Scanner v1.0\n")

    host = input("Target (hostname or IP): ").strip()
    port_input = input("Ports (single 80, comma 22,80, or range 1-1024): ").strip()
    timeout = float(input("Timeout per port (seconds, default 1.0): ") or "1.0")
    concurrency = int(input("Threads (concurrency, default 50): ") or "50")

    # build port list
    ports = []
    for part in port_input.split(","):
        part = part.strip()
        if not part:
            continue
        ports += list(human_range(part))

    ports = sorted(set(p for p in ports if 0 < int(p) <= 65535))

    print(f"\nScanning {host} — {len(ports)} ports — timeout {timeout}s — threads {concurrency}")
    start_time = time.time()

    results = []
    open_count = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as executor:
        future_to_port = {executor.submit(scan_port, host, p, timeout): p for p in ports}
        checked = 0
        for fut in concurrent.futures.as_completed(future_to_port):
            checked += 1
            res = fut.result()
            results.append(res)
            if res.get("open"):
                open_count += 1
                print(f"[OPEN] Port {res['port']}\tBanner: {res.get('banner','')[:120]}")
            # simple progress output
            if checked % 10 == 0 or checked == len(ports):
                print(f"Progress: {checked}/{len(ports)} checked — {open_count} open so far", end="\r")

    elapsed = time.time() - start_time
    print("\n\nScan complete.")
    print(f"Elapsed: {elapsed:.2f}s — Open ports: {open_count}/{len(ports)}")

    # save CSV details
    csv_name = "scan_details.csv"
    with open(csv_name, "w", newline="", encoding="utf-8") as csvf:
        writer = csv.DictWriter(csvf, fieldnames=["port","open","banner"])
        writer.writeheader()
        for r in sorted(results, key=lambda x: x["port"]):
            writer.writerow({"port": r["port"], "open": r["open"], "banner": r.get("banner","")})

    # save JSON summary
    summary = {
        "target": host,
        "ports_scanned": len(ports),
        "open_ports": sum(1 for r in results if r.get("open")),
        "elapsed_seconds": elapsed,
        "timestamp": datetime.utcnow().isoformat()+"Z"
    }
    json_name = "scan_summary.json"
    with open(json_name, "w", encoding="utf-8") as jf:
        json.dump(summary, jf, indent=2)

    print(f"Details saved to {csv_name} and summary to {json_name}\n")

if __name__ == "__main__":
    main()