import socket

# Input Target/Port range 
target = input("Enter the target IP address: ")
start_port = int(input("Enter the starting port number: "))
end_port = int(input("Enter the ending port number: "))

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
