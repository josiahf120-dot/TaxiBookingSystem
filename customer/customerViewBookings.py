

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from bookingController import BookingController


# Colour palette
YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"
GREY = "#EEEEEE"


class CustomerViewBookingsPage(tk.Frame):

    def __init__(self, window, controller):
        super().__init__(window, bg=WHITE)

        self.controller = controller
        self.booking_controller = BookingController()
        self.booking_records = {}

        customer_id, first_name, last_name = (
            self.controller.current_customer
        )

        self.customer_id = customer_id

        # ==============================
        # HEADER
        # ==============================

        header = tk.Frame(self, bg=BLACK)
        header.place(x=0, y=0, width=800, height=150)

        booking_icon = tk.Label(
            header,
            text="📋",
            font=("Segoe UI Emoji", 32),
            bg=BLACK,
            fg=YELLOW
        )
        booking_icon.place(relx=0.5, y=5, anchor="n")

        title = tk.Label(
            header,
            text="VIEW BOOKINGS",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )
        title.place(relx=0.5, y=60, anchor="n")

        subtitle = tk.Label(
            header,
            text="View and track your taxi bookings.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )
        subtitle.place(relx=0.5, y=110, anchor="n")

        separator = tk.Frame(self, bg=YELLOW)
        separator.place(x=0, y=150, width=800, height=5)

        # ==============================
        # BOOKINGS TABLE TITLE
        # ==============================

        table_label = tk.Label(
            self,
            text="Your Bookings",
            font=("Arial", 14, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        table_label.place(x=50, y=165)

        # ==============================
        # TABLE FRAME
        # ==============================

        table_frame = tk.Frame(self, bg=WHITE)

        table_frame.place(
            x=50, y=195, width=700, height=140
        )

        # ==============================
        # TABLE STYLING
        # ==============================

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Bookings.Treeview",
            background=WHITE,
            foreground=BLACK,
            fieldbackground=WHITE,
            font=("Arial", 10),
            rowheight=25
        )

        style.configure(
            "Bookings.Treeview.Heading",
            background=YELLOW,
            foreground=BLACK,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Bookings.Treeview",
            background=[("selected", YELLOW)],
            foreground=[("selected", BLACK)]
        )

        # ==============================
        # TABLE COLUMNS
        # ==============================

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
            style="Bookings.Treeview"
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
            width=220,
            anchor="center"
        )

        self.booking_table.column(
            "destination",
            width=220,
            anchor="center"
        )

        self.booking_table.column(
            "status",
            width=130,
            anchor="center"
        )

        # ==============================
        # SCROLLBAR
        # ==============================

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

        # Booking selection event

        self.booking_table.bind(
            "<<TreeviewSelect>>",
            self.show_booking_details
        )

        # ==============================
        # SELECTED BOOKING DETAILS
        # ==============================

        details_title = tk.Label(
            self,
            text="Selected Booking Details",
            font=("Arial", 13, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        details_title.place(x=50, y=345)

        details_frame = tk.Frame(
            self,
            bg=GREY,
            relief="solid",
            borderwidth=1
        )

        details_frame.place(
            x=50, y=375, width=700, height=105
        )

        # Detail variables

        self.booking_id_var = tk.StringVar(value="-")
        self.status_var = tk.StringVar(value="-")
        self.location_var = tk.StringVar(value="-")
        self.destination_var = tk.StringVar(value="-")
        self.date_var = tk.StringVar(value="-")
        self.time_var = tk.StringVar(value="-")
        self.driver_id_var = tk.StringVar(value="-")
        self.driver_name_var = tk.StringVar(value="-")

        details = [
            ("Booking ID:", self.booking_id_var),
            ("Status:", self.status_var),
            ("Pickup Location:", self.location_var),
            ("Destination:", self.destination_var),
            ("Pickup Date:", self.date_var),
            ("Pickup Time:", self.time_var),
            ("Driver ID:", self.driver_id_var),
            ("Driver Name:", self.driver_name_var)
        ]

        for index, (label, variable) in enumerate(details):

            row = index // 2
            column = (index % 2) * 2

            tk.Label(
                details_frame,
                text=label,
                font=("Arial", 10, "bold"),
                bg=GREY,
                fg=BLACK,
                anchor="w"
            ).grid(
                row=row,
                column=column,
                padx=8,
                pady=3,
                sticky="w"
            )

            tk.Label(
                details_frame,
                textvariable=variable,
                font=("Arial", 10),
                bg=GREY,
                fg=BLACK,
                anchor="w",
                width=22
            ).grid(
                row=row,
                column=column + 1,
                sticky="w"
            )

        # ==============================
        # REFRESH BOOKINGS BUTTON
        # ==============================

        refresh_button = tk.Button(
            self,
            text="Refresh Bookings",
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
            x=50, y=490, width=340, height=40
        )

        # ==============================
        # BACK TO DASHBOARD BUTTON
        # ==============================

        back_button = tk.Button(
            self,
            text="← Back to Dashboard",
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
            x=410, y=490, width=340, height=40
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
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        # Automatically load customer bookings

        self.load_bookings()

    # ==============================
    # LOAD BOOKINGS METHOD
    # ==============================

    def load_bookings(self):

        # Clear existing table records

        for item in self.booking_table.get_children():

            self.booking_table.delete(item)

        # Clear stored booking information

        self.booking_records.clear()

        # Clear selected booking details

        self.clear_booking_details()

        # Retrieve bookings from the database

        success, result = (
            self.booking_controller.get_customer_bookings(
                self.customer_id
            )
        )

        if not success:

            messagebox.showerror(
                "Booking Error",
                result
            )

            return

        # Check whether the customer has bookings

        if not result:

            messagebox.showinfo(
                "View Bookings",
                "No bookings found."
            )

            return

        # Display bookings in the table

        for booking in result:

            (
                booking_id,
                location,
                destination,
                status,
                pickup_datetime,
                driver_id,
                driver_first_name,
                driver_last_name
            ) = booking

            # Store complete booking information

            self.booking_records[booking_id] = booking

            # Insert booking into the table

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

    # ==============================
    # DISPLAY BOOKING DETAILS
    # ==============================

    def show_booking_details(self, event=None):

        selected_booking = self.booking_table.selection()

        if not selected_booking:

            self.clear_booking_details()

            return

        booking_id = selected_booking[0]

        booking = self.booking_records.get(booking_id)

        if booking is None:

            self.clear_booking_details()

            return

        (
            booking_id,
            location,
            destination,
            status,
            pickup_datetime,
            driver_id,
            driver_first_name,
            driver_last_name
        ) = booking

        # Format pickup date and time

        try:

            pickup = datetime.strptime(
                pickup_datetime,
                "%Y-%m-%d %H:%M:%S"
            )

            pickup_date = pickup.strftime("%d/%m/%Y")
            pickup_time = pickup.strftime("%H:%M")

        except (ValueError, TypeError):

            pickup_date = "Unavailable"
            pickup_time = "Unavailable"

        # Check whether a driver has been assigned

        if driver_id is None:

            driver_id = "Not assigned"
            driver_name = "Not assigned"

        else:

            driver_name = (
                f"{driver_first_name or ''} "
                f"{driver_last_name or ''}"
            ).strip()

            if not driver_name:

                driver_name = "Unavailable"

        # Display selected booking information

        self.booking_id_var.set(booking_id)
        self.status_var.set(status)
        self.location_var.set(location)
        self.destination_var.set(destination)
        self.date_var.set(pickup_date)
        self.time_var.set(pickup_time)
        self.driver_id_var.set(driver_id)
        self.driver_name_var.set(driver_name)

    # ==============================
    # CLEAR BOOKING DETAILS
    # ==============================

    def clear_booking_details(self):

        self.booking_id_var.set("-")
        self.status_var.set("-")
        self.location_var.set("-")
        self.destination_var.set("-")
        self.date_var.set("-")
        self.time_var.set("-")
        self.driver_id_var.set("-")
        self.driver_name_var.set("-")

    # ==============================
    # BACK TO DASHBOARD
    # ==============================

    def go_back(self):

        from customer.customerDashboard import CustomerDashboardPage

        self.controller.show_page(
            CustomerDashboardPage
        )
