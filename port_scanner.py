import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime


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

# List to store open ports
open_ports = []

def scan_port(target, port):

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
            # Send a simple HTTP request to get the banner
            s.send(b"HEAD / HTTP/1.0\r\n\r\n")
            # Receive the banner (up to 1024 bytes)
            banner = s.recv(1024)
            # Decode the banner to a string, ignoring any errors in decoding
            text_data = banner.decode('utf-8', errors='ignore')
            # Append the port and banner to the list of open ports
            open_ports.append((port, text_data))
            print(f"Banner for port {port}: {text_data}")
        
        s.close()

        return open_ports

# Run up to 100 port checks at the same time
# Most of the scan is waiting on timeouts, so overlapping the waits
# makes it much faster
with ThreadPoolExecutor(max_workers=100) as executor:
     # Hand this to a free worker. Pass the function and its 
     # arguments separately, so the worker runs it and not the loop.
     for port in range (start_port, end_port + 1):
          executor.submit(scan_port, target, port)
# leaving the "with" block will wait for all the workers to finish
if not open_ports:
    print("No open ports found.")


# Write the results to a file with the current date and time
with open("open_ports.txt", "w") as f:
    f.write(f"Scan of {target} at {datetime.now()}\n")
    # Write the open ports and their banners to the file
    for port, banner in sorted(open_ports):
        f.write(f"{port} {banner}\n")
    # If no ports were found, write a message to the file
    if not open_ports:
        f.write("No open ports found.\n")




print("\nPort scanning completed.")
