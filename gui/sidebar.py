import ttkbootstrap as ttk

from config import APP_NAME, APP_VERSION


class Sidebar(ttk.Frame):

    def __init__(self, parent, callback):
        super().__init__(parent, width=370, padding=15)

        self.callback = callback
        self.selected_button = None

        self.pack_propagate(False)

        self.create_widgets()

    def create_widgets(self):

        ttk.Label(
            self,
            text="⚙",
            font=("Segoe UI Emoji", 34)
        ).pack(pady=(10, 0))

        ttk.Label(
            self,
            text=APP_NAME,
            font=("Segoe UI", 17, "bold"),
            justify="center",
            anchor="center"
        ).pack(fill="x")

        ttk.Label(
            self,
            text=f"Version {APP_VERSION}",
            bootstyle="secondary",
            font=("Segoe UI", 10)
        ).pack(pady=(0, 25))

        menu_items = [
            ("🏠 Dashboard", "dashboard"),
            ("📂 File Organizer", "organizer"),
            ("📦 ZIP Manager", "zip"),
            ("🔍 Regex Extractor", "regex"),
            ("🌐 Web Scraper", "scraper"),
            ("📜 Activity", "activity"),
            ("⚙ Settings", "settings"),
            ("ℹ About", "about")
        ]

        self.buttons = {}

        for text, page in menu_items:

            btn = ttk.Button(
                self,
                text=text,
                bootstyle="secondary-outline",
                command=lambda p=page: self.select_page(p)
            )

            btn.pack(
                fill="x",
                pady=5,
                ipady=8
            )

            self.buttons[page] = btn

        ttk.Separator(self).pack(
            fill="x",
            pady=20
        )

        ttk.Label(
            self,
            text="InternGrow Project",
            bootstyle="secondary",
            font=("Segoe UI", 10)
        ).pack(side="bottom", pady=(0, 5))

    def select_page(self, page):

        if self.selected_button:
            self.selected_button.configure(
                bootstyle="secondary-outline"
            )

        self.selected_button = self.buttons[page]

        self.selected_button.configure(
            bootstyle="primary"
        )

        self.callback(page)