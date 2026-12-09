#生成式 AI 彩色雨滴模擬器
import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random
import winsound

class AIRainGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Generative AI - 彩色雨滴模擬器")

        ttk.Label(root, text="AI 彩色雨滴生成參數設定", font=("Arial", 12, "bold")).pack(pady=8)

        frame = ttk.Frame(root)
        frame.pack(pady=5)

        ttk.Label(frame, text="顏色種類：").grid(row=0, column=0)
        self.color_choice = ttk.Combobox(frame, values=["冷色調", "暖色調", "隨機"], width=8)
        self.color_choice.current(2)
        self.color_choice.grid(row=0, column=1, padx=5)

        ttk.Label(frame, text="顏色數量：").grid(row=0, column=2)
        self.num_colors = ttk.Combobox(frame, values=["3", "5", "8", "12"], width=8)
        self.num_colors.current(1)
        self.num_colors.grid(row=0, column=3, padx=5)

        ttk.Label(frame, text="雨滴大小：").grid(row=1, column=0)
        self.drop_size = ttk.Combobox(frame, values=["小", "中", "大"], width=8)
        self.drop_size.current(1)
        self.drop_size.grid(row=1, column=1, padx=5)

        ttk.Label(frame, text="雨滴數量：").grid(row=1, column=2)
        self.drop_count = ttk.Combobox(frame, values=["30", "60", "100"], width=8)
        self.drop_count.current(1)
        self.drop_count.grid(row=1, column=3, padx=5)

        ttk.Label(frame, text="速度：").grid(row=2, column=0)
        self.speed = ttk.Combobox(frame, values=["慢", "中", "快"], width=8)
        self.speed.current(1)
        self.speed.grid(row=2, column=1, padx=5)

        ttk.Label(frame, text="音效：").grid(row=2, column=2)
        self.sound_option = ttk.Combobox(frame, values=["開啟", "關閉"], width=8)
        self.sound_option.current(0)
        self.sound_option.grid(row=2, column=3, padx=5)

        ttk.Button(root, text="生成 AI 雨滴", command=self.generate_rain).pack(pady=10)

        self.fig, self.ax = plt.subplots(figsize=(5, 5))
        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().pack()

        self.ani = None  # 重要：儲存動畫參考，避免被 GC 清除

    def play_sound(self):
        """以 winsound 產生AI節奏音"""
        if self.sound_option.get() == "關閉":
            return
        freq = random.randint(400, 1200)
        dur = random.randint(50, 150)
        winsound.Beep(freq, dur)

    def generate_rain(self):
        # 每次按下按鈕都重新產生雨滴設定
        self.ax.clear()
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 10)
        self.ax.axis("off")

        # 使用者選項
        n_drops = int(self.drop_count.get())
        color_mode = self.color_choice.get()
        n_colors = int(self.num_colors.get())

        # 顏色組
        if color_mode == "冷色調":
            colors = plt.cm.Blues(np.linspace(0.3, 1, n_colors))
        elif color_mode == "暖色調":
            colors = plt.cm.Oranges(np.linspace(0.3, 1, n_colors))
        else:
            colors = plt.cm.gist_rainbow(np.linspace(0, 1, n_colors))

        # 雨滴大小
        size_map = {"小": 50, "中": 120, "大": 250}
        size_base = size_map[self.drop_size.get()]

        # 速度設定
        speed_map = {"慢": 200, "中": 100, "快": 50}
        speed_interval = speed_map[self.speed.get()]

        # 初始雨滴
        self.x = np.random.uniform(0, 10, n_drops)
        self.y = np.random.uniform(0, 10, n_drops)
        self.c = np.random.choice(range(n_colors), n_drops)

        # 動畫更新函數
        def update(_):
            self.ax.clear()
            self.ax.axis("off")
            self.y -= 0.1

            # 雨滴重置到頂端
            rain_reset = self.y < 0
            self.y[rain_reset] = 10
            self.x[rain_reset] = np.random.uniform(0, 10, np.sum(rain_reset))
            self.c[rain_reset] = np.random.choice(range(n_colors), np.sum(rain_reset))

            # 繪製雨滴
            self.ax.scatter(self.x, self.y, s=size_base, c=colors[self.c], alpha=0.6)
            self.play_sound()

        # 關鍵：重新建立動畫並保留引用
        self.ani = FuncAnimation(self.fig, update, frames=None, interval=speed_interval, repeat=True)
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = AIRainGenerator(root)
    root.mainloop()

