
import tkinter as tk
from tkinter import messagebox
from bookingController import BookingController


# Colour palette
YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"
GREY = "#EEEEEE"


class CustomerBookingPage(tk.Frame):

    def __init__(self, window, controller):
        super().__init__(window, bg=WHITE)

        self.controller = controller
        self.booking_controller = BookingController()

        # Retrieve logged-in customer information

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
        header.place(x=0, y=0, width=800, height=150)

        taxi_icon = tk.Label(
            header,
            text="🚕",
            font=("Segoe UI Emoji", 32),
            bg=BLACK,
            fg=YELLOW
        )
        taxi_icon.place(relx=0.5, y=5, anchor="n")

        title = tk.Label(
            header,
            text="BOOK A TAXI",
            font=("Arial", 28, "bold"),
            bg=BLACK,
            fg=YELLOW
        )
        title.place(relx=0.5, y=60, anchor="n")

        subtitle = tk.Label(
            header,
            text="Enter your journey details below.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )
        subtitle.place(relx=0.5, y=110, anchor="n")

        # Yellow separator

        separator = tk.Frame(self, bg=YELLOW)
        separator.place(x=0, y=150, width=800, height=5)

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
        first_name_label.place(x=100, y=165)

        self.first_name_entry = tk.Entry(
            self,
            font=("Arial", 12),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.first_name_entry.place(
            x=100, y=190, width=285, height=30
        )

        self.first_name_entry.insert(0, first_name)
        self.first_name_entry.config(state="readonly")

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
        last_name_label.place(x=415, y=165)

        self.last_name_entry = tk.Entry(
            self,
            font=("Arial", 12),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.last_name_entry.place(
            x=415, y=190, width=285, height=30
        )

        self.last_name_entry.insert(0, last_name)
        self.last_name_entry.config(state="readonly")

        # ==============================
        # CUSTOMER ID
        # ==============================

        customer_id_label = tk.Label(
            self,
            text="Customer ID",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        customer_id_label.place(x=100, y=230)

        self.customer_id_entry = tk.Entry(
            self,
            font=("Arial", 12),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.customer_id_entry.place(
            x=100, y=255, width=285, height=30
        )

        self.customer_id_entry.insert(0, customer_id)
        self.customer_id_entry.config(state="readonly")

       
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
        phone_label.place(x=415, y=230)

        self.phone_entry = tk.Entry(
            self,
            font=("Arial", 12),
            readonlybackground=GREY,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.phone_entry.place(
            x=415, y=255, width=285, height=30
        )

        self.phone_entry.insert(0, phone)
        self.phone_entry.config(state="readonly")


        # ==============================
        # PICKUP LOCATION
        # ==============================

        location_label = tk.Label(
            self,
            text="Pickup Location",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        location_label.place(x=100, y=295)

        self.location_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.location_entry.place(
            x=100, y=320, width=600, height=30
        )

        # ==============================
        # DESTINATION
        # ==============================

        destination_label = tk.Label(
            self,
            text="Destination",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        destination_label.place(x=100, y=360)

        self.destination_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.destination_entry.place(
            x=100, y=385, width=600, height=30
        )

        # ==============================
        # PICKUP DATE
        # ==============================

        date_label = tk.Label(
            self,
            text="Pickup Date (DD/MM/YYYY)",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        date_label.place(x=100, y=425)

        self.date_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.date_entry.place(
            x=100, y=450, width=285, height=30
        )

        # ==============================
        # PICKUP TIME
        # ==============================

        time_label = tk.Label(
            self,
            text="Pickup Time (HH:MM - 24 Hour)",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )
        time_label.place(x=415, y=425)

        self.time_entry = tk.Entry(
            self,
            font=("Arial", 12),
            bg=WHITE,
            fg=BLACK,
            relief="solid",
            borderwidth=1
        )
        self.time_entry.place(
            x=415, y=450, width=285, height=30
        )

        # ==============================
        # CONFIRM BOOKING BUTTON
        # ==============================

        confirm_button = tk.Button(
            self,
            text="Confirm Booking",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.confirm_booking
        )
        confirm_button.place(
            x=100, y=490, width=600, height=35
        )

        # ==============================
        # BACK TO DASHBOARD BUTTON
        # ==============================

        back_button = tk.Button(
            self,
            text="← Back to Dashboard",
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
            x=275, y=525, width=250, height=25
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
    # CONFIRM BOOKING METHOD
    # ==============================

    def confirm_booking(self):

        # Retrieve journey information

        location = self.location_entry.get()
        destination = self.destination_entry.get()
        pickup_date = self.date_entry.get()
        pickup_time = self.time_entry.get()

        # Create booking through the Booking Controller

        success, result = (
            self.booking_controller.create_booking(
                self.customer_id,
                location,
                destination,
                pickup_date,
                pickup_time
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
                f"Pickup Time: {pickup_time}\n"
                f"Status: Pending"
            )

            self.go_back()

        else:

            messagebox.showerror(
                "Booking Error",
                result
            )


    # ==============================
    # NAVIGATION METHOD
    # ==============================

    def go_back(self):

        from customer.customerDashboard import CustomerDashboardPage

        self.controller.show_page(
            CustomerDashboardPage
        )
