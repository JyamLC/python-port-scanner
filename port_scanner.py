import socket
import ipaddress


# Input Target/Port range 
target = input("Enter the target IP address: ")

try:
    # Validate the IP address
    ipaddress.ip_address(target)
except ValueError:
    print("Invalid IP address. Please enter a valid IP address.")
    exit()

try:
    start_port = int(input("Enter the starting port number: "))
    end_port = int(input("Enter the ending port number: "))
except ValueError:
    print("Invalid port number. Please enter valid port numbers.")
    exit()

if start_port < 1 or end_port > 65535 or start_port > end_port:
    print("Invalid port range. Please enter a valid range (1-65535).")
    exit()

print(f"\nScanning ports {start_port} to {end_port} on {target}...\n")

# Loop through the range provided (+ 1 to include the end port)
for port in range(start_port, end_port + 1):
    # Create a socket object
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Set a timeout for the connection for it not to hang indefinitely
    s.settimeout(1)

    # connect_ex returns 0 if the port is open, otherwise it returns an error code
    # Linux/Mac: 0 means open, 111 means closed, Windows: 0 means open, 10061 means 
    # closed
    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is open")

    s.close()

print("\nPort scanning completed.")
