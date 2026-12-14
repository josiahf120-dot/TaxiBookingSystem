class NavigationController:

    def __init__(self, window):

        self.window = window
        self.current_page = None

        # Store logged-in customer information

        self.current_customer = None

        # Store logged-in administrator information

        self.current_administrator = None

        # Store logged-in driver information

        self.current_driver = None

    # ==============================
    # PAGE NAVIGATION
    # ==============================

    def show_page(self, page):

        if self.current_page is not None:
            self.current_page.destroy()

        self.current_page = page(
            self.window,
            self
        )

        self.current_page.pack(
            fill="both",
            expand=True
        )