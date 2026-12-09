import socket
import threading

HOST = '127.0.0.1'
PORT = 6000

client_counts = {}  # key: (ip, port), value: count

def handle_client(conn, addr):
    key = addr[0]  # 僅顯示IP(如10.1.2.13)
    count = 0
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            count += len(data.decode('utf-8'))
            client_counts[key] = count
        except:
            break
    conn.close()
    client_counts.pop(key, None)

def display_counts():
    while True:
        stat = [f"{ip}：{count}字" for ip, count in client_counts.items()]
        if stat:
            print("各Client累積打鍵：", "／".join(stat))
        threading.Event().wait(1.5)

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"SERVER啟動於{HOST}:{PORT}")
    threading.Thread(target=display_counts, daemon=True).start()
    while True:
        conn, addr = server.accept()
        print(f"已連線: {addr}")
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    start_server()
