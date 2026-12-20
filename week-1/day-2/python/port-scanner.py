import socket

services = {21: "ftp", 22: "ssh", 23: "telnet", 25: "smtp", 53: "dns",
            80: "http", 111: "rpcbind", 139: "netbios", 445: "smb",
            512: "rexec", 513: "rlogin", 514: "rsh"}

target = input("Target IP: ")
open_count = 0

print("Scanning", target, "ports 1-1024...")

for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target, port))
    s.close()

    if result == 0:
        name = services.get(port, "unknown")
        print("Port", port, "is OPEN (" + name + ")")
        open_count = open_count + 1

print("Scan complete:", open_count, "open ports found")
