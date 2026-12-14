import tkinter as tk
from tkinter import messagebox


# ==============================
# COLOUR SETTINGS
# ==============================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class DriverLoginPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        # ==============================
        # HEADER
        # ==============================

        header = tk.Frame(self, bg=BLACK)

        header.place(
            x=0, y=0,
            width=800, height=180
        )

        driver_icon = tk.Label(
            header,
            text="🚕",
            font=("Segoe UI Emoji", 36),
            bg=BLACK,
            fg=YELLOW
        )

        driver_icon.place(
            relx=0.5, y=10,
            anchor="n"
        )

        title = tk.Label(
            header,
            text="DRIVER LOGIN",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )

        title.place(
            relx=0.5, y=75,
            anchor="n"
        )

        subtitle = tk.Label(
            header,
            text="Login to access your driver account.",
            font=("Arial", 14),
            bg=BLACK,
            fg=WHITE
        )

        subtitle.place(
            relx=0.5, y=130,
            anchor="n"
        )

        # ==============================
        # YELLOW SEPARATOR
        # ==============================

        separator = tk.Frame(self, bg=YELLOW)

        separator.place(
            x=0, y=180,
            width=800, height=5
        )

        # ==============================
        # EMAIL ADDRESS
        # ==============================

        email_label = tk.Label(
            self,
            text="Email Address",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        email_label.place(
            x=200, y=225
        )

        self.email_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.email_entry.place(
            x=200, y=255,
            width=400, height=35
        )

        # ==============================
        # PASSWORD
        # ==============================

        password_label = tk.Label(
            self,
            text="Password",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        password_label.place(
            x=200, y=310
        )

        self.password_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.password_entry.place(
            x=200, y=340,
            width=400, height=35
        )

        # ==============================
        # LOGIN BUTTON
        # ==============================

        login_button = tk.Button(
            self,
            text="Login",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.login_driver
        )

        login_button.place(
            x=200, y=400,
            width=400, height=45
        )

        # ==============================
        # BACK TO HOME BUTTON
        # ==============================

        back_button = tk.Button(
            self,
            text="Back to Home",
            font=("Arial", 11, "bold"),
            bg=BLACK,
            fg=WHITE,
            activebackground=YELLOW,
            activeforeground=BLACK,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.go_home
        )

        back_button.place(
            x=300, y=475,
            width=200, height=30
        )

        # ==============================
        # FOOTER
        # ==============================

        footer = tk.Frame(self, bg=BLACK)

        footer.place(
            x=0, y=550,
            width=800, height=50
        )

        footer_text = tk.Label(
            footer,
            text="Taxi Booking System © 2026",
            font=("Arial", 10),
            bg=BLACK,
            fg=WHITE
        )

        footer_text.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    # ==============================
    # DRIVER LOGIN
    # ==============================

    def login_driver(self):

        from driver.driverController import (
            DriverController
        )

        driver_controller = DriverController()

        email = self.email_entry.get()

        password = self.password_entry.get()

        success, result = driver_controller.login_driver(
            email,
            password
        )

        if success:

            driver_id, first_name, last_name = result

            # Store logged-in driver information

            self.controller.current_driver = result

            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {first_name} {last_name}!"
            )

            # Open Driver Dashboard

            from driver.driverDashboard import (
                DriverDashboardPage
            )

            self.controller.show_page(
                DriverDashboardPage
            )

        else:

            messagebox.showerror(
                "Driver Login Error",
                result
            )

    # ==============================
    # BACK TO HOME
    # ==============================

    def go_home(self):

        from welcome import WelcomePage

        self.controller.show_page(
            WelcomePage
        )