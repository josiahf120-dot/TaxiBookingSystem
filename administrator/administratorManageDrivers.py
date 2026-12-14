import tkinter as tk
from tkinter import ttk, messagebox

from administrator.administratorController import (
    AdministratorController
)


# ==============================
# COLOUR SETTINGS
# ==============================

YELLOW = "#FFC107"
WHITE = "#FFFFFF"
BLACK = "#121212"
RED = "#B91C1C"
GREY = "#EEEEEE"


class AdministratorManageDriversPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        self.administrator_controller = (
            AdministratorController()
        )

        self.drivers = {}

        self.selected_driver_id = None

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
            text="👥",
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
            text="MANAGE DRIVERS",
            font=("Arial", 26, "bold"),
            bg=BLACK,
            fg=YELLOW
        )

        title.place(
            relx=0.5, y=60,
            anchor="n"
        )

        subtitle = tk.Label(
            header,
            text="Register and manage driver accounts.",
            font=("Arial", 12),
            bg=BLACK,
            fg=WHITE
        )

        subtitle.place(
            relx=0.5, y=110,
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
        # REGISTERED DRIVERS TITLE
        # ==============================

        table_title = tk.Label(
            self,
            text="Registered Drivers",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        table_title.place(
            x=50, y=165
        )

        self.total_drivers_label = tk.Label(
            self,
            text="Total Drivers: 0",
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        self.total_drivers_label.place(
            x=750, y=165,
            anchor="ne"
        )

        # ==============================
        # TABLE STYLE
        # ==============================

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Drivers.Treeview",
            background=WHITE,
            foreground=BLACK,
            fieldbackground=WHITE,
            rowheight=25,
            font=("Arial", 10)
        )

        style.configure(
            "Drivers.Treeview.Heading",
            background=YELLOW,
            foreground=BLACK,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Drivers.Treeview",
            background=[("selected", YELLOW)],
            foreground=[("selected", BLACK)]
        )

        # ==============================
        # DRIVERS TABLE
        # ==============================

        table_frame = tk.Frame(
            self,
            bg=WHITE
        )

        table_frame.place(
            x=50, y=195,
            width=700, height=115
        )

        columns = (
            "driver_id",
            "first_name",
            "last_name",
            "email"
        )

        self.drivers_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            style="Drivers.Treeview"
        )

        self.drivers_table.heading(
            "driver_id",
            text="Driver ID"
        )

        self.drivers_table.heading(
            "first_name",
            text="First Name"
        )

        self.drivers_table.heading(
            "last_name",
            text="Last Name"
        )

        self.drivers_table.heading(
            "email",
            text="Email Address"
        )

        self.drivers_table.column(
            "driver_id",
            width=100,
            anchor="center"
        )

        self.drivers_table.column(
            "first_name",
            width=150,
            anchor="center"
        )

        self.drivers_table.column(
            "last_name",
            width=150,
            anchor="center"
        )

        self.drivers_table.column(
            "email",
            width=280,
            anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.drivers_table.yview
        )

        self.drivers_table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.drivers_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.drivers_table.bind(
            "<<TreeviewSelect>>",
            self.display_driver_details
        )

        # ==============================
        # DRIVER INFORMATION SECTION
        # ==============================

        information_frame = tk.LabelFrame(
            self,
            text="Driver Information",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        information_frame.place(
            x=50, y=320,
            width=700, height=120
        )

        # Store all entry fields

        self.entries = {}

        fields = [
            ("driver_id", "Driver ID", 10, 5),
            ("first_name", "First Name", 240, 5),
            ("last_name", "Last Name", 470, 5),
            ("email", "Email Address", 10, 38),
            ("phone", "Phone Number", 240, 38),
            ("address", "Address", 470, 38),
            ("password", "Password", 10, 71)
        ]

        for field_name, label_text, x, y in fields:

            label = tk.Label(
                information_frame,
                text=label_text,
                font=("Arial", 9, "bold"),
                bg=WHITE,
                fg=BLACK
            )

            label.place(
                x=x, y=y
            )

            entry = tk.Entry(
                information_frame,
                font=("Arial", 10),
                bg=WHITE,
                fg=BLACK,
                relief="solid",
                borderwidth=1
            )

            entry.place(
                x=x, y=y + 15,
                width=210, height=18
            )

            self.entries[field_name] = entry

        # Driver ID cannot be manually edited

        self.entries["driver_id"].insert(
            0,
            "Automatically generated"
        )

        self.entries["driver_id"].configure(
            state="readonly",
            readonlybackground=GREY
        )

        # ==============================
        # REGISTER DRIVER BUTTON
        # ==============================

        register_button = tk.Button(
            self,
            text="Register Driver",
            font=("Arial", 11, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.register_driver
        )

        register_button.place(
            x=50, y=450,
            width=220, height=35
        )

        # ==============================
        # UPDATE DRIVER BUTTON
        # ==============================

        update_button = tk.Button(
            self,
            text="Update Driver",
            font=("Arial", 11, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.update_driver
        )

        update_button.place(
            x=290, y=450,
            width=220, height=35
        )

        # ==============================
        # REMOVE DRIVER BUTTON
        # ==============================

        remove_button = tk.Button(
            self,
            text="Remove Driver",
            font=("Arial", 11, "bold"),
            bg=RED,
            fg=WHITE,
            activebackground=BLACK,
            activeforeground=WHITE,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.remove_driver
        )

        remove_button.place(
            x=530, y=450,
            width=220, height=35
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
            command=self.refresh_page
        )

        refresh_button.place(
            x=50, y=495,
            width=340, height=40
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
            x=410, y=495,
            width=340, height=40
        )

        # ==============================
        # FOOTER
        # ==============================

        footer = tk.Frame(
            self,
            bg=BLACK
        )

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

        # Load registered drivers

        self.refresh_page()

    # ==============================
    # CHECK ADMINISTRATOR LOGIN
    # ==============================

    def check_administrator(self):

        if self.controller.current_administrator is None:

            messagebox.showerror(
                "Access Denied",
                "Administrator login is required."
            )

            return False

        return True

    # ==============================
    # LOAD REGISTERED DRIVERS
    # ==============================

    def load_drivers(self):

        for item in self.drivers_table.get_children():

            self.drivers_table.delete(item)

        self.drivers.clear()

        self.total_drivers_label.configure(
            text="Total Drivers: 0"
        )

        success, result = (
            self.administrator_controller.get_all_drivers()
        )

        if not success:

            messagebox.showerror(
                "Database Error",
                result
            )

            return

        for driver in result:

            (
                driver_id,
                first_name,
                last_name,
                email,
                phone,
                address,
                password
            ) = driver

            self.drivers[driver_id] = driver

            self.drivers_table.insert(
                "",
                "end",
                iid=driver_id,
                values=(
                    driver_id,
                    first_name,
                    last_name,
                    email
                )
            )

        self.total_drivers_label.configure(
            text=f"Total Drivers: {len(result)}"
        )

    # ==============================
    # DISPLAY SELECTED DRIVER
    # ==============================

    def display_driver_details(self, event=None):

        selection = self.drivers_table.selection()

        if not selection:

            return

        driver_id = selection[0]

        driver = self.drivers.get(driver_id)

        if driver is None:

            return

        self.selected_driver_id = driver_id

        (
            driver_id,
            first_name,
            last_name,
            email,
            phone,
            address,
            password
        ) = driver

        driver_information = {
            "driver_id": driver_id,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone": phone,
            "address": address,
            "password": password
        }

        for field_name, value in driver_information.items():

            entry = self.entries[field_name]

            entry.configure(state="normal")

            entry.delete(0, tk.END)

            entry.insert(
                0,
                value if value is not None else ""
            )

            if field_name == "driver_id":

                entry.configure(state="readonly")

    # ==============================
    # RETRIEVE INPUT INFORMATION
    # ==============================

    def get_driver_information(self):

        first_name = self.entries["first_name"].get()

        last_name = self.entries["last_name"].get()

        email = self.entries["email"].get()

        phone = self.entries["phone"].get()

        address = self.entries["address"].get()

        password = self.entries["password"].get()

        return (
            first_name,
            last_name,
            email,
            phone,
            address,
            password
        )

    # ==============================
    # REGISTER DRIVER
    # ==============================

    def register_driver(self):

        if not self.check_administrator():

            return

        # Prevent accidental duplicate registration

        if self.selected_driver_id is not None:

            messagebox.showwarning(
                "Driver Selected",
                "Click Refresh before registering "
                "a new driver."
            )

            return

        driver_information = self.get_driver_information()

        success, result = (
            self.administrator_controller.register_driver(
                *driver_information
            )
        )

        if success:

            messagebox.showinfo(
                "Registration Successful",
                result
            )

            self.refresh_page()

        else:

            messagebox.showerror(
                "Registration Error",
                result
            )

    # ==============================
    # UPDATE DRIVER
    # ==============================

    def update_driver(self):

        if not self.check_administrator():

            return

        if self.selected_driver_id is None:

            messagebox.showwarning(
                "No Driver Selected",
                "Please select a driver to update."
            )

            return

        confirm = messagebox.askyesno(
            "Update Driver",
            f"Are you sure you want to update "
            f"driver {self.selected_driver_id}?"
        )

        if not confirm:

            return

        driver_information = self.get_driver_information()

        success, result = (
            self.administrator_controller.update_driver(
                self.selected_driver_id,
                *driver_information
            )
        )

        if success:

            messagebox.showinfo(
                "Update Successful",
                result
            )

            self.refresh_page()

        else:

            messagebox.showerror(
                "Update Error",
                result
            )

    # ==============================
    # REMOVE DRIVER
    # ==============================

    def remove_driver(self):

        if not self.check_administrator():

            return

        if self.selected_driver_id is None:

            messagebox.showwarning(
                "No Driver Selected",
                "Please select a driver to remove."
            )

            return

        confirm = messagebox.askyesno(
            "Remove Driver",
            f"Are you sure you want to remove "
            f"driver {self.selected_driver_id}?\n\n"
            "This action cannot be undone."
        )

        if not confirm:

            return

        success, result = (
            self.administrator_controller.remove_driver(
                self.selected_driver_id
            )
        )

        if success:

            messagebox.showinfo(
                "Removal Successful",
                result
            )

            self.refresh_page()

        else:

            messagebox.showerror(
                "Removal Error",
                result
            )

    # ==============================
    # RESET INPUT FIELDS
    # ==============================

    def reset_fields(self):

        self.selected_driver_id = None

        for field_name, entry in self.entries.items():

            entry.configure(state="normal")

            entry.delete(0, tk.END)

            if field_name == "driver_id":

                entry.insert(
                    0,
                    "Automatically generated"
                )

                entry.configure(
                    state="readonly"
                )

        for item in self.drivers_table.selection():

            self.drivers_table.selection_remove(item)

    # ==============================
    # REFRESH PAGE
    # ==============================

    def refresh_page(self):

        if not self.check_administrator():

            return

        self.reset_fields()

        self.load_drivers()

    # ==============================
    # BACK TO DASHBOARD
    # ==============================

    def go_back(self):

        from administrator.administratorDashboard import (
            AdministratorDashboardPage
        )

        self.controller.show_page(
            AdministratorDashboardPage
        )