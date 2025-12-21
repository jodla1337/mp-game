import socket
import threading
import time
import uuid
import json

class Point:
    def __init__(self, x, y, port):
        self.x = x
        self.y = y

port = 60321
ip = "127.0.0.1" #loopback interface, change to expose
userdata = {}
def conns():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((ip, port))
        s.listen()
        while True:
            sock, addr = s.accept()
            identifier = uuid.uuid4().__str__()
            sock.send(identifier.encode())
            connwrapperT = threading.Thread(target=lambda:conn(sock, identifier))
            connwrapperT.start()

def conn(s : socket.socket, identifier : str):
    global userdata
    s.settimeout(20)
    try:
        while True:
            pos = s.recv(1024)

            if not pos:
                s.close()
                if identifier in userdata:
                    userdata.pop(identifier)
                break
            pos = pos.decode()
            if "," in pos:
                lastpos = pos.split(",")[-2]
                point = userdata.setdefault(identifier, [None, None])
                point[0] = lastpos.split(" ")[0]
                point[1] = lastpos.split(" ")[1]
            s.send(json.dumps(userdata).encode())
    except:
        s.close()
        if identifier in userdata:
            userdata.pop(identifier)

if __name__ == "__main__":
    conns()