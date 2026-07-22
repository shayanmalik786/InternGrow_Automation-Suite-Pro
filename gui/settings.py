import tkinter as tk
from tkinter import messagebox

import ttkbootstrap as ttk

from core.settings_manager import SettingsManager


class SettingsPage(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        settings = SettingsManager.load_settings()

        self.theme = tk.StringVar(
            value=settings.get("theme", "flatly")
        )

        self.create_widgets()

    def create_widgets(self):

        ttk.Label(
            self,
            text="⚙ Settings",
            font=("Segoe UI", 26, "bold")
        ).pack(anchor="w")

        ttk.Label(
            self,
            text="Customize your application preferences.",
            bootstyle="secondary",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(0, 20))

        frame = ttk.Labelframe(
            self,
            text="Appearance",
            padding=15
        )

        frame.pack(fill="x")

        ttk.Label(
            frame,
            text="Application Theme"
        ).pack(anchor="w")

        themes = [
            "flatly",
            "cosmo",
            "minty",
            "litera",
            "journal",
            "pulse",
            "sandstone",
            "darkly",
            "superhero"
        ]

        ttk.Combobox(
            frame,
            values=themes,
            textvariable=self.theme,
            state="readonly",
            width=30
        ).pack(anchor="w", pady=10)

        ttk.Label(
            frame,
            text="Restart the application after changing the theme.",
            bootstyle="warning"
        ).pack(anchor="w")

        ttk.Button(
            self,
            text="💾 Save Settings",
            bootstyle="success",
            command=self.save
        ).pack(
            anchor="e",
            pady=20,
            ipadx=10
        )

    def save(self):

        SettingsManager.save_settings(
            {
                "theme": self.theme.get()
            }
        )

        messagebox.showinfo(
            "Settings",
            "Settings saved successfully.\n\nRestart the application to apply the new theme."
        )