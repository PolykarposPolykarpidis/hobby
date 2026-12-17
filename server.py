import socket

# hostname = socket.gethostname()
# ip = socket.gethostbyname(hostname)
# print(f'Hostname: {hostname}')
# print(f'IP: {ip}')
# print(f'TE: {socket.SOCK_DGRAM}')

address = ('127.0.0.1', 8080)
t = socket.socket()
print(t.family)