
#  Simple Port Scanner without Nmap

import socket

target = input("Enter target IP: ")
start  = int(input("Start port: "))
end    = int(input("End port: "))

print(f"\nScanning {target} from port {start} to {end}...\n")

for port in range(start, end + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"[OPEN] Port {port}")
    s.close()

print("\nDone.")
