import tkinter as tk
from tkinter import messagebox
from bookingController import BookingController


# Colour palette
YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"
GREY = "#EEEEEE"
GREEN = "#16803C"


class CustomerBookingPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller
        self.booking_controller = BookingController()

        # Store calculated fare information

        self.fare_details = None

        self.location_var = tk.StringVar()
        self.destination_var = tk.StringVar()

        self.distance_var = tk.StringVar(value="-- km")
        self.base_fare_var = tk.StringVar(value="TT$15.00")
        self.distance_charge_var = tk.StringVar(value="TT$0.00")
        self.total_fare_var = tk.StringVar(value="TT$0.00")

        # Retrieve logged-in customer information

        customer_id, first_name, last_name = (
            self.controller.current_customer
        )

        self.customer_id = customer_id

        # Retrieve customer details from the database

        success, result = (
            self.booking_controller.get_customer_details(
                customer_id
            )
        )

        if success:

            customer_id, first_name, last_name, phone = result

        else:

            phone = ""

            messagebox.showerror(
                "Customer Error",
                result
            )

        # ==============================
        # HEADER
        # ==============================

        header = tk.Frame(self, bg=BLACK)

        header.place(
            x=0, y=0, width=800, height=120
        )

        taxi_icon = tk.Label(
            header,
            text="🚕",
            font=("Segoe UI Emoji", 26),
            bg=BLACK,
            fg=YELLOW
        )

        taxi_icon.place(
            relx=0.5, y=0, anchor="n"
        )

        title = tk.Label(
            header,
            text="BOOK A TAXI",
            font=("Arial", 25, "bold"),
            bg=BLACK,
            fg=YELLOW
        )

        title.place(
            relx=0.5, y=43, anchor="n"
        )

        subtitle = tk.Label(
            header,
            text="Enter your journey details below.",
            font=("Arial", 11),
            bg=BLACK,
            fg=WHITE
        )

        subtitle.place(
            relx=0.5, y=88, anchor="n"
        )

        # Yellow separator

        separator = tk.Frame(self, bg=YELLOW)

        separator.place(
            x=0, y=120, width=800, height=5
        )

        # ==============================
        # FIRST NAME
        # ==============================

        first_name_label = tk.Label(
            self,
            text="First Name",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        first_name_label.place(x=50, y=135)

        self.first_name_entry = tk.Entry(
            self,
            font=("Arial", 11),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.first_name_entry.place(
            x=50, y=157, width=335, height=27
        )

        self.first_name_entry.insert(0, first_name)
        self.first_name_entry.config(state="readonly")

        # ==============================
        # LAST NAME
        # ==============================

        last_name_label = tk.Label(
            self,
            text="Last Name",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        last_name_label.place(x=415, y=135)

        self.last_name_entry = tk.Entry(
            self,
            font=("Arial", 11),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.last_name_entry.place(
            x=415, y=157, width=335, height=27
        )

        self.last_name_entry.insert(0, last_name)
        self.last_name_entry.config(state="readonly")

        # ==============================
        # CUSTOMER ID
        # ==============================

        customer_id_label = tk.Label(
            self,
            text="Customer ID",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        customer_id_label.place(x=50, y=190)

        self.customer_id_entry = tk.Entry(
            self,
            font=("Arial", 11),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.customer_id_entry.place(
            x=50, y=212, width=335, height=27
        )

        self.customer_id_entry.insert(0, customer_id)
        self.customer_id_entry.config(state="readonly")

        # ==============================
        # PHONE NUMBER
        # ==============================

        phone_label = tk.Label(
            self,
            text="Phone Number",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        phone_label.place(x=415, y=190)

        self.phone_entry = tk.Entry(
            self,
            font=("Arial", 11),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.phone_entry.place(
            x=415, y=212, width=335, height=27
        )

        self.phone_entry.insert(0, phone)
        self.phone_entry.config(state="readonly")

        # ==============================
        # PICKUP LOCATION
        # ==============================

        location_label = tk.Label(
            self,
            text="Pickup Location",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        location_label.place(x=50, y=245)

        self.location_entry = tk.Entry(
            self,
            textvariable=self.location_var,
            font=("Arial", 11),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.location_entry.place(
            x=50, y=267, width=335, height=27
        )

        # ==============================
        # DESTINATION
        # ==============================

        destination_label = tk.Label(
            self,
            text="Destination",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        destination_label.place(x=415, y=245)

        self.destination_entry = tk.Entry(
            self,
            textvariable=self.destination_var,
            font=("Arial", 11),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.destination_entry.place(
            x=415, y=267, width=335, height=27
        )

        # ==============================
        # PICKUP DATE
        # ==============================

        date_label = tk.Label(
            self,
            text="Pickup Date (DD/MM/YYYY)",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        date_label.place(x=50, y=300)

        self.date_entry = tk.Entry(
            self,
            font=("Arial", 11),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.date_entry.place(
            x=50, y=322, width=335, height=27
        )

        # ==============================
        # PICKUP TIME
        # ==============================

        time_label = tk.Label(
            self,
            text="Pickup Time (HH:MM - 24 Hour)",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        time_label.place(x=415, y=300)

        self.time_entry = tk.Entry(
            self,
            font=("Arial", 11),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )

        self.time_entry.place(
            x=415, y=322, width=335, height=27
        )

        # ==============================
        # AUTOMATIC FARE CALCULATOR
        # ==============================

        fare_frame = tk.Frame(
            self,
            bg=GREY,
            highlightbackground=BLACK,
            highlightthickness=1
        )

        fare_frame.place(
            x=50, y=360, width=700, height=125
        )

        fare_title = tk.Label(
            fare_frame,
            text="AUTOMATIC FARE CALCULATOR",
            font=("Arial", 12, "bold"),
            bg=BLACK,
            fg=YELLOW
        )

        fare_title.place(
            x=0, y=0, width=698, height=27
        )

        # Driving distance

        distance_label = tk.Label(
            fare_frame,
            text="Driving Distance:",
            font=("Arial", 10, "bold"),
            bg=GREY,
            fg=BLACK
        )

        distance_label.place(x=15, y=36)

        distance_value = tk.Label(
            fare_frame,
            textvariable=self.distance_var,
            font=("Arial", 10),
            bg=GREY,
            fg=BLACK
        )

        distance_value.place(x=150, y=36)

        # Base fare

        base_fare_label = tk.Label(
            fare_frame,
            text="Base Fare:",
            font=("Arial", 10, "bold"),
            bg=GREY,
            fg=BLACK
        )

        base_fare_label.place(x=15, y=60)

        base_fare_value = tk.Label(
            fare_frame,
            textvariable=self.base_fare_var,
            font=("Arial", 10),
            bg=GREY,
            fg=BLACK
        )

        base_fare_value.place(x=150, y=60)

        # Distance charge

        distance_charge_label = tk.Label(
            fare_frame,
            text="Distance Charge:",
            font=("Arial", 10, "bold"),
            bg=GREY,
            fg=BLACK
        )

        distance_charge_label.place(x=15, y=84)

        distance_charge_value = tk.Label(
            fare_frame,
            textvariable=self.distance_charge_var,
            font=("Arial", 10),
            bg=GREY,
            fg=BLACK
        )

        distance_charge_value.place(x=150, y=84)

        # Rate per kilometre

        rate_label = tk.Label(
            fare_frame,
            text="Rate: TT$3.00 per km",
            font=("Arial", 10),
            bg=GREY,
            fg=BLACK
        )

        rate_label.place(x=290, y=36)

        # Total fare

        total_fare_label = tk.Label(
            fare_frame,
            text="TOTAL FARE",
            font=("Arial", 12, "bold"),
            bg=GREY,
            fg=BLACK
        )

        total_fare_label.place(x=495, y=33)

        total_fare_value = tk.Label(
            fare_frame,
            textvariable=self.total_fare_var,
            font=("Arial", 21, "bold"),
            bg=GREY,
            fg=GREEN
        )

        total_fare_value.place(x=490, y=57)

        # Calculate fare button

        self.calculate_button = tk.Button(
            fare_frame,
            text="Calculate Fare",
            font=("Arial", 10, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.calculate_fare
        )

        self.calculate_button.place(
            x=290, y=62, width=170, height=35
        )

        # Map data attribution

        attribution = tk.Label(
            fare_frame,
            text="© OpenStreetMap contributors | Routing: OSRM",
            font=("Arial", 8),
            bg=GREY,
            fg=BLACK
        )

        attribution.place(x=15, y=104)

        # ==============================
        # CONFIRM BOOKING BUTTON
        # ==============================

        self.confirm_button = tk.Button(
            self,
            text="Confirm Booking",
            font=("Arial", 12, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            disabledforeground="#777777",
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            state="disabled",
            command=self.confirm_booking
        )

        self.confirm_button.place(
            x=50, y=495, width=335, height=40
        )

        # ==============================
        # BACK TO DASHBOARD BUTTON
        # ==============================

        back_button = tk.Button(
            self,
            text="← Back to Dashboard",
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
            x=415, y=495, width=335, height=40
        )

        # ==============================
        # FOOTER
        # ==============================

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
            relx=0.5, rely=0.5, anchor="center"
        )

        # ==============================
        # MONITOR LOCATION CHANGES
        # ==============================

        self.location_var.trace_add(
            "write",
            self.reset_fare
        )

        self.destination_var.trace_add(
            "write",
            self.reset_fare
        )

    # ==============================
    # RESET CALCULATED FARE
    # ==============================

    def reset_fare(self, *args):

        self.fare_details = None

        self.distance_var.set("-- km")
        self.base_fare_var.set("TT$15.00")
        self.distance_charge_var.set("TT$0.00")
        self.total_fare_var.set("TT$0.00")

        self.confirm_button.config(
            state="disabled"
        )

    # ==============================
    # CALCULATE AUTOMATIC FARE
    # ==============================

    def calculate_fare(self):

        location = self.location_entry.get().strip()
        destination = self.destination_entry.get().strip()

        self.reset_fare()

        if not location:

            messagebox.showerror(
                "Fare Error",
                "Please enter your pickup location."
            )

            return

        if not destination:

            messagebox.showerror(
                "Fare Error",
                "Please enter your destination."
            )

            return

        if location.lower() == destination.lower():

            messagebox.showerror(
                "Fare Error",
                "Pickup location and destination "
                "cannot be the same."
            )

            return

        # Display calculation status

        self.calculate_button.config(
            text="Calculating...",
            state="disabled"
        )

        self.update_idletasks()

        try:

            success, result = (
                self.booking_controller.calculate_booking_fare(
                    location,
                    destination
                )
            )

            if not success:

                messagebox.showerror(
                    "Fare Calculation Error",
                    result
                )

                return

            # Retrieve calculated information

            distance_km = result["distanceKM"]
            base_fare = result["baseFare"]
            distance_charge = result["distanceCharge"]
            total_fare = result["totalFare"]

            # Store calculated fare information

            self.fare_details = result

            # Update fare calculator display

            self.distance_var.set(
                f"{distance_km:.3f} km"
            )

            self.base_fare_var.set(
                f"TT${base_fare:.2f}"
            )

            self.distance_charge_var.set(
                f"TT${distance_charge:.2f}"
            )

            self.total_fare_var.set(
                f"TT${total_fare:.2f}"
            )

            # Enable booking confirmation

            self.confirm_button.config(
                state="normal"
            )

        except Exception as error:

            self.reset_fare()

            messagebox.showerror(
                "Fare Calculation Error",
                f"Unable to calculate fare.\n\n{error}"
            )

        finally:

            self.calculate_button.config(
                text="Calculate Fare",
                state="normal"
            )

    # ==============================
    # CONFIRM BOOKING METHOD
    # ==============================

    def confirm_booking(self):

        # Retrieve journey information

        location = self.location_entry.get().strip()
        destination = self.destination_entry.get().strip()
        pickup_date = self.date_entry.get().strip()
        pickup_time = self.time_entry.get().strip()

        # Ensure a fare has been calculated

        if self.fare_details is None:

            messagebox.showerror(
                "Booking Error",
                "Please calculate your fare before "
                "confirming your booking."
            )

            return

        # Validate booking information

        valid, result = (
            self.booking_controller.validate_booking(
                location,
                destination,
                pickup_date,
                pickup_time
            )
        )

        if not valid:

            messagebox.showerror(
                "Booking Error",
                result
            )

            return

        # Ensure calculated fare matches locations

        if (
            self.fare_details["pickupLocation"] != location
            or self.fare_details["destination"] != destination
        ):

            self.reset_fare()

            messagebox.showerror(
                "Booking Error",
                "Your journey details have changed.\n\n"
                "Please calculate your fare again."
            )

            return

        # Retrieve fare information

        distance_km = self.fare_details["distanceKM"]
        total_fare = self.fare_details["totalFare"]

        # Request customer confirmation

        confirmed = messagebox.askyesno(
            "Confirm Booking",
            f"Please confirm your journey details.\n\n"
            f"Pickup Location: {location}\n"
            f"Destination: {destination}\n"
            f"Pickup Date: {pickup_date}\n"
            f"Pickup Time: {pickup_time}\n\n"
            f"Driving Distance: {distance_km:.3f} km\n"
            f"Total Fare: TT${total_fare:.2f}\n\n"
            f"Would you like to confirm this booking?"
        )

        if not confirmed:

            return

        # Prevent duplicate booking submissions

        self.confirm_button.config(
            state="disabled"
        )

        # Create booking through the Booking Controller

        success, result = (
            self.booking_controller.create_booking(
                self.customer_id,
                location,
                destination,
                pickup_date,
                pickup_time,
                self.fare_details
            )
        )

        # Display booking result

        if success:

            messagebox.showinfo(
                "Booking Successful",
                f"Your taxi has been successfully booked!\n\n"
                f"Booking ID: {result}\n"
                f"Pickup Location: {location}\n"
                f"Destination: {destination}\n"
                f"Pickup Date: {pickup_date}\n"
                f"Pickup Time: {pickup_time}\n\n"
                f"Driving Distance: {distance_km:.3f} km\n"
                f"Total Fare: TT${total_fare:.2f}\n\n"
                f"Status: Pending"
            )

            self.go_back()

        else:

            messagebox.showerror(
                "Booking Error",
                result
            )

            self.confirm_button.config(
                state="normal"
            )

    # ==============================
    # NAVIGATION METHOD
    # ==============================

    def go_back(self):

        from customer.customerDashboard import (
            CustomerDashboardPage
        )

        self.controller.show_page(
            CustomerDashboardPage
        )