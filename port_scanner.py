import socket

# Target details
target = "127.0.0.1"   # localhost (safe to scan)
port = 80              # example port

# Create a socket object
scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Set timeout (important)
scanner.settimeout(3)

print(f"Scanning {target} on port {port}...")

# Try connecting
result = scanner.connect_ex((target, port))

if result == 0:
    print(f"Port {port} is OPEN")
else:
    print(f"Port {port} is CLOSED")

scanner.close()