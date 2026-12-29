import sys
import socket
import select
import time
import os
import random

ADDRESS = "127.0.0.1"
PORT = 8500
ENCODING = 'utf-8'
BUFFER_SIZE = 8

def server():
    print(f"Server PID: {os.getpid()}")
    connections = []
    buffers = {}
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as main:
        main.bind((ADDRESS, PORT))
        main.listen()
        main.setblocking(False)
        connections.append(main)
        buffers[main] = b''
        while True:
            ready_to_read, ready_to_write, in_error = select.select(connections, [], [])
            for pos, sock in enumerate(ready_to_read):
                if sock is main:
                    client_socket, address = sock.accept()
                    client_socket.setblocking(False)
                    client_socket
                    connections.append(client_socket)
                    buffers[client_socket] = b''
                else:
                    batch = sock.recv(BUFFER_SIZE)
                    buffers[sock] += batch
                    if batch == b'':
                        sock.close()
                        for p,i in enumerate(connections):
                            if i is ready_to_read[pos]:
                                del connections[p]
                                break
                        print(buffers[sock].decode(ENCODING))
                        del buffers[sock]
                    else:
                        pass

                





def client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((ADDRESS,PORT))
        message = input("Give me a message: ")
        time.sleep(random.randint(1, 5))
        client.sendall(message.encode(ENCODING))


if __name__ == "__main__":
    if sys.argv[1] == 'client':
        client()
    elif sys.argv[1] == 'server':
        server()
    else:
        raise ValueError("You must choose between client or server.")
        