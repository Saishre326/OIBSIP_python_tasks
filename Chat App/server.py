import socket

# Server setup
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("127.0.0.1", 5555))  # IP + PORT
server_socket.listen(2)

print("Server running... Waiting for connections...")

client_socket, addr = server_socket.accept()
print(f"Connected with {addr}")

while True:
    message = client_socket.recv(1024).decode()
    if message.lower() == "exit":
        print("Client disconnected.")
        break

    print(f"Client: {message}")
    reply = input("You: ")
    client_socket.send(reply.encode())

server_socket.close()
