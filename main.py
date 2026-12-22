import tkinter as tk
from game_ui import GameApp


if __name__ == "__main__":
    root = tk.Tk()
    GameApp(root, total_battles=10)
    root.mainloop()