
 Simple Port Scanner using nmap module
import nmap

target = input("Enter target IP: ")
ports  = input("Enter ports (e.g. 22-443): ")

nm = nmap.PortScanner()
print(f"\nScanning {target} on ports {ports}...\n")

nm.scan(target, ports)

for host in nm.all_hosts():
    print(f"Host: {host} — {nm[host].state()}")
    for proto in nm[host].all_protocols():
        for port in nm[host][proto]:
            state = nm[host][proto][port]['state']
            print(f"  Port {port}/{proto} — {state}")

print("\nDone.")
