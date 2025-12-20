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
            identifier = uuid.uuid4()
            sock.send(identifier.bytes)
            connwrapperT = threading.Thread(target=lambda:connwrapper(sock, identifier.__str__()))
            connwrapperT.start()

def connwrapper(s : socket.socket, identifier : str):
    connT = threading.Thread(target=lambda:conn(s, identifier))
    connT.start()
    connT.join()
    
    s.close()
    global userdata
    if identifier in userdata: 
        userdata.pop(identifier)

def conn(s : socket.socket, identifier : str):
    global userdata
    while True:
        time.sleep(0.005)
        pos = s.recv(1024)
        pos = pos.decode()
        if pos and "," in pos:
            lastpos = pos.split(",")[-2]
            point = userdata.setdefault(identifier, [None, None])
            point[0] = lastpos.split(" ")[0]
            point[1] = lastpos.split(" ")[1]
        s.send(json.dumps(userdata).encode())

if __name__ == "__main__":
    conns()