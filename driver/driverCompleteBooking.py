import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from bookingController import BookingController


# ==============================
# COLOUR SETTINGS
# ==============================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class DriverCompleteBookingPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        self.booking_controller = BookingController()

        # Retrieve logged-in driver information

        self.driver_id, self.first_name, self.last_name = (
            self.controller.current_driver
        )

        self.current_booking = None

        # ==============================
        # HEADER
        # ==============================

        header = tk.Frame(self, bg=BLACK)

        header.place(
            x=0, y=0,
            width=800, height=150
        )

        driver_icon = tk.Label(
            header,
            text="🚕",
            font=("Segoe UI Emoji", 30),
            bg=BLACK,
            fg=YELLOW
        )

        driver_icon.place(
            relx=0.5, y=5,
            anchor="n"
        )

        title = tk.Label(
            header,
            text="COMPLETE BOOKING",
            font=("Arial", 26, "bold"),
            bg=BLACK,
            fg=YELLOW
        )

        title.place(
            relx=0.5, y=55,
            anchor="n"
        )

        subtitle = tk.Label(
            header,
            text="View and complete your current booking",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )

        subtitle.place(
            relx=0.5, y=105,
            anchor="n"
        )

        # ==============================
        # YELLOW SEPARATOR
        # ==============================

        separator = tk.Frame(self, bg=YELLOW)

        separator.place(
            x=0, y=150,
            width=800, height=5
        )

        # ==============================
        # BOOKING INFORMATION MESSAGE
        # ==============================

        self.information_label = tk.Label(
            self,
            text="Current accepted booking",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        self.information_label.place(
            relx=0.5, y=170,
            anchor="n"
        )

        # ==============================
        # BOOKING DETAILS FRAME
        # ==============================

        details_frame = tk.LabelFrame(
            self,
            text="Current Booking Details",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        details_frame.place(
            x=50, y=205,
            width=700, height=220
        )

        self.details = {}

        fields = [
            ("Booking ID", 10, 10),
            ("Status", 350, 10),

            ("Customer Name", 10, 45),
            ("Phone Number", 350, 45),

            ("Pickup Location", 10, 80),
            ("Destination", 350, 80),

            ("Pickup Date", 10, 115),
            ("Pickup Time", 350, 115),

            ("Driver ID", 10, 150),
            ("Driver Name", 350, 150)
        ]

        for field, x, y in fields:

            label = tk.Label(
                details_frame,
                text=f"{field}:",
                font=("Arial", 10, "bold"),
                bg=WHITE,
                fg=BLACK
            )

            label.place(
                x=x, y=y
            )

            value = tk.Label(
                details_frame,
                text="-",
                font=("Arial", 10),
                bg=WHITE,
                fg=BLACK,
                anchor="w"
            )

            value.place(
                x=x + 125,
                y=y,
                width=200
            )

            self.details[field] = value

        # ==============================
        # COMPLETE BOOKING BUTTON
        # ==============================

        self.complete_button = tk.Button(
            self,
            text="Complete Booking",
            font=("Arial", 12, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            state="disabled",
            command=self.complete_booking
        )

        self.complete_button.place(
            x=50, y=440,
            width=700, height=45
        )

        # ==============================
        # REFRESH BUTTON
        # ==============================

        refresh_button = tk.Button(
            self,
            text="Refresh",
            font=("Arial", 11, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.load_current_booking
        )

        refresh_button.place(
            x=50, y=500,
            width=340, height=35
        )

        # ==============================
        # BACK TO DASHBOARD BUTTON
        # ==============================

        back_button = tk.Button(
            self,
            text="Back to Dashboard",
            font=("Arial", 11, "bold"),
            bg=BLACK,
            fg=WHITE,
            activebackground=YELLOW,
            activeforeground=BLACK,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.go_back
        )

        back_button.place(
            x=410, y=500,
            width=340, height=35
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

        # Automatically retrieve current booking

        self.load_current_booking()

    # ==============================
    # LOAD CURRENT BOOKING
    # ==============================

    def load_current_booking(self):

        self.clear_details()

        success, result = (
            self.booking_controller.get_current_booking(
                self.driver_id
            )
        )

        # Handle database errors

        if not success:

            self.information_label.config(
                text="Unable to retrieve current booking."
            )

            messagebox.showerror(
                "Booking Error",
                result
            )

            return

        # Check if driver has an active booking

        if result is None:

            self.information_label.config(
                text="No active booking. Accept a booking first."
            )

            return

        # Store current booking

        self.current_booking = result

        (
            booking_id,
            customer_id,
            first_name,
            last_name,
            location,
            destination,
            phone,
            status,
            pickup_datetime,
            driver_id
        ) = result

        # ==============================
        # FORMAT PICKUP DATE AND TIME
        # ==============================

        try:

            pickup_datetime = datetime.strptime(
                pickup_datetime,
                "%Y-%m-%d %H:%M:%S"
            )

            pickup_date = pickup_datetime.strftime(
                "%d/%m/%Y"
            )

            pickup_time = pickup_datetime.strftime(
                "%I:%M %p"
            )

        except (ValueError, TypeError):

            pickup_date = "Unavailable"

            pickup_time = "Unavailable"

        # ==============================
        # DISPLAY BOOKING INFORMATION
        # ==============================

        values = {
            "Booking ID": booking_id,
            "Status": status,
            "Customer Name": f"{first_name} {last_name}",
            "Phone Number": phone,
            "Pickup Location": location,
            "Destination": destination,
            "Pickup Date": pickup_date,
            "Pickup Time": pickup_time,
            "Driver ID": driver_id,
            "Driver Name": (
                f"{self.first_name} {self.last_name}"
            )
        }

        for field, value in values.items():

            self.details[field].config(
                text=value
            )

        self.information_label.config(
            text="Current accepted booking"
        )

        # Enable Complete Booking button

        self.complete_button.config(
            state="normal"
        )

    # ==============================
    # CLEAR BOOKING DETAILS
    # ==============================

    def clear_details(self):

        self.current_booking = None

        for label in self.details.values():

            label.config(
                text="-"
            )

        self.complete_button.config(
            state="disabled"
        )

    # ==============================
    # COMPLETE BOOKING
    # ==============================

    def complete_booking(self):

        if self.current_booking is None:

            messagebox.showerror(
                "Booking Error",
                "You do not have an active booking."
            )

            return

        booking_id = self.current_booking[0]

        # Request confirmation

        confirm = messagebox.askyesno(
            "Complete Booking",
            f"Are you sure you want to complete "
            f"booking {booking_id}?\n\n"
            "Confirm that the customer has reached "
            "their destination."
        )

        if not confirm:

            return

        # Update booking status through controller

        success, result = (
            self.booking_controller.complete_booking(
                self.driver_id,
                booking_id
            )
        )

        if success:

            messagebox.showinfo(
                "Booking Completed",
                result
            )

        else:

            messagebox.showerror(
                "Booking Error",
                result
            )

        # Refresh current booking information

        self.load_current_booking()

    # ==============================
    # BACK TO DASHBOARD
    # ==============================

    def go_back(self):

        from driver.driverDashboard import (
            DriverDashboardPage
        )

        self.controller.show_page(
            DriverDashboardPage
        )