import ttkbootstrap as ttk

from config import APP_NAME, APP_VERSION


class AboutPage(ttk.Frame):
    """About Page"""

    def __init__(self, parent):
        super().__init__(parent, padding=25)

        self.create_widgets()

    def create_widgets(self):

        # =========================
        # Title
        # =========================

        ttk.Label(
            self,
            text="ℹ About Automation Suite Pro",
            font=("Segoe UI", 26, "bold")
        ).pack(anchor="w")

        ttk.Label(
            self,
            text="Python Desktop Utility Application",
            bootstyle="secondary",
            font=("Segoe UI", 12)
        ).pack(anchor="w", pady=(0, 20))

        # =========================
        # Project Information
        # =========================

        info = ttk.Labelframe(
            self,
            text="Project Information",
            padding=15
        )

        info.pack(fill="x", pady=10)

        ttk.Label(
            info,
            text=f"Application : {APP_NAME}"
        ).pack(anchor="w", pady=2)

        ttk.Label(
            info,
            text=f"Version : {APP_VERSION}"
        ).pack(anchor="w", pady=2)

        ttk.Label(
            info,
            text="Developed For : InternGrow Python Internship"
        ).pack(anchor="w", pady=2)

        ttk.Label(
            info,
            text="GUI Framework : Tkinter + ttkbootstrap"
        ).pack(anchor="w", pady=2)

        ttk.Label(
            info,
            text="Programming Language : Python"
        ).pack(anchor="w", pady=2)

        # =========================
        # Features
        # =========================

        features = ttk.Labelframe(
            self,
            text="Implemented Modules",
            padding=15
        )

        features.pack(fill="x", pady=15)

        modules = [
            "📂 File Organizer",
            "📦 ZIP Manager",
            "🔍 Regex Extractor",
            "🌐 Web Scraper",
            "📜 Activity Logger",
            "⚙ Settings Manager"
        ]

        for module in modules:

            ttk.Label(
                features,
                text=f"✔ {module}",
                font=("Segoe UI", 11)
            ).pack(anchor="w", pady=2)

        # =========================
        # Libraries
        # =========================

        libraries = ttk.Labelframe(
            self,
            text="Libraries Used",
            padding=15
        )

        libraries.pack(fill="x", pady=10)

        libs = [
            "Python Standard Library",
            "ttkbootstrap",
            "BeautifulSoup (bs4)",
            "Requests",
            "Regular Expressions (re)",
            "Pathlib"
        ]

        for lib in libs:

            ttk.Label(
                libraries,
                text=f"• {lib}"
            ).pack(anchor="w", pady=2)

        # =========================
        # Footer
        # =========================

        ttk.Separator(self).pack(fill="x", pady=20)

        ttk.Label(
            self,
            text="Automation Suite Pro © 2026\nDeveloped as an Internship Project",
            justify="center",
            bootstyle="secondary",
            font=("Segoe UI", 10)
        ).pack()