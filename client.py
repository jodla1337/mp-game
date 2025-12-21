import pygame
import socket
import json

address = ("127.0.0.1", 60321)
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(address)
    identifier = s.recv(1024)
    identifier = identifier.decode()
except ConnectionRefusedError:
    raise ConnectionRefusedError("Error connecting to the server")

pygame.init()
screen = pygame.display.set_mode(tuple(map(lambda x:x//1.5,pygame.display.get_desktop_sizes()[0])))
clock = pygame.time.Clock()
running = True
pos = pygame.Vector2(x=screen.get_width()//2, y=screen.get_height()//2)
otherpos = {}

while running:
    s.sendall(bytes(f"{pos.x} {pos.y},","utf-8"))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")

    buffer = s.recv(1024)
    if buffer:
        otherpos = json.loads(buffer.decode())
    
    for k, v in otherpos.items():
        if k == identifier: continue
        pygame.draw.circle(screen, pygame.Color(0,255,0),tuple(map(float,v)), 20)

    pygame.draw.circle(screen, pygame.Color(255,0,0),pos, 20)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        pos.y -= 1
        pos.y %= screen.get_height()
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        pos.y += 1
        pos.y %= screen.get_height()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        pos.x -= 1
        pos.x %= screen.get_width()
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        pos.x += 1
        pos.x %= screen.get_width()

    pygame.display.flip()

    clock.tick_busy_loop(60)

s.close()
pygame.quit()