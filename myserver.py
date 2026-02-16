import socket

HOST = "0.0.0.0"
PORT = 9998
TIMEOUT = input("how many seconds do you need the timeout to be : ")   # seconds


try:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print("Server listening...")
    server.settimeout(TIMEOUT)

    conn, addr = server.accept()
    print("Connected from:", addr)

    conn.settimeout(TIMEOUT)

    with open("received_image.jpg", "wb") as f:
        while True:
            data = conn.recv(4096)
            if not data:
                break
            f.write(data)

    print("Image received successfully.")

except socket.timeout:
    print("Connection timed out!")

except Exception as e:
    print("Error:", e)

finally:
    try:
        conn.close()
    except:
        pass
    server.close()
