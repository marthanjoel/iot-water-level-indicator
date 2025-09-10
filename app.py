import tkinter as tk
import random

class WaterLevelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IoT Water Level Indicator")

        # Canvas for water tank
        self.canvas = tk.Canvas(root, width=200, height=400, bg="white")
        self.canvas.pack(pady=20)

        # Draw tank outline
        self.canvas.create_rectangle(50, 50, 150, 350, outline="black", width=2)

        # Water level (blue rectangle, dynamic)
        self.water = self.canvas.create_rectangle(50, 350, 150, 350, fill="blue")

        # Status label
        self.status_label = tk.Label(root, text="Water Level: Empty", font=("Arial", 14))
        self.status_label.pack(pady=10)

        # Control buttons
        tk.Button(root, text="Fill Tank", command=self.fill_tank).pack(side="left", padx=20)
        tk.Button(root, text="Empty Tank", command=self.empty_tank).pack(side="right", padx=20)

        # Water level percentage
        self.level = 0  # 0 = empty, 100 = full

    def update_display(self):
        # Update water height based on level
        y1 = 350 - (3 * self.level)  # Scale percentage to canvas height
        self.canvas.coords(self.water, 50, y1, 150, 350)

        # Update label
        if self.level == 0:
            self.status_label.config(text="Water Level: Empty", fg="red")
        elif self.level < 50:
            self.status_label.config(text=f"Water Level: {self.level}%", fg="orange")
        else:
            self.status_label.config(text=f"Water Level: {self.level}%", fg="green")

    def fill_tank(self):
        if self.level < 100:
            self.level += 10
            self.update_display()

    def empty_tank(self):
        if self.level > 0:
            self.level -= 10
            self.update_display()

if __name__ == "__main__":
    root = tk.Tk()
    app = WaterLevelApp(root)
    root.mainloop()
