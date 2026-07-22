import ttkbootstrap as ttk

from config import (
    APP_NAME,
    APP_VERSION,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    MIN_WIDTH,
    MIN_HEIGHT,
    THEME,
)

from gui.sidebar import Sidebar
from gui.dashboard import DashboardPage
from gui.organizer import OrganizerPage
from gui.zip_manager import ZipManagerPage
from gui.regex import RegexPage
from gui.scraper import ScraperPage
from gui.activity import ActivityPage
from gui.settings import SettingsPage
from gui.about import AboutPage


class AutomationSuiteApp(ttk.Window):
    """Main Application Window"""

    def __init__(self):
        super().__init__(themename=THEME)

        self.title(f"{APP_NAME} v{APP_VERSION}")
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.minsize(MIN_WIDTH, MIN_HEIGHT)

        self.center_window()
        self.create_layout()

    def center_window(self):

        self.update_idletasks()

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = (screen_width - WINDOW_WIDTH) // 2
        y = (screen_height - WINDOW_HEIGHT) // 2

        self.geometry(
            f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}"
        )

    def create_layout(self):

        self.sidebar = Sidebar(
            self,
            self.change_page
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.content = ttk.Frame(
            self,
            padding=20
        )

        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.current_page = None

        self.sidebar.select_page("dashboard")

    def clear_page(self):

        if self.current_page:
            self.current_page.destroy()

    def change_page(self, page):

        self.clear_page()

        pages = {
            "dashboard": DashboardPage,
            "organizer": OrganizerPage,
            "zip": ZipManagerPage,
            "regex": RegexPage,
            "scraper": ScraperPage,
            "activity": ActivityPage,
            "settings": SettingsPage,
            "about": AboutPage,
        }

        page_class = pages.get(page)

        if page_class:

            self.current_page = page_class(
                self.content
            )

        else:

            self.current_page = ttk.Frame(
                self.content
            )

            ttk.Label(
                self.current_page,
                text="Page Not Found",
                font=("Segoe UI", 22, "bold")
            ).pack(pady=40)

        self.current_page.pack(
            fill="both",
            expand=True
        )