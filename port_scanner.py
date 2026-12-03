import socket

print("=== Mini Port Scanner ===")

target = input("Enter target IP or website: ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

print("\nScanning target:", target)
print("Scanning ports from", start_port, "to", end_port)
print("Please wait...\n")

for port in range(start_port, end_port + 1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")
    
    sock.close()

print("\nScan completed.")
