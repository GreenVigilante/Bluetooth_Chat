import socket
server = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
server.bind(("70:08:94:bc:8c:8a", 4))
server.listen(1)
client, addr = server.accept()

try:
    while True:
        data = client.recv(1024)
        if not data:
            break
        print(f"""Him: {data.decode("utf-8")}""")
        message = input("You: ")
        if message == "exit()":
            break
        client.send(message.encode("utf-8"))
except OSError:
    pass

client.close()
server.close()