import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from bookingController import BookingController


# ==========================================================
# COLOURS
# ==========================================================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class AdministratorViewBookingsPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller
        self.booking_controller = BookingController()

        # Store retrieved booking records

        self.bookings = {}

        # ==================================================
        # HEADER
        # ==================================================

        header = tk.Frame(self, bg=BLACK)
        header.place(x=0, y=0, width=800, height=150)

        booking_icon = tk.Label(
            header,
            text="📋",
            font=("Segoe UI Emoji", 30),
            bg=BLACK,
            fg=YELLOW
        )
        booking_icon.place(relx=0.5, y=5, anchor="n")

        title = tk.Label(
            header,
            text="VIEW ALL BOOKINGS",
            font=("Arial", 26, "bold"),
            bg=BLACK,
            fg=YELLOW
        )
        title.place(relx=0.5, y=60, anchor="n")

        subtitle = tk.Label(
            header,
            text="View and monitor all customer bookings.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )
        subtitle.place(relx=0.5, y=110, anchor="n")

        separator = tk.Frame(self, bg=YELLOW)
        separator.place(x=0, y=150, width=800, height=5)

        # ==================================================
        # BOOKING TABLE TITLE
        # ==================================================

        table_title = tk.Label(
            self,
            text="All Customer Bookings",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        table_title.place(x=50, y=165)

        self.total_label = tk.Label(
            self,
            text="Total: 0",
            font=("Arial", 11),
            bg=WHITE,
            fg=BLACK
        )
        self.total_label.place(x=750, y=165, anchor="ne")

        # ==================================================
        # TABLE STYLE
        # ==================================================

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Admin.Treeview",
            background=WHITE,
            foreground=BLACK,
            fieldbackground=WHITE,
            rowheight=25,
            font=("Arial", 10)
        )

        style.configure(
            "Admin.Treeview.Heading",
            background=YELLOW,
            foreground=BLACK,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Admin.Treeview",
            background=[("selected", YELLOW)],
            foreground=[("selected", BLACK)]
        )

        # ==================================================
        # BOOKING TABLE
        # ==================================================

        table_frame = tk.Frame(self, bg=WHITE)
        table_frame.place(
            x=50,
            y=195,
            width=700,
            height=155
        )

        columns = (
            "booking_id",
            "customer_id",
            "location",
            "destination",
            "status"
        )

        self.booking_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            style="Admin.Treeview"
        )

        self.booking_table.heading(
            "booking_id", text="Booking ID"
        )

        self.booking_table.heading(
            "customer_id", text="Customer ID"
        )

        self.booking_table.heading(
            "location", text="Pickup Location"
        )

        self.booking_table.heading(
            "destination", text="Destination"
        )

        self.booking_table.heading(
            "status", text="Status"
        )

        self.booking_table.column(
            "booking_id", width=90, anchor="center"
        )

        self.booking_table.column(
            "customer_id", width=100, anchor="center"
        )

        self.booking_table.column(
            "location", width=185, anchor="center"
        )

        self.booking_table.column(
            "destination", width=185, anchor="center"
        )

        self.booking_table.column(
            "status", width=110, anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.booking_table.yview
        )

        self.booking_table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")

        self.booking_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.booking_table.bind(
            "<<TreeviewSelect>>",
            self.display_booking_details
        )

        # ==================================================
        # SELECTED BOOKING DETAILS
        # ==================================================

        details_frame = tk.LabelFrame(
            self,
            text="Selected Booking Details",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        details_frame.place(
            x=50,
            y=360,
            width=700,
            height=125
        )

        self.detail_labels = {}

        detail_fields = [
            ("booking_id", "Booking ID"),
            ("status", "Status"),
            ("customer_id", "Customer ID"),
            ("customer_name", "Customer Name"),
            ("phone", "Phone Number"),
            ("location", "Pickup Location"),
            ("destination", "Destination"),
            ("pickup_date", "Pickup Date"),
            ("pickup_time", "Pickup Time"),
            ("driver_id", "Driver ID"),
            ("driver_name", "Driver Name")
        ]

        for index, (key, label_text) in enumerate(detail_fields):

            column = index % 3
            row = index // 3

            detail_label = tk.Label(
                details_frame,
                text=f"{label_text}: -",
                font=("Arial", 9),
                bg=WHITE,
                fg=BLACK,
                anchor="w"
            )

            detail_label.place(
                x=8 + column * 230,
                y=5 + row * 23,
                width=225
            )

            self.detail_labels[key] = detail_label

        # ==================================================
        # REFRESH BUTTON
        # ==================================================

        refresh_button = tk.Button(
            self,
            text="Refresh",
            font=("Arial", 12, "bold"),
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
            x=50,
            y=495,
            width=340,
            height=40
        )

        # ==================================================
        # BACK BUTTON
        # ==================================================

        back_button = tk.Button(
            self,
            text="Back to Dashboard",
            font=("Arial", 12, "bold"),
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
            x=410,
            y=495,
            width=340,
            height=40
        )

        # ==================================================
        # FOOTER
        # ==================================================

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
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        # Automatically retrieve bookings

        self.load_bookings()

    # ======================================================
    # LOAD ALL BOOKINGS
    # ======================================================

    def load_bookings(self):

        if self.controller.current_administrator is None:

            messagebox.showerror(
                "Access Denied",
                "Administrator login is required."
            )

            return

        # Clear existing table records

        for item in self.booking_table.get_children():

            self.booking_table.delete(item)

        self.bookings.clear()

        self.clear_booking_details()

        self.total_label.configure(text="Total: 0")

        # Retrieve bookings from database

        success, result = (
            self.booking_controller.get_all_bookings()
        )

        if not success:

            messagebox.showerror(
                "Booking Error",
                result
            )

            return

        # Insert bookings into table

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
                driver_id,
                driver_first_name,
                driver_last_name
            ) = booking

            self.bookings[booking_id] = booking

            self.booking_table.insert(
                "",
                "end",
                iid=booking_id,
                values=(
                    booking_id,
                    customer_id,
                    location,
                    destination,
                    status
                )
            )

        self.total_label.configure(
            text=f"Total: {len(result)}"
        )

    # ======================================================
    # DISPLAY SELECTED BOOKING DETAILS
    # ======================================================

    def display_booking_details(self, event=None):

        selected = self.booking_table.selection()

        if not selected:

            self.clear_booking_details()
            return

        booking_id = selected[0]

        booking = self.bookings.get(booking_id)

        if booking is None:

            return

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
            driver_id,
            driver_first_name,
            driver_last_name
        ) = booking

        # Format customer name

        customer_name = f"{first_name} {last_name}"

        # Format pickup date and time

        try:

            pickup = datetime.strptime(
                pickup_datetime,
                "%Y-%m-%d %H:%M:%S"
            )

            pickup_date = pickup.strftime("%d/%m/%Y")

            pickup_time = pickup.strftime("%I:%M %p")

        except (ValueError, TypeError):

            pickup_date = pickup_datetime or "Unknown"
            pickup_time = "Unknown"

        # Retrieve assigned driver details

        if driver_id:

            driver_name = (
                f"{driver_first_name or ''} "
                f"{driver_last_name or ''}"
            ).strip() or "Unknown"

        else:

            driver_id = "Not Assigned"
            driver_name = "Not Assigned"

        # Update selected booking details

        details = {
            "booking_id": f"Booking ID: {booking_id}",
            "status": f"Status: {status}",
            "customer_id": f"Customer ID: {customer_id}",
            "customer_name": f"Customer Name: {customer_name}",
            "phone": f"Phone Number: {phone}",
            "location": f"Pickup Location: {location}",
            "destination": f"Destination: {destination}",
            "pickup_date": f"Pickup Date: {pickup_date}",
            "pickup_time": f"Pickup Time: {pickup_time}",
            "driver_id": f"Driver ID: {driver_id}",
            "driver_name": f"Driver Name: {driver_name}"
        }

        for key, value in details.items():

            self.detail_labels[key].configure(
                text=value
            )

    # ======================================================
    # CLEAR BOOKING DETAILS
    # ======================================================

    def clear_booking_details(self):

        for label in self.detail_labels.values():

            current_text = label.cget("text")

            field_name = current_text.split(":", 1)[0]

            label.configure(
                text=f"{field_name}: -"
            )

    # ======================================================
    # RETURN TO ADMINISTRATOR DASHBOARD
    # ======================================================

    def go_back(self):

        from administrator.administratorDashboard import (
            AdministratorDashboardPage
        )

        self.controller.show_page(
            AdministratorDashboardPage
        )