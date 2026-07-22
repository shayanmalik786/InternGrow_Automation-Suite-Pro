import tkinter as tk
from tkinter import filedialog, messagebox

import ttkbootstrap as ttk

from core.regex_extractor import RegexExtractor


class RegexPage(ttk.Frame):
    """Regex Extractor Page"""

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.file_path = ""

        self.create_widgets()

    def create_widgets(self):

        ttk.Label(
            self,
            text="🔍 Regex Extractor",
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", pady=(0, 20))

        top = ttk.Frame(self)
        top.pack(fill="x")

        self.file_entry = ttk.Entry(top)
        self.file_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ttk.Button(
            top,
            text="Browse",
            command=self.select_file
        ).pack(side="left")

        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", pady=10)

        ttk.Button(
            button_frame,
            text="Extract",
            bootstyle="success",
            command=self.extract_patterns
        ).pack(side="left")

        ttk.Button(
            button_frame,
            text="Clear",
            bootstyle="secondary",
            command=self.clear_output
        ).pack(side="left", padx=10)

        self.output = tk.Text(
            self,
            height=22,
            wrap="word"
        )

        self.output.pack(fill="both", expand=True)

    def select_file(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if path:
            self.file_path = path
            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, path)

    def extract_patterns(self):

        if not self.file_path:
            messagebox.showwarning(
                "Warning",
                "Please select a file."
            )
            return

        try:

            results = RegexExtractor.extract(
                self.file_path
            )

            self.output.delete("1.0", tk.END)

            for category, matches in results.items():

                self.output.insert(
                    tk.END,
                    f"{category}\n"
                )

                self.output.insert(
                    tk.END,
                    "-" * 40 + "\n"
                )

                if matches:

                    for item in matches:
                        self.output.insert(
                            tk.END,
                            item + "\n"
                        )

                else:

                    self.output.insert(
                        tk.END,
                        "No Matches\n"
                    )

                self.output.insert(
                    tk.END,
                    "\n"
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def clear_output(self):

        self.output.delete(
            "1.0",
            tk.END
        )