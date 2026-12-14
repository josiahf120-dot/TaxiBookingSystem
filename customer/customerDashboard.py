
import tkinter as tk
from tkinter import messagebox


# Colour palette
YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class CustomerDashboardPage(tk.Frame):

    def __init__(self, window, controller):
        super().__init__(window, bg=WHITE)

        self.controller = controller

        # Retrieve logged-in customer information

        customer_id, first_name, last_name = (
            self.controller.current_customer
        )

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
        customer_icon.place(relx=0.5, y=5, anchor="n")

        title = tk.Label(
            header,
            text="CUSTOMER DASHBOARD",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )
        title.place(relx=0.5, y=65, anchor="n")

        welcome_label = tk.Label(
            header,
            text=f"Welcome, {first_name} {last_name}!",
            font=("Arial", 13),
            bg=BLACK,
            fg=WHITE
        )
        welcome_label.place(
            relx=0.5, y=115, anchor="n"
        )

        customer_id_label = tk.Label(
            header,
            text=f"Customer ID: {customer_id}",
            font=("Arial", 11),
            bg=BLACK,
            fg=WHITE
        )
        customer_id_label.place(
            relx=0.5, y=145, anchor="n"
        )

        # Yellow separator

        separator = tk.Frame(self, bg=YELLOW)
        separator.place(x=0, y=180, width=800, height=5)

        # ==============================
        # INSTRUCTION
        # ==============================

        instruction = tk.Label(
            self,
            text="What would you like to do today?",
            font=("Arial", 14, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        instruction.place(
            relx=0.5, y=205, anchor="n"
        )

        
        # ==============================
        # BOOK A TAXI BUTTON
        # ==============================

        book_button = tk.Button(
            self,
            text="Book a Taxi",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.book_taxi
        )
        book_button.place(
            x=200, y=250, width=400, height=50
        )


         # ==============================
        # VIEW BOOKINGS BUTTON
        # ==============================

        view_button = tk.Button(
            self,
            text="View Bookings",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.view_bookings
        )
        view_button.place(
            x=200, y=315, width=400, height=50
        )

               # ==============================
        # CANCEL BOOKING BUTTON
        # ==============================

        cancel_button = tk.Button(
            self,
            text="Cancel Booking",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.cancel_booking
        )

        cancel_button.place(
            x=200, y=380, width=400, height=50
        )

        # ==============================
        # LOGOUT BUTTON
        # ==============================

        logout_button = tk.Button(
            self,
            text="Logout",
            font=("Arial", 14, "bold"),
            bg=BLACK,
            fg=WHITE,
            activebackground=YELLOW,
            activeforeground=BLACK,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.logout
        )
        logout_button.place(
            x=200, y=445, width=400, height=50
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
    # LOGOUT METHOD
    # ==============================

    def logout(self):

        confirm = messagebox.askyesno(
            "Confirm Logout",
            "Are you sure you want to log out?"
        )

        if confirm:

            self.controller.current_customer = None

            from customer.customerLogin import CustomerLoginPage

            self.controller.show_page(CustomerLoginPage)

    # ==============================
    # BOOK A TAXI NAVIGATION
    # ==============================

    def book_taxi(self):

        from customer.customerBooking import CustomerBookingPage

        self.controller.show_page(
            CustomerBookingPage
        )

    # ==============================
    # VIEW BOOKINGS NAVIGATION
    # ==============================

    def view_bookings(self):

        from customer.customerViewBookings import CustomerViewBookingsPage

        self.controller.show_page(
            CustomerViewBookingsPage
        )

        # ==============================
    # CANCEL BOOKING NAVIGATION
    # ==============================

    def cancel_booking(self):

        from customer.customerCancelBooking import CustomerCancelBookingPage

        self.controller.show_page(
            CustomerCancelBookingPage
        )