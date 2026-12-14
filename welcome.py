
import tkinter as tk
from customer.customerLogin import CustomerLoginPage
from administrator.administratorLogin import AdministratorLoginPage
from driver.driverLogin import DriverLoginPage

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


# MAIN WINDOW

class WelcomePage(tk.Frame):

    def __init__(self, window, controller):
        super().__init__(window, bg=WHITE)

        self.controller = controller

        # HEADER

        header = tk.Frame(self, bg=BLACK)
        header.place(x=0, y=0, width=800, height=180)

        taxi_icon = tk.Label(
            header,
            text="🚕",
            font=("Segoe UI Emoji", 36),
            bg=BLACK,
            fg=YELLOW
        )
        taxi_icon.place(relx=0.5, y=10, anchor="n")

        title = tk.Label(
            header,
            text="TAXI BOOKING SYSTEM",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )
        title.place(relx=0.5, y=75, anchor="n")

        subtitle = tk.Label(
            header,
            text="Your journey starts here.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )
        subtitle.place(relx=0.5, y=130, anchor="n")

        # Yellow separator

        separator = tk.Frame(self, bg=YELLOW)
        separator.place(x=0, y=180, width=800, height=5)

        # USER SELECTION

        instruction = tk.Label(
            self,
            text="Select your user type",
            font=("Arial", 16, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        instruction.place(relx=0.5, y=205, anchor="n")

        # CUSTOMER BUTTON

        customer_button = tk.Button(
            self,
            text="Customer",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=lambda: self.controller.show_page(CustomerLoginPage)
        )
        customer_button.place(
            x=250, y=250, width=300, height=50
        )

        # ADMINISTRATOR BUTTON

        admin_button = tk.Button(
            self,
            text="Administrator",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=lambda: self.controller.show_page(AdministratorLoginPage)
        )
        admin_button.place(
            x=250, y=315, width=300, height=50
        )

        # DRIVER BUTTON

        driver_button = tk.Button(
            self,
            text="Driver",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=lambda: self.controller.show_page(DriverLoginPage)
        )
        driver_button.place(
            x=250, y=380, width=300, height=50
        )

        # EXIT BUTTON

        exit_button = tk.Button(
            self,
            text="Exit",
            font=("Arial", 14, "bold"),
            bg=BLACK,
            fg=WHITE,
            activebackground=YELLOW,
            activeforeground=BLACK,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=window.destroy
        )
        exit_button.place(
            x=250, y=445, width=300, height=50
        )

        # FOOTER

        footer = tk.Frame(self, bg=BLACK)
        footer.place(x=0, y=550, width=800, height=50)

        footer_text = tk.Label(
            footer,
            text="Taxi Booking System © 2026",
            font=("Arial", 10),
            bg=BLACK,
            fg=WHITE
        )
        footer_text.place(
            relx=0.5, rely=0.5, anchor="center"
        )