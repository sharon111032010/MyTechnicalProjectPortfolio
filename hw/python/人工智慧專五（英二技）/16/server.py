import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen(1)

print("Server 啟動，等待連線中...")

conn, addr = server.accept()
print(f"已連線：{addr}")

while True:
    data = conn.recv(1024)
    if not data:
        break
    print("收到：", data.decode("utf-8"))

conn.close()
server.close()

