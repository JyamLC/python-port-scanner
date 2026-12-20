import socket

for port in range(7995, 8006):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex(("127.0.0.1", port))

    if result == 0:
        print(f"Port {port} is open")

    s.close()
