#!/home/kali/venv/bin/python

import socket

target_host = "192.168.17.128"
target_port = 9998

client = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

client.sendto(b"lsdfjakdfk",(target_host,target_port))

data ,addr = client.recvfrom(4096)

print(data.decode())

client.close()