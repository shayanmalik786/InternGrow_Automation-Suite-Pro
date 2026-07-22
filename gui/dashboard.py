import ttkbootstrap as ttk


class DashboardPage(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, padding=25)

        self.create_widgets()

    def create_widgets(self):

        ttk.Label(
            self,
            text="🏠 Dashboard",
            font=("Segoe UI", 30, "bold")
        ).pack(anchor="w")

        ttk.Label(
            self,
            text="Manage files, archives, regex extraction and web scraping from one place.",
            bootstyle="secondary",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(0, 25))

        stats = ttk.Frame(self)
        stats.pack(fill="x", pady=(0, 30))

        self.create_stat_card(stats, "📂", "Modules", "7")
        self.create_stat_card(stats, "⚡", "Status", "Ready")
        self.create_stat_card(stats, "📜", "Logs", "Enabled")
        self.create_stat_card(stats, "⚙", "Version", "1.0")

        ttk.Label(
            self,
            text="Available Modules",
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", pady=(5, 15))

        modules = ttk.Frame(self)
        modules.pack(fill="both", expand=True)

        module_data = [

            (
                "📂 File Organizer",
                "Automatically organize files into categorized folders."
            ),

            (
                "📦 ZIP Manager",
                "Compress folders into ZIP files and extract archives."
            ),

            (
                "🔍 Regex Extractor",
                "Extract emails, URLs, phone numbers and custom patterns."
            ),

            (
                "🌐 Web Scraper",
                "Collect webpage titles, headings, links and images."
            ),

            (
                "📜 Activity Logger",
                "Track every important activity performed inside the application."
            ),

            (
                "⚙ Settings",
                "Customize application preferences and appearance."
            )

        ]

        for index, (title, description) in enumerate(module_data):

            row = index // 3
            column = index % 3

            card = ttk.Labelframe(
                modules,
                text=title,
                padding=18
            )

            card.grid(
                row=row,
                column=column,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            modules.columnconfigure(column, weight=1)

            ttk.Label(
                card,
                text=description,
                wraplength=240,
                justify="left",
                font=("Segoe UI", 10)
            ).pack(
                anchor="w",
                fill="x",
                expand=True,
                pady=(0, 15)
            )

            badge = ttk.Label(
                card,
                text="✔ Ready",
                bootstyle="success",
                font=("Segoe UI", 10, "bold")
            )

            badge.pack(anchor="e")

        modules.rowconfigure(0, weight=1)
        modules.rowconfigure(1, weight=1)

    def create_stat_card(
        self,
        parent,
        icon,
        title,
        value
    ):

        card = ttk.Labelframe(
            parent,
            padding=15
        )

        card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=8
        )

        ttk.Label(
            card,
            text=icon,
            font=("Segoe UI Emoji", 26)
        ).pack(pady=(0, 6))

        ttk.Label(
            card,
            text=title,
            bootstyle="secondary",
            font=("Segoe UI", 10)
        ).pack()

        ttk.Label(
            card,
            text=value,
            font=("Segoe UI", 18, "bold")
        ).pack(pady=(5, 0))