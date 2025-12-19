import socket
import threading
import time

class Position:
    def __init__(self, x, y, port):
        self.x = x
        self.y = y
        self.port = port

class Sock:
    def __init__(self, sock, port):
        self.sock = sock
        self.port = port

port = 60321
ip = "127.0.0.1"
sockets = []

def conns():
    global sockets
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((ip, 60321))
        while True:
            s.listen()
            sock, addr = s.accept()
            print(addr)
            sockets.append(Sock(sock, addr[1]))

def loop():
    global sockets
    while True:
        if not sockets:
            time.sleep(0.5)
            continue
        for x in sockets:
            print(x.sock)
        tempsockets = sockets[:]
        print(tempsockets)

        closed = []
        positions = []
        for i, s in enumerate(tempsockets):
            print("here")
            posx = s.sock.recv(100)
            posy = s.sock.recv(100)
            print("there")
            print(posx, posy)

            if not posx and not posy:
                closed.append(i)
                s.sock.close()
                continue

            positions.append(Position(posx, posy, s.port))

        for i, s in enumerate(tempsockets):
            # number of players meaning how many players to .recv
            if i in closed: continue
            s.sock.send(len(positions).to_bytes(10))
            for pos in positions:
                # if its not own position do not send
                if pos.port != s.port:
                    s.sock.send(pos.x)
                    s.sock.send(pos.y)

        if closed:
            sockets = [s for i, s in enumerate(sockets) if i not in closed]

if __name__ == "__main__":
    connsT = threading.Thread(target = conns)   
    loopT = threading.Thread(target = loop)    
    connsT.start()  
    loopT.start()
    connsT.join()
    loopT.join()