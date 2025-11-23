import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 5555))

print("Connected to server. Type 'exit' to quit.\n")

while True:
    message = input("You: ")
    client_socket.send(message.encode())

    if message.lower() == "exit":
        break

    reply = client_socket.recv(1024).decode()
    print(f"Server: {reply}")

client_socket.close()
