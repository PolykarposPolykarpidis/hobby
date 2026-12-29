"""
|-----|---------------------------------|--------------------------------------------------|
|     | Server                          | Client                                           |
|-----|---------------------------------|--------------------------------------------------|
| TCP | socket → bind → listen → accept | socket → connect → sendall/recv                  |
|     | → recv/sendall στο νέο socket   |                                                  |
|-----|---------------------------------|--------------------------------------------------|
| UDP | socket → bind → recvfrom/sendto | socket → (connect προαιρετικό) → sendto/recvfrom |
|-----|---------------------------------|--------------------------------------------------|
"""

import socket
import sys


ADDRESS = "127.0.0.1"
PORT = 8500
ENCODING = 'utf-8'
BUFFER_SIZE = 8

def udp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp_server:
        udp_server.bind((ADDRESS, PORT))
        data = udp_server.recv(BUFFER_SIZE)
        print(data.decode(ENCODING))
        input('check')


def udp_client():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp_client:
        udp_client.connect((ADDRESS, PORT))
        udp_client.sendall(b"Hello")
        input('check')



def tcp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tcp_server:
        tcp_server.bind((ADDRESS, PORT))
        tcp_server.listen()
        new_socket, address = tcp_server.accept()
        with new_socket:
            message = b''
            while True:
                batch = new_socket.recv(BUFFER_SIZE)
                if b'' == batch:
                    break
                message += batch
            print(message.decode(ENCODING))
            input('check')


def tcp_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tcp_client:
        tcp_client.connect((ADDRESS, PORT))
        message_str = input("Give me a message:")
        message = message_str.encode(ENCODING)
        tcp_client.sendall(message)
        input('check')
        



if __name__ == '__main__':
    protocol = sys.argv[1]
    role = sys.argv[2]
    if protocol == 'udp':
        if  "server" == role:
            udp_server()
        elif "client" == role:
            udp_client()
        else:
            raise KeyError("the argument must be either server or client")
    elif protocol == 'tcp':
        if  "server" == role:
            tcp_server()
        elif "client" == role:
            tcp_client()
        else:
            raise KeyError("the argument must be either server or client")
    else:
        raise KeyError("Protocol must be either tcp or udp.")