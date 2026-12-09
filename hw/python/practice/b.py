import socket
import sounddevice as sd
import numpy as np

# 配置
HOST = '0.0.0.0'  # 監聽所有網絡接口
PORT = 50007
Fs = 8000  # 音訊採樣率

# 建立 UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))

# 即時接收並播放音訊
print("Receiving and playing audio...")
def receive_audio():
    while True:
        data, _ = sock.recvfrom(1024)  # 接收音訊數據
        audio_data = np.frombuffer(data, dtype=np.int16) / 32767
        sd.play(audio_data, samplerate=Fs)

receive_audio()