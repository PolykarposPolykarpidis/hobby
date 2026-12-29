"""
|-----|---------------------------------|--------------------------------------------------|
|     | Server                          | Client                                           |
|-----|---------------------------------|--------------------------------------------------|
| TCP | socket → bind → listen → accept | socket → connect → sendall/recv                  |
|     | → recv/sendall στο νέο socket   |                                                  |
|-----|---------------------------------|--------------------------------------------------|
"""
import sys
import socket
import time
import os

ADDRESS = "127.0.0.1"
PORT = 8500
ENCODING = 'utf-8'
BUFFER_SIZE = 8


def server():
    print(f"Server getpid = {os.getpid()}")
    connections = []
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as main_socket:
        main_socket.bind((ADDRESS,PORT))
        main_socket.listen()
        main_socket.setblocking(False)
        while True:
            try:
                secondary_socket_connection, address = main_socket.accept()
                secondary_socket_connection.setblocking(False)
                connections.append({"conn": secondary_socket_connection, "addr" : address, "message" : b''})
            except BlockingIOError:
                pass
            except Exception:
                main_socket.close()
            for pos,a_conn in enumerate(connections):
                try:
                    batch = a_conn['conn'].recv(BUFFER_SIZE)
                except BlockingIOError:
                    continue 
                except Exception:
                    main_socket.close()            
                if batch == b'':
                    print(connections[pos]['message'].decode(ENCODING))
                    connections[pos]["conn"].close()
                    del connections[pos]
                    break
                else:
                    a_conn['message'] += batch
            

def client():
    print(f"Client getpid = {os.getpid()}")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((ADDRESS,PORT))
        message = input("Give a message: ")
        time.sleep(10)
        client_socket.sendall(message.encode(ENCODING))



if __name__ == '__main__':
    choice = sys.argv[1]
    if choice == 'server':
        server()
    elif choice == 'client':
        client()
    else:
        raise ValueError("You have to choose between 'server' and 'client'.")
