import tkinter as tk
from tkinter import filedialog, messagebox

import ttkbootstrap as ttk

from core.logger import ActivityLogger


class ActivityPage(ttk.Frame):
    """Activity Logs Page"""

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.logger = ActivityLogger()

        self.create_widgets()

        self.load_logs()

    def create_widgets(self):

        # =========================
        # Title
        # =========================

        ttk.Label(
            self,
            text="📜 Activity Logs",
            font=("Segoe UI", 26, "bold")
        ).pack(anchor="w")

        ttk.Label(
            self,
            text="View all application activities.",
            bootstyle="secondary",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(0, 15))

        # =========================
        # Buttons
        # =========================

        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", pady=(0, 10))

        ttk.Button(
            button_frame,
            text="🔄 Refresh",
            bootstyle="info",
            command=self.load_logs
        ).pack(side="left")

        ttk.Button(
            button_frame,
            text="🗑 Clear Logs",
            bootstyle="danger",
            command=self.clear_logs
        ).pack(side="left", padx=10)

        ttk.Button(
            button_frame,
            text="💾 Export",
            bootstyle="success",
            command=self.export_logs
        ).pack(side="left")

        # =========================
        # Log Viewer
        # =========================

        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame)

        self.text = tk.Text(
            frame,
            wrap="word",
            font=("Consolas", 10),
            yscrollcommand=scrollbar.set
        )

        scrollbar.config(command=self.text.yview)

        scrollbar.pack(side="right", fill="y")

        self.text.pack(
            side="left",
            fill="both",
            expand=True
        )

    def load_logs(self):

        self.text.delete("1.0", tk.END)

        logs = self.logger.read_logs()

        self.text.insert(
            tk.END,
            logs
        )

    def clear_logs(self):

        if not messagebox.askyesno(
            "Confirm",
            "Clear all activity logs?"
        ):
            return

        self.logger.clear_logs()

        self.load_logs()

        messagebox.showinfo(
            "Success",
            "Activity logs cleared successfully."
        )

    def export_logs(self):

        logs = self.text.get("1.0", tk.END)

        if not logs.strip():
            messagebox.showwarning(
                "Warning",
                "No logs available."
            )
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt")
            ]
        )

        if not filename:
            return

        try:

            with open(
                filename,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(logs)

            messagebox.showinfo(
                "Success",
                "Logs exported successfully."
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )