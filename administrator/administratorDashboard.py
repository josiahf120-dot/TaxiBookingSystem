import tkinter as tk
from tkinter import messagebox


# ==============================
# COLOUR SETTINGS
# ==============================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"


class AdministratorDashboardPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        # Retrieve logged-in administrator
        administrator_id, first_name, last_name = (
            self.controller.current_administrator
        )

        # ==============================
        # HEADER
        # ==============================

        header = tk.Frame(self, bg=BLACK)

        header.place(
            x=0, y=0,
            width=800, height=180
        )

        administrator_icon = tk.Label(
            header,
            text="🛡️",
            font=("Segoe UI Emoji", 36),
            bg=BLACK,
            fg=YELLOW
        )

        administrator_icon.place(
            relx=0.5, y=5,
            anchor="n"
        )

        title = tk.Label(
            header,
            text="ADMINISTRATOR DASHBOARD",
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
            text=f"Administrator ID: {administrator_id}",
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
            relx=0.5, y=200,
            anchor="n"
        )

        # ==============================
        # VIEW ALL BOOKINGS BUTTON
        # ==============================

        view_bookings_button = tk.Button(
            self,
            text="View All Bookings",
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
            x=200, y=235,
            width=400, height=45
        )

        # ==============================
        # ASSIGN DRIVERS BUTTON
        # ==============================

        assign_drivers_button = tk.Button(
            self,
            text="Assign Drivers",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.assign_drivers
        )

        assign_drivers_button.place(
            x=200, y=295,
            width=400, height=45
        )

        # ==============================
        # MANAGE DRIVERS BUTTON
        # ==============================

        manage_drivers_button = tk.Button(
            self,
            text="Manage Drivers",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.manage_drivers
        )

        manage_drivers_button.place(
            x=200, y=355,
            width=400, height=45
        )

        # ==============================
        # MANAGE VEHICLES BUTTON
        # ==============================

        manage_vehicles_button = tk.Button(
            self,
            text="Manage Vehicles",
            font=("Arial", 14, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.manage_vehicles
        )

        manage_vehicles_button.place(
            x=200, y=415,
            width=400, height=45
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
            x=200, y=475,
            width=400, height=45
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
    # VIEW ALL BOOKINGS
    # ==============================

    def view_bookings(self):

        from administrator.administratorViewBookings import (
            AdministratorViewBookingsPage
        )

        self.controller.show_page(
            AdministratorViewBookingsPage
        )

    # ==============================
    # ASSIGN DRIVERS
    # ==============================

    def assign_drivers(self):

        from administrator.administratorAssignDrivers import (
            AdministratorAssignDriversPage
        )

        self.controller.show_page(
            AdministratorAssignDriversPage
        )

    # ==============================
    # MANAGE DRIVERS
    # ==============================

    def manage_drivers(self):

        from administrator.administratorManageDrivers import (
            AdministratorManageDriversPage
        )

        self.controller.show_page(
            AdministratorManageDriversPage
        )

    # ==============================
    # MANAGE VEHICLES
    # ==============================

    def manage_vehicles(self):

        from administrator.administratorManageVehicles import (
            AdministratorManageVehiclesPage
        )

        self.controller.show_page(
            AdministratorManageVehiclesPage
        )

    # ==============================
    # ADMINISTRATOR LOGOUT
    # ==============================

    def logout(self):

        confirm = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if confirm:

            self.controller.current_administrator = None

            from administrator.administratorLogin import (
                AdministratorLoginPage
            )

            self.controller.show_page(
                AdministratorLoginPage
            )