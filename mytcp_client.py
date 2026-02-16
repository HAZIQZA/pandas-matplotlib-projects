import socket

SERVER_IP = input("enter your server's ip: ")
PORT = int(input("enter the server's port: "))
FILE_NAME = input("enter the filename which you want to send: ")

client = None

try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER_IP, PORT))

    with open(FILE_NAME, "rb") as f:
        while True:
            data = f.read(4096)
            if not data:
                break
            client.sendall(data)

    print("Image sent successfully.")

    #to tell the server we are done sending the data  (for gracefull communication close )
    client.shutdown(socket.SHUT_WR)


    response = client.recv(1024)
    print("Server says:", response.decode())

except FileNotFoundError:
    print("File not found. Check the image path.")

except socket.error as e:
    print("Network error:", e)

except Exception as e:
    print("Unexpected error:", e)

finally:
    if client:
        client.close()
    print("Client closed.")
