import tkinter as tk
from tkinter import filedialog, messagebox

import ttkbootstrap as ttk

from core.zip_manager import ZipManager


class ZipManagerPage(ttk.Frame):
    """ZIP Manager Page"""

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.folder = tk.StringVar()
        self.zip_file = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):

        ttk.Label(
            self,
            text="📦 ZIP Manager",
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", pady=(0, 20))

        compress = ttk.Labelframe(
            self,
            text="Compress Folder",
            padding=15
        )
        compress.pack(fill="x", pady=10)

        row = ttk.Frame(compress)
        row.pack(fill="x")

        ttk.Entry(
            row,
            textvariable=self.folder
        ).pack(side="left", fill="x", expand=True)

        ttk.Button(
            row,
            text="Browse",
            command=self.select_folder
        ).pack(side="right", padx=10)

        ttk.Button(
            compress,
            text="Create ZIP",
            bootstyle="success",
            command=self.compress
        ).pack(pady=15)

        extract = ttk.Labelframe(
            self,
            text="Extract ZIP",
            padding=15
        )
        extract.pack(fill="x", pady=20)

        row2 = ttk.Frame(extract)
        row2.pack(fill="x")

        ttk.Entry(
            row2,
            textvariable=self.zip_file
        ).pack(side="left", fill="x", expand=True)

        ttk.Button(
            row2,
            text="Browse",
            command=self.select_zip
        ).pack(side="right", padx=10)

        ttk.Button(
            extract,
            text="Extract ZIP",
            bootstyle="info",
            command=self.extract
        ).pack(pady=15)

    def select_folder(self):

        folder = filedialog.askdirectory()

        if folder:
            self.folder.set(folder)

    def select_zip(self):

        file = filedialog.askopenfilename(
            filetypes=[("ZIP Files", "*.zip")]
        )

        if file:
            self.zip_file.set(file)

    def compress(self):

        success, message = ZipManager.compress_folder(
            self.folder.get()
        )

        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

    def extract(self):

        zip_path = self.zip_file.get()

        if not zip_path:
            messagebox.showwarning(
                "Warning",
                "Please select a ZIP file."
            )
            return

        destination = filedialog.askdirectory(
            title="Select Destination Folder"
        )

        if not destination:
            return

        success, message = ZipManager.extract_zip(
            zip_path,
            destination
        )

        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)