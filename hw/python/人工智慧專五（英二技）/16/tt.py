import socket

SERVER_IP = '10.135.109.215'   # Server 電腦的 IP
SERVER_PORT = 65432

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect((SERVER_IP, SERVER_PORT))
    print("[*] 已成功連接到 Server")
except Exception as e:
    print(f"[!] 無法連接到 Server: {e}")
    exit()

print("請輸入文字，按 Enter 送出（輸入 exit 結束）")

while True:
    msg = input("> ")

    if msg.lower() == "exit":
        break

    try:
        client_socket.sendall(msg.encode("utf-8"))
    except:
        print("[!] 傳送失敗")
        break

client_socket.close()
print("[*] 連線已關閉")

