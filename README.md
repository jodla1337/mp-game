# Multiplayer Game

This project is a small multiplayer game written in **Python** in *pygame*.

![Overview](https://2115420.xyz/static/mpgame.png)

It contains two python scripts, one for the *client* and the other for the *server*.
Players can connect to the server and they appear as red balls on the map.
Other players that connect to the server will appear as green balls.
Players can move using WSAD keys or arrow keys.

# Installation

To run the game, set `ip` in `server.py` to the public IP of the server.
`port` can stay as it is, but note that port forwarding for TCP must be set up for the server to work.

In `client.py`, `ip` must be the IP of the server and `port` must be the same port as the server.

Run on client:
```
pip install -r requirements.txt
```

Then run `server.py` in Python in order to start the server, and `client.py` to connect to the server.

# Purpose

I created this project to learn more about networking, mostly how TCP and UDP sockets work.