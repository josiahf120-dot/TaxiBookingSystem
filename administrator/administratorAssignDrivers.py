import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from bookingController import BookingController
from administrator.administratorController import AdministratorController


# ==========================================================
# COLOURS
# ==========================================================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class AdministratorAssignDriversPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        self.booking_controller = BookingController()

        self.administrator_controller = AdministratorController()

        # Store retrieved records

        self.bookings = {}
        self.drivers = {}

        # ==================================================
        # HEADER
        # ==================================================

        header = tk.Frame(self, bg=BLACK)
        header.place(x=0, y=0, width=800, height=150)

        driver_icon = tk.Label(
            header,
            text="🚕",
            font=("Segoe UI Emoji", 30),
            bg=BLACK,
            fg=YELLOW
        )

        driver_icon.place(
            relx=0.5, y=5, anchor="n"
        )

        title = tk.Label(
            header,
            text="ASSIGN DRIVERS",
            font=("Arial", 26, "bold"),
            bg=BLACK,
            fg=YELLOW
        )

        title.place(
            relx=0.5, y=60, anchor="n"
        )

        subtitle = tk.Label(
            header,
            text="Assign drivers to pending customer bookings.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )

        subtitle.place(
            relx=0.5, y=110, anchor="n"
        )

        separator = tk.Frame(self, bg=YELLOW)

        separator.place(
            x=0, y=150, width=800, height=5
        )

        # ==================================================
        # PENDING BOOKINGS TITLE
        # ==================================================

        table_title = tk.Label(
            self,
            text="Pending Bookings",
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

        self.total_label.place(
            x=750, y=165, anchor="ne"
        )

        # ==================================================
        # TABLE STYLE
        # ==================================================

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Assign.Treeview",
            background=WHITE,
            foreground=BLACK,
            fieldbackground=WHITE,
            rowheight=25,
            font=("Arial", 10)
        )

        style.configure(
            "Assign.Treeview.Heading",
            background=YELLOW,
            foreground=BLACK,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Assign.Treeview",
            background=[("selected", YELLOW)],
            foreground=[("selected", BLACK)]
        )

        # ==================================================
        # PENDING BOOKINGS TABLE
        # ==================================================

        table_frame = tk.Frame(self, bg=WHITE)

        table_frame.place(
            x=50,
            y=195,
            width=700,
            height=120
        )

        columns = (
            "booking_id",
            "customer_id",
            "location",
            "destination"
        )

        self.booking_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            style="Assign.Treeview"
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

        self.booking_table.column(
            "booking_id", width=100, anchor="center"
        )

        self.booking_table.column(
            "customer_id", width=110, anchor="center"
        )

        self.booking_table.column(
            "location", width=230, anchor="center"
        )

        self.booking_table.column(
            "destination", width=230, anchor="center"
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
            y=325,
            width=700,
            height=85
        )

        self.detail_labels = {}

        detail_fields = [
            ("booking_id", "Booking ID"),
            ("status", "Status"),
            ("location", "Pickup Location"),
            ("destination", "Destination"),
            ("pickup_date", "Pickup Date"),
            ("pickup_time", "Pickup Time")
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
                y=5 + row * 25,
                width=225
            )

            self.detail_labels[key] = detail_label

        # ==================================================
        # DRIVER SELECTION
        # ==================================================

        driver_label = tk.Label(
            self,
            text="Select Driver",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        driver_label.place(x=50, y=420)

        self.driver_selection = ttk.Combobox(
            self,
            font=("Arial", 11),
            state="readonly"
        )

        self.driver_selection.place(
            x=50,
            y=445,
            width=450,
            height=35
        )

        # ==================================================
        # ASSIGN DRIVER BUTTON
        # ==================================================

        assign_button = tk.Button(
            self,
            text="Assign Driver",
            font=("Arial", 12, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.assign_driver
        )

        assign_button.place(
            x=520,
            y=445,
            width=230,
            height=35
        )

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
            command=self.refresh_page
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

        footer.place(
            x=0, y=550, width=800, height=50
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

        # Automatically load records

        self.refresh_page()

    # ======================================================
    # LOAD PENDING BOOKINGS
    # ======================================================

    def load_bookings(self):

        for item in self.booking_table.get_children():

            self.booking_table.delete(item)

        self.bookings.clear()

        self.clear_booking_details()

        self.total_label.configure(text="Total: 0")

        success, result = (
            self.booking_controller.get_pending_bookings()
        )

        if not success:

            messagebox.showerror(
                "Booking Error",
                result
            )

            return

        for booking in result:

            (
                booking_id,
                customer_id,
                location,
                destination,
                status,
                pickup_datetime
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
                    destination
                )
            )

        self.total_label.configure(
            text=f"Total: {len(result)}"
        )

    # ======================================================
    # LOAD REGISTERED DRIVERS
    # ======================================================

    def load_drivers(self):

        self.drivers.clear()

        self.driver_selection.set("")

        self.driver_selection.configure(values=[])

        success, result = (
            self.administrator_controller.get_registered_drivers()
        )

        if not success:

            messagebox.showerror(
                "Driver Error",
                result
            )

            return

        driver_options = []

        for driver in result:

            driver_id, first_name, last_name = driver

            driver_name = (
                f"{driver_id} - {first_name} {last_name}"
            )

            self.drivers[driver_name] = driver_id

            driver_options.append(driver_name)

        self.driver_selection.configure(
            values=driver_options
        )

    # ======================================================
    # DISPLAY SELECTED BOOKING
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
            location,
            destination,
            status,
            pickup_datetime
        ) = booking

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

        details = {
            "booking_id": f"Booking ID: {booking_id}",
            "status": f"Status: {status}",
            "location": f"Pickup Location: {location}",
            "destination": f"Destination: {destination}",
            "pickup_date": f"Pickup Date: {pickup_date}",
            "pickup_time": f"Pickup Time: {pickup_time}"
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
    # ASSIGN DRIVER
    # ======================================================

    def assign_driver(self):

        if self.controller.current_administrator is None:

            messagebox.showerror(
                "Access Denied",
                "Administrator login is required."
            )

            return

        selected_booking = self.booking_table.selection()

        selected_driver = self.driver_selection.get()

        # Validate booking selection

        if not selected_booking:

            messagebox.showerror(
                "Assignment Error",
                "Please select a booking."
            )

            return

        # Validate driver selection

        if not selected_driver:

            messagebox.showerror(
                "Assignment Error",
                "Please select a driver."
            )

            return

        booking_id = selected_booking[0]

        driver_id = self.drivers.get(selected_driver)

        if driver_id is None:

            messagebox.showerror(
                "Assignment Error",
                "Invalid driver selection."
            )

            return

        # Confirm assignment

        confirm = messagebox.askyesno(
            "Confirm Assignment",
            f"Booking ID: {booking_id}\n"
            f"Driver: {selected_driver}\n\n"
            "Are you sure you want to assign this driver?"
        )

        if not confirm:

            return

        # Assign driver through Booking Controller

        success, result = (
            self.booking_controller.assign_driver(
                booking_id,
                driver_id
            )
        )

        if success:

            messagebox.showinfo(
                "Assignment Successful",
                result
            )

            self.refresh_page()

        else:

            messagebox.showerror(
                "Assignment Error",
                result
            )

    # ======================================================
    # REFRESH PAGE
    # ======================================================

    def refresh_page(self):

        if self.controller.current_administrator is None:

            messagebox.showerror(
                "Access Denied",
                "Administrator login is required."
            )

            return

        self.load_bookings()

        self.load_drivers()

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