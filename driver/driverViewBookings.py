import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from bookingController import BookingController


# ==============================
# COLOUR SETTINGS
# ==============================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"
RED = "#B91C1C"


class DriverViewBookingsPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        self.booking_controller = BookingController()

        # Retrieve logged-in driver information

        self.driver_id, self.first_name, self.last_name = (
            self.controller.current_driver
        )

        # Store retrieved booking information

        self.bookings = {}

        self.selected_booking = None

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
            text="VIEW BOOKINGS",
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
            text="View and manage your assigned bookings",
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
        # BOOKING TABLE TITLE
        # ==============================

        bookings_label = tk.Label(
            self,
            text="Your Bookings",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        bookings_label.place(
            x=50, y=165
        )

        self.total_label = tk.Label(
            self,
            text="Total Bookings: 0",
            font=("Arial", 10),
            bg=WHITE,
            fg=BLACK
        )

        self.total_label.place(
            x=750, y=168,
            anchor="ne"
        )

        # ==============================
        # TABLE STYLING
        # ==============================

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Driver.Treeview",
            background=WHITE,
            foreground=BLACK,
            fieldbackground=WHITE,
            rowheight=25,
            font=("Arial", 10)
        )

        style.configure(
            "Driver.Treeview.Heading",
            background=YELLOW,
            foreground=BLACK,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Driver.Treeview",
            background=[("selected", YELLOW)],
            foreground=[("selected", BLACK)]
        )

        # ==============================
        # BOOKING TABLE
        # ==============================

        table_frame = tk.Frame(self, bg=WHITE)

        table_frame.place(
            x=50, y=195,
            width=700, height=135
        )

        columns = (
            "booking_id",
            "location",
            "destination",
            "status"
        )

        self.booking_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            style="Driver.Treeview"
        )

        self.booking_table.heading(
            "booking_id",
            text="Booking ID"
        )

        self.booking_table.heading(
            "location",
            text="Pickup Location"
        )

        self.booking_table.heading(
            "destination",
            text="Destination"
        )

        self.booking_table.heading(
            "status",
            text="Status"
        )

        self.booking_table.column(
            "booking_id",
            width=100,
            anchor="center"
        )

        self.booking_table.column(
            "location",
            width=230,
            anchor="center"
        )

        self.booking_table.column(
            "destination",
            width=230,
            anchor="center"
        )

        self.booking_table.column(
            "status",
            width=115,
            anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.booking_table.yview
        )

        self.booking_table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.booking_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.booking_table.bind(
            "<<TreeviewSelect>>",
            self.display_booking_details
        )

        # ==============================
        # BOOKING DETAILS
        # ==============================

        details_frame = tk.LabelFrame(
            self,
            text="Selected Booking Details",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        details_frame.place(
            x=50, y=340,
            width=700, height=115
        )

        self.details = {}

        fields = [
            ("Booking ID", 10, 5),
            ("Customer", 350, 5),
            ("Pickup Location", 10, 27),
            ("Destination", 350, 27),
            ("Pickup Date", 10, 49),
            ("Pickup Time", 350, 49),
            ("Phone Number", 10, 71),
            ("Status", 350, 71)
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
                x=x + 120,
                y=y,
                width=205
            )

            self.details[field] = value

        # ==============================
        # ACCEPT BOOKING BUTTON
        # ==============================

        self.accept_button = tk.Button(
            self,
            text="Accept Booking",
            font=("Arial", 11, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            state="disabled",
            command=self.accept_booking
        )

        self.accept_button.place(
            x=50, y=465,
            width=340, height=35
        )

        # ==============================
        # DECLINE BOOKING BUTTON
        # ==============================

        self.decline_button = tk.Button(
            self,
            text="Decline Booking",
            font=("Arial", 11, "bold"),
            bg=RED,
            fg=WHITE,
            activebackground=BLACK,
            activeforeground=WHITE,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            state="disabled",
            command=self.decline_booking
        )

        self.decline_button.place(
            x=410, y=465,
            width=340, height=35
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
            command=self.load_bookings
        )

        refresh_button.place(
            x=50, y=510,
            width=340, height=30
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
            x=410, y=510,
            width=340, height=30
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

        # Load driver bookings automatically

        self.load_bookings()

    # ==============================
    # LOAD DRIVER BOOKINGS
    # ==============================

    def load_bookings(self):

        # Clear existing table information

        for item in self.booking_table.get_children():

            self.booking_table.delete(item)

        self.bookings.clear()

        self.clear_details()

        self.total_label.config(
            text="Total Bookings: 0"
        )

        # Retrieve only the logged-in driver's bookings

        success, result = (
            self.booking_controller.get_driver_bookings(
                self.driver_id
            )
        )

        if not success:

            messagebox.showerror(
                "Booking Error",
                result
            )

            return

        # Insert retrieved bookings into the table

        for booking in result:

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
            ) = booking

            self.bookings[booking_id] = booking

            self.booking_table.insert(
                "",
                "end",
                iid=booking_id,
                values=(
                    booking_id,
                    location,
                    destination,
                    status
                )
            )

        self.total_label.config(
            text=f"Total Bookings: {len(result)}"
        )

    # ==============================
    # DISPLAY BOOKING DETAILS
    # ==============================

    def display_booking_details(self, event=None):

        selection = self.booking_table.selection()

        if not selection:

            self.clear_details()

            return

        booking_id = selection[0]

        booking = self.bookings.get(booking_id)

        if booking is None:

            self.clear_details()

            return

        self.selected_booking = booking_id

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
        ) = booking

        # Format pickup date and time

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

        # Display selected booking information

        values = {
            "Booking ID": booking_id,
            "Customer": f"{first_name} {last_name}",
            "Pickup Location": location,
            "Destination": destination,
            "Pickup Date": pickup_date,
            "Pickup Time": pickup_time,
            "Phone Number": phone,
            "Status": status
        }

        for field, value in values.items():

            self.details[field].config(
                text=value
            )

        # Only Assigned bookings can be accepted or declined

        if status == "Assigned":

            self.accept_button.config(
                state="normal"
            )

            self.decline_button.config(
                state="normal"
            )

        else:

            self.accept_button.config(
                state="disabled"
            )

            self.decline_button.config(
                state="disabled"
            )

    # ==============================
    # CLEAR BOOKING DETAILS
    # ==============================

    def clear_details(self):

        self.selected_booking = None

        for label in self.details.values():

            label.config(
                text="-"
            )

        self.accept_button.config(
            state="disabled"
        )

        self.decline_button.config(
            state="disabled"
        )

    # ==============================
    # ACCEPT BOOKING
    # ==============================

    def accept_booking(self):

        if not self.selected_booking:

            messagebox.showerror(
                "Booking Error",
                "Please select a booking."
            )

            return

        booking_id = self.selected_booking

        confirm = messagebox.askyesno(
            "Accept Booking",
            f"Are you sure you want to accept "
            f"booking {booking_id}?"
        )

        if not confirm:

            return

        success, result = (
            self.booking_controller.accept_booking(
                self.driver_id,
                booking_id
            )
        )

        if success:

            messagebox.showinfo(
                "Booking Accepted",
                result
            )

        else:

            messagebox.showerror(
                "Booking Error",
                result
            )

        self.load_bookings()

    # ==============================
    # DECLINE BOOKING
    # ==============================

    def decline_booking(self):

        if not self.selected_booking:

            messagebox.showerror(
                "Booking Error",
                "Please select a booking."
            )

            return

        booking_id = self.selected_booking

        confirm = messagebox.askyesno(
            "Decline Booking",
            f"Are you sure you want to decline "
            f"booking {booking_id}?\n\n"
            "The booking will be returned to the "
            "administrator for reassignment."
        )

        if not confirm:

            return

        success, result = (
            self.booking_controller.decline_booking(
                self.driver_id,
                booking_id
            )
        )

        if success:

            messagebox.showinfo(
                "Booking Declined",
                result
            )

        else:

            messagebox.showerror(
                "Booking Error",
                result
            )

        self.load_bookings()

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