import socket

HOST = '127.0.0.1'
PORT = 6000

def send_keys():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    print("已連線至Server")
    user_text = ''
    while True:
        key = input("請輸入字元（Ctrl+C結束）：")
        if len(key) == 0:
            continue
        user_text += key
        print("目前累積輸入：", user_text)
        client.sendall(key.encode('utf-8'))

if __name__ == "__main__":
    try:
        send_keys()
    except KeyboardInterrupt:
        print("\n結束")
