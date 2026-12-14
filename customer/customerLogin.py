
import tkinter as tk
from tkinter import messagebox

from customer.customerRegistration import CustomerRegistrationPage
from customer.customerController import CustomerController

# Colour palette
YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


# MAIN WINDOW

class CustomerLoginPage(tk.Frame):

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
            text="CUSTOMER LOGIN",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )
        title.place(relx=0.5, y=75, anchor="n")

        subtitle = tk.Label(
            header,
            text="Welcome back! Your journey awaits.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )
        subtitle.place(relx=0.5, y=130, anchor="n")

        # Yellow separator

        separator = tk.Frame(self, bg=YELLOW)
        separator.place(x=0, y=180, width=800, height=5)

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
        email_label.place(x=200, y=205)

        self.email_entry = tk.Entry(
            self,
            font=("Arial", 14),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.email_entry.place(
            x=200, y=235, width=400, height=35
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
        password_label.place(x=200, y=285)

        self.password_entry = tk.Entry(
            self,
            font=("Arial", 14),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.password_entry.place(
            x=200, y=315, width=400, height=35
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
            command=self.login_customer
        )
        login_button.place(
            x=200, y=370, width=400, height=40
        )

        # ==============================
        # REGISTER BUTTON
        # ==============================

        register_label = tk.Label(
            self,
            text="Don't have an account?",
            font=("Arial", 11),
            bg=WHITE,
            fg=BLACK
        )
        register_label.place(relx=0.5, y=420, anchor="n")

        register_button = tk.Button(
            self,
            text="Register",
            font=("Arial", 14, "bold"),
            bg=BLACK,
            fg=WHITE,
            activebackground=YELLOW,
            activeforeground=BLACK,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=lambda: self.controller.show_page(
                CustomerRegistrationPage
            )
        )
        register_button.place(
            x=200, y=445, width=400, height=40
        )

        # ==============================
        # BACK TO HOME BUTTON
        # ==============================

        back_button = tk.Button(
            self,
            text="← Back to Home",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK,
            activebackground=WHITE,
            activeforeground=BLACK,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.go_home
        )
        back_button.place(
            x=300, y=500, width=200, height=30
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

    def go_home(self):
        from welcome import WelcomePage
        self.controller.show_page(WelcomePage)

    
    # ==============================
    # CUSTOMER LOGIN METHOD
    # ==============================

    def login_customer(self):

        # Retrieve login credentials

        email = self.email_entry.get()
        password = self.password_entry.get()

        # Authenticate customer

        success, result = (
            self.customer_controller.login_customer(
                email,
                password
            )
        )

        # ==============================
        # SUCCESSFUL LOGIN
        # ==============================

        if success:

            customer_id, first_name, last_name = result

            # Store logged-in customer information

            self.controller.current_customer = result

            # Display successful login message

            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {first_name} {last_name}!"
            )

            # Open Customer Dashboard

            from customer.customerDashboard import CustomerDashboardPage

            self.controller.show_page(
                CustomerDashboardPage
            )

        # ==============================
        # UNSUCCESSFUL LOGIN
        # ==============================

        else:

            messagebox.showerror(
                "Login Error",
                result
            )
