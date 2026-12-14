import tkinter as tk
from tkinter import messagebox


# ==============================
# COLOUR SETTINGS
# ==============================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class DriverDashboardPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        # Retrieve logged-in driver information

        driver_id, first_name, last_name = (
            self.controller.current_driver
        )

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
            relx=0.5, y=5,
            anchor="n"
        )

        title = tk.Label(
            header,
            text="DRIVER DASHBOARD",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )

        title.place(
            relx=0.5, y=65,
            anchor="n"
        )

        welcome_label = tk.Label(
            header,
            text=f"Welcome, {first_name} {last_name}!",
            font=("Arial", 14),
            bg=BLACK,
            fg=WHITE
        )

        welcome_label.place(
            relx=0.5, y=115,
            anchor="n"
        )

        id_label = tk.Label(
            header,
            text=f"Driver ID: {driver_id}",
            font=("Arial", 11),
            bg=BLACK,
            fg=WHITE
        )

        id_label.place(
            relx=0.5, y=145,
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
        # INSTRUCTION
        # ==============================

        instruction = tk.Label(
            self,
            text="Select an option below",
            font=("Arial", 14, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        instruction.place(
            relx=0.5, y=205,
            anchor="n"
        )

        # ==============================
        # VIEW BOOKINGS BUTTON
        # ==============================

        view_bookings_button = tk.Button(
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

        view_bookings_button.place(
            x=200, y=260,
            width=400, height=50
        )

        # ==============================
        # COMPLETE BOOKING BUTTON
        # ==============================

        complete_booking_button = tk.Button(
            self,
            text="Complete Booking",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.complete_booking
        )

        complete_booking_button.place(
            x=200, y=335,
            width=400, height=50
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
            x=200, y=410,
            width=400, height=50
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
    # VIEW BOOKINGS
    # ==============================

    def view_bookings(self):

        from driver.driverViewBookings import (
            DriverViewBookingsPage
        )

        self.controller.show_page(
            DriverViewBookingsPage
        )

    # ==============================
    # COMPLETE BOOKING
    # ==============================

    def complete_booking(self):

        from driver.driverCompleteBooking import (
            DriverCompleteBookingPage
        )

        self.controller.show_page(
            DriverCompleteBookingPage
        )

    # ==============================
    # LOGOUT
    # ==============================

    def logout(self):

        confirm = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if confirm:

            self.controller.current_driver = None

            from driver.driverLogin import (
                DriverLoginPage
            )

            self.controller.show_page(
                DriverLoginPage
            )