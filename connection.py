import customtkinter as ctk
import tkinter as tk
import random


class Launcher:

    def __init__(self):
        self.username = None
        self.host = None
        self.port = None

        # ---------- НАЛАШТУВАННЯ ----------
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # ---------- ГОЛОВНЕ ВІКНО ----------
        self.app = ctk.CTk()
        self.app.geometry("500x400")
        self.app.title("agario.launcher")
        self.app.resizable(False, False)

        

        # ---------- CANVAS ----------
        self.canvas = tk.Canvas(
            self.app,
            width=500,
            height=400,
            bg="#0f0f1a",
            highlightthickness=0
        )
        self.canvas.place(x=0, y=0)

        # ---------- БУЛЬБАШКИ ----------
        self.bubbles = []
        self.create_bubbles()

        # ---------- UI ----------
        self.create_ui()

        # ---------- АНІМАЦІЇ ----------
        self.animate_bubbles()

        self.app.attributes("-alpha", 0)
        self.fade()

    # =====================================================
    # СТВОРЕННЯ БУЛЬБАШОК
    # =====================================================

    def create_bubbles(self):

        for _ in range(25):

            x = random.randint(0, 500)
            y = random.randint(0, 400)
            r = random.randint(4, 12)

            bubble = self.canvas.create_oval(
                x,
                y,
                x + r,
                y + r,
                fill="#2a2a55",
                outline=""
            )

            speed = random.uniform(0.3, 1.0)

            self.bubbles.append([bubble, speed])

    # =====================================================
    # АНІМАЦІЯ БУЛЬБАШОК
    # =====================================================

    def animate_bubbles(self):

        for bubble_data in self.bubbles:

            bubble, speed = bubble_data

            self.canvas.move(bubble, 0, -speed)

            x1, y1, x2, y2 = self.canvas.coords(bubble)

            if y2 < 0:

                new_x = random.randint(0, 500)
                new_y = 400

                self.canvas.coords(
                    bubble,
                    new_x,
                    new_y,
                    new_x + 10,
                    new_y + 10
                )

        self.app.after(30, self.animate_bubbles)

    # =====================================================
    # UI
    # =====================================================

    def create_ui(self):

        # ---------- FRAME ----------
        self.frame = ctk.CTkFrame(
            self.app,
            width=320,
            height=300,
            corner_radius=20
        )

        self.frame.place(relx=0.5, rely=0.55, anchor="center")

        # ---------- TITLE ----------
        self.title = ctk.CTkLabel(
            self.app,
            text="Launcher",
            font=("Arial", 28, "bold"),
            text_color="#7aa2ff"
        )

        self.title.place(relx=0.5, rely=0.08, anchor="center")

        # ---------- SUBTITLE ----------
        self.subtitle = ctk.CTkLabel(
            self.app,
            text="agario launcher",
            font=("Arial", 12),
            text_color="#aaaaaa"
        )

        self.subtitle.place(relx=0.5, rely=0.14, anchor="center")

        # ---------- ENTRY NICK ----------
        self.entry_name = ctk.CTkEntry(
            self.frame,
            placeholder_text="Ваш нік",
            width=220
        )

        self.entry_name.pack(pady=10)

        # ---------- ENTRY IP ----------
        self.entry_ip = ctk.CTkEntry(
            self.frame,
            placeholder_text="IP",
            width=220
        )

        self.entry_ip.pack(pady=10)

        # ---------- ENTRY PORT ----------
        self.entry_port = ctk.CTkEntry(
            self.frame,
            placeholder_text="Порт",
            width=220
        )

        self.entry_port.pack(pady=10)

        # ---------- BUTTON ----------
        self.button = ctk.CTkButton(
            self.frame,
            text="Увійти",
            command=self.login,
            width=200
        )

        self.button.pack(pady=20)

        # ---------- HOVER ----------
        self.button.bind(
            "<Enter>",
            lambda e: self.button.configure(width=210)
        )

        self.button.bind(
            "<Leave>",
            lambda e: self.button.configure(width=200)
        )

    # =====================================================
    # LOGIN
    # =====================================================

    def login(self):
        self.username = self.entry_name.get()
        self.host = self.entry_ip.get()
        self.port = int(self.entry_port.get())

        self.app.destroy()
    # =====================================================
    # FADE ANIMATION
    # =====================================================

    def fade(self, alpha=0):

        if alpha <= 1:

            self.app.attributes("-alpha", alpha)

            self.app.after(
                20,
                self.fade,
                alpha + 0.05
            )

    # =====================================================
    # START APP
    # =====================================================

    def run(self):
        self.app.mainloop()


# =========================================================
# START
# =========================================================

# if __name__ == "__main__":

#     launcher = Launcher()
#     launcher.run()