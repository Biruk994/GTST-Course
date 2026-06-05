
Simple Host Discovery Tool


import os
import socket
import struct
import subprocess

# ── 1. Get local IP ───────────────────────────────────────────────────────────
def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip

# ── 2. Get default gateway ────────────────────────────────────────────────────
def get_gateway():
    try:
        with open("/proc/net/route") as f:
            for line in f.readlines()[1:]:
                fields = line.split()
                if fields[1] == "00000000":   # default route
                    gw = struct.pack("<I", int(fields[2], 16))
                    return socket.inet_ntoa(gw)
    except Exception:
        pass
    # fallback: ip route command
    out = subprocess.getoutput("ip route show default")
    for word in out.split():
        if word.count(".") == 3:
            return word
    return "Not found"

# ── 3. Determine IP class ─────────────────────────────────────────────────────
def get_ip_class(ip):
    first = int(ip.split(".")[0])
    if 1 <= first <= 126:   return "A"
    if 128 <= first <= 191: return "B"
    if 192 <= first <= 223: return "C"
    if 224 <= first <= 239: return "D (Multicast)"
    return "E (Reserved)"

# ── 4. Ping sweep ─────────────────────────────────────────────────────────────
def ping_sweep(subnet_base):
    print(f"\nPinging {subnet_base}.1 to {subnet_base}.254 ...\n")
    for i in range(1, 255):
        ip = f"{subnet_base}.{i}"
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1", ip],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        if result.returncode == 0:
            print(f"  [UP] {ip}")

# ── Main ──────────────────────────────────────────────────────────────────────
local_ip = get_local_ip()
gateway  = get_gateway()
ip_class = get_ip_class(local_ip)

# Derive subnet base (e.g. "192.168.1" from "192.168.1.5")
subnet_base = ".".join(local_ip.split(".")[:3])

print("=" * 40)
print(f"  Local IP   : {local_ip}")
print(f"  Gateway    : {gateway}")
print(f"  IP Class   : Class {ip_class}")
print(f"  Subnet     : {subnet_base}.0/24")
print("=" * 40)

ping_sweep(subnet_base)
print("\nDone.")
