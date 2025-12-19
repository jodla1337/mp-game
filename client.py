import pygame
import socket

address = ("127.0.0.1", 60321)
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(address)
except ConnectionRefusedError:
    raise ConnectionRefusedError("Error connecting to the server")

pygame.init()
screen = pygame.display.set_mode(tuple(map(lambda x:x//1.5,pygame.display.get_desktop_sizes()[0])))
clock = pygame.time.Clock()
running = True
pos = pygame.Vector2(x=screen.get_width()//2, y=screen.get_height()//2)
while running:
    s.send(int(pos.x).to_bytes(100))
    s.send(int(pos.y).to_bytes(100))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")
    players = s.recv(10)
    for _ in range(int.from_bytes(players)-1):
        posx = s.recv(100)
        posy = s.recv(100)
        posx = int.from_bytes(posx)
        posy = int.from_bytes(posy)
        pygame.draw.circle(screen, pygame.Color(0,255,0),(posx, posy),20)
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

    clock.tick(240)

s.close()
pygame.quit()