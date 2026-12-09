import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("已連線到 Server，輸入文字後按 Enter 傳送（輸入 exit 離開）")

while True:
    text = input("> ")

    if text.lower() == "exit":
        break

    client.sendall(text.encode("utf-8"))

client.close()

