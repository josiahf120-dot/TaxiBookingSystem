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


class AdministratorManageVehiclesPage(tk.Frame):

    def __init__(self, window, controller):

        super().__init__(window, bg=WHITE)

        self.controller = controller

        self.administrator_controller = (
            AdministratorController()
        )

        self.vehicles = {}
        self.drivers = {}

        self.selected_vehicle_id = None

        # ==============================
        # HEADER
        # ==============================

        header = tk.Frame(self, bg=BLACK)

        header.place(
            x=0, y=0,
            width=800, height=150
        )

        vehicle_icon = tk.Label(
            header,
            text="🚕",
            font=("Segoe UI Emoji", 30),
            bg=BLACK,
            fg=YELLOW
        )

        vehicle_icon.place(
            relx=0.5, y=5,
            anchor="n"
        )

        title = tk.Label(
            header,
            text="MANAGE VEHICLES",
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
            text="Register, assign and manage vehicles.",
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
        # REGISTERED VEHICLES TITLE
        # ==============================

        table_title = tk.Label(
            self,
            text="Registered Vehicles",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        table_title.place(
            x=50, y=165
        )

        self.total_vehicles_label = tk.Label(
            self,
            text="Total Vehicles: 0",
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        self.total_vehicles_label.place(
            x=750, y=165,
            anchor="ne"
        )

        # ==============================
        # TABLE STYLE
        # ==============================

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Vehicles.Treeview",
            background=WHITE,
            foreground=BLACK,
            fieldbackground=WHITE,
            rowheight=25,
            font=("Arial", 10)
        )

        style.configure(
            "Vehicles.Treeview.Heading",
            background=YELLOW,
            foreground=BLACK,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Vehicles.Treeview",
            background=[("selected", YELLOW)],
            foreground=[("selected", BLACK)]
        )

        # ==============================
        # VEHICLES TABLE
        # ==============================

        table_frame = tk.Frame(
            self,
            bg=WHITE
        )

        table_frame.place(
            x=50, y=195,
            width=700, height=145
        )

        columns = (
            "vehicle_id",
            "make",
            "model",
            "colour",
            "status",
            "driver_id"
        )

        self.vehicles_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            style="Vehicles.Treeview"
        )

        headings = [
            ("vehicle_id", "Vehicle ID", 90),
            ("make", "Make", 110),
            ("model", "Model", 120),
            ("colour", "Colour", 90),
            ("status", "Status", 125),
            ("driver_id", "Driver ID", 145)
        ]

        for column, heading, width in headings:

            self.vehicles_table.heading(
                column,
                text=heading
            )

            self.vehicles_table.column(
                column,
                width=width,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.vehicles_table.yview
        )

        self.vehicles_table.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.vehicles_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.vehicles_table.bind(
            "<<TreeviewSelect>>",
            self.display_vehicle_details
        )

        # ==============================
        # VEHICLE INFORMATION SECTION
        # ==============================

        information_frame = tk.LabelFrame(
            self,
            text="Vehicle Information",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        information_frame.place(
            x=50, y=350,
            width=700, height=90
        )

        self.entries = {}

        fields = [
            ("vehicle_id", "Vehicle ID", 10, 2),
            ("make", "Make", 240, 2),
            ("model", "Model", 470, 2),
            ("colour", "Colour", 10, 35)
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

        # Vehicle ID cannot be manually edited

        self.entries["vehicle_id"].insert(
            0,
            "Automatically generated"
        )

        self.entries["vehicle_id"].configure(
            state="readonly",
            readonlybackground=GREY
        )

        # ==============================
        # VEHICLE STATUS DROPDOWN
        # ==============================

        status_label = tk.Label(
            information_frame,
            text="Vehicle Status",
            font=("Arial", 9, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        status_label.place(
            x=240, y=35
        )

        self.status_selection = ttk.Combobox(
            information_frame,
            font=("Arial", 10),
            state="readonly",
            values=(
                "Available",
                "Assigned",
                "Maintenance"
            )
        )

        self.status_selection.place(
            x=240, y=50,
            width=210, height=20
        )

        self.status_selection.set(
            "Available"
        )

        self.status_selection.bind(
            "<<ComboboxSelected>>",
            self.status_changed
        )

        # ==============================
        # ASSIGNED DRIVER DROPDOWN
        # ==============================

        driver_label = tk.Label(
            information_frame,
            text="Assigned Driver",
            font=("Arial", 9, "bold"),
            bg=WHITE,
            fg=BLACK
        )

        driver_label.place(
            x=470, y=35
        )

        self.driver_selection = ttk.Combobox(
            information_frame,
            font=("Arial", 10),
            state="readonly"
        )

        self.driver_selection.place(
            x=470, y=50,
            width=210, height=20
        )

        self.driver_selection.set(
            "Not Assigned"
        )

        self.driver_selection.bind(
            "<<ComboboxSelected>>",
            self.driver_changed
        )

        # ==============================
        # REGISTER VEHICLE BUTTON
        # ==============================

        register_button = tk.Button(
            self,
            text="Register Vehicle",
            font=("Arial", 11, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.register_vehicle
        )

        register_button.place(
            x=50, y=450,
            width=220, height=35
        )

        # ==============================
        # UPDATE VEHICLE BUTTON
        # ==============================

        update_button = tk.Button(
            self,
            text="Update Vehicle",
            font=("Arial", 11, "bold"),
            bg=YELLOW,
            fg=BLACK,
            activebackground=BLACK,
            activeforeground=YELLOW,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.update_vehicle
        )

        update_button.place(
            x=290, y=450,
            width=220, height=35
        )

        # ==============================
        # REMOVE VEHICLE BUTTON
        # ==============================

        remove_button = tk.Button(
            self,
            text="Remove Vehicle",
            font=("Arial", 11, "bold"),
            bg=RED,
            fg=WHITE,
            activebackground=BLACK,
            activeforeground=WHITE,
            cursor="hand2",
            relief="flat",
            borderwidth=0,
            command=self.remove_vehicle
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

        # Load vehicles and registered drivers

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
    # LOAD REGISTERED VEHICLES
    # ==============================

    def load_vehicles(self):

        for item in self.vehicles_table.get_children():

            self.vehicles_table.delete(item)

        self.vehicles.clear()

        self.total_vehicles_label.configure(
            text="Total Vehicles: 0"
        )

        success, result = (
            self.administrator_controller.get_all_vehicles()
        )

        if not success:

            messagebox.showerror(
                "Database Error",
                result
            )

            return

        for vehicle in result:

            (
                vehicle_id,
                make,
                model,
                colour,
                status,
                driver_id
            ) = vehicle

            self.vehicles[vehicle_id] = vehicle

            self.vehicles_table.insert(
                "",
                "end",
                iid=vehicle_id,
                values=(
                    vehicle_id,
                    make,
                    model,
                    colour,
                    status,
                    driver_id if driver_id else "Not Assigned"
                )
            )

        self.total_vehicles_label.configure(
            text=f"Total Vehicles: {len(result)}"
        )

    # ==============================
    # LOAD REGISTERED DRIVERS
    # ==============================

    def load_drivers(self):

        self.drivers.clear()

        self.drivers["Not Assigned"] = None

        self.driver_selection.configure(
            values=("Not Assigned",)
        )

        self.driver_selection.set(
            "Not Assigned"
        )

        success, result = (
            self.administrator_controller.get_registered_drivers()
        )

        if not success:

            messagebox.showerror(
                "Database Error",
                result
            )

            return

        for driver in result:

            driver_id, first_name, last_name = driver

            display_name = (
                f"{driver_id} - "
                f"{first_name} {last_name}"
            )

            self.drivers[display_name] = driver_id

        self.driver_selection.configure(
            values=list(self.drivers.keys())
        )

    # ==============================
    # DISPLAY SELECTED VEHICLE
    # ==============================

    def display_vehicle_details(self, event=None):

        selection = self.vehicles_table.selection()

        if not selection:

            return

        vehicle_id = selection[0]

        vehicle = self.vehicles.get(vehicle_id)

        if vehicle is None:

            return

        self.selected_vehicle_id = vehicle_id

        (
            vehicle_id,
            make,
            model,
            colour,
            status,
            driver_id
        ) = vehicle

        vehicle_information = {
            "vehicle_id": vehicle_id,
            "make": make,
            "model": model,
            "colour": colour
        }

        for field_name, value in vehicle_information.items():

            entry = self.entries[field_name]

            entry.configure(state="normal")

            entry.delete(0, tk.END)

            entry.insert(0, value)

            if field_name == "vehicle_id":

                entry.configure(
                    state="readonly"
                )

        self.status_selection.set(status)

        self.driver_selection.set(
            "Not Assigned"
        )

        for display_name, registered_driver_id in (
            self.drivers.items()
        ):

            if registered_driver_id == driver_id:

                self.driver_selection.set(
                    display_name
                )

                break

    # ==============================
    # DRIVER SELECTION CHANGED
    # ==============================

    def driver_changed(self, event=None):

        selected_driver = self.driver_selection.get()

        current_status = self.status_selection.get()

        if selected_driver == "Not Assigned":

            if current_status == "Assigned":

                self.status_selection.set(
                    "Available"
                )

        else:

            if current_status == "Maintenance":

                messagebox.showwarning(
                    "Vehicle Unavailable",
                    "A vehicle under maintenance "
                    "cannot be assigned to a driver."
                )

                self.driver_selection.set(
                    "Not Assigned"
                )

                return

            self.status_selection.set(
                "Assigned"
            )

    # ==============================
    # VEHICLE STATUS CHANGED
    # ==============================

    def status_changed(self, event=None):

        status = self.status_selection.get()

        selected_driver = self.driver_selection.get()

        if status == "Assigned":

            if selected_driver == "Not Assigned":

                messagebox.showwarning(
                    "Driver Required",
                    "Please select a driver "
                    "to assign this vehicle."
                )

                self.status_selection.set(
                    "Available"
                )

        elif status in ("Available", "Maintenance"):

            if selected_driver != "Not Assigned":

                confirm = messagebox.askyesno(
                    "Unassign Driver",
                    "Changing this status will unassign "
                    "the current driver when saved.\n\n"
                    "Do you want to continue?"
                )

                if confirm:

                    self.driver_selection.set(
                        "Not Assigned"
                    )

                else:

                    self.status_selection.set(
                        "Assigned"
                    )

    # ==============================
    # RETRIEVE VEHICLE INFORMATION
    # ==============================

    def get_vehicle_information(self):

        make = self.entries["make"].get()

        model = self.entries["model"].get()

        colour = self.entries["colour"].get()

        status = self.status_selection.get()

        selected_driver = self.driver_selection.get()

        driver_id = self.drivers.get(
            selected_driver
        )

        return (
            make,
            model,
            colour,
            status,
            driver_id
        )

    # ==============================
    # REGISTER VEHICLE
    # ==============================

    def register_vehicle(self):

        if not self.check_administrator():

            return

        if self.selected_vehicle_id is not None:

            messagebox.showwarning(
                "Vehicle Selected",
                "Click Refresh before registering "
                "a new vehicle."
            )

            return

        vehicle_information = (
            self.get_vehicle_information()
        )

        success, result = (
            self.administrator_controller.register_vehicle(
                *vehicle_information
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
    # UPDATE VEHICLE
    # ==============================

    def update_vehicle(self):

        if not self.check_administrator():

            return

        if self.selected_vehicle_id is None:

            messagebox.showwarning(
                "No Vehicle Selected",
                "Please select a vehicle to update."
            )

            return

        confirm = messagebox.askyesno(
            "Update Vehicle",
            f"Are you sure you want to update "
            f"vehicle {self.selected_vehicle_id}?"
        )

        if not confirm:

            return

        vehicle_information = (
            self.get_vehicle_information()
        )

        success, result = (
            self.administrator_controller.update_vehicle(
                self.selected_vehicle_id,
                *vehicle_information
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
    # REMOVE VEHICLE
    # ==============================

    def remove_vehicle(self):

        if not self.check_administrator():

            return

        if self.selected_vehicle_id is None:

            messagebox.showwarning(
                "No Vehicle Selected",
                "Please select a vehicle to remove."
            )

            return

        confirm = messagebox.askyesno(
            "Remove Vehicle",
            f"Are you sure you want to remove "
            f"vehicle {self.selected_vehicle_id}?\n\n"
            "This action cannot be undone."
        )

        if not confirm:

            return

        success, result = (
            self.administrator_controller.remove_vehicle(
                self.selected_vehicle_id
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

        self.selected_vehicle_id = None

        for field_name, entry in self.entries.items():

            entry.configure(
                state="normal"
            )

            entry.delete(0, tk.END)

            if field_name == "vehicle_id":

                entry.insert(
                    0,
                    "Automatically generated"
                )

                entry.configure(
                    state="readonly"
                )

        self.status_selection.set(
            "Available"
        )

        self.driver_selection.set(
            "Not Assigned"
        )

        for item in self.vehicles_table.selection():

            self.vehicles_table.selection_remove(
                item
            )

    # ==============================
    # REFRESH PAGE
    # ==============================

    def refresh_page(self):

        if not self.check_administrator():

            return

        self.reset_fields()

        self.load_drivers()

        self.load_vehicles()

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