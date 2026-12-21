from multiprocessing.pool import ThreadPool
import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor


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

        s.close()

# Run up to 100 port checks at the same time
# Most of the scan is waiting on timeouts, so overlapping the waits
# makes it much faster
with ThreadPoolExecutor(max_workers=100) as executor:
     # Hand this to a free worker. Pass the function and its 
     # arguments separately, so the worker runs it and not the loop.
     for port in range (start_port, end_port + 1):
          executor.submit(scan_port, target, port)
# leaving the "with" block will wait for all the workers to finish

print("\nPort scanning completed.")
