import sys
import socket
import select
import time
import os
import random

ADDRESS = "127.0.0.1"
PORT = 8501
ENCODING = 'utf-8'
BUFFER_SIZE = 8

def server():
    print(f"Server PID: {os.getpid()}")
    buffers = {}  
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as main:
        main.bind((ADDRESS, PORT))
        main.listen()
        main.setblocking(False)
        buffers[main] = None
        while True:
            # Ο κώδικας τρέχει επειδή ισχύει τα ακόλουθα
            # 1. Το select.select δέχεται iterable με στοιχεία που είναι είτε ακέραιοι (fd)
            #    είτε αντικείμενα με μέθοδο fileno().
            # 2. Ένα dict, όταν το διατρέχεις απλά, δίνει μόνο τα κλειδιά του.
            # 3. Το select επιστρέφει τα ίδια αντικείμενα που του δόθηκαν (όχι αντίγραφα,
            #    όχι αριθμούς fd), γι' αυτό το buffers[sock] βρίσκει κατευθείαν τον buffer.
            ready_to_read, ready_to_write, in_error = select.select(buffers, [], [])
            for sock in ready_to_read:
                if sock is main:
                    client_socket, _ = sock.accept()
                    client_socket.setblocking(False)
                    buffers[client_socket] = b''
                else:
                    batch = sock.recv(BUFFER_SIZE)
                    buffers[sock] += batch
                    if batch == b'':
                        print(buffers[sock].decode(ENCODING))
                        del buffers[sock]
                        sock.close()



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
        