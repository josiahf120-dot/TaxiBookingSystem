
import tkinter as tk
from tkinter import messagebox

from customer.customerController import CustomerController


# Colour palette
YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class CustomerRegistrationPage(tk.Frame):

    def __init__(self, window, controller):
        super().__init__(window, bg=WHITE)

        self.controller = controller
        self.customer_controller = CustomerController()

        # ==============================
        # HEADER
        # ==============================

        header = tk.Frame(self, bg=BLACK)
        header.place(x=0, y=0, width=800, height=180)

        customer_icon = tk.Label(
            header,
            text="👤",
            font=("Segoe UI Emoji", 36),
            bg=BLACK,
            fg=YELLOW
        )
        customer_icon.place(relx=0.5, y=10, anchor="n")

        title = tk.Label(
            header,
            text="CUSTOMER REGISTRATION",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )
        title.place(relx=0.5, y=75, anchor="n")

        subtitle = tk.Label(
            header,
            text="Create your account to start your journey.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )
        subtitle.place(relx=0.5, y=130, anchor="n")

        # Yellow separator

        separator = tk.Frame(self, bg=YELLOW)
        separator.place(x=0, y=180, width=800, height=5)

        # ==============================
        # FIRST NAME
        # ==============================

        first_name_label = tk.Label(
            self,
            text="First Name",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        first_name_label.place(x=100, y=200)

        self.first_name_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.first_name_entry.place(
            x=100, y=225, width=285, height=30
        )

        # ==============================
        # LAST NAME
        # ==============================

        last_name_label = tk.Label(
            self,
            text="Last Name",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        last_name_label.place(x=415, y=200)

        self.last_name_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.last_name_entry.place(
            x=415, y=225, width=285, height=30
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
        email_label.place(x=100, y=265)

        self.email_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.email_entry.place(
            x=100, y=290, width=285, height=30
        )

        # ==============================
        # PHONE NUMBER
        # ==============================

        phone_label = tk.Label(
            self,
            text="Phone Number",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        phone_label.place(x=415, y=265)

        self.phone_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.phone_entry.place(
            x=415, y=290, width=285, height=30
        )

        # ==============================
        # ADDRESS
        # ==============================

        address_label = tk.Label(
            self,
            text="Address",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        address_label.place(x=100, y=330)

        self.address_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.address_entry.place(
            x=100, y=355, width=600, height=30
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
        password_label.place(x=100, y=395)

        self.password_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1,
        )
        self.password_entry.place(
            x=100, y=420, width=600, height=30
        )

        # ==============================
        # REGISTER BUTTON
        # ==============================

        register_button = tk.Button(
            self,
            text="Register",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.register_customer
        )
        register_button.place(
            x=100, y=465, width=600, height=40
        )

        # ==============================
        # BACK TO LOGIN BUTTON
        # ==============================

        back_button = tk.Button(
            self,
            text="← Back to Login",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK,
            activebackground=WHITE,
            activeforeground=BLACK,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.go_back
        )
        back_button.place(
            x=300, y=510, width=200, height=30
        )

        # ==============================
        # FOOTER
        # ==============================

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

    # ==============================
    # NAVIGATION METHOD
    # ==============================

    def go_back(self):
        from customer.customerLogin import CustomerLoginPage
        self.controller.show_page(CustomerLoginPage)

    # ==============================
    # CUSTOMER REGISTRATION METHOD
    # ==============================

    def register_customer(self):

        # Retrieve information from input fields

        first_name = self.first_name_entry.get()
        last_name = self.last_name_entry.get()
        email = self.email_entry.get()
        phone = self.phone_entry.get()
        address = self.address_entry.get()
        password = self.password_entry.get()

        # Send information to Customer Controller

        success, message = (
            self.customer_controller.register_customer(
                first_name,
                last_name,
                email,
                phone,
                address,
                password
            )
        )

        # Display registration result

        if success:

            messagebox.showinfo(
                "Registration Successful",
                message
            )

            self.go_back()

        else:

            messagebox.showerror(
                "Registration Error",
                message
            )
