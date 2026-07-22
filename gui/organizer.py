import tkinter as tk
from tkinter import filedialog, messagebox

import ttkbootstrap as ttk

from core.file_organizer import FileOrganizer


class OrganizerPage(ttk.Frame):
    """File Organizer page."""

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.folder_path = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):

        ttk.Label(
            self,
            text="📂 File Organizer",
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", pady=(0, 25))

        ttk.Label(
            self,
            text="Select Folder"
        ).pack(anchor="w")

        path_frame = ttk.Frame(self)
        path_frame.pack(fill="x", pady=10)

        ttk.Entry(
            path_frame,
            textvariable=self.folder_path
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ttk.Button(
            path_frame,
            text="Browse",
            bootstyle="info",
            command=self.browse_folder
        ).pack(side="right")

        ttk.Separator(self).pack(fill="x", pady=20)

        ttk.Label(
            self,
            text="Supported Categories",
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w")

        categories = [
            "🖼 Images",
            "📄 Documents",
            "📊 Spreadsheets",
            "📽 Presentations",
            "🎥 Videos",
            "🎵 Music",
            "🗜 Archives",
            "🐍 Python Files",
            "📦 Others"
        ]

        for category in categories:
            ttk.Label(
                self,
                text=category
            ).pack(anchor="w", padx=15)

        ttk.Button(
            self,
            text="Organize Files",
            bootstyle="success",
            command=self.organize_files
        ).pack(
            pady=30,
            ipadx=20,
            ipady=8
        )

    def browse_folder(self):

        folder = filedialog.askdirectory()

        if folder:
            self.folder_path.set(folder)

    def organize_files(self):

        folder = self.folder_path.get().strip()

        if not folder:
            messagebox.showwarning(
                "Folder Required",
                "Please select a folder first."
            )
            return

        organizer = FileOrganizer(folder)

        success, message = organizer.organize()

        if success:

            messagebox.showinfo(
                "Success",
                message
            )

        else:

            messagebox.showerror(
                "Error",
                message
            )